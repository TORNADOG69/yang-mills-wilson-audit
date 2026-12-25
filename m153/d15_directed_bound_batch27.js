#!/usr/bin/env node
"use strict";
/**
 * Batch 27 — Exact Directed-Rounding Upper Bound for Full `D15` (`pure15` + `mixed15`)
 * on the 3^3 SU(2) Wilson Lattice at beta = 1.
 *
 * 100% pure BigInt directed-rounding arithmetic (scale Q = 10^30, upward ceilings
 * ce(a, b) = (a + b - 1n) / b, integer isqrtCeil, final ceilings in 10^-12).
 * Zero floating-point arithmetic is used in any bound.
 *
 * Proof ingredients:
 *   1. Clean-room verification of `odd[11]` (1,748,223 supports) and `odd[13]` (20,092
 *      base orbits / 24,481,521 supports: exact match with Batch 17 `pure13` in both
 *      `simple13` and `nonsimple13`, Single q=1 and Triple q=7).
 *   2. Exact exhaustive orbit census & unified global AM-GM + Parseval + Gauge-Tree
 *      Poisson Hypercontractivity bound for ALL of `D15 = pure15 U mixed15`
 *      (odd-popcount center charges q in {1, 2, 4} Single x3 and q = 7 Triple x1;
 *      E_mu[phi_a] = 0 identically by Z_2^3 center symmetry):
 *        E(D15_q, D15_q) <= N_p * s^{-15} * (sum_{a in pure15_q} lambda_a^2 * V_a^(p)
 *                                          + sum_{a in mixed15_q} lambda_a^2 * V_a^(p)),
 *      valid for any (p, s, N_p) with p in (1, 2], s^81 <= (p - 1)^55, N_p >= ||mu||_p^2.
 *      Bounding `pure15` and `mixed15` inside the same linear HG(V^(p)) sum eliminates
 *      any 2*sqrt(pure15 * mixed15) cross penalty!
 *   3. Exact e0-incidence double-counting orbit extraction for `pure15` (both `simple15`
 *      and `nonsimple15`, all 16 Eulerian partitions of 15 into parts >= 3):
 *      every q=7 support has 15 edges (all in the single ts-orbit of 81 edges) and every
 *      q=1 support has nx >= 3 x-edges (all in the single ts1-orbit of 27 x-edges), so
 *      every orbit intersects {m : edge 0 in m} with exact orbit size
 *      |O_ts(m)| = 81 * |O_ts(m) cap X_0| / 15 (q=7) and
 *      |O_ts1(m)| = 27 * |O_ts1(m) cap X_0| / nx (q=1, x3 for q in {1,2,4}).
 *   4. Exact sector-by-sector isqrtCeil PSD crosses C(D15, D3..D13), exact bit-for-bit
 *      10^30 replay of E(D >= 16) = 0.143982203940 from `far-tail-independent-output.txt`,
 *      and updated zero-missing-pieces beta = 1 full ledger with parity-aware
 *      2*C(D <= 15, D >= 16).
 */

const fs = require("fs");
const path = require("path");
const t0 = Date.now();
const log = (...a) => console.log(`[${((Date.now() - t0) / 1000).toFixed(1)}s]`, ...a);

// ==================== 1. EXACT BIGINT Q30 DIRECTED ARITHMETIC ====================
const Q = 10n ** 30n;
const ce = (a, b) => (a + b - 1n) / b;
const mul = (a, b) => ce(a * b, Q);
const pow = (a, n) => { let v = Q; for (let i = 0; i < n; i++) v = mul(v, a); return v; };
const min = (...xs) => xs.reduce((a, b) => a < b ? a : b);
const to12 = x => ce(x, 10n ** 18n);
const fmt12 = x12 => { let s = String(x12).padStart(13, "0"); return s.slice(0, -12) + "." + s.slice(-12); };
const fmtQ = xQ => fmt12(to12(xQ));

function P(str) {
  let [a, b = ""] = String(str).split(".");
  return BigInt(a || "0") * Q + BigInt((b + "0".repeat(30)).slice(0, 30));
}
function parseFrac(str) {
  str = String(str);
  if (str.includes("/")) { let [a, b] = str.split("/"); return [BigInt(a), BigInt(b)]; }
  if (str.includes(".")) { let [a, b] = str.split("."); return [BigInt((a || "0") + b), 10n ** BigInt(b.length)]; }
  return [BigInt(str), 1n];
}
function isqrtCeil(n) {
  if (n <= 0n) return 0n;
  let x = n, y = (x + 1n) >> 1n;
  while (y < x) { x = y; y = (x + n / x) >> 1n; }
  return x * x < n ? x + 1n : x;
}
function srQ(a) { return isqrtCeil(a * Q); }
function sqQ(a) { return ce(a * a, Q); }
function psdQ(a, b) { return isqrtCeil(a * b); }
function combineQ(...xs) {
  let s = 0n;
  for (let x of xs) s += srQ(x);
  return sqQ(s);
}

// Exact Bessel I_n(num/den) interval [lo, hi] in Q30 with explicit doubled omitted tail
const fact = [1n];
for (let n = 1; n <= 160; n++) fact.push(fact[n - 1] * BigInt(n));
function IvalFrac(num, den, n) {
  let lo = 0n, hi = 0n, bn = BigInt(num), bd = BigInt(den);
  for (let k = 0; k <= 45; k++) {
    let p = 2 * k + n;
    let numTerm = Q * (bn ** BigInt(p));
    let denTerm = (2n ** BigInt(p)) * (bd ** BigInt(p)) * fact[k] * fact[k + n];
    lo += numTerm / denTerm;
    hi += ce(numTerm, denTerm);
  }
  let k = 46, p = 2 * k + n;
  let numTerm = 2n * Q * (bn ** BigInt(p));
  let denTerm = (2n ** BigInt(p)) * (bd ** BigInt(p)) * fact[k] * fact[k + n];
  hi += ce(numTerm, denTerm);
  return [lo, hi];
}
const MAX_N_TABLE = 16;
const r1_exact = Array.from({ length: MAX_N_TABLE }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(1n, 1n, n + 1)[1] * Q, IvalFrac(1n, 1n, 1)[0])
);
const r1_pure15_w2 = pow(pow(r1_exact[1], 15), 2); // exact directed ceiling of r_1(1)^30

// ==================== 2. 3^3 TORUS GEOMETRY & SYMMETRY GROUPS ====================
const V = 27, E = 81;
const co = v => [v % 3, (v / 3 | 0) % 3, v / 9 | 0];
const vv = (x, y, z) => (x + 3) % 3 + 3 * ((y + 3) % 3) + 9 * ((z + 3) % 3);
const step = (i, k, d) => { let p = co(i); p[k] += d; return vv(p[0], p[1], p[2]); };
const edge = (i, k, d = 1) => 3 * (d === 1 ? i : step(i, k, -1)) + k;
const edges = Array.from({ length: E }, (_, e) => [e / 3 | 0, step(e / 3 | 0, e % 3, 1)]);
const em = Array.from({ length: E }, (_, e) => 1n << BigInt(e));
const charge = edges.map(([a, b], e) => co(a)[e % 3] === 2 ? 1 << (e % 3) : 0);
const vvEdges = Array.from({ length: V }, () => []);
for (let e = 0; e < E; e++) for (let v of edges[e]) vvEdges[v].push(e);
const nb = Array.from({ length: V }, () => []);
for (let i = 0; i < V; i++)
  for (let k = 0; k < 3; k++)
    for (let sg of [1, -1]) nb[i].push([step(i, k, sg), edge(i, k, sg)]);

const key2 = (a, b) => Math.min(a, b) * 27 + Math.max(a, b);
const eidx = new Map(edges.map(([a, b], i) => [key2(a, b), i]));

const ts = [];   // full symmetry group (order 1296)
const ts1 = [];  // stabilizer of q = 1 (fixes x-axis, order 432)
for (let p of [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]])
  for (let g = 0; g < 8; g++)
    for (let t = 0; t < 27; t++) {
      let sh = co(t);
      let f = v => {
        let c = co(v);
        return vv(
          sh[0] + ((g & 1) ? -1 : 1) * c[p[0]],
          sh[1] + ((g & 2) ? -1 : 1) * c[p[1]],
          sh[2] + ((g & 4) ? -1 : 1) * c[p[2]]
        );
      };
      let tr = Int8Array.from(edges, ([u, v]) => eidx.get(key2(f(u), f(v))));
      ts.push(tr);
      if (p[0] === 0) ts1.push(tr);
    }
if (ts.length !== 1296 || ts1.length !== 432) throw Error("sym group size");

// Pre-bucket ts and ts1 by preimage of edge 0: tsByPre0[e] = { tr in ts : tr[e] === 0 }
const tsByPre0 = Array.from({ length: E }, () => []);
for (let tr of ts) {
  for (let e = 0; e < E; e++) if (tr[e] === 0) { tsByPre0[e].push(tr); break; }
}
for (let e = 0; e < E; e++) if (tsByPre0[e].length !== 16) throw Error("tsByPre0 size");

const ts1ByPre0 = Array.from({ length: E }, () => []);
for (let tr of ts1) {
  for (let e = 0; e < E; e++) if (tr[e] === 0) { ts1ByPre0[e].push(tr); break; }
}
for (let e = 0; e < E; e++) {
  let expect = (e % 3 === 0) ? 16 : 0;
  if (ts1ByPre0[e].length !== expect) throw Error("ts1ByPre0 size");
}

function maskToEdges(m) {
  let a = [];
  for (let e = 0; e < E; e++) if (m & em[e]) a.push(e);
  return a;
}

// Sharded Set for BigInt masks exceeding V8's 2^24 single-Set capacity
class ShardedSet {
  constructor(nShards = 16) {
    this.mask = BigInt(nShards - 1);
    this.shards = Array.from({ length: nShards }, () => new Set());
  }
  add(m) { this.shards[Number((m >> 1n) & this.mask)].add(m); }
  has(m) { return this.shards[Number((m >> 1n) & this.mask)].has(m); }
  delete(m) { return this.shards[Number((m >> 1n) & this.mask)].delete(m); }
  get size() { let s = 0; for (let sh of this.shards) s += sh.size; return s; }
}

// Simple loops of length 3..11 (all vertices, with charge q and edge-0 flag)
const loops = Array.from({ length: 12 }, () => []);
const loopsByQ = Array.from({ length: 12 }, () => Array.from({ length: 8 }, () => []));
const loopsAt0 = Array.from({ length: 12 }, () => []);
for (let start = 0; start < V; start++) {
  function dfs(i, seen, len, firstV, mask, q) {
    for (let [j, e] of nb[i]) {
      if (j < start) continue;
      if (j === start) {
        if (len >= 2 && len <= 10 && firstV < i) {
          let m = mask | em[e], qf = q ^ charge[e], L = len + 1;
          let obj = { m, q: qf };
          loops[L].push(obj);
          loopsByQ[L][qf].push(obj);
          if (m & 1n) loopsAt0[L].push(obj);
        }
        continue;
      }
      if ((seen >> j & 1) || len >= 10) continue;
      dfs(j, seen | (1 << j), len + 1, len === 0 ? j : firstV, mask | em[e], q ^ charge[e]);
    }
  }
  dfs(start, 1 << start, 0, -1, 0n, 0);
}
log("Enumerated simple loops L[3..11]:", [3,4,5,6,7,8,9,10,11].map(n => `${n}:${loops[n].length}`).join(", "));
const EXPECTED_L = { 3: 27, 4: 81, 5: 324, 6: 972, 7: 4536, 8: 18387, 9: 65088, 10: 228744 };
for (let [n, sz] of Object.entries(EXPECTED_L)) {
  if (loops[n].length !== sz) throw Error(`L[${n}] mismatch: ${loops[n].length} != ${sz}`);
}

// Plaquette conflict masks
const conf = Array.from({ length: E }, (_, i) => em[i]);
for (let lp of loops[4]) {
  let m = lp.m;
  for (let e = 0; e < E; e++) if (m & em[e]) conf[e] |= m;
}
const misCache = new Map();
function mis(m) {
  if (!m) return 0;
  let c = misCache.get(m);
  if (c !== undefined) return c;
  let b = m & -m, i = b.toString(2).length - 1;
  let k = Math.max(mis(m ^ b), 1 + mis(m & ~conf[i]));
  if (misCache.size < 4000000) misCache.set(m, k);
  return k;
}

// Exact SU(2) vertex intertwiner multiplicity
const multCache = new Map();
function mult(ns) {
  let key = ns.slice().sort((a, b) => a - b).join(",");
  if (multCache.has(key)) return multCache.get(key);
  let m = new Map([[0, 1]]);
  for (let n of ns) {
    let p = new Map();
    for (let [a, v] of m) for (let b = Math.abs(a - n); b <= a + n; b += 2) p.set(b, (p.get(b) || 0) + v);
    m = p;
  }
  let ans = m.get(0) || 0;
  multCache.set(key, ans);
  return ans;
}

// Path decomposition & cycle helpers
function pathsOf(pMap) {
  let a = Array.from({ length: 27 }, () => []), left = new Set(pMap.keys()), out = [];
  for (let e of pMap.keys()) for (let v of edges[e]) a[v].push(e);
  let walk = (v, e, free) => {
    let start = v, n = pMap.get(e), es = [];
    for (;;) {
      if (!left.delete(e)) throw Error("path repeated");
      es.push(e);
      if (pMap.get(e) !== n) throw Error("bivalent label");
      let [x, y] = edges[e]; v = v === x ? y : x;
      if (v === start || a[v].length !== 2) break;
      e = a[v].find(f => left.has(f));
      if (e === undefined) throw Error("path gap");
    }
    return { n, es, loop: v === start, free, start, end: v };
  };
  for (let v = 0; v < 27; v++) if (a[v].length !== 0 && a[v].length !== 2)
    for (let e of a[v]) if (left.has(e)) out.push(walk(v, e, false));
  while (left.size) { let e = left.values().next().value; out.push(walk(edges[e][0], e, true)); }
  return { out, a };
}
function walkPath(es, u) {
  let v = u, used = new Set(), steps = [];
  while (steps.length < es.length) {
    let e = es.find(e => !used.has(e) && edges[e].includes(v));
    if (e === undefined) throw Error("path");
    used.add(e); let [a, b] = edges[e], w = v === a ? b : a;
    steps.push([e, v === a ? 1 : -1]); v = w;
  }
  return { steps, v };
}
function cyclesFor(base) {
  let left = new Set(base), adj = Array.from({ length: 27 }, () => []);
  for (let e of left) for (let v of edges[e]) adj[v].push(e);
  let C = [];
  while (left.size) {
    let e0 = left.values().next().value, u = edges[e0][0], v = edges[e0][1], found = null;
    function rec(v, seen, es) {
      if (found) return;
      if (v === u) { found = es; return; }
      for (let e of adj[v]) if (left.has(e) && !es.includes(e)) {
        let [x, y] = edges[e], z = x === v ? y : x;
        if (z === u || !(seen >> z & 1)) rec(z, seen | (1 << z), [...es, e]);
      }
    }
    rec(v, (1 << u) | (1 << v), [e0]);
    if (!found || found.length < 3) throw Error("Euler cycle");
    for (let e of found) left.delete(e);
    let m = 0n; for (let e of found) m |= em[e];
    C.push({ es: found, m, vs: new Set(found.flatMap(e => edges[e])) });
  }
  return C;
}

// ==================== 3. PRECOMPUTE HG(V^(p)) TABLES ====================
const ROOT_DIR = "C:\\Users\\PC\\.gemini\\antigravity\\brain\\203a34b9-7850-455e-84f6-f6dc1ed8d92f\\scratch\\dot_r7_0815";
const directGrid = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0815-root", "HG-direct-grid.json"), "utf8"));
const interpGrid = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0815-root", "HG-grid.json"), "utf8"));

// Evaluate directly pressure-certified points: 29/20, 3/2, 31/20
const evalList = directGrid.slice(0, 3).map(x => [...x, "0815-direct"]);
const MAX_LABEL_CAP = 7;
const sqrtD = Array.from({ length: MAX_LABEL_CAP + 2 }, (_, d) => d ? srQ(BigInt(d) * Q) - 1n : 0n);

const evalState = evalList.map(([pStr, sStr, aStr, src]) => {
  let [pn, pd] = parseFrac(pStr);
  let [sn, sd] = parseFrac(sStr);
  let [an, ad] = parseFrac(aStr);
  if ((sn ** 81n) * (pd ** 55n) > ((pn - pd) ** 55n) * (sd ** 81n)) {
    throw Error("HG condition failed for p=" + pStr);
  }
  let r4p = Array.from({ length: 2 * MAX_LABEL_CAP + 2 }, (_, n) =>
    n === 0 ? Q : ce(IvalFrac(4n * pn, pd, n + 1)[1] * Q, IvalFrac(4n * pn, pd, 1)[0])
  );
  const capTab = Array.from({ length: MAX_LABEL_CAP + 1 }, (_, n) => {
    if (n === 0) return [];
    let d = BigInt(n + 1), d2 = d * d * Q;
    return Array.from({ length: 16 }, (_, k) => {
      if (k === 0) return d2;
      let v = Q;
      for (let m = 2; m <= 2 * n; m += 2) v += mul(BigInt(m + 1) * Q, pow(r4p[m], k));
      return min(v, d2);
    });
  });
  const r2pow = Array.from({ length: 16 }, (_, k) => pow(r4p[2], k));
  return {
    pStr, sStr, aStr, src, pn, pd, sn, sd, an, ad, capTab, r2pow,
    // mixed15 accumulators
    mGenS: 0n, mGenT: 0n, mSpS: 0n, mSpT: 0n,
    // pure15 accumulators (simple15 + ns15)
    pSimpleS: 0n, pSimpleT: 0n, pNsS: 0n, pNsT: 0n,
  };
});

// Shared union-find scratch buffer to avoid GC allocations in inner loop
const dsBuf = new Int8Array(27);

// Fast packed-key independent-set enumeration for a path decomposition A
function computeKsList(A, eList) {
  let mp = new Int8Array(E);
  for (let i = 0; i < A.length; i++) for (let e of A[i].es) mp[e] = i;
  let nE = eList.length;
  let ePath = new Int8Array(nE);
  let locConf = new Int32Array(nE);
  for (let i = 0; i < nE; i++) {
    let e = eList[i];
    ePath[i] = mp[e];
    let cf = 0;
    for (let j = 0; j < nE; j++) if (conf[e] & em[eList[j]]) cf |= (1 << j);
    locConf[i] = cf;
  }
  let ksList = [];
  let curKs = new Int8Array(A.length);
  if (A.length <= 13) {
    // Pack 4 bits per path into a single JS safe integer (< 2^52)
    let seen = new Set();
    let mult4 = new Float64Array(A.length);
    for (let i = 0; i < A.length; i++) mult4[i] = Math.pow(16, i);
    function indDfs(idx, forbidden, key) {
      if (!seen.has(key)) { seen.add(key); ksList.push(Int8Array.from(curKs)); }
      for (let j = idx; j < nE; j++) {
        if (forbidden & (1 << j)) continue;
        let pi = ePath[j];
        curKs[pi]++;
        indDfs(j + 1, forbidden | locConf[j], key + mult4[pi]);
        curKs[pi]--;
      }
    }
    indDfs(0, 0, 0);
  } else {
    let seen = new Set();
    function indDfs(idx, forbidden) {
      let kk = curKs.join(",");
      if (!seen.has(kk)) { seen.add(kk); ksList.push(Int8Array.from(curKs)); }
      for (let j = idx; j < nE; j++) {
        if (forbidden & (1 << j)) continue;
        curKs[ePath[j]]++;
        indDfs(j + 1, forbidden | locConf[j]);
        curKs[ePath[j]]--;
      }
    }
    indDfs(0, 0);
  }
  return ksList;
}

// Compute Vgen(A, incAct, M2, ksList, K, capTab)
function evalVgen(A, incAct, M2, ksList, K, capTab) {
  let Vgen = M2;
  let nA = A.length;
  for (let ki = 0; ki < ksList.length; ki++) {
    let ks = ksList[ki];
    let v = Q, ww = Q;
    for (let i = 0; i < nA; i++) {
      let ai = A[i], k = ks[i];
      let cm = capTab[ai.n][k];
      v = mul(v, cm);
      let d = BigInt(ai.n + 1);
      ww = mul(ww, k ? cm : d * (ai.loop ? d : 1n) * Q);
    }
    for (let ii = 0; ii < incAct.length; ii++) {
      let I = incAct[ii];
      let s1 = -1, sCnt = 0, r1 = -1, rCnt = 0;
      for (let idx = 0; idx < I.length; idx++) {
        let i = I[idx];
        if (ks[i] > 0) { sCnt++; s1 = i; } else { rCnt++; r1 = i; }
      }
      let j = sCnt === 1 ? s1 : (rCnt === 1 ? r1 : -1);
      if (j >= 0) ww = ce(ww * Q, sqrtD[A[j].n + 1]);
    }
    let u = Q;
    for (let z = 0; z < 27; z++) dsBuf[z] = z;
    for (let idx = 0; idx < nA; idx++) {
      let i = K[idx], ai = A[i];
      if (ks[i]) u = mul(u, capTab[ai.n][ks[i]]);
      else if (ai.free) { let d = BigInt(ai.n + 1); u *= d * d; }
      else {
        let rA = ai.start; while (dsBuf[rA] !== rA) rA = dsBuf[rA];
        let rB = ai.end; while (dsBuf[rB] !== rB) rB = dsBuf[rB];
        if (rA === rB) { let d = BigInt(ai.n + 1); u *= d * d; }
        else dsBuf[rA] = rB;
      }
    }
    if (v < Vgen) Vgen = v;
    if (ww < Vgen) Vgen = ww;
    if (u < Vgen) Vgen = u;
  }
  return Vgen;
}

// ==================== 4. BUILD ODD BASE ORBITS [3, 5, 7, 9, 11, 13] ====================
function addUnion2Set(S, a, b) {
  let A = loops[a], B = loops[b];
  for (let i = 0; i < A.length; i++) {
    let m = A[i].m;
    for (let j = (a === b ? i + 1 : 0); j < B.length; j++) {
      let n = B[j].m;
      if (!(m & n)) S.add(m | n);
    }
  }
}

const oddSets = {
  3: new Set(loops[3].map(x => x.m)),
  5: new Set(loops[5].map(x => x.m)),
  7: new Set(loops[7].map(x => x.m)),
  9: new Set(loops[9].map(x => x.m)),
  11: new Set(loops[11].map(x => x.m)),
};
addUnion2Set(oddSets[7], 3, 4);
addUnion2Set(oddSets[9], 3, 6);
addUnion2Set(oddSets[9], 4, 5);
addUnion2Set(oddSets[11], 3, 8);
addUnion2Set(oddSets[11], 4, 7);
addUnion2Set(oddSets[11], 5, 6);
for (let i = 0; i < loops[3].length; i++) {
  let m1 = loops[3][i].m;
  for (let j = i + 1; j < loops[3].length; j++) if (!(m1 & loops[3][j].m)) {
    let m2 = m1 | loops[3][j].m;
    for (let k = j + 1; k < loops[3].length; k++) if (!(m2 & loops[3][k].m)) oddSets[9].add(m2 | loops[3][k].m);
    for (let lp5 of loops[5]) if (!(m2 & lp5.m)) oddSets[11].add(m2 | lp5.m);
  }
}
for (let i = 0; i < loops[4].length; i++) {
  let m1 = loops[4][i].m;
  for (let j = i + 1; j < loops[4].length; j++) if (!(m1 & loops[4][j].m)) {
    let m2 = m1 | loops[4][j].m;
    for (let lp3 of loops[3]) if (!(m2 & lp3.m)) oddSets[11].add(m2 | lp3.m);
  }
}
if (oddSets[11].size !== 1748223) throw Error("odd[11] mismatch: " + oddSets[11].size);

function extractOddBaseOrbits(S) {
  let out = [];
  for (let m of S) {
    let a = maskToEdges(m);
    let O = new Set(), stab = [];
    for (let tr of ts) {
      let z = 0n; for (let e of a) z |= em[tr[e]];
      O.add(z); if (z === m) stab.push(tr);
    }
    if (O.size * stab.length !== ts.length) throw Error("stabilizer");
    for (let z of O) S.delete(z);
    let q = 0; for (let e of a) q ^= charge[e];
    if (q !== 1 && q !== 2 && q !== 4 && q !== 7) throw Error("unexpected odd charge " + q);
    out.push({ m, a, q, Osize: O.size, stab });
  }
  return out;
}

const oddBaseOrbs = {
  3: extractOddBaseOrbits(oddSets[3]),
  5: extractOddBaseOrbits(oddSets[5]),
  7: extractOddBaseOrbits(oddSets[7]),
  9: extractOddBaseOrbits(oddSets[9]),
  11: extractOddBaseOrbits(oddSets[11]),
};
log("Extracted odd base orbits [3..11]:", [3,5,7,9,11].map(oc => `${oc}:${oddBaseOrbs[oc].length}`).join(", "));

// Build odd[13] base orbits using exact e0-filtered extraction for q=1 (ts1, x3) and q=7 (ts, x1)
// Note: for odd[13], we also need the exact stabilizer `stab` (for kAdd=1 mixed15), which has
// |stab| = 1296 / Osize and is a subset of ts1 (for q=1) or ts (for q=7).
// Even better: if m contains edge 0, then every g in stab(m) maps edge 0 to some e in m (an x-edge for q=1),
// so g^{-1} maps e to 0 -> g^{-1} in tsByPre0[e] -> g in {tr : tr[e] === 0} for e in m? Wait:
// g(m) = m ==> g(0) in m ==> g^{-1}(e) = 0 for some e in m, or equivalently g(e') = 0 for some e' in m!
// Because g(m) = m and 0 in m ==> e' = g^{-1}(0) is in m ==> g in tsByPre0[e']!!
// So stab(m) is ALWAYS a subset of union_{e in m cap E0} tsByPre0[e]!!
function extractOrbitsFromE0(shSet, q, ocLen, needStab) {
  const isQ1 = (q === 1);
  const byPre0 = isQ1 ? ts1ByPre0 : tsByPre0;
  const E0size = isQ1 ? 27 : 81;
  const multQ = isQ1 ? 3 : 1;
  const grpOrder = isQ1 ? 432 : 1296;
  const out = [];
  for (let sh of shSet.shards) {
    for (let m of sh) {
      let a = maskToEdges(m);
      let e0List = isQ1 ? a.filter(e => e % 3 === 0) : a;
      let denom = e0List.length;
      if (denom === 0) throw Error("no E0 edge in m");
      let O0 = new Set();
      let stab = needStab ? [] : null;
      for (let ei = 0; ei < denom; ei++) {
        let trs = byPre0[e0List[ei]];
        for (let ti = 0; ti < 16; ti++) {
          let tr = trs[ti];
          let z = 0n;
          for (let k = 0; k < ocLen; k++) z |= em[tr[a[k]]];
          O0.add(z);
          if (needStab && z === m) stab.push(tr);
        }
      }
      for (let z of O0) shSet.delete(z);
      let num = E0size * O0.size;
      if (num % denom !== 0) throw Error(`orbit divisibility failed: ${num} % ${denom}`);
      let OsizeQ = num / denom;
      if (needStab && OsizeQ * stab.length !== grpOrder) {
        throw Error(`stabilizer size mismatch: ${OsizeQ} * ${stab.length} != ${grpOrder}`);
      }
      out.push({ m, a, q, Osize: multQ * OsizeQ, OsizeQ, stab });
    }
  }
  return out;
}

// 1) simple13 at edge 0 (q=1 and q=7)
const simple13_q1 = new ShardedSet(16);
const simple13_q7 = new ShardedSet(16);
{
  function dfs13(v, seen, len, mask, q) {
    if (len === 12) {
      for (let [u, e] of nb[v]) {
        if (u === 0 && e !== 0) {
          let qf = q ^ charge[e];
          if (qf === 1) simple13_q1.add(mask | em[e]);
          else if (qf === 7) simple13_q7.add(mask | em[e]);
          break;
        }
      }
      return;
    }
    for (let [u, e] of nb[v]) {
      if (!(seen & (1 << u))) dfs13(u, seen | (1 << u), len + 1, mask | em[e], q ^ charge[e]);
    }
  }
  dfs13(1, 3, 1, 1n, charge[0]);
}
const s13Orbs1 = extractOrbitsFromE0(simple13_q1, 1, 13, true);
const s13Orbs7 = extractOrbitsFromE0(simple13_q7, 7, 13, true);
const s13Supps1 = s13Orbs1.reduce((s, o) => s + o.OsizeQ, 0);
const s13Supps7 = s13Orbs7.reduce((s, o) => s + o.OsizeQ, 0);
if (s13Orbs1.length !== 4658 || s13Supps1 !== 1972512 || s13Orbs7.length !== 1858 || s13Supps7 !== 2349000) {
  throw Error(`simple13 mismatch: q1=(${s13Orbs1.length},${s13Supps1}), q7=(${s13Orbs7.length},${s13Supps7})`);
}

// 2) ns13 at edge 0 (q=1 and q=7): partitions of 13 into >=2 parts >=3
const ns13Parts = [[3,10],[4,9],[5,8],[6,7],[3,3,7],[3,4,6],[3,5,5],[4,4,5],[3,3,3,4]];
const ns13_q1 = new ShardedSet(16);
const ns13_q7 = new ShardedSet(16);
function fillPartitionsAtE0(partList, set1, set7) {
  for (let part of partList) {
    // Choose which distinct part length contains edge 0!
    // For each distinct value `val` in `part`, pick one loop from loopsAt0[val],
    // and pick the remaining parts from loops[...] with edge-disjointness (which
    // automatically forbids edge 0 in the remaining parts!).
    let distinctVals = [...new Set(part)];
    for (let val of distinctVals) {
      let rem = part.slice();
      rem.splice(rem.indexOf(val), 1); // remaining parts sorted ascending
      for (let lp0 of loopsAt0[val]) {
        function rec(idx, m, q, prev) {
          let l = rem[idx];
          if (idx === rem.length - 1) {
            if (idx > 0 && rem[idx - 1] === l) {
              let arr = loops[l];
              for (let j = prev + 1; j < arr.length; j++) {
                let z = arr[j];
                let qf = q ^ z.q;
                if ((qf === 1 || qf === 7) && !(m & z.m)) {
                  if (qf === 1) set1.add(m | z.m); else set7.add(m | z.m);
                }
              }
            } else {
              for (let target of [1, 7]) {
                let arr = loopsByQ[l][q ^ target];
                for (let j = 0; j < arr.length; j++) {
                  let z = arr[j];
                  if (!(m & z.m)) {
                    if (target === 1) set1.add(m | z.m); else set7.add(m | z.m);
                  }
                }
              }
            }
            return;
          }
          let start = (idx > 0 && rem[idx - 1] === l) ? prev + 1 : 0;
          let arr = loops[l];
          for (let j = start; j < arr.length; j++) {
            let z = arr[j];
            if (!(m & z.m)) rec(idx + 1, m | z.m, q ^ z.q, j);
          }
        }
        rec(0, lp0.m, lp0.q, -1);
      }
    }
  }
}
fillPartitionsAtE0(ns13Parts, ns13_q1, ns13_q7);
const ns13Orbs1 = extractOrbitsFromE0(ns13_q1, 1, 13, true);
const ns13Orbs7 = extractOrbitsFromE0(ns13_q7, 7, 13, true);
const ns13Supps1 = ns13Orbs1.reduce((s, o) => s + o.OsizeQ, 0);
const ns13Supps7 = ns13Orbs7.reduce((s, o) => s + o.OsizeQ, 0);
if (ns13Orbs1.length !== 10707 || ns13Supps1 !== 4252554 || ns13Orbs7.length !== 2869 || ns13Supps7 !== 3457323) {
  throw Error(`ns13 mismatch: q1=(${ns13Orbs1.length},${ns13Supps1}), q7=(${ns13Orbs7.length},${ns13Supps7})`);
}
oddBaseOrbs[13] = [...s13Orbs1, ...ns13Orbs1, ...s13Orbs7, ...ns13Orbs7];
log(`[PASS] Verified odd[13]: ${oddBaseOrbs[13].length} base orbits (s13=${s13Orbs1.length}+${s13Orbs7.length}, ns13=${ns13Orbs1.length}+${ns13Orbs7.length}), total supports=${3*(s13Supps1+ns13Supps1)+(s13Supps7+ns13Supps7)} (EXACT match with Batch 17 pure13!)`);

// ==================== 5. EXACT MIXED15 CENSUS & STREAMING HG(V^(p)) ====================
const censusByOc = {};
for (let oc of [3, 5, 7, 9, 11, 13]) {
  censusByOc[oc] = {
    kAdd: (15 - oc) / 2,
    baseOrbs: oddBaseOrbs[oc].length,
    mixOrbs: 0, suppS: 0, suppT: 0, modesS: 0, modesT: 0,
  };
}
let mixOrbs15 = 0, maxLabel = 0, splitEligible = 0;
let sumW2M2_mS = 0n, sumW2M2_mT = 0n;
const byM_mS = [0, 0, 0, 0], byM_mT = [0, 0, 0, 0];

function processMixed15Orbit(oc, q, N, t, p, a) {
  mixOrbs15++;
  let c = censusByOc[oc];
  c.mixOrbs++;

  let pMap = new Map(), w = Q, degCheck = 0, f1 = 0, f2 = 0, f3 = false, f4 = false;
  for (let e = 0; e < E; e++) if (p[e]) {
    let pe = p[e];
    pMap.set(e, pe); degCheck += pe;
    if (pe > maxLabel) maxLabel = pe;
    if (pe > MAX_LABEL_CAP) throw Error("label exceeds MAX_LABEL_CAP: " + pe);
    w = mul(w, r1_exact[pe]);
    if (pe === 1) f1++; else if (pe === 2) f2++; else if (pe === 3) f3 = true; else f4 = true;
  }
  if (degCheck !== 15) throw Error("degree != 15");
  let w2 = pow(w, 2);

  // M-stratum (max missing temporal slabs along uncharged axes)
  let bestM = 0;
  for (let ax = 0; ax < 3; ax++) {
    if ((q >> ax) & 1) continue;
    let occ = 0;
    for (let e = 0; e < E; e++) if (p[e] && (e % 3 === ax)) occ |= (1 << co(e / 3 | 0)[ax]);
    let miss = 3 - ((occ & 1) + ((occ >> 1) & 1) + ((occ >> 2) & 1));
    if (miss > bestM) bestM = miss;
  }
  if (q === 7) byM_mT[bestM] += N; else byM_mS[bestM] += N;

  // Path decomposition + independent edge sets
  let { out: A } = pathsOf(pMap);
  let M2 = Q;
  for (let x of A) { let d = BigInt(x.n + 1); M2 *= d; if (x.loop) M2 *= d; }
  let eList = [...pMap.keys()];
  let inc = Array.from({ length: 27 }, () => []);
  for (let i = 0; i < A.length; i++) if (!A[i].free) { inc[A[i].start].push(i); inc[A[i].end].push(i); }
  let incAct = inc.filter(I => I.length > 0);
  let ksList = computeKsList(A, eList);

  // Exact theta / bridge splitModes (valid whenever f1 > 0, f2 > 0, f3 = f4 = 0, adjoint path is simple open path)
  let splits = null;
  if (f1 > 0 && f2 > 0 && !f3 && !f4) {
    let ae = eList.filter(e => pMap.get(e) === 2);
    let deg = new Int8Array(27);
    for (let e of ae) { deg[edges[e][0]]++; deg[edges[e][1]]++; }
    let ep = [], badDeg = false;
    for (let v = 0; v < 27; v++) {
      if (deg[v] === 1) ep.push(v);
      else if (deg[v] > 2) { badDeg = true; break; }
    }
    if (!badDeg && ep.length === 2) {
      let [u, v] = ep;
      let okP = false;
      try { if (walkPath(ae, u).v === v) okP = true; } catch {}
      if (okP) {
        let C = cyclesFor(a), sel = [];
        for (let i = 0; i < C.length; i++) if (C[i].vs.has(u))
          for (let j = 0; j < C.length; j++) if (C[j].vs.has(v)) {
            let cA = C[i], cB = C[j], kind = cA === cB ? "theta" : "bridge", paths;
            let spec = C.filter(x => x !== cA && x !== cB);
            if (kind === "bridge") paths = [cA.m, cB.m, ...spec.map(x => x.m)];
            else {
              let pp0 = [];
              function recT(wV, S, esT) {
                if (wV === v) { let mm = 0n; for (let e of esT) mm |= em[e]; pp0.push(mm); return; }
                for (let e of vvEdges[wV]) if (cA.es.includes(e)) {
                  let [x, y] = edges[e], jj = x === wV ? y : x;
                  if (!(S >> jj & 1)) recT(jj, S | (1 << jj), [...esT, e]);
                }
              }
              recT(u, 1 << u, []);
              if (pp0.length !== 2 || (pp0[0] & pp0[1])) throw Error("split theta");
              paths = [...pp0, ...spec.map(x => x.m)];
            }
            let fList = a, nf = fList.length;
            let fLocConf = new Int32Array(nf);
            let fPath = new Int8Array(nf);
            for (let ii = 0; ii < nf; ii++) {
              let e = fList[ii];
              let cf = 0; for (let jj = 0; jj < nf; jj++) if (conf[e] & em[fList[jj]]) cf |= (1 << jj);
              fLocConf[ii] = cf;
              let pi = paths.findIndex(mm => !!(mm & em[e]));
              if (pi < 0) throw Error("split path");
              fPath[ii] = pi;
            }
            let sKsList = [], sSeen = new Set(), sCur = new Int8Array(paths.length);
            let mult4 = new Float64Array(paths.length);
            for (let pi = 0; pi < paths.length; pi++) mult4[pi] = Math.pow(16, pi);
            function sDfs(idx, forb, key) {
              if (!sSeen.has(key)) { sSeen.add(key); sKsList.push(Int8Array.from(sCur)); }
              for (let jj = idx; jj < nf; jj++) {
                if (forb & (1 << jj)) continue;
                let pi = fPath[jj];
                sCur[pi]++;
                sDfs(jj + 1, forb | fLocConf[jj], key + mult4[pi]);
                sCur[pi]--;
              }
            }
            sDfs(0, 0, 0);
            sel.push({ kind, nPaths: paths.length, ksList: sKsList });
          }
        if (sel.length > t) throw Error("split rank overflow");
        if (sel.length > 0) { splits = sel; splitEligible++; }
      }
    }
  }

  let nt = BigInt(N * t);
  if (q === 7) {
    c.suppT += N; c.modesT += N * t;
    sumW2M2_mT += nt * mul(w2, M2);
  } else {
    c.suppS += N; c.modesS += N * t;
    sumW2M2_mS += nt * mul(w2, M2);
  }

  let K = A.map((_, i) => i).sort((i, j) => A[j].n - A[i].n);
  let bigN = BigInt(N), bigT = BigInt(t);
  for (let st of evalState) {
    let { capTab, r2pow } = st;
    let Vgen = evalVgen(A, incAct, M2, ksList, K, capTab);
    let genModeSum = bigT * Vgen;
    let spModeSum = genModeSum;
    if (splits) {
      let sm = 0n;
      for (let sp of splits) {
        let bestS = Vgen;
        for (let ki = 0; ki < sp.ksList.length; ki++) {
          let ks = sp.ksList[ki];
          let x = r2pow[ks[0]], y = r2pow[ks[1]];
          let vv0 = sp.kind === "bridge"
            ? Q + ce(x + y, 3n) + ce(11n * mul(x, y), 3n)
            : Q + 2n * (x + y) + 7n * mul(x, y);
          for (let j = 2; j < sp.nPaths; j++) vv0 = mul(vv0, Q + 3n * r2pow[ks[j]]);
          if (vv0 < bestS) bestS = vv0;
        }
        sm += bestS;
      }
      spModeSum = sm + BigInt(t - splits.length) * Vgen;
    }
    let genTerm = bigN * mul(w2, genModeSum);
    let spTerm = bigN * mul(w2, spModeSum);
    if (q === 7) { st.mGenT += genTerm; st.mSpT += spTerm; }
    else { st.mGenS += genTerm; st.mSpS += spTerm; }
  }
}

const exkey = arr => arr.slice().sort((x, y) => x - y).join(",");

for (let oc of [3, 5, 7, 9, 11, 13]) {
  const kAdd = (15 - oc) / 2;
  const bases = oddBaseOrbs[oc];
  for (let bi = 0; bi < bases.length; bi++) {
    let { a, q, Osize, stab } = bases[bi];
    let p = new Uint8Array(E), sums = new Uint8Array(V);
    for (let e of a) { p[e] = 1; sums[edges[e][0]]++; sums[edges[e][1]]++; }

    if (kAdd === 1) {
      // Fast path for oc = 13 (kAdd = 1): single edge added, zero string allocations!
      let seenE = new Uint8Array(E);
      for (let e = 0; e < E; e++) {
        if (seenE[e]) continue;
        p[e] += 2;
        let u = edges[e][0], v = edges[e][1];
        sums[u] += 2; sums[v] += 2;
        // Triangle inequality only needs checking at u and v!
        let ok = true;
        if (2 * p[e] > sums[u] || 2 * p[e] > sums[v]) ok = false;
        if (ok) {
          let EOsize = 0;
          for (let ti = 0; ti < stab.length; ti++) {
            let te = stab[ti][e];
            if (!seenE[te]) { seenE[te] = 1; EOsize++; }
          }
          let N = Osize * EOsize;
          let t = 1;
          for (let vv0 = 0; vv0 < V; vv0++) {
            if (sums[vv0] === 0) continue;
            let ns = []; for (let ee of vvEdges[vv0]) if (p[ee]) ns.push(p[ee]);
            t *= mult(ns);
          }
          if (t <= 0) throw Error("zero intertwiner");
          processMixed15Orbit(oc, q, N, t, p, a);
        }
        sums[u] -= 2; sums[v] -= 2; p[e] -= 2;
      }
    } else if (kAdd === 2) {
      // Fast path for oc = 11 (kAdd = 2): pair of edges, integer key e1*81+e2
      let seenPair = new Set();
      for (let e1 = 0; e1 < E; e1++) {
        p[e1] += 2;
        let u1 = edges[e1][0], v1 = edges[e1][1];
        sums[u1] += 2; sums[v1] += 2;
        // Quick deficit check: can adding 1 more edge fix any deficit?
        let def1 = 0;
        for (let vv0 of [u1, v1]) {
          let s = sums[vv0];
          let mx = 0; for (let ee of vvEdges[vv0]) if (p[ee] > mx) mx = p[ee];
          if (2 * mx > s) def1 += (2 * mx - s) >> 1;
        }
        if (def1 <= 2) {
          for (let e2 = e1; e2 < E; e2++) {
            let pk = e1 * 81 + e2;
            if (seenPair.has(pk)) continue;
            p[e2] += 2;
            let u2 = edges[e2][0], v2 = edges[e2][1];
            sums[u2] += 2; sums[v2] += 2;
            let ok = true;
            for (let vv0 of [u1, v1, u2, v2]) {
              let s = sums[vv0];
              for (let ee of vvEdges[vv0]) if (2 * p[ee] > s) { ok = false; break; }
              if (!ok) break;
            }
            if (ok) {
              let EO = new Set();
              for (let ti = 0; ti < stab.length; ti++) {
                let tr = stab[ti], a1 = tr[e1], a2 = tr[e2];
                let k2 = a1 <= a2 ? a1 * 81 + a2 : a2 * 81 + a1;
                EO.add(k2);
              }
              for (let k2 of EO) seenPair.add(k2);
              let N = Osize * EO.size;
              let t = 1;
              for (let vv0 = 0; vv0 < V; vv0++) {
                if (sums[vv0] === 0) continue;
                let ns = []; for (let ee of vvEdges[vv0]) if (p[ee]) ns.push(p[ee]);
                t *= mult(ns);
              }
              if (t <= 0) throw Error("zero intertwiner");
              processMixed15Orbit(oc, q, N, t, p, a);
            }
            sums[u2] -= 2; sums[v2] -= 2; p[e2] -= 2;
          }
        }
        sums[u1] -= 2; sums[v1] -= 2; p[e1] -= 2;
      }
    } else {
      // General path for oc in {3, 5, 7, 9}
      let es = [], Exseen = new Set();
      function deficitBound() {
        let def = 0;
        for (let v = 0; v < V; v++) {
          let s = sums[v]; if (s === 0) continue;
          let mx = 0; for (let e of vvEdges[v]) if (p[e] > mx) mx = p[e];
          if (2 * mx > s) def += (2 * mx - s) >> 1;
        }
        return def;
      }
      function put() {
        for (let v = 0; v < V; v++) {
          let s = sums[v]; if (s === 0) continue;
          for (let e of vvEdges[v]) if (2 * p[e] > s) return;
        }
        let k = exkey(es); if (Exseen.has(k)) return;
        let EO = new Set();
        for (let tr of stab) EO.add(exkey(es.map(e => tr[e])));
        for (let ek of EO) Exseen.add(ek);
        let N = Osize * EO.size;
        let t = 1;
        for (let v = 0; v < V; v++) {
          if (sums[v] === 0) continue;
          let ns = []; for (let e of vvEdges[v]) if (p[e]) ns.push(p[e]);
          t *= mult(ns);
        }
        if (t <= 0) throw Error("zero intertwiner");
        processMixed15Orbit(oc, q, N, t, p, a);
      }
      function rec(at, rem) {
        if (rem === 0) { put(); return; }
        if (deficitBound() > 2 * rem) return;
        for (let e = at; e < E; e++) {
          es.push(e); p[e] += 2;
          let u = edges[e][0], v = edges[e][1]; sums[u] += 2; sums[v] += 2;
          rec(e, rem - 1);
          sums[u] -= 2; sums[v] -= 2; p[e] -= 2; es.pop();
        }
      }
      rec(0, kAdd);
    }
  }
  log(`  Finished mixed15 oc=${oc}: mixOrbs=${censusByOc[oc].mixOrbs}, suppS=${censusByOc[oc].suppS}, suppT=${censusByOc[oc].suppT}`);
}

// Free oddBaseOrbs[13] to reclaim RAM before pure15!
oddBaseOrbs[13] = null;

// ==================== 6. EXACT PURE15 (SIMPLE15 + NS15) CENSUS & HG(V^(p)) ====================
// 6A. simple15 at edge 0 -> exact orbit census & exact MIS histogram
log("Starting pure15_simple enumeration at edge 0...");
let p15sOrbsS = 0, p15sOrbsT = 0, p15sSuppS = 0, p15sSuppT = 0;
const misHistS = new Float64Array(16), misHistT = new Float64Array(16);
{
  const s15_q1 = new ShardedSet(16);
  const s15_q7 = new ShardedSet(16);
  function dfs15(v, seen, len, mask, q) {
    if (len === 14) {
      for (let [u, e] of nb[v]) {
        if (u === 0 && e !== 0) {
          let qf = q ^ charge[e];
          if (qf === 1) s15_q1.add(mask | em[e]);
          else if (qf === 7) s15_q7.add(mask | em[e]);
          break;
        }
      }
      return;
    }
    for (let [u, e] of nb[v]) {
      if (!(seen & (1 << u))) dfs15(u, seen | (1 << u), len + 1, mask | em[e], q ^ charge[e]);
    }
  }
  dfs15(1, 3, 1, 1n, charge[0]);
  log(`  Generated simple15 at e0: q1=${s15_q1.size}, q7=${s15_q7.size}`);

  // Stream orbits directly without retaining orbit array
  function consumeSimple15(shSet, q) {
    const isQ1 = (q === 1);
    const byPre0 = isQ1 ? ts1ByPre0 : tsByPre0;
    const E0size = isQ1 ? 27 : 81;
    const multQ = isQ1 ? 3 : 1;
    let orbs = 0, supps = 0;
    for (let sh of shSet.shards) {
      for (let m of sh) {
        let a = maskToEdges(m);
        let e0List = isQ1 ? a.filter(e => e % 3 === 0) : a;
        let denom = e0List.length;
        let O0 = new Set();
        for (let ei = 0; ei < denom; ei++) {
          let trs = byPre0[e0List[ei]];
          for (let ti = 0; ti < 16; ti++) {
            let tr = trs[ti], z = 0n;
            for (let k = 0; k < 15; k++) z |= em[tr[a[k]]];
            O0.add(z);
          }
        }
        for (let z of O0) shSet.delete(z);
        let num = E0size * O0.size;
        if (num % denom !== 0) throw Error(`simple15 div fail: ${num} % ${denom}`);
        let N = multQ * (num / denom);
        orbs++; supps += N;
        let kMis = mis(m);
        if (isQ1) misHistS[kMis] += N; else misHistT[kMis] += N;
      }
    }
    return { orbs, supps };
  }
  let r1 = consumeSimple15(s15_q1, 1);
  let r7 = consumeSimple15(s15_q7, 7);
  p15sOrbsS = r1.orbs; p15sSuppS = r1.supps;
  p15sOrbsT = r7.orbs; p15sSuppT = r7.supps;

  // Evaluate simple15 HG(V^(p)) from exact MIS histogram (each simple 15-cycle has t=1, V <= capTab[1][mis])
  for (let st of evalState) {
    let sumS = 0n, sumT = 0n;
    for (let k = 1; k < 16; k++) {
      if (misHistS[k] > 0) sumS += BigInt(misHistS[k]) * mul(r1_pure15_w2, st.capTab[1][k]);
      if (misHistT[k] > 0) sumT += BigInt(misHistT[k]) * mul(r1_pure15_w2, st.capTab[1][k]);
    }
    st.pSimpleS = sumS;
    st.pSimpleT = sumT;
  }
  log(`  Finished pure15_simple: orbsS=${p15sOrbsS} (suppS=${p15sSuppS}), orbsT=${p15sOrbsT} (suppT=${p15sSuppT})`);
}

// 6B. nonsimple15 at edge 0 -> all 16 Eulerian partitions of 15 into >=2 parts >=3
log("Starting pure15_nonsimple enumeration at edge 0 (all 16 partitions)...");
let p15nOrbsS = 0, p15nOrbsT = 0, p15nSuppS = 0, p15nSuppT = 0, p15nModesS = 0, p15nModesT = 0;
let sumW2M2_pS = BigInt(p15sSuppS) * mul(r1_pure15_w2, 4n * Q);
let sumW2M2_pT = BigInt(p15sSuppT) * mul(r1_pure15_w2, 4n * Q);
{
  const ns15_q1 = new ShardedSet(32);
  const ns15_q7 = new ShardedSet(32);

  // First: the 15 partitions using L[3..11]
  const ns15PartsNo12 = [
    [4,11],[5,10],[6,9],[7,8],
    [3,3,9],[3,4,8],[3,5,7],[3,6,6],[4,4,7],[4,5,6],[5,5,5],
    [3,3,3,6],[3,3,4,5],[3,4,4,4],
    [3,3,3,3,3]
  ];
  fillPartitionsAtE0(ns15PartsNo12, ns15_q1, ns15_q7);
  log(`  After 15 partitions (no 12): ns15_e0 q1=${ns15_q1.size}, q7=${ns15_q7.size}`);

  // Second: partition [3, 12] streamed via dfs12 (zero RAM for L[12]!)
  const c3_at0 = loopsAt0[3][0]; // unique 3-cycle containing edge 0 (q = 1)
  if (loopsAt0[3].length !== 1 || c3_at0.q !== 1) throw Error("c3_at0");
  const L3arr = loops[3];
  for (let start = 0; start < V; start++) {
    function dfs12(i, seen, len, firstV, mask, q) {
      if (len === 11) {
        for (let [j, e] of nb[i]) {
          if (j === start && firstV < i) {
            let m12 = mask | em[e], q12 = q ^ charge[e];
            // Case A: 3-cycle contains edge 0
            if ((q12 === 0 || q12 === 6) && !(m12 & c3_at0.m)) {
              if (q12 === 0) ns15_q1.add(m12 | c3_at0.m);
              else ns15_q7.add(m12 | c3_at0.m);
            }
            // Case B: 12-cycle contains edge 0
            if (m12 & 1n) {
              for (let idx = 0; idx < L3arr.length; idx++) {
                let c3 = L3arr[idx];
                let qf = q12 ^ c3.q;
                if ((qf === 1 || qf === 7) && !(m12 & c3.m)) {
                  if (qf === 1) ns15_q1.add(m12 | c3.m);
                  else ns15_q7.add(m12 | c3.m);
                }
              }
            }
            break;
          }
        }
        return;
      }
      for (let [j, e] of nb[i]) {
        if (j <= start || (seen >> j & 1)) continue;
        dfs12(j, seen | (1 << j), len + 1, len === 0 ? j : firstV, mask | em[e], q ^ charge[e]);
      }
    }
    dfs12(start, 1 << start, 0, -1, 0n, 0);
  }
  log(`  After [3,12] partition:      ns15_e0 q1=${ns15_q1.size}, q7=${ns15_q7.size}`);

  // Extract & evaluate ns15 orbits on the fly!
  function consumeNs15(shSet, q) {
    const isQ1 = (q === 1);
    const byPre0 = isQ1 ? ts1ByPre0 : tsByPre0;
    const E0size = isQ1 ? 27 : 81;
    const multQ = isQ1 ? 3 : 1;
    let orbs = 0, supps = 0, modes = 0;
    let deg = new Uint8Array(V);
    for (let sh of shSet.shards) {
      for (let m of sh) {
        let a = maskToEdges(m);
        let e0List = isQ1 ? a.filter(e => e % 3 === 0) : a;
        let denom = e0List.length;
        let O0 = new Set();
        for (let ei = 0; ei < denom; ei++) {
          let trs = byPre0[e0List[ei]];
          for (let ti = 0; ti < 16; ti++) {
            let tr = trs[ti], z = 0n;
            for (let k = 0; k < 15; k++) z |= em[tr[a[k]]];
            O0.add(z);
          }
        }
        for (let z of O0) shSet.delete(z);
        let num = E0size * O0.size;
        if (num % denom !== 0) throw Error(`ns15 div fail: ${num} % ${denom}`);
        let N = multQ * (num / denom);

        // Intertwiner multiplicity t = 2^k * 5^l (all edge spins = 1)
        deg.fill(0);
        for (let k = 0; k < 15; k++) { deg[edges[a[k]][0]]++; deg[edges[a[k]][1]]++; }
        let t = 1;
        for (let v = 0; v < V; v++) {
          if (deg[v] === 4) t *= 2;
          else if (deg[v] === 6) t *= 5;
          else if (deg[v] !== 0 && deg[v] !== 2) throw Error("ns15 bad deg " + deg[v]);
        }

        orbs++; supps += N; modes += N * t;

        // Path decomposition & Vgen (all edge labels = 1)
        let pMap = new Map();
        for (let k = 0; k < 15; k++) pMap.set(a[k], 1);
        let { out: A } = pathsOf(pMap);
        let M2 = Q;
        for (let x of A) { M2 *= 2n; if (x.loop) M2 *= 2n; }
        let nt = BigInt(N * t);
        if (isQ1) sumW2M2_pS += nt * mul(r1_pure15_w2, M2);
        else sumW2M2_pT += nt * mul(r1_pure15_w2, M2);

        let inc = Array.from({ length: 27 }, () => []);
        for (let i = 0; i < A.length; i++) if (!A[i].free) { inc[A[i].start].push(i); inc[A[i].end].push(i); }
        let incAct = inc.filter(I => I.length > 0);
        let ksList = computeKsList(A, a);
        let K = A.map((_, i) => i);
        for (let st of evalState) {
          let Vgen = evalVgen(A, incAct, M2, ksList, K, st.capTab);
          let term = nt * mul(r1_pure15_w2, Vgen);
          if (isQ1) st.pNsS += term; else st.pNsT += term;
        }
      }
    }
    return { orbs, supps, modes };
  }

  let r1 = consumeNs15(ns15_q1, 1);
  log(`  Finished pure15_nonsimple q=1: orbs=${r1.orbs}, suppS=${r1.supps}, modesS=${r1.modes}`);
  let r7 = consumeNs15(ns15_q7, 7);
  log(`  Finished pure15_nonsimple q=7: orbs=${r7.orbs}, suppT=${r7.supps}, modesT=${r7.modes}`);
  p15nOrbsS = r1.orbs; p15nSuppS = r1.supps; p15nModesS = r1.modes;
  p15nOrbsT = r7.orbs; p15nSuppT = r7.supps; p15nModesT = r7.modes;
}

// ==================== 7. SUMMARY OF CENSUS & DIRECTED HG(V^(p)) BOUNDS ====================
const mSuppS = Object.values(censusByOc).reduce((s, x) => s + x.suppS, 0);
const mSuppT = Object.values(censusByOc).reduce((s, x) => s + x.suppT, 0);
const mModesS = Object.values(censusByOc).reduce((s, x) => s + x.modesS, 0);
const mModesT = Object.values(censusByOc).reduce((s, x) => s + x.modesT, 0);

const pOrbs = p15sOrbsS + p15sOrbsT + p15nOrbsS + p15nOrbsT;
const pSuppS = p15sSuppS + p15nSuppS;
const pSuppT = p15sSuppT + p15nSuppT;
const pModesS = p15sSuppS + p15nModesS;
const pModesT = p15sSuppT + p15nModesT;

console.log(`\n=== 1. EXACT FULL D15 CENSUS (${((Date.now() - t0) / 1000).toFixed(1)}s) ===`);
for (let oc of [3, 5, 7, 9, 11, 13]) {
  let c = censusByOc[oc];
  console.log(`  mixed15 oc=${String(oc).padStart(2)} (k=${c.kAdd}): baseOrbs=${String(c.baseOrbs).padStart(5)}, mixOrbs=${String(c.mixOrbs).padStart(6)}, suppS=${c.suppS}, suppT=${c.suppT}, modesS=${c.modesS}, modesT=${c.modesT}`);
}
console.log(`  MIXED15 TOTAL: orbs=${mixOrbs15} (splitEligible=${splitEligible}, maxLabel=${maxLabel})`);
console.log(`                 suppS(3x)=${mSuppS}, suppT=${mSuppT}, totalSupp=${mSuppS + mSuppT}`);
console.log(`                 modesS(3x)=${mModesS}, modesT=${mModesT}, totalModes=${mModesS + mModesT}`);
console.log(`                 M-strata mixed15 Single: ${JSON.stringify(byM_mS)}, Triple: ${JSON.stringify(byM_mT)}`);
console.log(`  PURE15 SIMPLE: orbsS=${p15sOrbsS}, orbsT=${p15sOrbsT}, suppS(3x)=${p15sSuppS}, suppT=${p15sSuppT}`);
console.log(`  PURE15 NS:     orbsS=${p15nOrbsS}, orbsT=${p15nOrbsT}, suppS(3x)=${p15nSuppS}, suppT=${p15nSuppT}, modesS(3x)=${p15nModesS}, modesT=${p15nModesT}`);
console.log(`  PURE15 TOTAL:  orbs=${pOrbs}, suppS(3x)=${pSuppS}, suppT=${pSuppT}, totalSupp=${pSuppS + pSuppT}`);
console.log(`                 modesS(3x)=${pModesS}, modesT=${pModesT}, totalModes=${pModesS + pModesT}`);
console.log(`  FULL D15:      orbs=${mixOrbs15 + pOrbs}, totalSupp=${mSuppS + mSuppT + pSuppS + pSuppT}, totalModes=${mModesS + mModesT + pModesS + pModesT}`);

console.log("\n=== 2. EXACT DIRECTED HG(V^(p)) BOUNDS FOR PURE15, MIXED15, AND UNIFIED D15 ===");
let bestS = null, bestT = null;
for (let st of evalState) {
  let s15_num = st.sn ** 15n, s15_den = st.sd ** 15n;
  const scale = sumQ => ce(st.an * s15_den * sumQ, st.ad * s15_num);

  let eM2_mS = scale(sumW2M2_mS), eM2_mT = scale(sumW2M2_mT);
  let eM2_pS = scale(sumW2M2_pS), eM2_pT = scale(sumW2M2_pT);

  let eMixGenS = scale(st.mGenS), eMixGenT = scale(st.mGenT);
  let eMixSpS = scale(st.mSpS), eMixSpT = scale(st.mSpT);

  let ePureSimS = scale(st.pSimpleS), ePureSimT = scale(st.pSimpleT);
  let ePureNsS = scale(st.pNsS), ePureNsT = scale(st.pNsT);
  let ePureS = scale(st.pSimpleS + st.pNsS);
  let ePureT = scale(st.pSimpleT + st.pNsT);

  // Unified D15 = pure15 U mixed15 inside ONE linear HG(V^(p)) sum (ZERO cross penalty!)
  let eD15S = scale(st.pSimpleS + st.pNsS + st.mSpS);
  let eD15T = scale(st.pSimpleT + st.pNsT + st.mSpT);

  let res = {
    pStr: st.pStr, sStr: st.sStr, aStr: st.aStr, src: st.src,
    eM2_mS, eM2_mT, eM2_pS, eM2_pT,
    eMixGenS, eMixGenT, eMixSpS, eMixSpT,
    ePureSimS, ePureSimT, ePureNsS, ePureNsT, ePureS, ePureT,
    eD15S, eD15T,
  };
  console.log(`  p=${st.pStr} (${st.src}, s=${st.sStr}, Np=${st.aStr}):`);
  console.log(`    L^inf M^2 D15:      S=${fmtQ(eM2_mS + eM2_pS)}, T=${fmtQ(eM2_mT + eM2_pT)}, TOT=${fmtQ(eM2_mS + eM2_pS + eM2_mT + eM2_pT)}`);
  console.log(`    pure15 simple:      S=${fmtQ(ePureSimS)}, T=${fmtQ(ePureSimT)}, TOT=${fmtQ(ePureSimS + ePureSimT)}`);
  console.log(`    pure15 nonsimple:   S=${fmtQ(ePureNsS)}, T=${fmtQ(ePureNsT)}, TOT=${fmtQ(ePureNsS + ePureNsT)}`);
  console.log(`    pure15 total:       S=${fmtQ(ePureS)}, T=${fmtQ(ePureT)}, TOT=${fmtQ(ePureS + ePureT)}`);
  console.log(`    mixed15 forest:     S=${fmtQ(eMixGenS)}, T=${fmtQ(eMixGenT)}, TOT=${fmtQ(eMixGenS + eMixGenT)}`);
  console.log(`    mixed15 + split:    S=${fmtQ(eMixSpS)}, T=${fmtQ(eMixSpT)}, TOT=${fmtQ(eMixSpS + eMixSpT)}`);
  console.log(`    >>> UNIFIED D15:    S=${fmtQ(eD15S)}, T=${fmtQ(eD15T)}, TOT=${fmtQ(eD15S + eD15T)}`);

  if (!bestS || eD15S < bestS.eD15S) bestS = res;
  if (!bestT || eD15T < bestT.eD15T) bestT = res;
}

const D15_S = bestS.eD15S;
const D15_T = bestT.eD15T;
const D15_TOT = D15_S + D15_T;

// ==================== 8. C(D15, D3..D13) & FULL D15 LOWER INCREMENT ====================
// Upstream certified odd-degree sector self caps (exact same constants as Batch 17 & 21)
const E3_S = P(".005201613630");
const E5_S = P(".000251898627");
const E7_S = combineQ(P(".000036169235"), P(".000068879415"), P(".000002858439"), P(".000013951326"));
const E9_S = P(".000321623376"), E9_T = P(".000063866617");
const E11_ns_S = P(".000124284236533"), E11_ns_T = P(".000007474732286");
const E11_s_S = P(".000003000955"), E11_s_T = P(".000000652843");
const C11_s_ns_S = min(psdQ(E11_s_S, E11_ns_S), P(".000015336097"));
const C11_s_ns_T = min(psdQ(E11_s_T, E11_ns_T), P(".000001143962"));
const E11_pure_S = E11_ns_S + E11_s_S + 2n * C11_s_ns_S;
const E11_pure_T = E11_ns_T + E11_s_T + 2n * C11_s_ns_T;
const E11_mixed_S = P(".000075127317"), E11_mixed_T = P(".000001173299");
if (E11_mixed_S + E11_mixed_T !== P(".000076300616")) throw Error("E11_mixed mismatch");

// Batch 21 full D13 sector self caps
const D13_S = P(".012462558126");
const D13_T = P(".002151915127");

// Exact sector-by-sector isqrtCeil PSD crosses C(D15, D3..D13)
const C_D15_D3 = psdQ(D15_S, E3_S);
const C_D15_D5 = psdQ(D15_S, E5_S);
const C_D15_D7 = psdQ(D15_S, E7_S);
const C_D15_D9_S = psdQ(D15_S, E9_S), C_D15_D9_T = psdQ(D15_T, E9_T);
const C_D15_D9 = C_D15_D9_S + C_D15_D9_T;
const C_D15_D11_S = psdQ(D15_S, E11_pure_S) + psdQ(D15_S, E11_mixed_S);
const C_D15_D11_T = psdQ(D15_T, E11_pure_T) + psdQ(D15_T, E11_mixed_T);
const C_D15_D11 = C_D15_D11_S + C_D15_D11_T;
const C_D15_D13_S = psdQ(D15_S, D13_S), C_D15_D13_T = psdQ(D15_T, D13_T);
const C_D15_D13 = C_D15_D13_S + C_D15_D13_T;

const C_D15_lower_sum = C_D15_D3 + C_D15_D5 + C_D15_D7 + C_D15_D9 + C_D15_D11 + C_D15_D13;
const D15_INC = D15_TOT + 2n * C_D15_lower_sum;

// ==================== 9. BIT-FOR-BIT REPLAY OF E(D>=16) & UPDATED FULL LEDGER ====================
const farTxt = fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0615-root", "far-tail-independent-output.txt"), "utf8").trim().split(/\r?\n/);
const G = JSON.parse(farTxt[farTxt.length - 1].replace(/\b(\d{15,})\b/g, '"$1"')).strata;
const Ndeg = 90;
const rNum = 240193723871n, rDen = 10n ** 12n;
const densFrac = ["3490246064.539", "25976361.903", "671027.295", "29279.129"].map(parseFrac);
const hgParams = [
  ["1.42", ".5545", "3500"],
  ["1.6", ".7069", "157835"],
  ["1.7", ".7849", "1215745"],
  ["2", "1", "3490246064.539"],
  ...interpGrid,
  ...directGrid,
].map(([p, s, a]) => {
  let [pn, pd] = parseFrac(p), [sn, sd] = parseFrac(s), [an, ad] = parseFrac(a);
  if ((sn ** 81n) * (pd ** 55n) > ((pn - pd) ** 55n) * (sd ** 81n)) throw Error("HG cond fail");
  return { pn, pd, sn, sd, an, ad };
});
const uNum = 3n, uDen = 20n;
let detNum = (uDen * uDen - uNum * uNum) ** 54n;
let detDen = (uDen * uDen) ** 54n;
for (let [l, m] of [[6n, 1n], [3n, 6n], [0n, 12n], [-3n, 8n]]) {
  detNum *= (uDen * uDen - l * uNum * uDen + 5n * uNum * uNum) ** m;
  detDen *= (uDen * uDen) ** m;
}
const gasNum = detDen * detDen, gasDen = detNum * detNum;
function tailFrac(tNum, tDen) {
  if (tNum * uDen >= uNum * tDen) throw Error("t >= u");
  return [(tNum ** 90n) * (uDen ** 90n) * gasNum, (tDen ** 90n) * (uNum ** 90n) * gasDen];
}
function comb3(M) { return [1n, 3n, 3n, 1n][M]; }
function popc(q) { return (q & 1) + ((q >> 1) & 1) + ((q >> 2) & 1); }

const validPar = hgParams.filter(({ sn, sd }) => (rNum * rNum * sd) * uDen < uNum * (rDen * rDen * sn));
const rrNum = rNum * rNum, rrDen = rDen * rDen;
const [tailRR_n, tailRR_d] = tailFrac(rrNum, rrDen);

function evalHGGeK(K) {
  const secE = Array(8).fill(0n);
  const parPre = validPar.map(({ sn, sd, an, ad }) => {
    let tN = rrNum * sd, tD = rrDen * sn;
    let [tfN, tfD] = tailFrac(tN, tD);
    let ff = ce(an * tfN * Q, ad * tfD);
    return { tN, tD, an, ad, ff };
  });
  for (let q = 0; q < 8; q++) {
    let ms = q === 7 ? [0] : [0, 1, 2, 3];
    let old = {}, hg = {};
    for (let M of ms) {
      let multM = M === 0 ? 1n : BigInt(3 - popc(q)) * comb3(M);
      let [dn, dd] = densFrac[M];
      let totOld = ce(dn * multM * tailRR_n * Q, dd * tailRR_d);
      let pRRn = rrNum ** BigInt(K), pRRd = rrDen ** BigInt(K);
      for (let d = K; d < Ndeg; d++) {
        let g = BigInt(G[M][q][d]);
        if (g > 0n) totOld += ce(dn * multM * g * pRRn * Q, dd * pRRd);
        pRRn *= rrNum; pRRd *= rrDen;
      }
      old[M] = totOld;
      for (let i = 0; i < parPre.length; i++) {
        let { tN, tD, an, ad, ff } = parPre[i];
        let totHG = ff;
        let pTn = tN ** BigInt(K), pTd = tD ** BigInt(K);
        for (let d = K; d < Ndeg; d++) {
          let g = BigInt(G[M][q][d]);
          if (g > 0n) totHG += ce(an * g * pTn * Q, ad * pTd);
          pTn *= tN; pTd *= tD;
        }
        hg[M + "," + i] = totHG;
      }
    }
    let caps = {};
    for (let bit = 1; bit < (1 << ms.length); bit++) {
      let incl = ms.filter(M => (bit >> M) & 1);
      let vHG = null;
      for (let i = 0; i < parPre.length; i++) {
        let s = 0n; for (let M of incl) s += hg[M + "," + i];
        if (vHG === null || s < vHG) vHG = s;
      }
      let sOld = 0n; for (let M of incl) sOld += srQ(old[M]);
      caps[bit] = min(vHG, sqQ(sOld));
    }
    let dp = { 0: 0n };
    for (let bit = 1; bit < (1 << ms.length); bit++) {
      dp[bit] = srQ(caps[bit]);
      for (let sub = (bit - 1) & bit; sub > 0; sub = (sub - 1) & bit) {
        let v = dp[sub] + dp[bit ^ sub];
        if (v < dp[bit]) dp[bit] = v;
      }
    }
    secE[q] = sqQ(dp[(1 << ms.length) - 1]);
  }
  return secE;
}

const secGe16 = evalHGGeK(16);
const E_ge16 = secGe16.reduce((a, b) => a + b, 0n);
const DOT_GE16 = 143982203939565372038128425182n;
if (E_ge16 !== DOT_GE16) throw Error(`E_ge16 mismatch: ${E_ge16} != ${DOT_GE16}`);

const E_ge16_N = secGe16[0];
const E_ge16_D = secGe16[3] + secGe16[5] + secGe16[6];
const E_ge16_even = E_ge16_N + E_ge16_D;
const E_ge16_S = secGe16[1] + secGe16[2] + secGe16[4];
const E_ge16_T = secGe16[7];
const E_ge16_odd = E_ge16_S + E_ge16_T;

// Zero-missing-pieces beta = 1 full ledger!
// D<=12 (Batch 19 pure12) + D13 (Batch 21) + D14 (Batch 26) + D15 (Batch 27)
const E_le12 = P(".020961746454");
const D13_INC_HYB = P(".046999744227");
const D13_INC_CONS = P(".047075696133");
const D14_INC = P(".027902693991");
const D14_N = P(".003437130149");
const D14_D = P(".005693732515");

const E_le14_hyb = E_le12 + D13_INC_HYB + D14_INC;
const E_le14_cons = E_le12 + D13_INC_CONS + D14_INC;
const E_le15_hyb = E_le14_hyb + D15_INC;
const E_le15_cons = E_le14_cons + D15_INC;

// Parity-aware C(D<=15, D>=16):
//   D<=15 = D<=12 + D13 + D14 + D15
//   D13, D15 only cross (D>=16)_odd = S + T (exact center-charge orthogonality)
//   D14 only crosses (D>=16)_even = N + D (exact center-charge orthogonality)
const C_le12_ge16_psd = psdQ(E_le12, E_ge16);
const C_D13_ge16_S = psdQ(D13_S, E_ge16_S), C_D13_ge16_T = psdQ(D13_T, E_ge16_T);
const C_D13_ge16 = C_D13_ge16_S + C_D13_ge16_T;
const C_D14_ge16_N = psdQ(D14_N, E_ge16_N), C_D14_ge16_D = psdQ(D14_D, E_ge16_D);
const C_D14_ge16 = C_D14_ge16_N + C_D14_ge16_D;
const C_D15_ge16_S = psdQ(D15_S, E_ge16_S), C_D15_ge16_T = psdQ(D15_T, E_ge16_T);
const C_D15_ge16 = C_D15_ge16_S + C_D15_ge16_T;

const C_le15_ge16_split = C_le12_ge16_psd + C_D13_ge16 + C_D14_ge16 + C_D15_ge16;
const C_le15_ge16_whole_hyb = psdQ(E_le15_hyb, E_ge16);
const C_le15_ge16_best_hyb = min(C_le15_ge16_split, C_le15_ge16_whole_hyb);
const C_le15_ge16_best_cons = min(C_le15_ge16_split, psdQ(E_le15_cons, E_ge16));

const FULL_B27_HYB = E_le15_hyb + E_ge16 + 2n * C_le15_ge16_best_hyb;
const FULL_B27_CONS = E_le15_cons + E_ge16 + 2n * C_le15_ge16_best_cons;

const CAP = P(".014634589613");
const B15_HG_D15_S = P(".132649166586");
const B15_HG_D15_T = P(".036971929574");
const B15_HG_D15 = P(".169621096159");
const B15_FULL = P("1.733382672259");
const B26_FULL = P(".755516152493");

console.log("\n=== 3. FULL D15 SELF & LOWER-DEGREE CROSSES (10^-12 DIRECTED CEILINGS) ===");
console.log(`  >>> UNIFIED E(D15, D15):         S=${fmtQ(D15_S)} (p=${bestS.pStr}), T=${fmtQ(D15_T)} (p=${bestT.pStr}), TOT=${fmtQ(D15_TOT)}`);
console.log(`      (pure15 share at best p:     S=${fmtQ(bestS.ePureS)}, T=${fmtQ(bestT.ePureT)}, TOT=${fmtQ(bestS.ePureS + bestT.ePureT)})`);
console.log(`      (mixed15 share at best p:    S=${fmtQ(bestS.eMixSpS)}, T=${fmtQ(bestT.eMixSpT)}, TOT=${fmtQ(bestS.eMixSpS + bestT.eMixSpT)})`);
console.log(`  >>> Compare Batch 15 HG D15:     S=${fmtQ(B15_HG_D15_S)}, T=${fmtQ(B15_HG_D15_T)}, TOT=${fmtQ(B15_HG_D15)}`);
console.log(`  >>> Reduction ratio HG / Full:   TOT=${(Number(B15_HG_D15) / Number(D15_TOT)).toFixed(2)}x (S=${(Number(B15_HG_D15_S) / Number(D15_S)).toFixed(2)}x, T=${(Number(B15_HG_D15_T) / Number(D15_T)).toFixed(2)}x)`);

console.log("\n=== 4. C(D15, D3..D13) ONE-WAY EXACT PSD CROSSES ===");
console.log(`  C(D15, D3)  [S]:                 ${fmtQ(C_D15_D3)}`);
console.log(`  C(D15, D5)  [S]:                 ${fmtQ(C_D15_D5)}`);
console.log(`  C(D15, D7)  [S]:                 ${fmtQ(C_D15_D7)}`);
console.log(`  C(D15, D9)  [S+T]:               ${fmtQ(C_D15_D9)} (S=${fmtQ(C_D15_D9_S)}, T=${fmtQ(C_D15_D9_T)})`);
console.log(`  C(D15, D11) [S+T]:               ${fmtQ(C_D15_D11)} (S=${fmtQ(C_D15_D11_S)}, T=${fmtQ(C_D15_D11_T)})`);
console.log(`  C(D15, D13) [S+T]:               ${fmtQ(C_D15_D13)} (S=${fmtQ(C_D15_D13_S)}, T=${fmtQ(C_D15_D13_T)})`);
console.log(`  SUM C(D15, D3..D13) [1-way]:     ${fmtQ(C_D15_lower_sum)} (2*C=${fmtQ(2n * C_D15_lower_sum)})`);
console.log(`  >>> FULL D15 LOWER INC:          ${fmtQ(D15_INC)}`);

console.log("\n=== 5. UPDATED ZERO-MISSING-PIECES BETA = 1 FULL LEDGER (D<=15 + D>=16) ===");
console.log(`  Sanity check E(D>=16) exact Q30: ${E_ge16} === Dot ${DOT_GE16} (EXACT MATCH)`);
console.log(`    E(D>=16) Neutral (q=0):        ${fmtQ(E_ge16_N)}`);
console.log(`    E(D>=16) Double (q=3,5,6):     ${fmtQ(E_ge16_D)}`);
console.log(`    E(D>=16) Even total:           ${fmtQ(E_ge16_even)}`);
console.log(`    E(D>=16) Single (q=1,2,4):     ${fmtQ(E_ge16_S)}`);
console.log(`    E(D>=16) Triple (q=7):         ${fmtQ(E_ge16_T)}`);
console.log(`    E(D>=16) Odd total:            ${fmtQ(E_ge16_odd)}`);
console.log(`  E(D<=12) [B19 pure12]:           ${fmtQ(E_le12)}`);
console.log(`  D13 full lower increment (hyb):  ${fmtQ(D13_INC_HYB)}`);
console.log(`  D14 full lower increment (B26):  ${fmtQ(D14_INC)}`);
console.log(`  D15 full lower increment (B27):  ${fmtQ(D15_INC)}`);
console.log(`  E(D<=15) subtotal (hyb):         ${fmtQ(E_le15_hyb)}`);
console.log(`  E(D>=16) [Dot HG tail]:          ${fmtQ(E_ge16)}`);
console.log(`  C(D<=12, D>=16) [PSD 1-way]:     ${fmtQ(C_le12_ge16_psd)}`);
console.log(`  C(D13, (D>=16)_odd) [1-way]:     ${fmtQ(C_D13_ge16)} (S=${fmtQ(C_D13_ge16_S)}, T=${fmtQ(C_D13_ge16_T)})`);
console.log(`  C(D14, (D>=16)_even)[1-way]:     ${fmtQ(C_D14_ge16)} (N=${fmtQ(C_D14_ge16_N)}, D=${fmtQ(C_D14_ge16_D)})`);
console.log(`  C(D15, (D>=16)_odd) [1-way]:     ${fmtQ(C_D15_ge16)} (S=${fmtQ(C_D15_ge16_S)}, T=${fmtQ(C_D15_ge16_T)})`);
console.log(`  2*C(D<=15, D>=16) [parity split]:${fmtQ(2n * C_le15_ge16_split)} (vs whole PSD 2*C=${fmtQ(2n * C_le15_ge16_whole_hyb)})`);
console.log(`  ----------------------------------------------------------------`);
console.log(`  BATCH 27 FULL BETA=1 TOTAL (hyb):  ${fmtQ(FULL_B27_HYB)} (${(Number(FULL_B27_HYB) / Number(CAP)).toFixed(2)}x cap)`);
console.log(`  BATCH 27 FULL BETA=1 TOTAL (cons): ${fmtQ(FULL_B27_CONS)} (${(Number(FULL_B27_CONS) / Number(CAP)).toFixed(2)}x cap)`);
console.log(`  Compare Batch 26 total:            ${fmtQ(B26_FULL)} (saving: -${fmtQ(B26_FULL - FULL_B27_HYB)})`);
console.log(`  Compare Batch 15 unified total:    ${fmtQ(B15_FULL)} (saving: -${fmtQ(B15_FULL - FULL_B27_HYB)})`);
console.log(`  Total runtime: ${((Date.now() - t0) / 1000).toFixed(1)}s`);

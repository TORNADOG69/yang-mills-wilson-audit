#!/usr/bin/env node
"use strict";
/**
 * Batch 54 — Exact Directed-Rounding Upper Bound for Full `D17` (`pure17` + `mixed17`)
 * + Exact `W_S^(p), W_T^(p)` Direct Gauge-Tree HC Cross Weights on the 3^3 SU(2) Wilson Lattice at beta = 1.
 *
 * 100% pure BigInt directed-rounding arithmetic (scale Q = 10^30, upward ceilings
 * ce(a, b) = (a + b - 1n) / b, integer isqrtCeil, final ceilings in 10^-12).
 * Zero floating-point arithmetic is used in any bound.
 *
 * Proof ingredients:
 *   1. Clean-room verification of:
 *        - simple loops L[3..11]
 *        - `odd[11]` (1,591 base orbits / 1,748,223 supports)
 *        - `odd[13]` via e0-incidence (20,092 base orbits / 24,481,521 supports — exact match with Batch 17/27)
 *        - `odd[15]` via e0-incidence (239,209 base orbits / 302,986,008 supports — exact match with Batch 27)
 *   2. Exact exhaustive orbit census & unified global AM-GM + Parseval + Gauge-Tree
 *      Poisson Hypercontractivity bound for ALL of `D17 = pure17 U mixed17`
 *      (odd-popcount center charges q in {1, 2, 4} Single x3 and q = 7 Triple x1;
 *       E_mu[phi_a] = 0 identically by Z_2^3 center symmetry — zero mean subtraction):
 *        E(D17_q, D17_q) <= N_p * s^{-17} * (sum_{a in pure17_q} lambda_a^2 * V_a^(p)
 *                                          + sum_{a in mixed17_q} lambda_a^2 * V_a^(p)),
 *      plus exact direct HC cross weights:
 *        W_q^(p) = sum_{a in pure17_q} lambda_a * V_a^(p) + sum_{a in mixed17_q} lambda_a * V_a^(p)
 *      across Batch 50's certified direct-pressure grid (p = 3/2, 31/20, 39/25, 157/100,
 *      159/100, 8/5, 33/20, 17/10, 7/4), with exact integer verification s^81 <= (p-1)^55.
 *   3. Exact e0-incidence double-counting orbit extraction for `pure17` (`simple17`
 *      and `nonsimple17`, all 24 Eulerian partitions of 17 into >=2 parts >= 3, with
 *      [5,12], [4,13], [3,14] streamed via dfs12/dfs13/dfs14, partitioned into exact
 *      group-invariant (nx, ny, nz) strata to keep peak RAM < 3 GB).
 *   4. Exact JSON export to `d17_batch54_q30.json` for `d17_ledger_update_batch54.py`.
 */

const fs = require("fs");
const path = require("path");
const { Worker, isMainThread, parentPort, workerData } = require("worker_threads");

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
function psdQ(a, b) { return isqrtCeil(a * b); }

// Exact integer binary search for certified s = floor(R * ((p-1)^(55/81))) / R
function certS12(pn, pd) {
  const R = 10n ** 12n;
  let lo = 0n, hi = R;
  const rhs = ((pn - pd) ** 55n) * (R ** 81n);
  const pd55 = pd ** 55n;
  while (lo + 1n < hi) {
    let mid = (lo + hi) >> 1n;
    if ((mid ** 81n) * pd55 <= rhs) lo = mid;
    else hi = mid;
  }
  if ((lo ** 81n) * pd55 > rhs) throw Error("certS12 failed");
  return [lo, R];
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

const MAX_N_TABLE = 18;
const r1_exact = Array.from({ length: MAX_N_TABLE }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(1n, 1n, n + 1)[1] * Q, IvalFrac(1n, 1n, 1)[0])
);
const r1_pure17_w1 = pow(r1_exact[1], 17); // exact directed ceiling of r_1(1)^17
const r1_pure17_w2 = pow(r1_pure17_w1, 2); // exact directed ceiling of r_1(1)^34

// ==================== 2. 3^3 TORUS GEOMETRY & PLAQUETTE CONFLICTS ====================
const V = 27, E = 81;
const co = v => [v % 3, (v / 3 | 0) % 3, v / 9 | 0];
const vv = (x, y, z) => (x + 3) % 3 + 3 * ((y + 3) % 3) + 9 * ((z + 3) % 3);
const step = (i, k, d) => { let p = co(i); p[k] += d; return vv(p[0], p[1], p[2]); };
const edge = (i, k, d = 1) => 3 * (d === 1 ? i : step(i, k, -1)) + k;
const edges = Array.from({ length: E }, (_, e) => [e / 3 | 0, step(e / 3 | 0, e % 3, 1)]);
const em = Array.from({ length: E }, (_, e) => 1n << BigInt(e));
const charge = edges.map(([a, b], e) => co(a)[e % 3] === 2 ? 1 << (e % 3) : 0);
const eAxis = Int8Array.from({ length: E }, (_, e) => e % 3);
const vvEdges = Array.from({ length: V }, () => []);
for (let e = 0; e < E; e++) for (let v of edges[e]) vvEdges[v].push(e);
const nb = Array.from({ length: V }, () => []);
for (let i = 0; i < V; i++)
  for (let k = 0; k < 3; k++)
    for (let sg of [1, -1]) nb[i].push([step(i, k, sg), edge(i, k, sg)]);

const key2 = (a, b) => Math.min(a, b) * 27 + Math.max(a, b);
const eidx = new Map(edges.map(([a, b], i) => [key2(a, b), i]));

function maskToEdges(m) {
  let a = [];
  for (let e = 0; e < E; e++) if (m & em[e]) a.push(e);
  return a;
}

// Plaquette conflict masks (built directly from 81 plaquettes)
const conf = Array.from({ length: E }, (_, i) => em[i]);
for (let v = 0; v < V; v++) {
  for (let [a, b] of [[0, 1], [0, 2], [1, 2]]) {
    let e1 = edge(v, a, 1);
    let e2 = edge(step(v, a, 1), b, 1);
    let e3 = edge(step(v, b, 1), a, 1);
    let e4 = edge(v, b, 1);
    let m = em[e1] | em[e2] | em[e3] | em[e4];
    conf[e1] |= m; conf[e2] |= m; conf[e3] |= m; conf[e4] |= m;
  }
}

const misCache = new Map();
function mis(m) {
  if (!m) return 0;
  let c = misCache.get(m);
  if (c !== undefined) return c;
  let b = m & -m, i = b.toString(2).length - 1;
  let k = Math.max(mis(m ^ b), 1 + mis(m & ~conf[i]));
  if (misCache.size < 2500000) misCache.set(m, k);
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

// ==================== 3. PRECOMPUTE CERTIFIED HG(V^(p)) TABLES (BATCH 50 GRID) ====================
// All N_p values are directly pressure-certified in Batch 50 (dge17_batch50_q30.json) / 0815-direct / 0745-direct.
// All s(p) values are certified via exact integer binary search s^81 <= (p-1)^55 at R = 10^12.
const evalSpec = [
  ["3/2",     "15714",   "b50-0815-direct"],
  ["31/20",   "43247",   "b50-0815-direct"],
  ["39/25",   "53181",   "b50-direct"],
  ["157/100", "65510",   "b50-direct"],
  ["159/100", "99970",   "b50-direct"],
  ["8/5",     "123878",  "b50-direct"],
  ["33/20",   "375135",  "b50-0815-direct"],
  ["17/10",   "1215745", "0745-direct"],
  ["7/4",     "4225862", "b50-0815-direct"],
];
const MAX_LABEL_CAP = 9;
const sqrtD = Array.from({ length: MAX_LABEL_CAP + 2 }, (_, d) => d ? srQ(BigInt(d) * Q) - 1n : 0n);

function buildEvalState() {
  return evalSpec.map(([pStr, aStr, src]) => {
    let [pn, pd] = parseFrac(pStr);
    let [sn, sd] = certS12(pn, pd);
    let sStr = `${sn}/${sd}`;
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
      return Array.from({ length: 18 }, (_, k) => {
        if (k === 0) return d2;
        let v = Q;
        for (let m = 2; m <= 2 * n; m += 2) v += mul(BigInt(m + 1) * Q, pow(r4p[m], k));
        return min(v, d2);
      });
    });
    const r2pow = Array.from({ length: 18 }, (_, k) => pow(r4p[2], k));
    return {
      pStr, sStr, aStr, src, pn, pd, sn, sd, an, ad, capTab, r2pow,
      // Self-energy raw sums: sum lambda_a^2 * V_a^(p)
      mGenS: 0n, mGenT: 0n, mSpS: 0n, mSpT: 0n,
      pSimpleS: 0n, pSimpleT: 0n, pNsS: 0n, pNsT: 0n,
      // Direct HC cross weights: sum lambda_a * V_a^(p) (exact zero mean m_a = 0!)
      wMixS: 0n, wMixT: 0n,
      wPureSimS: 0n, wPureSimT: 0n, wPureNsS: 0n, wPureNsT: 0n,
    };
  });
}

const dsBuf = new Int8Array(27);

// Exact independent-set multiplicity list with 100%-exact same-support dominance pruning:
// If ks1, ks2 have identical nonzero-support bitmask (ks[i]>0) and ks1[i] <= ks2[i] for all i,
// then ks2 <= ks1 in ALL THREE of v, ww, u (since capTab[n][k] is strictly decreasing in k >= 1
// and incAct / union-find tree structure depend ONLY on which ks[i] are nonzero).
function computeKsList(A, eList, prune = true) {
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
  if (!prune || ksList.length <= 4) return ksList;

  // Group by nonzero-support bitmask (nA <= 17 fits in 32-bit int)
  const nA = A.length;
  const groups = new Map();
  for (let ki = 0; ki < ksList.length; ki++) {
    let ks = ksList[ki], sm = 0;
    for (let i = 0; i < nA; i++) if (ks[i] > 0) sm |= (1 << i);
    let g = groups.get(sm);
    if (!g) { g = []; groups.set(sm, g); }
    g.push(ks);
  }
  const pruned = [];
  for (let g of groups.values()) {
    if (g.length === 1) { pruned.push(g[0]); continue; }
    for (let i = 0; i < g.length; i++) {
      let a = g[i], dominated = false;
      for (let j = 0; j < g.length; j++) {
        if (i === j) continue;
        let b = g[j], ge = true;
        for (let t = 0; t < nA; t++) if (b[t] < a[t]) { ge = false; break; }
        if (ge) { dominated = true; break; }
      }
      if (!dominated) pruned.push(a);
    }
  }
  return pruned;
}

function evalVgen(A, incAct, M2, ksList, K, capTab) {
  let Vgen = M2;
  let nA = A.length;
  for (let ki = 0; ki < ksList.length; ki++) {
    let ks = ksList[ki];
    let v = Q, ww = Q;
    for (let i = 0; i < nA; i++) {
      let ai = A[i], k = ks[i];
      let cm = capTab[ai.n][k];
      if (v < Vgen) v = mul(v, cm);
      let d = BigInt(ai.n + 1);
      ww = mul(ww, k ? cm : d * (ai.loop ? d : 1n) * Q);
    }
    if (v < Vgen) Vgen = v;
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
    if (ww < Vgen) Vgen = ww;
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
      if (u >= Vgen) break;
    }
    if (u < Vgen) Vgen = u;
  }
  return Vgen;
}

// Evaluate one mixed17 orbit and accumulate into `acc` and `evalState`
let pruneCheckCount = 0;
function evalMixed17Orbit(acc, evalState, q, N, t, p, a) {
  acc.mixOrbs++;
  let pMap = new Map(), w = Q, degCheck = 0, f1 = 0, f2 = 0, f3 = false, f4 = false;
  for (let e = 0; e < E; e++) if (p[e]) {
    let pe = p[e];
    pMap.set(e, pe); degCheck += pe;
    if (pe > acc.maxLabel) acc.maxLabel = pe;
    if (pe > MAX_LABEL_CAP) throw Error("label exceeds MAX_LABEL_CAP: " + pe);
    w = mul(w, r1_exact[pe]);
    if (pe === 1) f1++; else if (pe === 2) f2++; else if (pe === 3) f3 = true; else f4 = true;
  }
  if (degCheck !== 17) throw Error("degree != 17");
  let w2 = pow(w, 2);

  let bestM = 0;
  for (let ax = 0; ax < 3; ax++) {
    if ((q >> ax) & 1) continue;
    let occ = 0;
    for (let e = 0; e < E; e++) if (p[e] && (e % 3 === ax)) occ |= (1 << co(e / 3 | 0)[ax]);
    let miss = 3 - ((occ & 1) + ((occ >> 1) & 1) + ((occ >> 2) & 1));
    if (miss > bestM) bestM = miss;
  }
  if (q === 7) acc.byM_T[bestM] += N; else acc.byM_S[bestM] += N;

  let { out: A } = pathsOf(pMap);
  let M2 = Q;
  for (let x of A) { let d = BigInt(x.n + 1); M2 *= d; if (x.loop) M2 *= d; }
  let eList = [...pMap.keys()];
  let inc = Array.from({ length: 27 }, () => []);
  for (let i = 0; i < A.length; i++) if (!A[i].free) { inc[A[i].start].push(i); inc[A[i].end].push(i); }
  let incAct = inc.filter(I => I.length > 0);
  let ksList = computeKsList(A, eList, true);

  let K = A.map((_, i) => i).sort((i, j) => A[j].n - A[i].n);
  if (pruneCheckCount < 200) {
    pruneCheckCount++;
    let ksRaw = computeKsList(A, eList, false);
    let vP = evalVgen(A, incAct, M2, ksList, K, evalState[0].capTab);
    let vR = evalVgen(A, incAct, M2, ksRaw, K, evalState[0].capTab);
    if (vP !== vR) throw Error(`prune mismatch: ${vP} != ${vR}`);
  }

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
        if (sel.length > 0) { splits = sel; acc.splitEligible++; }
      }
    }
  }

  let nt = BigInt(N * t);
  if (q === 7) {
    acc.suppT += N; acc.modesT += N * t;
    acc.sumW2M2_mT += nt * mul(w2, M2);
  } else {
    acc.suppS += N; acc.modesS += N * t;
    acc.sumW2M2_mS += nt * mul(w2, M2);
  }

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
    let wTerm = bigN * mul(w, spModeSum);
    if (q === 7) { st.mGenT += genTerm; st.mSpT += spTerm; st.wMixT += wTerm; }
    else { st.mGenS += genTerm; st.mSpS += spTerm; st.wMixS += wTerm; }
  }
}

// ==================== WORKER THREAD DISPATCHER ====================
if (!isMainThread) {
  const { task } = workerData;
  if (task === "mixed17_oc") {
    const { oc, bases } = workerData;
    const kAdd = (17 - oc) / 2;
    const evalState = buildEvalState();
    const acc = {
      mixOrbs: 0, splitEligible: 0, maxLabel: 0,
      suppS: 0, suppT: 0, modesS: 0, modesT: 0,
      byM_S: [0, 0, 0, 0], byM_T: [0, 0, 0, 0],
      sumW2M2_mS: 0n, sumW2M2_mT: 0n,
    };
    const exkey = arr => arr.slice().sort((x, y) => x - y).join(",");

    for (let bi = 0; bi < bases.length; bi++) {
      let { a, q, Osize, stab } = bases[bi];
      let p = new Uint8Array(E), sums = new Uint8Array(V);
      for (let e of a) { p[e] = 1; sums[edges[e][0]]++; sums[edges[e][1]]++; }

      if (kAdd === 1) {
        let seenE = new Uint8Array(E);
        for (let e = 0; e < E; e++) {
          if (seenE[e]) continue;
          p[e] += 2;
          let u = edges[e][0], v = edges[e][1];
          sums[u] += 2; sums[v] += 2;
          if (2 * p[e] <= sums[u] && 2 * p[e] <= sums[v]) {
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
            evalMixed17Orbit(acc, evalState, q, N, t, p, a);
          }
          sums[u] -= 2; sums[v] -= 2; p[e] -= 2;
        }
      } else if (kAdd === 2) {
        let seenPair = new Set();
        for (let e1 = 0; e1 < E; e1++) {
          p[e1] += 2;
          let u1 = edges[e1][0], v1 = edges[e1][1];
          sums[u1] += 2; sums[v1] += 2;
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
                evalMixed17Orbit(acc, evalState, q, N, t, p, a);
              }
              sums[u2] -= 2; sums[v2] -= 2; p[e2] -= 2;
            }
          }
          sums[u1] -= 2; sums[v1] -= 2; p[e1] -= 2;
        }
      } else {
        // kAdd === 3 (oc = 11)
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
          evalMixed17Orbit(acc, evalState, q, N, t, p, a);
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
    parentPort.postMessage({
      acc,
      evalAccs: evalState.map(st => ({
        mGenS: st.mGenS, mGenT: st.mGenT, mSpS: st.mSpS, mSpT: st.mSpT,
        wMixS: st.wMixS, wMixT: st.wMixT,
      })),
    });
  } else if (task === "pure17_simple") {
    const { items } = workerData;
    const hist = new Float64Array(18);
    for (let i = 0; i < items.length; i++) {
      let { m, N } = items[i];
      hist[mis(m)] += N;
    }
    parentPort.postMessage({ hist: Array.from(hist) });
  } else if (task === "pure17_ns") {
    const { items } = workerData;
    const evalState = buildEvalState();
    let sumM2_raw = 0n;
    const sumV_raw = evalState.map(() => 0n);
    for (let idx = 0; idx < items.length; idx++) {
      let { m, N, t } = items[idx];
      let a = maskToEdges(m);
      let pMap = new Map();
      for (let k = 0; k < 17; k++) pMap.set(a[k], 1);
      let { out: A } = pathsOf(pMap);
      let M2 = Q;
      for (let x of A) { M2 *= 2n; if (x.loop) M2 *= 2n; }
      let nt = BigInt(N * t);
      sumM2_raw += nt * M2;
      let inc = Array.from({ length: 27 }, () => []);
      for (let i = 0; i < A.length; i++) if (!A[i].free) { inc[A[i].start].push(i); inc[A[i].end].push(i); }
      let incAct = inc.filter(I => I.length > 0);
      let ksList = computeKsList(A, a, true);
      let K = A.map((_, i) => i);
      for (let si = 0; si < evalState.length; si++) {
        let Vgen = evalVgen(A, incAct, M2, ksList, K, evalState[si].capTab);
        sumV_raw[si] += nt * Vgen;
      }
    }
    parentPort.postMessage({ sumM2_raw, sumV_raw });
  }
  return;
}

// ==================== MAIN THREAD ====================
const N_WORKERS = 12;

function runWorkerPool(task, chunks) {
  return Promise.all(chunks.map(chunkData => new Promise((resolve, reject) => {
    const w = new Worker(__filename, { workerData: { task, ...chunkData } });
    w.on("message", resolve);
    w.on("error", reject);
    w.on("exit", code => { if (code !== 0) reject(new Error(`Worker stopped with exit code ${code}`)); });
  })));
}

function splitIntoChunks(arr, nChunks) {
  const chunks = [];
  const k = Math.min(nChunks, Math.max(1, arr.length));
  for (let i = 0; i < k; i++) {
    const start = Math.floor(i * arr.length / k);
    const end = Math.floor((i + 1) * arr.length / k);
    if (end > start) chunks.push(arr.slice(start, end));
  }
  return chunks;
}

class ShardedSet {
  constructor(nShards = 64) {
    this.mask = BigInt(nShards - 1);
    this.shards = Array.from({ length: nShards }, () => new Set());
  }
  add(m) { this.shards[Number((m >> 1n) & this.mask)].add(m); }
  has(m) { return this.shards[Number((m >> 1n) & this.mask)].has(m); }
  delete(m) { return this.shards[Number((m >> 1n) & this.mask)].delete(m); }
  get size() { let s = 0; for (let sh of this.shards) s += sh.size; return s; }
}

async function main() {
  // Build full symmetry group ts (1296) and q=1 stabilizer ts1 (432, fixes x-axis)
  const ts = [];
  const ts1 = [];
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

  // Pre-bucket ts and ts1 by preimage of edge 0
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

  // Simple loops L[3..11] with axis edge counts (nx, ny, nz)
  const loops = Array.from({ length: 12 }, () => []);
  const loopsByQ = Array.from({ length: 12 }, () => Array.from({ length: 8 }, () => []));
  const loopsAt0 = Array.from({ length: 12 }, () => []);
  for (let start = 0; start < V; start++) {
    function dfs(i, seen, len, firstV, mask, q, nx, ny, nz) {
      for (let [j, e] of nb[i]) {
        if (j < start) continue;
        let ax = eAxis[e];
        let nx2 = nx + (ax === 0 ? 1 : 0);
        let ny2 = ny + (ax === 1 ? 1 : 0);
        let nz2 = nz + (ax === 2 ? 1 : 0);
        if (j === start) {
          if (len >= 2 && len <= 10 && firstV < i) {
            let m = mask | em[e], qf = q ^ charge[e], L = len + 1;
            let obj = { m, q: qf, nx: nx2, ny: ny2, nz: nz2 };
            loops[L].push(obj);
            loopsByQ[L][qf].push(obj);
            if (m & 1n) loopsAt0[L].push(obj);
          }
          continue;
        }
        if ((seen >> j & 1) || len >= 10) continue;
        dfs(j, seen | (1 << j), len + 1, len === 0 ? j : firstV, mask | em[e], q ^ charge[e], nx2, ny2, nz2);
      }
    }
    dfs(start, 1 << start, 0, -1, 0n, 0, 0, 0, 0);
  }
  const EXPECTED_L = { 3: 27, 4: 81, 5: 324, 6: 972, 7: 4536, 8: 18387, 9: 65088, 10: 228744, 11: 780192 };
  for (let [n, sz] of Object.entries(EXPECTED_L)) {
    if (loops[n].length !== sz) throw Error(`L[${n}] mismatch: ${loops[n].length} != ${sz}`);
  }
  log("[PASS] Enumerated simple loops L[3..11]:", [3,4,5,6,7,8,9,10,11].map(n => `${n}:${loops[n].length}`).join(", "));

  // ==================== 4. BUILD ODD BASE ORBITS [3, 5, 7, 9, 11, 13, 15] ====================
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
  function addUnion3Set(S, a, b, c) {
    let A = loops[a], B = loops[b], C = loops[c];
    for (let i = 0; i < A.length; i++) {
      let m1 = A[i].m;
      for (let j = (a === b ? i + 1 : 0); j < B.length; j++) {
        let m2 = B[j].m;
        if (m1 & m2) continue;
        let m12 = m1 | m2;
        for (let k = (b === c ? j + 1 : 0); k < C.length; k++) {
          let m3 = C[k].m;
          if (!(m12 & m3)) S.add(m12 | m3);
        }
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
  addUnion3Set(oddSets[9], 3, 3, 3);
  addUnion2Set(oddSets[11], 3, 8);
  addUnion2Set(oddSets[11], 4, 7);
  addUnion2Set(oddSets[11], 5, 6);
  addUnion3Set(oddSets[11], 3, 3, 5);
  addUnion3Set(oddSets[11], 3, 4, 4);
  if (oddSets[11].size !== 1748223) throw Error(`odd[11] support count mismatch: ${oddSets[11].size}`);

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
  if (oddBaseOrbs[11].length !== 1591) throw Error(`odd[11] orbit count mismatch: ${oddBaseOrbs[11].length}`);
  log(`[PASS] Verified odd[3..11]: orbits=[${[3,5,7,9,11].map(k => `${k}:${oddBaseOrbs[k].length}`).join(", ")}], odd[11] supports=1748223`);

  // Extract orbits from e0-filtered ShardedSet for q=1 (ts1, E0=27, 3x) or q=7 (ts, E0=81, 1x)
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

  // Fill partitions at e0 for a single target charge targetQ in {1, 7} with optional (nx,ny,nz) filter
  function fillPartitionsAtE0SingleQ(partList, targetQ, outSet, filterFn = null) {
    for (let part of partList) {
      let distinctVals = [...new Set(part)];
      for (let val of distinctVals) {
        let rem = part.slice();
        rem.splice(rem.indexOf(val), 1);
        for (let lp0 of loopsAt0[val]) {
          function rec(idx, m, q, nx, ny, nz, prev) {
            let l = rem[idx];
            if (idx === rem.length - 1) {
              if (idx > 0 && rem[idx - 1] === l) {
                let arr = loops[l];
                for (let j = prev + 1; j < arr.length; j++) {
                  let z = arr[j];
                  if ((q ^ z.q) === targetQ && !(m & z.m)) {
                    if (!filterFn || filterFn(nx + z.nx, ny + z.ny, nz + z.nz)) outSet.add(m | z.m);
                  }
                }
              } else {
                let arr = loopsByQ[l][q ^ targetQ];
                for (let j = 0; j < arr.length; j++) {
                  let z = arr[j];
                  if (!(m & z.m)) {
                    if (!filterFn || filterFn(nx + z.nx, ny + z.ny, nz + z.nz)) outSet.add(m | z.m);
                  }
                }
              }
              return;
            }
            let start = (idx > 0 && rem[idx - 1] === l) ? prev + 1 : 0;
            let arr = loops[l];
            for (let j = start; j < arr.length; j++) {
              let z = arr[j];
              if (!(m & z.m)) rec(idx + 1, m | z.m, q ^ z.q, nx + z.nx, ny + z.ny, nz + z.nz, j);
            }
          }
          rec(0, lp0.m, lp0.q, lp0.nx, lp0.ny, lp0.nz, -1);
        }
      }
    }
  }

  // Build odd[13] via e0-incidence and verify EXACT match with Batch 17/27
  {
    const s13_q1 = new ShardedSet(16), s13_q7 = new ShardedSet(16);
    function dfs13e0(v, seen, len, mask, q) {
      if (len === 12) {
        for (let [u, e] of nb[v]) {
          if (u === 0 && e !== 0) {
            let qf = q ^ charge[e];
            if (qf === 1) s13_q1.add(mask | em[e]);
            else if (qf === 7) s13_q7.add(mask | em[e]);
            break;
          }
        }
        return;
      }
      for (let [u, e] of nb[v]) {
        if (!(seen & (1 << u))) dfs13e0(u, seen | (1 << u), len + 1, mask | em[e], q ^ charge[e]);
      }
    }
    dfs13e0(1, 3, 1, 1n, charge[0]);
    const s13O1 = extractOrbitsFromE0(s13_q1, 1, 13, true);
    const s13O7 = extractOrbitsFromE0(s13_q7, 7, 13, true);
    const ns13Parts = [[3,10],[4,9],[5,8],[6,7],[3,3,7],[3,4,6],[3,5,5],[4,4,5],[3,3,3,4]];
    const ns13_q1 = new ShardedSet(16), ns13_q7 = new ShardedSet(16);
    fillPartitionsAtE0SingleQ(ns13Parts, 1, ns13_q1);
    fillPartitionsAtE0SingleQ(ns13Parts, 7, ns13_q7);
    const ns13O1 = extractOrbitsFromE0(ns13_q1, 1, 13, true);
    const ns13O7 = extractOrbitsFromE0(ns13_q7, 7, 13, true);
    const sS = s13O1.reduce((s, o) => s + o.Osize, 0);
    const sT = s13O7.reduce((s, o) => s + o.Osize, 0);
    const nS = ns13O1.reduce((s, o) => s + o.Osize, 0);
    const nT = ns13O7.reduce((s, o) => s + o.Osize, 0);
    if (s13O1.length !== 4658 || s13O7.length !== 1858 || ns13O1.length !== 10707 || ns13O7.length !== 2869 ||
        sS + nS + sT + nT !== 24481521) {
      throw Error(`odd[13] mismatch: orbs=(${s13O1.length},${s13O7.length},${ns13O1.length},${ns13O7.length}), supps=${sS+nS+sT+nT}`);
    }
    oddBaseOrbs[13] = [...s13O1, ...ns13O1, ...s13O7, ...ns13O7];
    log(`[PASS] Verified odd[13]: ${oddBaseOrbs[13].length} base orbits, 24481521 supports (EXACT match with Batch 17/27)`);
  }

  // Build odd[15] via e0-incidence and verify EXACT match with Batch 27!
  const c3_at0 = loopsAt0[3][0];
  if (loopsAt0[3].length !== 1 || c3_at0.q !== 1 || c3_at0.nx !== 3) throw Error("c3_at0");
  const L3arr = loops[3];
  const L4at0 = loopsAt0[4];
  const L4arr = loops[4];
  const L5at0 = loopsAt0[5];
  const L5arr = loops[5];
  {
    const s15_q1 = new ShardedSet(16), s15_q7 = new ShardedSet(16);
    function dfs15e0(v, seen, len, mask, q) {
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
        if (!(seen & (1 << u))) dfs15e0(u, seen | (1 << u), len + 1, mask | em[e], q ^ charge[e]);
      }
    }
    dfs15e0(1, 3, 1, 1n, charge[0]);
    const s15O1 = extractOrbitsFromE0(s15_q1, 1, 15, true);
    const s15O7 = extractOrbitsFromE0(s15_q7, 7, 15, true);

    const ns15PartsNo12 = [
      [4,11],[5,10],[6,9],[7,8],
      [3,3,9],[3,4,8],[3,5,7],[3,6,6],[4,4,7],[4,5,6],[5,5,5],
      [3,3,3,6],[3,3,4,5],[3,4,4,4],
      [3,3,3,3,3],
    ];
    let ns15_q1 = new ShardedSet(32), ns15_q7 = new ShardedSet(32);
    fillPartitionsAtE0SingleQ(ns15PartsNo12, 1, ns15_q1);
    fillPartitionsAtE0SingleQ(ns15PartsNo12, 7, ns15_q7);
    // Stream [3, 12]
    for (let start = 0; start < V; start++) {
      function dfs12(i, seen, len, firstV, mask, q) {
        if (len === 11) {
          for (let [j, e] of nb[i]) {
            if (j === start && firstV < i) {
              let m12 = mask | em[e], q12 = q ^ charge[e];
              if ((q12 === 0 || q12 === 6) && !(m12 & c3_at0.m)) {
                if (q12 === 0) ns15_q1.add(m12 | c3_at0.m);
                else ns15_q7.add(m12 | c3_at0.m);
              }
              if (m12 & 1n) {
                for (let idx = 0; idx < L3arr.length; idx++) {
                  let c3 = L3arr[idx], qf = q12 ^ c3.q;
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
    const ns15O1 = extractOrbitsFromE0(ns15_q1, 1, 15, true); ns15_q1 = null;
    const ns15O7 = extractOrbitsFromE0(ns15_q7, 7, 15, true); ns15_q7 = null;
    const totSupp = [s15O1, s15O7, ns15O1, ns15O7].reduce((s, arr) => s + arr.reduce((a, o) => a + o.Osize, 0), 0);
    if (s15O1.length !== 40508 || s15O7.length !== 14979 || ns15O1.length !== 140416 || ns15O7.length !== 43306 ||
        totSupp !== 302986008) {
      throw Error(`odd[15] mismatch: orbs=(${s15O1.length},${s15O7.length},${ns15O1.length},${ns15O7.length}), supps=${totSupp}`);
    }
    oddBaseOrbs[15] = [...s15O1, ...ns15O1, ...s15O7, ...ns15O7];
    log(`[PASS] Verified odd[15]: ${oddBaseOrbs[15].length} base orbits, 302986008 supports (EXACT match with Batch 27!)`);
  }

  // ==================== 5. EXACT MIXED17 CENSUS & PARALLEL HG(V^(p)) + W^(p) ====================
  const evalState = buildEvalState();
  const censusByOc = {};
  for (let oc of [3, 5, 7, 9, 11, 13, 15]) {
    censusByOc[oc] = {
      kAdd: (17 - oc) / 2,
      baseOrbs: oddBaseOrbs[oc].length,
      mixOrbs: 0, suppS: 0, suppT: 0, modesS: 0, modesT: 0,
    };
  }
  const mixAcc = {
    mixOrbs: 0, splitEligible: 0, maxLabel: 0,
    suppS: 0, suppT: 0, modesS: 0, modesT: 0,
    byM_S: [0, 0, 0, 0], byM_T: [0, 0, 0, 0],
    sumW2M2_mS: 0n, sumW2M2_mT: 0n,
  };
  const exkey = arr => arr.slice().sort((x, y) => x - y).join(",");

  // 5A. oc in {3, 5, 7, 9} on main thread
  for (let oc of [3, 5, 7, 9]) {
    const kAdd = (17 - oc) / 2;
    const localAcc = {
      mixOrbs: 0, splitEligible: 0, maxLabel: 0,
      suppS: 0, suppT: 0, modesS: 0, modesT: 0,
      byM_S: [0, 0, 0, 0], byM_T: [0, 0, 0, 0],
      sumW2M2_mS: 0n, sumW2M2_mT: 0n,
    };
    for (let base of oddBaseOrbs[oc]) {
      let { a, q, Osize, stab } = base;
      let p = new Uint8Array(E), sums = new Uint8Array(V);
      for (let e of a) { p[e] = 1; sums[edges[e][0]]++; sums[edges[e][1]]++; }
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
        evalMixed17Orbit(localAcc, evalState, q, N, t, p, a);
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
    censusByOc[oc].mixOrbs = localAcc.mixOrbs;
    censusByOc[oc].suppS = localAcc.suppS; censusByOc[oc].suppT = localAcc.suppT;
    censusByOc[oc].modesS = localAcc.modesS; censusByOc[oc].modesT = localAcc.modesT;
    mixAcc.mixOrbs += localAcc.mixOrbs; mixAcc.splitEligible += localAcc.splitEligible;
    if (localAcc.maxLabel > mixAcc.maxLabel) mixAcc.maxLabel = localAcc.maxLabel;
    mixAcc.suppS += localAcc.suppS; mixAcc.suppT += localAcc.suppT;
    mixAcc.modesS += localAcc.modesS; mixAcc.modesT += localAcc.modesT;
    mixAcc.sumW2M2_mS += localAcc.sumW2M2_mS; mixAcc.sumW2M2_mT += localAcc.sumW2M2_mT;
    for (let m = 0; m < 4; m++) { mixAcc.byM_S[m] += localAcc.byM_S[m]; mixAcc.byM_T[m] += localAcc.byM_T[m]; }
    log(`  Finished mixed17 oc=${String(oc).padStart(2)}: mixOrbs=${censusByOc[oc].mixOrbs}, suppS=${censusByOc[oc].suppS}, suppT=${censusByOc[oc].suppT}`);
  }

  // 5B. oc in {11, 13, 15} in parallel across N_WORKERS
  for (let oc of [11, 13, 15]) {
    const slimBases = oddBaseOrbs[oc].map(({ a, q, Osize, stab }) => ({ a, q, Osize, stab }));
    oddBaseOrbs[oc] = null; // reclaim RAM immediately
    const chunks = splitIntoChunks(slimBases, N_WORKERS).map(bases => ({ oc, bases }));
    const results = await runWorkerPool("mixed17_oc", chunks);
    for (let r of results) {
      let la = r.acc;
      censusByOc[oc].mixOrbs += la.mixOrbs;
      censusByOc[oc].suppS += la.suppS; censusByOc[oc].suppT += la.suppT;
      censusByOc[oc].modesS += la.modesS; censusByOc[oc].modesT += la.modesT;
      mixAcc.mixOrbs += la.mixOrbs; mixAcc.splitEligible += la.splitEligible;
      if (la.maxLabel > mixAcc.maxLabel) mixAcc.maxLabel = la.maxLabel;
      mixAcc.suppS += la.suppS; mixAcc.suppT += la.suppT;
      mixAcc.modesS += la.modesS; mixAcc.modesT += la.modesT;
      mixAcc.sumW2M2_mS += la.sumW2M2_mS; mixAcc.sumW2M2_mT += la.sumW2M2_mT;
      for (let m = 0; m < 4; m++) { mixAcc.byM_S[m] += la.byM_S[m]; mixAcc.byM_T[m] += la.byM_T[m]; }
      for (let si = 0; si < evalState.length; si++) {
        evalState[si].mGenS += r.evalAccs[si].mGenS;
        evalState[si].mGenT += r.evalAccs[si].mGenT;
        evalState[si].mSpS += r.evalAccs[si].mSpS;
        evalState[si].mSpT += r.evalAccs[si].mSpT;
        evalState[si].wMixS += r.evalAccs[si].wMixS;
        evalState[si].wMixT += r.evalAccs[si].wMixT;
      }
    }
    log(`  Finished mixed17 oc=${oc} (${N_WORKERS} workers): mixOrbs=${censusByOc[oc].mixOrbs}, suppS=${censusByOc[oc].suppS}, suppT=${censusByOc[oc].suppT}`);
  }

  // ==================== 6. EXACT PURE17 (SIMPLE17 + NS17) CENSUS & PARALLEL HG(V^(p)) ====================
  // 6A. simple17 at edge 0 (sequential q=7 then q=1 to keep RAM < 2.5 GB)
  log("Starting pure17_simple enumeration at edge 0...");
  let p17sOrbsS = 0, p17sOrbsT = 0, p17sSuppS = 0, p17sSuppT = 0;
  const misHistS = new Float64Array(18), misHistT = new Float64Array(18);
  {
    async function runSimple17ForQ(targetQ) {
      const isQ1 = (targetQ === 1);
      let shSet = new ShardedSet(64);
      function dfs17(v, seen, len, mask, q) {
        if (len === 16) {
          for (let [u, e] of nb[v]) {
            if (u === 0 && e !== 0) {
              if ((q ^ charge[e]) === targetQ) shSet.add(mask | em[e]);
              break;
            }
          }
          return;
        }
        for (let [u, e] of nb[v]) {
          if (!(seen & (1 << u))) dfs17(u, seen | (1 << u), len + 1, mask | em[e], q ^ charge[e]);
        }
      }
      dfs17(1, 3, 1, 1n, charge[0]);
      log(`  Generated simple17 at e0 q=${targetQ}: ${shSet.size} masks`);

      const byPre0 = isQ1 ? ts1ByPre0 : tsByPre0;
      const E0size = isQ1 ? 27 : 81;
      const multQ = isQ1 ? 3 : 1;
      const reps = [];
      let supps = 0;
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
              for (let k = 0; k < 17; k++) z |= em[tr[a[k]]];
              O0.add(z);
            }
          }
          for (let z of O0) shSet.delete(z);
          let num = E0size * O0.size;
          if (num % denom !== 0) throw Error(`simple17 div fail: ${num} % ${denom}`);
          let N = multQ * (num / denom);
          supps += N;
          reps.push({ m, N });
        }
      }
      shSet = null;
      const res = await runWorkerPool("pure17_simple", splitIntoChunks(reps, N_WORKERS).map(items => ({ items })));
      const hist = isQ1 ? misHistS : misHistT;
      for (let x of res) for (let k = 0; k < 18; k++) hist[k] += x.hist[k];
      return { orbs: reps.length, supps };
    }

    let r7 = await runSimple17ForQ(7);
    p17sOrbsT = r7.orbs; p17sSuppT = r7.supps;
    let r1 = await runSimple17ForQ(1);
    p17sOrbsS = r1.orbs; p17sSuppS = r1.supps;

    for (let st of evalState) {
      let sumS = 0n, sumT = 0n, wS = 0n, wT = 0n;
      for (let k = 1; k < 18; k++) {
        if (misHistS[k] > 0) {
          let cnt = BigInt(misHistS[k]);
          sumS += cnt * mul(r1_pure17_w2, st.capTab[1][k]);
          wS += cnt * mul(r1_pure17_w1, st.capTab[1][k]);
        }
        if (misHistT[k] > 0) {
          let cnt = BigInt(misHistT[k]);
          sumT += cnt * mul(r1_pure17_w2, st.capTab[1][k]);
          wT += cnt * mul(r1_pure17_w1, st.capTab[1][k]);
        }
      }
      st.pSimpleS = sumS; st.pSimpleT = sumT;
      st.wPureSimS = wS; st.wPureSimT = wT;
    }
    log(`  Finished pure17_simple: orbsS=${p17sOrbsS} (suppS=${p17sSuppS}), orbsT=${p17sOrbsT} (suppT=${p17sSuppT})`);
  }

  // 6B. nonsimple17 at edge 0 -> all 24 Eulerian partitions of 17 into >=2 parts >= 3
  // Partitioned into exact group-invariant (nx, ny, nz) strata so peak RAM stays < 3 GB!
  const ns17PartsNo12_13_14 = [
    [6,11],[7,10],[8,9],
    [3,3,11],[3,4,10],[3,5,9],[3,6,8],[3,7,7],[4,4,9],[4,5,8],[4,6,7],[5,5,7],[5,6,6],
    [3,3,3,8],[3,3,4,7],[3,3,5,6],[3,4,4,6],[3,4,5,5],[4,4,4,5],
    [3,3,3,3,5],[3,3,3,4,4],
  ];

  // Exact group-invariant disjoint strata covering 100% of (nx, ny, nz) with nx+ny+nz = 17:
  // For q=7 (ts-invariant): sorted {nx, ny, nz} are all odd.
  //   Stratum 0: min <= 1 || (min === 3 && max === 11)
  //   Stratum 1: min === 3 && max === 9   (i.e., {3, 5, 9})
  //   Stratum 2: (min === 3 && max === 7) || min >= 5  (i.e., {3, 7, 7} and {5, 5, 7})
  const q7Strata = [
    { name: "q7-S0({1,*,*}+{3,3,11})", fn: (nx, ny, nz) => { let mn = Math.min(nx, ny, nz), mx = Math.max(nx, ny, nz); return mn <= 1 || (mn === 3 && mx === 11); } },
    { name: "q7-S1({3,5,9})",           fn: (nx, ny, nz) => { let mn = Math.min(nx, ny, nz), mx = Math.max(nx, ny, nz); return mn === 3 && mx === 9; } },
    { name: "q7-S2({3,7,7}+{5,5,7})",   fn: (nx, ny, nz) => { let mn = Math.min(nx, ny, nz), mx = Math.max(nx, ny, nz); return (mn === 3 && mx === 7) || mn >= 5; } },
  ];
  // For q=1 (ts1-invariant): nx is odd in {3, 5, 7, 9, 11, 13, 15, 17}.
  const q1Strata = [
    { name: "q1-S0(nx<=5)", fn: (nx) => nx <= 5 },
    { name: "q1-S1(nx==7)", fn: (nx) => nx === 7 },
    { name: "q1-S2(nx>=9)", fn: (nx) => nx >= 9 },
  ];

  // Sanity-check exact partition of (nx, ny, nz) space!
  for (let nx = 1; nx <= 17; nx += 2) {
    for (let ny = 1; ny <= 17 - nx; ny += 2) {
      let nz = 17 - nx - ny;
      if (nz >= 1 && (nz & 1)) {
        let cnt = q7Strata.reduce((s, st) => s + (st.fn(nx, ny, nz) ? 1 : 0), 0);
        if (cnt !== 1) throw Error(`q7Strata partition fail at (${nx},${ny},${nz}): cnt=${cnt}`);
      }
    }
    if (nx >= 3) {
      let cnt = q1Strata.reduce((s, st) => s + (st.fn(nx, 0, 0) ? 1 : 0), 0);
      if (cnt !== 1) throw Error(`q1Strata partition fail at nx=${nx}: cnt=${cnt}`);
    }
  }

  let p17nOrbsS = 0, p17nOrbsT = 0, p17nSuppS = 0, p17nSuppT = 0, p17nModesS = 0, p17nModesT = 0;
  let sumW2M2_pS = BigInt(p17sSuppS) * mul(r1_pure17_w2, 4n * Q);
  let sumW2M2_pT = BigInt(p17sSuppT) * mul(r1_pure17_w2, 4n * Q);

  // Helper: stream [5,12], [4,13], [3,14] into shSet for a given (targetQ, filterFn)
  function streamBig2PartsAtE0(targetQ, filterFn, shSet) {
    // 1) [5, 12]: Case A (5-cycle at e0) + Case B (12-cycle at e0)
    // Case A: all 12-cycles disjoint from some c5 in L5at0
    const L5at0ByQ = Array.from({ length: 8 }, () => []);
    for (let c5 of L5at0) L5at0ByQ[c5.q].push(c5);
    const L5ByQ = Array.from({ length: 8 }, () => []);
    for (let c5 of L5arr) L5ByQ[c5.q].push(c5);

    for (let start = 0; start < V; start++) {
      function dfs12(i, seen, len, firstV, mask, q, nx, ny, nz) {
        if (len === 11) {
          for (let [j, e] of nb[i]) {
            if (j === start && firstV < i) {
              let ax = eAxis[e];
              let nx2 = nx + (ax === 0 ? 1 : 0), ny2 = ny + (ax === 1 ? 1 : 0), nz2 = nz + (ax === 2 ? 1 : 0);
              let m12 = mask | em[e], q12 = q ^ charge[e];
              let needQ5 = targetQ ^ q12;
              let arrA = L5at0ByQ[needQ5];
              for (let k = 0; k < arrA.length; k++) {
                let c5 = arrA[k];
                if (!(m12 & c5.m) && filterFn(nx2 + c5.nx, ny2 + c5.ny, nz2 + c5.nz)) shSet.add(m12 | c5.m);
              }
              if (m12 & 1n) {
                let arrB = L5ByQ[needQ5];
                for (let k = 0; k < arrB.length; k++) {
                  let c5 = arrB[k];
                  if (!(m12 & c5.m) && filterFn(nx2 + c5.nx, ny2 + c5.ny, nz2 + c5.nz)) shSet.add(m12 | c5.m);
                }
              }
              break;
            }
          }
          return;
        }
        for (let [j, e] of nb[i]) {
          if (j <= start || (seen >> j & 1)) continue;
          let ax = eAxis[e];
          dfs12(j, seen | (1 << j), len + 1, len === 0 ? j : firstV, mask | em[e], q ^ charge[e],
                nx + (ax === 0 ? 1 : 0), ny + (ax === 1 ? 1 : 0), nz + (ax === 2 ? 1 : 0));
        }
      }
      dfs12(start, 1 << start, 0, -1, 0n, 0, 0, 0, 0);
    }

    // 2) [4, 13]: every 4-cycle has q = 0! So q13 MUST equal targetQ.
    for (let start = 0; start < V; start++) {
      function dfs13(i, seen, len, firstV, mask, q, nx, ny, nz) {
        if (len === 12) {
          for (let [j, e] of nb[i]) {
            if (j === start && firstV < i) {
              if ((q ^ charge[e]) === targetQ) {
                let ax = eAxis[e];
                let nx2 = nx + (ax === 0 ? 1 : 0), ny2 = ny + (ax === 1 ? 1 : 0), nz2 = nz + (ax === 2 ? 1 : 0);
                let m13 = mask | em[e];
                for (let k = 0; k < L4at0.length; k++) {
                  let c4 = L4at0[k];
                  if (!(m13 & c4.m) && filterFn(nx2 + c4.nx, ny2 + c4.ny, nz2 + c4.nz)) shSet.add(m13 | c4.m);
                }
                if (m13 & 1n) {
                  for (let k = 0; k < L4arr.length; k++) {
                    let c4 = L4arr[k];
                    if (!(m13 & c4.m) && filterFn(nx2 + c4.nx, ny2 + c4.ny, nz2 + c4.nz)) shSet.add(m13 | c4.m);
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
          let ax = eAxis[e];
          dfs13(j, seen | (1 << j), len + 1, len === 0 ? j : firstV, mask | em[e], q ^ charge[e],
                nx + (ax === 0 ? 1 : 0), ny + (ax === 1 ? 1 : 0), nz + (ax === 2 ? 1 : 0));
        }
      }
      dfs13(start, 1 << start, 0, -1, 0n, 0, 0, 0, 0);
    }

    // 3) [3, 14]:
    // Case A: 3-cycle is c3_at0 (q=1, nx=3, ny=0, nz=0). Forbid edges of c3_at0 during dfs14!
    const needQ14 = targetQ ^ 1;
    const c3m = c3_at0.m;
    for (let start = 0; start < V; start++) {
      function dfs14A(i, seen, len, firstV, mask, q, nx, ny, nz) {
        if (len === 13) {
          for (let [j, e] of nb[i]) {
            if (j === start && firstV < i) {
              if (!(c3m & em[e]) && (q ^ charge[e]) === needQ14) {
                let ax = eAxis[e];
                let nx2 = nx + (ax === 0 ? 1 : 0), ny2 = ny + (ax === 1 ? 1 : 0), nz2 = nz + (ax === 2 ? 1 : 0);
                if (filterFn(nx2 + 3, ny2, nz2)) shSet.add(mask | em[e] | c3m);
              }
              break;
            }
          }
          return;
        }
        for (let [j, e] of nb[i]) {
          if (j <= start || (seen >> j & 1) || (c3m & em[e])) continue;
          let ax = eAxis[e];
          dfs14A(j, seen | (1 << j), len + 1, len === 0 ? j : firstV, mask | em[e], q ^ charge[e],
                 nx + (ax === 0 ? 1 : 0), ny + (ax === 1 ? 1 : 0), nz + (ax === 2 ? 1 : 0));
        }
      }
      dfs14A(start, 1 << start, 0, -1, 0n, 0, 0, 0, 0);
    }
    // Case B: 14-cycle contains edge 0 (only 4.3M cycles -> < 1.5s!)
    const L3ByQ = Array.from({ length: 8 }, () => []);
    for (let c3 of L3arr) L3ByQ[c3.q].push(c3);
    function dfs14e0(v, seen, len, mask, q, nx, ny, nz) {
      if (len === 13) {
        for (let [u, e] of nb[v]) {
          if (u === 0 && e !== 0) {
            let ax = eAxis[e];
            let nx2 = nx + (ax === 0 ? 1 : 0), ny2 = ny + (ax === 1 ? 1 : 0), nz2 = nz + (ax === 2 ? 1 : 0);
            let m14 = mask | em[e], q14 = q ^ charge[e];
            let arr3 = L3ByQ[targetQ ^ q14];
            for (let k = 0; k < arr3.length; k++) {
              let c3 = arr3[k];
              if (!(m14 & c3.m) && filterFn(nx2 + c3.nx, ny2 + c3.ny, nz2 + c3.nz)) shSet.add(m14 | c3.m);
            }
            break;
          }
        }
        return;
      }
      for (let [u, e] of nb[v]) {
        if (!(seen & (1 << u))) {
          let ax = eAxis[e];
          dfs14e0(u, seen | (1 << u), len + 1, mask | em[e], q ^ charge[e],
                  nx + (ax === 0 ? 1 : 0), ny + (ax === 1 ? 1 : 0), nz + (ax === 2 ? 1 : 0));
        }
      }
    }
    dfs14e0(1, 3, 1, 1n, charge[0], 1, 0, 0);
  }

  async function processNs17ForQ(targetQ, strata) {
    const isQ1 = (targetQ === 1);
    const byPre0 = isQ1 ? ts1ByPre0 : tsByPre0;
    const E0size = isQ1 ? 27 : 81;
    const multQ = isQ1 ? 3 : 1;
    let totalOrbs = 0, totalSupps = 0, totalModes = 0;
    let totalM2_raw = 0n;
    const totalV_raw = evalState.map(() => 0n);

    for (let stDef of strata) {
      log(`Starting pure17_nonsimple [${stDef.name}]...`);
      let shSet = new ShardedSet(64);
      fillPartitionsAtE0SingleQ(ns17PartsNo12_13_14, targetQ, shSet, stDef.fn);
      let sz21 = shSet.size;
      streamBig2PartsAtE0(targetQ, stDef.fn, shSet);
      log(`  [${stDef.name}] e0 masks: after 21 parts=${sz21}, after [5,12]+[4,13]+[3,14]=${shSet.size}`);

      const reps = [];
      let supps = 0, modes = 0;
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
              for (let k = 0; k < 17; k++) z |= em[tr[a[k]]];
              O0.add(z);
            }
          }
          for (let z of O0) shSet.delete(z);
          let num = E0size * O0.size;
          if (num % denom !== 0) throw Error(`ns17 div fail: ${num} % ${denom}`);
          let N = multQ * (num / denom);
          deg.fill(0);
          for (let k = 0; k < 17; k++) { deg[edges[a[k]][0]]++; deg[edges[a[k]][1]]++; }
          let t = 1;
          for (let v = 0; v < V; v++) {
            if (deg[v] === 4) t *= 2;
            else if (deg[v] === 6) t *= 5;
            else if (deg[v] !== 0 && deg[v] !== 2) throw Error("ns17 bad deg " + deg[v]);
          }
          supps += N; modes += N * t;
          reps.push({ m, N, t });
        }
      }
      shSet = null;
      log(`  [${stDef.name}] extracted ${reps.length} orbits (${supps} supps, ${modes} modes); running ${N_WORKERS} workers...`);

      const chunks = splitIntoChunks(reps, N_WORKERS).map(items => ({ items }));
      const results = await runWorkerPool("pure17_ns", chunks);
      for (let r of results) {
        totalM2_raw += r.sumM2_raw;
        for (let si = 0; si < evalState.length; si++) totalV_raw[si] += r.sumV_raw[si];
      }
      totalOrbs += reps.length; totalSupps += supps; totalModes += modes;
      log(`  [${stDef.name}] finished! (cumulative orbs=${totalOrbs})`);
    }

    // Multiply exact raw sums by r1_pure17_w2 (self) and r1_pure17_w1 (HC cross W) ONCE with directed ceiling!
    const totW2M2 = mul(r1_pure17_w2, totalM2_raw);
    const totPNs = totalV_raw.map(v => mul(r1_pure17_w2, v));
    const totWNs = totalV_raw.map(v => mul(r1_pure17_w1, v));
    return { orbs: totalOrbs, supps: totalSupps, modes: totalModes, totW2M2, totPNs, totWNs };
  }

  const nsResT = await processNs17ForQ(7, q7Strata);
  p17nOrbsT = nsResT.orbs; p17nSuppT = nsResT.supps; p17nModesT = nsResT.modes;
  sumW2M2_pT += nsResT.totW2M2;
  for (let si = 0; si < evalState.length; si++) {
    evalState[si].pNsT = nsResT.totPNs[si];
    evalState[si].wPureNsT = nsResT.totWNs[si];
  }

  const nsResS = await processNs17ForQ(1, q1Strata);
  p17nOrbsS = nsResS.orbs; p17nSuppS = nsResS.supps; p17nModesS = nsResS.modes;
  sumW2M2_pS += nsResS.totW2M2;
  for (let si = 0; si < evalState.length; si++) {
    evalState[si].pNsS = nsResS.totPNs[si];
    evalState[si].wPureNsS = nsResS.totWNs[si];
  }

  // ==================== 7. SUMMARY OF CENSUS & DIRECTED HG(V^(p)) + W^(p) ====================
  const pOrbs = p17sOrbsS + p17sOrbsT + p17nOrbsS + p17nOrbsT;
  const pSuppS = p17sSuppS + p17nSuppS;
  const pSuppT = p17sSuppT + p17nSuppT;
  const pModesS = p17sSuppS + p17nModesS;
  const pModesT = p17sSuppT + p17nModesT;

  console.log(`\n=== 1. EXACT FULL D17 CENSUS (${((Date.now() - t0) / 1000).toFixed(1)}s) ===`);
  for (let oc of [3, 5, 7, 9, 11, 13, 15]) {
    let c = censusByOc[oc];
    console.log(`  mixed17 oc=${String(oc).padStart(2)} (k=${c.kAdd}): baseOrbs=${String(c.baseOrbs).padStart(6)}, mixOrbs=${String(c.mixOrbs).padStart(7)}, suppS=${c.suppS}, suppT=${c.suppT}, modesS=${c.modesS}, modesT=${c.modesT}`);
  }
  console.log(`  MIXED17 TOTAL: orbs=${mixAcc.mixOrbs} (splitEligible=${mixAcc.splitEligible}, maxLabel=${mixAcc.maxLabel})`);
  console.log(`                 suppS(3x)=${mixAcc.suppS}, suppT(1x)=${mixAcc.suppT}, totalSupp=${mixAcc.suppS + mixAcc.suppT}`);
  console.log(`                 modesS(3x)=${mixAcc.modesS}, modesT(1x)=${mixAcc.modesT}, totalModes=${mixAcc.modesS + mixAcc.modesT}`);
  console.log(`                 M-strata mixed17 Single: ${JSON.stringify(mixAcc.byM_S)}, Triple: ${JSON.stringify(mixAcc.byM_T)}`);
  console.log(`  PURE17 SIMPLE: orbsS=${p17sOrbsS}, orbsT=${p17sOrbsT}, suppS(3x)=${p17sSuppS}, suppT(1x)=${p17sSuppT}`);
  console.log(`  PURE17 NS:     orbsS=${p17nOrbsS}, orbsT=${p17nOrbsT}, suppS(3x)=${p17nSuppS}, suppT(1x)=${p17nSuppT}, modesS(3x)=${p17nModesS}, modesT(1x)=${p17nModesT}`);
  console.log(`  PURE17 TOTAL:  orbs=${pOrbs}, suppS(3x)=${pSuppS}, suppT(1x)=${pSuppT}, totalSupp=${pSuppS + pSuppT}`);
  console.log(`                 modesS(3x)=${pModesS}, modesT(1x)=${pModesT}, totalModes=${pModesS + pModesT}`);
  console.log(`  FULL D17:      orbs=${mixAcc.mixOrbs + pOrbs}, totalSupp=${mixAcc.suppS + mixAcc.suppT + pSuppS + pSuppT}, totalModes=${mixAcc.modesS + mixAcc.modesT + pModesS + pModesT}`);

  console.log("\n=== 2. EXACT DIRECTED HG(V^(p)) BOUNDS & W_S^(p), W_T^(p) FOR D17 ===");
  let bestS = null, bestT = null;
  const hgTable = [];
  for (let st of evalState) {
    let s17_num = st.sn ** 17n, s17_den = st.sd ** 17n;
    const scale = sumQ => ce(st.an * s17_den * sumQ, st.ad * s17_num);

    let eM2_mS = scale(mixAcc.sumW2M2_mS), eM2_mT = scale(mixAcc.sumW2M2_mT);
    let eM2_pS = scale(sumW2M2_pS), eM2_pT = scale(sumW2M2_pT);
    let eMixGenS = scale(st.mGenS), eMixGenT = scale(st.mGenT);
    let eMixSpS = scale(st.mSpS), eMixSpT = scale(st.mSpT);
    let ePureSimS = scale(st.pSimpleS), ePureSimT = scale(st.pSimpleT);
    let ePureNsS = scale(st.pNsS), ePureNsT = scale(st.pNsT);
    let ePureS = scale(st.pSimpleS + st.pNsS);
    let ePureT = scale(st.pSimpleT + st.pNsT);
    let eD17S = scale(st.pSimpleS + st.pNsS + st.mSpS);
    let eD17T = scale(st.pSimpleT + st.pNsT + st.mSpT);

    let W_pure_S = st.wPureSimS + st.wPureNsS;
    let W_pure_T = st.wPureSimT + st.wPureNsT;
    let W_mix_S = st.wMixS;
    let W_mix_T = st.wMixT;
    let W_D17_S = W_pure_S + W_mix_S;
    let W_D17_T = W_pure_T + W_mix_T;

    let res = {
      pStr: st.pStr, sStr: st.sStr, aStr: st.aStr, src: st.src,
      eM2_mS, eM2_mT, eM2_pS, eM2_pT,
      eMixGenS, eMixGenT, eMixSpS, eMixSpT,
      ePureSimS, ePureSimT, ePureNsS, ePureNsT, ePureS, ePureT,
      eD17S, eD17T,
      W_pureSim_S: st.wPureSimS, W_pureSim_T: st.wPureSimT,
      W_pureNs_S: st.wPureNsS, W_pureNs_T: st.wPureNsT,
      W_pure_S, W_pure_T, W_mix_S, W_mix_T, W_D17_S, W_D17_T,
    };
    hgTable.push(res);
    console.log(`  p=${st.pStr} (${st.src}, Np=${st.aStr}):`);
    console.log(`    pure17 total:    S=${fmtQ(ePureS)}, T=${fmtQ(ePureT)}, TOT=${fmtQ(ePureS + ePureT)}`);
    console.log(`    mixed17 + split: S=${fmtQ(eMixSpS)}, T=${fmtQ(eMixSpT)}, TOT=${fmtQ(eMixSpS + eMixSpT)}`);
    console.log(`    >>> UNIFIED D17: S=${fmtQ(eD17S)}, T=${fmtQ(eD17T)}, TOT=${fmtQ(eD17S + eD17T)}`);
    console.log(`    W_D17^(p):       W_S=${fmtQ(W_D17_S)} (pure=${fmtQ(W_pure_S)}, mix=${fmtQ(W_mix_S)}), W_T=${fmtQ(W_D17_T)} (pure=${fmtQ(W_pure_T)}, mix=${fmtQ(W_mix_T)})`);

    if (!bestS || eD17S < bestS.eD17S) bestS = res;
    if (!bestT || eD17T < bestT.eD17T) bestT = res;
  }

  const D17_S = bestS.eD17S;
  const D17_T = bestT.eD17T;
  const D17_TOT = D17_S + D17_T;

  // Export exact Q30 JSON to D:\yang-mills-wilson-audit\m153\d17_batch54_q30.json
  const outJsonPath = path.join(__dirname, "d17_batch54_q30.json");
  const exportObj = {
    scale: "10^30",
    runtimeSec: Number(((Date.now() - t0) / 1000).toFixed(1)),
    census: {
      censusByOc,
      mixOrbs: mixAcc.mixOrbs,
      mixSplitEligible: mixAcc.splitEligible,
      mixMaxLabel: mixAcc.maxLabel,
      mixSuppS: mixAcc.suppS,
      mixSuppT: mixAcc.suppT,
      mixModesS: mixAcc.modesS,
      mixModesT: mixAcc.modesT,
      mixByM_S: mixAcc.byM_S,
      mixByM_T: mixAcc.byM_T,
      pureSimOrbsS: p17sOrbsS,
      pureSimOrbsT: p17sOrbsT,
      pureSimSuppS: p17sSuppS,
      pureSimSuppT: p17sSuppT,
      pureNsOrbsS: p17nOrbsS,
      pureNsOrbsT: p17nOrbsT,
      pureNsSuppS: p17nSuppS,
      pureNsSuppT: p17nSuppT,
      pureNsModesS: p17nModesS,
      pureNsModesT: p17nModesT,
      pureOrbs: pOrbs,
      pureSuppS: pSuppS,
      pureSuppT: pSuppT,
      pureModesS: pModesS,
      pureModesT: pModesT,
      totalOrbs: mixAcc.mixOrbs + pOrbs,
      totalSupp: mixAcc.suppS + mixAcc.suppT + pSuppS + pSuppT,
      totalModes: mixAcc.modesS + mixAcc.modesT + pModesS + pModesT,
    },
    D17_S: String(D17_S),
    D17_T: String(D17_T),
    D17_TOT: String(D17_TOT),
    bestS_p: bestS.pStr,
    bestT_p: bestT.pStr,
    hgTable: hgTable.map(x => ({
      pStr: x.pStr, sStr: x.sStr, aStr: x.aStr, src: x.src,
      eM2_mS: String(x.eM2_mS), eM2_mT: String(x.eM2_mT),
      eM2_pS: String(x.eM2_pS), eM2_pT: String(x.eM2_pT),
      ePureSimS: String(x.ePureSimS), ePureSimT: String(x.ePureSimT),
      ePureNsS: String(x.ePureNsS), ePureNsT: String(x.ePureNsT),
      ePureS: String(x.ePureS), ePureT: String(x.ePureT),
      eMixGenS: String(x.eMixGenS), eMixGenT: String(x.eMixGenT),
      eMixSpS: String(x.eMixSpS), eMixSpT: String(x.eMixSpT),
      eD17S: String(x.eD17S), eD17T: String(x.eD17T),
      W_pureSim_S: String(x.W_pureSim_S), W_pureSim_T: String(x.W_pureSim_T),
      W_pureNs_S: String(x.W_pureNs_S), W_pureNs_T: String(x.W_pureNs_T),
      W_pure_S: String(x.W_pure_S), W_pure_T: String(x.W_pure_T),
      W_mix_S: String(x.W_mix_S), W_mix_T: String(x.W_mix_T),
      W_D17_S: String(x.W_D17_S), W_D17_T: String(x.W_D17_T),
    })),
  };
  fs.writeFileSync(outJsonPath, JSON.stringify(exportObj, null, 2));
  log(`Exported exact Q30 JSON to ${outJsonPath}`);
  log(`>>> UNIFIED E(D17, D17): S=${fmtQ(D17_S)} (p=${bestS.pStr}), T=${fmtQ(D17_T)} (p=${bestT.pStr}), TOT=${fmtQ(D17_TOT)}`);
  log(`Total runtime: ${((Date.now() - t0) / 1000).toFixed(1)}s`);
}

main().catch(err => { console.error(err); process.exit(1); });

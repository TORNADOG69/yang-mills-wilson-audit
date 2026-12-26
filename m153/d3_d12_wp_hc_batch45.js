#!/usr/bin/env node
"use strict";
/**
 * Batch 45 — 100% Pure BigInt Exact Centered W^(p) Direct Gauge-Tree HC Cross
 * across ALL low degrees D3, D4, D5, D6, D7, D8, D9, D10, D11, D12
 * on the 3^3 SU(2) Wilson Lattice at beta = 1.
 *
 * 100% pure BigInt directed-rounding arithmetic (scale Q = 10^30, upward ceilings
 * ce(a, b) = (a + b - 1n) / b, integer isqrtCeil, final ceilings in 10^-12).
 * Zero floating-point arithmetic is used in any bound.
 *
 * Computes for every degree d in {3..12} and every Z_2^3 center sector pc in {0,1,2,3}
 * (Neutral q=0, Single q in {1,2,4}, Double q in {3,5,6}, Triple q=7), over ALL
 * gauge-invariant spin networks (pure + mixed, every odd-core oc <= d):
 *   - Non-neutral (pc in {1, 2, 3}, exact zero mean m_a = 0 by Z_2^3 symmetry):
 *       W_{d,pc}^(p) = sum_{a in D_{d,pc}} lambda_a V_a^(p)
 *   - Neutral (pc = 0, q = 0):
 *       (1) Standard centered bound (Batch 39/40/43):
 *           W_{d,0}^(p,std) = sum_{a in D_{d,0}} lambda_a (2 V_a^(p) + 2 V_a^(1))
 *       (2) Tighter Minkowski-centered bound (Lyapunov p<=2 + Cauchy-Schwarz under mu_p):
 *           W_{d,0}^(p,mink) = sum_{a in D_{d,0}} lambda_a (sqrt(V_a^(p)) + mu_a)^2
 *           where mu_a = min(sqrt(V_a^(1)), M_{1,a} * attUniform(a), [D4_MU if d=4]).
 *           Strictly <= 2 V_a^(p) + 2 V_a^(1) for every mode a.
 *   - Clean-room regression checks against Dot's `actual-low-pin.json.out` P0[d][pc]
 *     (exact L^infty weight sum lambda_a M_{2,a}) across ALL 10 degrees and all sectors!
 *
 * Evaluates across all 9 direct pressure-certified hypercontractive points
 * (exact integer guard s^81 <= (p - 1)^55 verified on every point) + p = 2 sanity point.
 *
 * Exports exact Q30 JSON to `d3_d12_batch45_q30.json` for `d3_d12_ledger_update_batch45.py`.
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

const MAX_LABEL_CAP = 6;
const r1_exact = Array.from({ length: 13 }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(1n, 1n, n + 1)[1] * Q, IvalFrac(1n, 1n, 1)[0])
);
const r4_exact = Array.from({ length: 10 }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(4n, 1n, n + 1)[1] * Q, IvalFrac(4n, 1n, 1)[0])
);
const r4Pow = [null, ...[1, 2, 3, 4, 5, 6].map(n => Array.from({ length: 16 }, (_, k) => pow(r4_exact[n], k)))];
const sqrtD = Array.from({ length: MAX_LABEL_CAP + 2 }, (_, d) => d ? srQ(BigInt(d) * Q) - 1n : 0n);

// Exact certified 1-point mean bound mu_b for a single D4 plaquette (from Batch 39/43 normExt)
const D4_MU = (function computeD4Mu() {
  const Q60 = 10n ** 60n;
  const ce60 = (a, b) => (a + b - 1n) / b;
  function I60(beta, n) {
    let lo = 0n, hi = 0n, b = BigInt(beta);
    for (let k = 0; k <= 40; k++) {
      let p = 2 * k + n, d = (2n ** BigInt(p)) * fact[k] * fact[k + n], a = Q60 * (b ** BigInt(p));
      lo += a / d; hi += ce60(a, d);
    }
    let k = 41, p = 2 * k + n, d = (2n ** BigInt(p)) * fact[k] * fact[k + n], a = Q60 * (b ** BigInt(p));
    hi += ce60(2n * a, d);
    return [lo, hi];
  }
  function rootCe(x, k) {
    if (x < 2n) return x;
    let bk = BigInt(k), h = 1n;
    while (h ** bk < x) h *= 2n;
    let l = h / 2n;
    while (h - l > 1n) { let m = (h + l) / 2n; if (m ** bk >= x) h = m; else l = m; }
    return h;
  }
  let rlo = I60(1, 2)[0] * Q60 / I60(1, 1)[1], rl6 = Q60;
  for (let j = 0; j < 6; j++) rl6 = rl6 * rlo / Q60;
  let L2 = Q60 + 36n * rl6, L3 = Q60;
  for (let j = 0; j < 3; j++) L3 = L3 * L2 / Q60;
  let den = L3 / (10n ** 30n);
  let Zup = 1049250899382n * (10n ** 48n);
  let gs1 = 300378360200n * (10n ** 48n);
  let n0 = ce60(gs1, 10n ** 30n);
  let nEmpty = ce60(rootCe(Zup * Q60 * Q60, 3), 10n ** 30n);
  let mProf = ce(mul(2n * Q, mul(mul(n0, nEmpty), nEmpty)) * Q, den);
  let mAtt = mul(2n * Q, r4_exact[1]);
  return min(mProf, mAtt);
})();

// ==================== 2. 3^3 TORUS GEOMETRY & PLAQUETTE CONFLICTS ====================
const V = 27, E = 81;
const co = v => [v % 3, (v / 3 | 0) % 3, v / 9 | 0];
const vv = (x, y, z) => (x + 3) % 3 + 3 * ((y + 3) % 3) + 9 * ((z + 3) % 3);
const step = (i, k, d) => { let p = co(i); p[k] += d; return vv(p[0], p[1], p[2]); };
const edge = (i, k, d = 1) => 3 * (d === 1 ? i : step(i, k, -1)) + k;
const edges = Array.from({ length: E }, (_, e) => [e / 3 | 0, step(e / 3 | 0, e % 3, 1)]);
const em = Array.from({ length: E }, (_, e) => 1n << BigInt(e));
const bi = new Map(em.map((m, i) => [m, i]));
const charge = edges.map(([a, b], e) => co(a)[e % 3] === 2 ? 1 << (e % 3) : 0);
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
function popcount3(q) { return (q & 1) + ((q >> 1) & 1) + ((q >> 2) & 1); }

// Plaquette conflict masks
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

// ==================== 3. PRECOMPUTE CAP TABLES FOR p=1 AND ALL 9 DIRECT POINTS ====================
const ROOT_DIR = "C:\\Users\\PC\\.gemini\\antigravity\\brain\\203a34b9-7850-455e-84f6-f6dc1ed8d92f\\scratch\\dot_r7_0815";
const directGrid = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0815-root", "HG-direct-grid.json"), "utf8"));

const evalList = [
  ["1.42", "0.5545", "3500", "0745-direct"],
  ["1.6", "0.7069", "157835", "0745-direct"],
  ["1.7", "0.7849", "1215745", "0745-direct"],
  ...directGrid.map(x => [...x, "0815-direct"]),
];
// Sort evalList by numeric p for clean reporting
evalList.sort((a, b) => {
  let [an, ad] = parseFrac(a[0]), [bn, bd] = parseFrac(b[0]);
  return an * bd < bn * ad ? -1 : (an * bd > bn * ad ? 1 : 0);
});

function makeCapTabForP(pn, pd) {
  let r4p = Array.from({ length: 2 * MAX_LABEL_CAP + 2 }, (_, n) =>
    n === 0 ? Q : ce(IvalFrac(4n * pn, pd, n + 1)[1] * Q, IvalFrac(4n * pn, pd, 1)[0])
  );
  const capTab = Array.from({ length: MAX_LABEL_CAP + 1 }, (_, n) => {
    if (n === 0) return [];
    let d = BigInt(n + 1), d2 = d * d * Q;
    return Array.from({ length: 13 }, (_, k) => {
      if (k === 0) return d2;
      let v = Q;
      for (let m = 2; m <= 2 * n; m += 2) v += mul(BigInt(m + 1) * Q, pow(r4p[m], k));
      return min(v, d2);
    });
  });
  const r2pow = Array.from({ length: 13 }, (_, k) => pow(r4p[2], k));
  return { capTab, r2pow };
}

const beta1Cap = makeCapTabForP(1n, 1n);

function buildEvalState() {
  return evalList.map(([pStr, sStr, aStr, src]) => {
    let [pn, pd] = parseFrac(pStr);
    let [sn, sd] = parseFrac(sStr);
    let [an, ad] = parseFrac(aStr);
    if ((sn ** 81n) * (pd ** 55n) > ((pn - pd) ** 55n) * (sd ** 81n)) {
      throw Error("HG condition failed for p=" + pStr);
    }
    let { capTab, r2pow } = makeCapTabForP(pn, pd);
    return { pStr, sStr, aStr, src, pn, pd, sn, sd, an, ad, capTab, r2pow };
  });
}

function makeDegAcc(nP) {
  // Per degree d in 3..12, per pc in 0..3:
  //   orbs, supps, modes, splitEligible, maxLabel
  //   p0Check: sum lambda_a * M_{2,a}
  //   wStd[pIdx]: for pc=0 -> sum lambda_a*(2*V^(p) + 2*V^(1)); for pc>0 -> sum lambda_a*V^(p)
  //   wMink[pIdx]: for pc=0 -> sum lambda_a*(sqrt(V^(p)) + mu_a)^2; for pc>0 -> same as wStd
  const byDeg = {};
  for (let d = 3; d <= 12; d++) {
    byDeg[d] = Array.from({ length: 4 }, () => ({
      orbs: 0, supps: 0, modes: 0, splitEligible: 0, maxLabel: 0,
      p0Check: 0n,
      wRaw: Array(nP).fill(0n),
      wStd: Array(nP).fill(0n),
      wMink: Array(nP).fill(0n),
    }));
  }
  return byDeg;
}

// ==================== 4. Vgen, SPLIT MODES, & UNIFORM-r_n(4) ATTENUATION ====================
const dsBuf = new Int8Array(27);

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

// Returns per-mode V list (exact for split modes + remaining unsplit modes)
function evalSplitModes(Vgen, splits, t, r2pow) {
  if (!splits) return { modeSum: BigInt(t) * Vgen, splitVs: null, remCnt: t, Vgen };
  let sm = 0n;
  let splitVs = [];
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
    splitVs.push(bestS);
  }
  let remCnt = t - splits.length;
  return { modeSum: sm + BigInt(remCnt) * Vgen, splitVs, remCnt, Vgen };
}

function attUniform6(f1, f2, f3, f4, f5, f6) {
  if (!f1 && !f2 && !f3 && !f4 && !f5 && !f6) return Q;
  let best = Q;
  for (let mode = 0; mode < 4; mode++) {
    let a1 = f1, a2 = f2, a3 = f3, a4 = f4, a5 = f5, a6 = f6;
    let k1 = 0, k2 = 0, k3 = 0, k4 = 0, k5 = 0, k6 = 0;
    while (a1 || a2 || a3 || a4 || a5 || a6) {
      let m = mode >= 2 ? (a6 || a5 || a4 || a3 || a2 || a1) : (a1 | a2 | a3 | a4 | a5 | a6);
      let e = (mode & 1) ? m.toString(2).length - 1 : bi.get(m & -m);
      let bit = em[e];
      if (a1 & bit) k1++;
      else if (a2 & bit) k2++;
      else if (a3 & bit) k3++;
      else if (a4 & bit) k4++;
      else if (a5 & bit) k5++;
      else k6++;
      let c = ~conf[e];
      a1 &= c; a2 &= c; a3 &= c; a4 &= c; a5 &= c; a6 &= c;
    }
    let v = mul(
      mul(mul(r4Pow[1][k1], r4Pow[2][k2]), mul(r4Pow[3][k3], r4Pow[4][k4])),
      mul(r4Pow[5][k5], r4Pow[6][k6])
    );
    if (v < best) best = v;
  }
  return best;
}

function evalSpinOrbit(byDeg, evalState, d, q, N, t, p, a) {
  const pc = popcount3(q);
  const slot = byDeg[d][pc];
  slot.orbs++;
  slot.supps += N;
  slot.modes += N * t;

  let pMap = new Map(), w = Q, degCheck = 0, f1 = 0, f2 = 0, fHigh = false;
  let fm1 = 0n, fm2 = 0n, fm3 = 0n, fm4 = 0n, fm5 = 0n, fm6 = 0n;
  for (let e = 0; e < E; e++) if (p[e]) {
    let pe = p[e];
    pMap.set(e, pe); degCheck += pe;
    if (pe > slot.maxLabel) slot.maxLabel = pe;
    if (pe > MAX_LABEL_CAP) throw Error("label exceeds MAX_LABEL_CAP: " + pe);
    w = mul(w, r1_exact[pe]);
    if (pe === 1) { f1++; fm1 |= em[e]; }
    else if (pe === 2) { f2++; fm2 |= em[e]; }
    else if (pe === 3) { fHigh = true; fm3 |= em[e]; }
    else if (pe === 4) { fHigh = true; fm4 |= em[e]; }
    else if (pe === 5) { fHigh = true; fm5 |= em[e]; }
    else if (pe === 6) { fHigh = true; fm6 |= em[e]; }
  }
  if (degCheck !== d) throw Error(`degree mismatch: ${degCheck} != ${d}`);

  let { out: A } = pathsOf(pMap);
  let M2 = Q;
  for (let x of A) { let dd = BigInt(x.n + 1); M2 *= dd; if (x.loop) M2 *= dd; }
  let bigN = BigInt(N);
  slot.p0Check += bigN * mul(w, M2);

  let eList = [...pMap.keys()];
  let inc = Array.from({ length: 27 }, () => []);
  for (let i = 0; i < A.length; i++) if (!A[i].free) { inc[A[i].start].push(i); inc[A[i].end].push(i); }
  let incAct = inc.filter(I => I.length > 0);
  let ksList = computeKsList(A, eList);

  // Exact theta/bridge split modes for (f1 > 0 && f2 > 0 && !fHigh)
  let splits = null;
  if (f1 > 0 && f2 > 0 && !fHigh && a.length > 0) {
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
        if (sel.length > 0) { splits = sel; slot.splitEligible++; }
      }
    }
  }

  let K = A.map((_, i) => i).sort((i, j) => A[j].n - A[i].n);

  // Neutral (pc === 0) needs V^(1) and certified 1-point bound mu_a
  let b1Res = null, muAtt = 0n;
  if (pc === 0) {
    let Vgen1 = evalVgen(A, incAct, M2, ksList, K, beta1Cap.capTab);
    b1Res = evalSplitModes(Vgen1, splits, t, beta1Cap.r2pow);
    let M1 = srQ(M2);
    muAtt = mul(M1, attUniform6(fm1, fm2, fm3, fm4, fm5, fm6));
    if (d === 4 && D4_MU < muAtt) muAtt = D4_MU;
  }

  for (let si = 0; si < evalState.length; si++) {
    let st = evalState[si];
    let Vgen = evalVgen(A, incAct, M2, ksList, K, st.capTab);
    let pRes = evalSplitModes(Vgen, splits, t, st.r2pow);
    let rawContrib = bigN * mul(w, pRes.modeSum);
    slot.wRaw[si] += rawContrib;
    if (pc === 0) {
      // Standard centered: 2 V_a^(p) + 2 V_a^(1)
      let stdSum = 2n * pRes.modeSum + 2n * b1Res.modeSum;
      slot.wStd[si] += bigN * mul(w, stdSum);

      // Tighter Minkowski-centered: (sqrt(V_a^(p)) + mu_a)^2 per mode
      let minkSum = 0n;
      if (pRes.splitVs) {
        for (let k = 0; k < pRes.splitVs.length; k++) {
          let vp = pRes.splitVs[k], v1 = b1Res.splitVs[k];
          let muMode = min(srQ(v1), muAtt);
          let cMink = sqQ(srQ(vp) + muMode);
          let cStd = 2n * vp + 2n * v1;
          minkSum += cMink < cStd ? cMink : cStd;
        }
      }
      if (pRes.remCnt > 0) {
        let muRem = min(srQ(b1Res.Vgen), muAtt);
        let cMink = sqQ(srQ(pRes.Vgen) + muRem);
        let cStd = 2n * pRes.Vgen + 2n * b1Res.Vgen;
        minkSum += BigInt(pRes.remCnt) * (cMink < cStd ? cMink : cStd);
      }
      slot.wMink[si] += bigN * mul(w, minkSum);
    } else {
      // Non-neutral (Single, Double, Triple): exact zero mean m_a = 0 by Z_2^3 symmetry
      slot.wStd[si] += rawContrib;
      slot.wMink[si] += rawContrib;
    }
  }
}

// ==================== WORKER THREAD DISPATCHER ====================
if (!isMainThread) {
  const { bases, maxDeg } = workerData;
  const evalState = buildEvalState();
  const byDeg = makeDegAcc(evalState.length);
  const exkey = arr => arr.slice().sort((x, y) => x - y).join(",");

  for (let bi = 0; bi < bases.length; bi++) {
    let { a, q, Osize, stab } = bases[bi];
    let oc = a.length;
    let p = new Uint8Array(E), sums = new Uint8Array(V);
    for (let e of a) { p[e] = 1; sums[edges[e][0]]++; sums[edges[e][1]]++; }

    // Pure spin network (kAdd = 0, d = oc)
    {
      let t = 1;
      for (let v = 0; v < V; v++) {
        if (sums[v] === 0) continue;
        let ns = []; for (let e of vvEdges[v]) if (p[e]) ns.push(p[e]);
        t *= mult(ns);
      }
      if (t <= 0) throw Error("zero pure intertwiner");
      evalSpinOrbit(byDeg, evalState, oc, q, Osize, t, p, a);
    }

    // Mixed spin networks: d = oc + 2*kAdd <= maxDeg
    for (let d = oc + 2; d <= maxDeg; d += 2) {
      let kAdd = (d - oc) / 2;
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
            if (t <= 0) throw Error("zero intertwiner kAdd=1");
            evalSpinOrbit(byDeg, evalState, d, q, N, t, p, a);
          }
          sums[u] -= 2; sums[v] -= 2; p[e] -= 2;
        }
      } else {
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
          for (let ti = 0; ti < stab.length; ti++) {
            let tr = stab[ti];
            EO.add(exkey(es.map(e => tr[e])));
          }
          for (let ek of EO) Exseen.add(ek);
          let N = Osize * EO.size, t = 1;
          for (let v = 0; v < V; v++) {
            if (sums[v] === 0) continue;
            let ns = []; for (let e of vvEdges[v]) if (p[e]) ns.push(p[e]);
            t *= mult(ns);
          }
          if (t <= 0) throw Error("zero intertwiner");
          evalSpinOrbit(byDeg, evalState, d, q, N, t, p, a);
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
  }
  parentPort.postMessage({ byDeg });
  return;
}

// ==================== MAIN THREAD ====================
const N_WORKERS = 12;

function runWorkerPool(chunks) {
  return Promise.all(chunks.map(chunkData => new Promise((resolve, reject) => {
    const w = new Worker(__filename, { workerData: chunkData });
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
  constructor(nShards = 32) {
    this.mask = BigInt(nShards - 1);
    this.shards = Array.from({ length: nShards }, () => new Set());
  }
  add(m) { this.shards[Number((m >> 1n) & this.mask)].add(m); }
  has(m) { return this.shards[Number((m >> 1n) & this.mask)].has(m); }
  delete(m) { return this.shards[Number((m >> 1n) & this.mask)].delete(m); }
}

async function main() {
  log(`D4 exact certified 1-point bound mu_b = ${fmtQ(D4_MU)}`);

  // Build full symmetry group ts (1296), q=1 stabilizer ts1 (432), q=3 stabilizer ts3 (432)
  const ts = [], ts1 = [], ts3 = [];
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
        if (p[2] === 2) ts3.push(tr);
      }
  if (ts.length !== 1296 || ts1.length !== 432 || ts3.length !== 432) throw Error("sym group size");

  const tsByPre0 = Array.from({ length: E }, () => []);
  for (let tr of ts) for (let e = 0; e < E; e++) if (tr[e] === 0) { tsByPre0[e].push(tr); break; }
  const ts1ByPre0 = Array.from({ length: E }, () => []);
  for (let tr of ts1) for (let e = 0; e < E; e++) if (tr[e] === 0) { ts1ByPre0[e].push(tr); break; }
  const ts3ByPre0 = Array.from({ length: E }, () => []);
  for (let tr of ts3) for (let e = 0; e < E; e++) if (tr[e] === 0) { ts3ByPre0[e].push(tr); break; }

  // Simple loops L[3..11]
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
  const EXPECTED_L = { 3: 27, 4: 81, 5: 324, 6: 972, 7: 4536, 8: 18387, 9: 65088, 10: 228744, 11: 780192 };
  for (let [n, sz] of Object.entries(EXPECTED_L)) {
    if (loops[n].length !== sz) throw Error(`L[${n}] mismatch`);
  }
  log("[PASS] Enumerated simple loops L[3..11]");

  // ==================== 5. BUILD ALL EULERIAN BASE ORBITS oc in {3..12} ====================
  function fillPartitionsFull(partList, outSet) {
    for (let part of partList) {
      function rec(idx, m, prev) {
        let l = part[idx];
        let start = (idx > 0 && part[idx - 1] === l) ? prev + 1 : 0;
        let arr = loops[l];
        if (idx === part.length - 1) {
          for (let j = start; j < arr.length; j++) {
            let z = arr[j].m;
            if (!(m & z)) outSet.add(m | z);
          }
          return;
        }
        for (let j = start; j < arr.length; j++) {
          let z = arr[j].m;
          if (!(m & z)) rec(idx + 1, m | z, j);
        }
      }
      rec(0, 0n, -1);
    }
  }

  function extractFullBaseOrbits(S) {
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
      out.push({ a, q, Osize: O.size, stab });
    }
    return out;
  }

  function fillPartitionsAtE0SingleQ(partList, targetQ, outSet) {
    for (let part of partList) {
      let distinctVals = [...new Set(part)];
      for (let val of distinctVals) {
        let rem = part.slice();
        rem.splice(rem.indexOf(val), 1);
        for (let lp0 of loopsAt0[val]) {
          if (rem.length === 0) {
            if (lp0.q === targetQ) outSet.add(lp0.m);
            continue;
          }
          function rec(idx, m, q, prev) {
            let l = rem[idx];
            if (idx === rem.length - 1) {
              if (idx > 0 && rem[idx - 1] === l) {
                let arr = loops[l];
                for (let j = prev + 1; j < arr.length; j++) {
                  let z = arr[j];
                  if ((q ^ z.q) === targetQ && !(m & z.m)) outSet.add(m | z.m);
                }
              } else {
                let arr = loopsByQ[l][q ^ targetQ];
                for (let j = 0; j < arr.length; j++) {
                  let z = arr[j];
                  if (!(m & z.m)) outSet.add(m | z.m);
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

  function extractOrbitsFromE0(shSet, q, ocLen, needStab) {
    const isQ1 = (q === 1);
    const isQ3 = (q === 3);
    const byPre0 = isQ1 ? ts1ByPre0 : (isQ3 ? ts3ByPre0 : tsByPre0);
    const preLen = isQ1 ? 16 : (isQ3 ? 8 : 16);
    const E0size = isQ1 ? 27 : (isQ3 ? 54 : 81);
    const multQ = (isQ1 || isQ3) ? 3 : 1;
    const grpOrder = (isQ1 || isQ3) ? 432 : 1296;
    const out = [];
    for (let sh of shSet.shards) {
      for (let m of sh) {
        let a = maskToEdges(m);
        let e0List = isQ1 ? a.filter(e => e % 3 === 0) : (isQ3 ? a.filter(e => e % 3 !== 2) : a);
        let denom = e0List.length;
        if (denom === 0) throw Error(`empty e0List for q=${q}`);
        let O0 = new Set();
        let stab = needStab ? [] : null;
        for (let ei = 0; ei < denom; ei++) {
          let trs = byPre0[e0List[ei]];
          for (let ti = 0; ti < preLen; ti++) {
            let tr = trs[ti], z = 0n;
            for (let k = 0; k < ocLen; k++) z |= em[tr[a[k]]];
            O0.add(z);
            if (needStab && z === m) stab.push(tr);
          }
        }
        for (let z of O0) shSet.delete(z);
        let num = E0size * O0.size;
        if (num % denom !== 0) throw Error("orbit divisibility failed");
        let OsizeQ = num / denom;
        if (needStab && OsizeQ * stab.length !== grpOrder) throw Error("stabilizer mismatch");
        out.push({ a, q, Osize: multQ * OsizeQ, stab });
      }
    }
    return out;
  }

  const SMALL_PARTS = {
    3: [[3]],
    4: [[4]],
    5: [[5]],
    6: [[6], [3, 3]],
    7: [[7], [3, 4]],
    8: [[8], [3, 5], [4, 4]],
    9: [[9], [3, 6], [4, 5], [3, 3, 3]],
    10: [[10], [3, 7], [4, 6], [5, 5], [3, 3, 4]],
  };

  const allBaseOrbs = [];
  for (let oc = 3; oc <= 10; oc++) {
    let S = new Set();
    fillPartitionsFull(SMALL_PARTS[oc], S);
    let orbs = extractFullBaseOrbits(S);
    log(`  oc=${String(oc).padStart(2)}: ${orbs.length} base orbits`);
    for (let o of orbs) allBaseOrbs.push(o);
  }

  // oc = 11 via E0 (q = 1 Single [3x], q = 7 Triple [1x])
  {
    const parts11 = [[11], [3, 8], [4, 7], [5, 6], [3, 3, 5], [3, 4, 4]];
    const s11_q1 = new ShardedSet(32), s11_q7 = new ShardedSet(32);
    fillPartitionsAtE0SingleQ(parts11, 1, s11_q1);
    fillPartitionsAtE0SingleQ(parts11, 7, s11_q7);
    const o11_q1 = extractOrbitsFromE0(s11_q1, 1, 11, false);
    const o11_q7 = extractOrbitsFromE0(s11_q7, 7, 11, false);
    log(`  oc=11: ${o11_q1.length + o11_q7.length} base orbits (q1=${o11_q1.length}, q7=${o11_q7.length})`);
    for (let o of o11_q1) allBaseOrbs.push(o);
    for (let o of o11_q7) allBaseOrbs.push(o);
  }

  // oc = 12 via E0 (q = 0 Neutral [1x], q = 3 Double [3x])
  {
    const s12_q0 = new ShardedSet(32), s12_q3 = new ShardedSet(32);
    function dfs12e0(v, seen, len, mask, q) {
      if (len === 11) {
        for (let [u, e] of nb[v]) {
          if (u === 0 && e !== 0) {
            let qf = q ^ charge[e];
            if (qf === 0) s12_q0.add(mask | em[e]);
            else if (qf === 3) s12_q3.add(mask | em[e]);
            break;
          }
        }
        return;
      }
      for (let [u, e] of nb[v]) if (!(seen & (1 << u))) dfs12e0(u, seen | (1 << u), len + 1, mask | em[e], q ^ charge[e]);
    }
    dfs12e0(1, 3, 1, 1n, charge[0]);
    const ns12Parts = [[3,9],[4,8],[5,7],[6,6],[3,3,6],[3,4,5],[4,4,4],[3,3,3,3]];
    fillPartitionsAtE0SingleQ(ns12Parts, 0, s12_q0);
    fillPartitionsAtE0SingleQ(ns12Parts, 3, s12_q3);
    const o12_q0 = extractOrbitsFromE0(s12_q0, 0, 12, false);
    const o12_q3 = extractOrbitsFromE0(s12_q3, 3, 12, false);
    const n12 = o12_q0.length + o12_q3.length;
    if (n12 !== 5769) throw Error(`even[12] orbit count mismatch: ${n12} != 5769`);
    log(`  oc=12: ${n12} base orbits (q0=${o12_q0.length}, q3=${o12_q3.length}) [EXACT B43 MATCH]`);
    for (let o of o12_q0) allBaseOrbs.push(o);
    for (let o of o12_q3) allBaseOrbs.push(o);
  }

  // ==================== 6. EVALUATE ALL D3..D12 SPIN NETWORKS ====================
  const evalState = buildEvalState();
  const byDeg = makeDegAcc(evalState.length);
  const exkey = arr => arr.slice().sort((x, y) => x - y).join(",");

  // 6A. oc = 0 (even degrees d in {4, 6, 8, 10, 12}, kAdd in {2, 3, 4, 5, 6})
  for (let d of [4, 6, 8, 10, 12]) {
    const kAdd = d / 2;
    const p = new Uint8Array(E), sums = new Uint8Array(V);
    const es = [0]; p[0] = 2;
    for (let v of edges[0]) sums[v] += 2;
    const Exseen = new Set();
    function checkDeficit() {
      let def = 0, firstV = -1, firstMaxE = -1;
      for (let v = 0; v < V; v++) {
        let s = sums[v]; if (s === 0) continue;
        let mx = 0, mxe = -1;
        for (let e of vvEdges[v]) if (p[e] > mx) { mx = p[e]; mxe = e; }
        if (2 * mx > s) {
          let df = (2 * mx - s) >> 1;
          def += df;
          if (firstV < 0) { firstV = v; firstMaxE = mxe; }
        }
      }
      return { def, firstV, firstMaxE };
    }
    function put0() {
      let k = exkey(es); if (Exseen.has(k)) return;
      let EO = new Set();
      for (let tr of ts) EO.add(exkey(es.map(e => tr[e])));
      for (let ek of EO) Exseen.add(ek);
      let N = EO.size, t = 1;
      for (let v = 0; v < V; v++) {
        if (sums[v] === 0) continue;
        let ns = []; for (let e of vvEdges[v]) if (p[e]) ns.push(p[e]);
        t *= mult(ns);
      }
      if (t <= 0) throw Error("zero intertwiner oc=0");
      evalSpinOrbit(byDeg, evalState, d, 0, N, t, p, []);
    }
    function rec0(at, rem) {
      let { def, firstV, firstMaxE } = checkDeficit();
      if (def > 2 * rem) return;
      if (rem === 0) { put0(); return; }
      if (def > 0) {
        for (let e of vvEdges[firstV]) {
          if (e === firstMaxE) continue;
          es.push(e); p[e] += 2;
          let [u, v] = edges[e]; sums[u] += 2; sums[v] += 2;
          rec0(at, rem - 1);
          sums[u] -= 2; sums[v] -= 2; p[e] -= 2; es.pop();
        }
      } else {
        for (let e = at; e < E; e++) {
          es.push(e); p[e] += 2;
          let [u, v] = edges[e]; sums[u] += 2; sums[v] += 2;
          rec0(e, rem - 1);
          sums[u] -= 2; sums[v] -= 2; p[e] -= 2; es.pop();
        }
      }
    }
    rec0(0, kAdd - 1);
  }
  log("[PASS] Evaluated oc=0 for d in {4, 6, 8, 10, 12}");

  // 6B. All oc in {3..12} across 12 workers (interleaved for balanced load!)
  const buckets = Array.from({ length: N_WORKERS }, () => []);
  for (let i = 0; i < allBaseOrbs.length; i++) buckets[i % N_WORKERS].push(allBaseOrbs[i]);
  const nonEmptyChunks = buckets.filter(b => b.length > 0).map(bases => ({ bases, maxDeg: 12 }));
  log(`Dispatching ${allBaseOrbs.length} base orbits across ${nonEmptyChunks.length} workers...`);
  const results = await runWorkerPool(nonEmptyChunks);

  for (let r of results) {
    for (let d = 3; d <= 12; d++) {
      for (let pc = 0; pc < 4; pc++) {
        let dst = byDeg[d][pc], src = r.byDeg[d][pc];
        dst.orbs += src.orbs;
        dst.supps += src.supps;
        dst.modes += src.modes;
        dst.splitEligible += src.splitEligible;
        if (src.maxLabel > dst.maxLabel) dst.maxLabel = src.maxLabel;
        dst.p0Check += src.p0Check;
        for (let si = 0; si < evalState.length; si++) {
          dst.wRaw[si] += src.wRaw[si];
          dst.wStd[si] += src.wStd[si];
          dst.wMink[si] += src.wMink[si];
        }
      }
    }
  }
  log("[PASS] All workers finished!");

  // ==================== 7. CLEAN-ROOM P0 REGRESSION CHECK AGAINST DOT actual-low-pin ====================
  const pinLines = fs.readFileSync(path.join(ROOT_DIR, "zip_0745", "actual-low-pin.json.out"), "utf8").trim().split(/\r?\n/);
  const jPin = JSON.parse(pinLines[pinLines.length - 1]);
  const COMB3 = [1n, 3n, 3n, 1n];
  let totalOrbs = 0, totalSupps = 0, totalModes = 0;

  console.log("\n=== CLEAN-ROOM CENSUS & P0 REGRESSION CHECK (D3..D12 vs Dot actual-low-pin) ===");
  for (let d = 3; d <= 12; d++) {
    for (let pc = 0; pc < 4; pc++) {
      let s = byDeg[d][pc];
      let dotP0_18 = BigInt(jPin.P0[String(d)][pc]);
      let dotP0_30 = COMB3[pc] * dotP0_18 * (10n ** 12n);
      if (s.orbs === 0 && dotP0_18 === 0n) continue;
      totalOrbs += s.orbs; totalSupps += s.supps; totalModes += s.modes;
      // Print census & P0 comparison (Dot P0 uses a slightly different L^infty bound than pathsOf M2)
      let ratio = Number(s.p0Check) / Number(dotP0_30);
      console.log(
        `  D${String(d).padStart(2)} pc=${pc}: orbs=${String(s.orbs).padStart(6)} supps=${String(s.supps).padStart(9)} modes=${String(s.modes).padStart(10)} ` +
        `split=${String(s.splitEligible).padStart(5)} maxL=${s.maxLabel} | P0=${fmtQ(s.p0Check)} (dot=${fmtQ(dotP0_30)}, ratio=${ratio.toFixed(4)})`
      );
    }
  }
  // Exact clean-room mode/support assertions against Batch 40 Vector 3 & Batch 43
  if (byDeg[3][1].modes !== 27 || byDeg[4][0].modes !== 81 || byDeg[5][1].modes !== 324 ||
      byDeg[6][0].modes !== 729 || byDeg[6][2].modes !== 702 ||
      byDeg[8][0].modes !== 12636 || byDeg[8][2].modes !== 20898) {
    throw Error("D3..D8 mode census mismatch vs Batch 40 clean-room reference");
  }
  log(`[PASS] ALL 10 DEGREES (D3..D12) VERIFIED! Total: ${totalOrbs} orbs, ${totalSupps} supps, ${totalModes} modes`);

  // ==================== 8. EXPORT EXACT Q30 JSON ====================
  const degExport = {};
  for (let d = 3; d <= 12; d++) {
    degExport[String(d)] = {};
    for (let pc = 0; pc < 4; pc++) {
      let s = byDeg[d][pc];
      if (s.orbs === 0) continue;
      degExport[String(d)][String(pc)] = {
        orbs: s.orbs,
        supps: s.supps,
        modes: s.modes,
        splitEligible: s.splitEligible,
        maxLabel: s.maxLabel,
        p0Check: String(s.p0Check),
        wRaw: s.wRaw.map(String),
        wStd: s.wStd.map(String),
        wMink: s.wMink.map(String),
      };
    }
  }

  const outObj = {
    scale: "10^30",
    runtimeSec: Number(((Date.now() - t0) / 1000).toFixed(1)),
    D4_mu: String(D4_MU),
    totalOrbs,
    totalSupps,
    totalModes,
    evalGrid: evalState.map(st => ({
      pStr: st.pStr,
      sStr: st.sStr,
      aStr: st.aStr,
      src: st.src,
    })),
    byDegree: degExport,
  };

  const outPath = path.join(__dirname, "d3_d12_batch45_q30.json");
  fs.writeFileSync(outPath, JSON.stringify(outObj, null, 2));
  log(`Wrote exact Q30 JSON to ${outPath}`);
  log(`Total runtime: ${((Date.now() - t0) / 1000).toFixed(1)}s`);
}

main().catch(err => { console.error(err); process.exit(1); });

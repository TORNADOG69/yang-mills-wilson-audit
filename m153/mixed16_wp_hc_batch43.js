#!/usr/bin/env node
"use strict";
/**
 * Batch 43 — Exact Centered W_N^(p), W_D^(p) Direct Gauge-Tree HC Cross
 * (`mixed16 x (D>=17)_even` + `pure16_N x (D>=17)_even`) + Unified `D16_N x D4`
 * Direct Pairwise Uniform-r_n(4) Lower-Cross Tightening on the 3^3 SU(2) Wilson Lattice at beta = 1.
 *
 * 100% pure BigInt directed-rounding arithmetic (scale Q = 10^30, upward ceilings
 * ce(a, b) = (a + b - 1n) / b, integer isqrtCeil, final ceilings in 10^-12).
 * Zero floating-point arithmetic is used in any bound.
 *
 * Proof ingredients:
 *   1. Exact clean-room regression against Batch 34:
 *        - Simple loops L[3..11]
 *        - even[12] (5,769 base orbits / 6,631,956 supports)
 *        - even[14] (70,423 base orbits / 87,634,143 supports)
 *        - mixed16 census (985,406 orbits / 843,224 split-eligible / maxLabel = 5 /
 *          1,248,183,675 supports / 1,868,640,030 modes)
 *        - BIT-FOR-BIT replay of Batch 34 E_HG^(3/2)(mixed16) (eMixSpN, eMixSpD)
 *        - pure16_N census (34,810 simple + 167,260 nonsimple = 202,070 Neutral orbits /
 *          255,905,082 supports / 525,568,014 modes) and BIT-FOR-BIT replay of
 *          Batch 34 E_HG^(3/2)(pure16_N) (ePureSimN, ePureNsN).
 *   2. Exact centered p-tilted variance weights across all 9 direct pressure-certified
 *      hypercontractive points (s^81 <= (p - 1)^55 verified in exact integer arithmetic):
 *        - Neutral (q = 0): W_N^(p) = sum_{a in mixed16_0} lambda_a (2 V_a^(p) + 2 V_a^(1))
 *          (exact centered bound E_{mu_p}[(phi_a - m_a)^2] <= 2 V_a^(p) + 2 V_a^(1),
 *          audited 20/20 by Red Team in Batch 40), plus exact W_pure16_N^(p) for pure16_0.
 *        - Double (q in {3, 5, 6}, 3x): W_D^(p) = sum_{a in mixed16_D} lambda_a V_a^(p)
 *          (exact zero mean m_a = 0 by Z_2^3 center symmetry).
 *   3. Exact unified `D16_N x D4` direct pairwise uniform-r_n(4) local-smoothing cross
 *      (n = 1..5, with rigorous centered covariance |Cov(a,b)| <= |E[ab]| + mu_a * mu_b)
 *      combined with exact unified `greedyRowPsdSplit` over all 492,000+ Neutral orbits
 *      of `D16_N = pure16_N U mixed16_N` using the exact linear HG(V^(3/2)) orbit weights.
 *
 * Exports exact Q30 JSON to `mixed16_batch43_q30.json` for `mixed16_ledger_update_batch43.py`.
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
function sqQ(a) { return ce(a * a, Q); }
function psdQ(a, b) { return isqrtCeil(a * b); }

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

const MAX_LABEL_CAP = 8;
const r1_exact = Array.from({ length: 17 }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(1n, 1n, n + 1)[1] * Q, IvalFrac(1n, 1n, 1)[0])
);
const r4_exact = Array.from({ length: 14 }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(4n, 1n, n + 1)[1] * Q, IvalFrac(4n, 1n, 1)[0])
);
const r4Pow = [null, ...[1, 2, 3, 4, 5].map(n => Array.from({ length: 20 }, (_, k) => pow(r4_exact[n], k)))];
const r1_pure16_w1 = pow(r1_exact[1], 16);
const r1_pure16_w2 = pow(r1_pure16_w1, 2);
const r1_d4_w = pow(r1_exact[1], 4);
const sqrtD = Array.from({ length: MAX_LABEL_CAP + 2 }, (_, d) => d ? srQ(BigInt(d) * Q) - 1n : 0n);

// Exact certified 1-point mean bound mu_b for a single D4 plaquette (from Batch 39 normExt)
const D4_MU = (function computeD4Mu() {
  const Q60 = 10n ** 60n;
  const ce60 = (a, b) => (a + b - 1n) / b;
  const mul60 = (a, b) => ce60(a * b, Q60);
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

// Plaquette conflict masks + all 81 D4 plaquette masks
const conf = Array.from({ length: E }, (_, i) => em[i]);
const d4Masks = [];
for (let v = 0; v < V; v++) {
  for (let [a, b] of [[0, 1], [0, 2], [1, 2]]) {
    let e1 = edge(v, a, 1);
    let e2 = edge(step(v, a, 1), b, 1);
    let e3 = edge(step(v, b, 1), a, 1);
    let e4 = edge(v, b, 1);
    let m = em[e1] | em[e2] | em[e3] | em[e4];
    d4Masks.push(m);
    conf[e1] |= m; conf[e2] |= m; conf[e3] |= m; conf[e4] |= m;
  }
}
if (d4Masks.length !== 81) throw Error("d4Masks size");

const misCache = new Map();
function mis(m) {
  if (!m) return 0;
  let c = misCache.get(m);
  if (c !== undefined) return c;
  let b = m & -m, i = b.toString(2).length - 1;
  let k = Math.max(mis(m ^ b), 1 + mis(m & ~conf[i]));
  if (misCache.size < 2000000) misCache.set(m, k);
  return k;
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
const P32_IDX = evalList.findIndex(x => x[0] === "3/2");
if (P32_IDX < 0) throw Error("3/2 not found in evalList");

function makeCapTabForP(pn, pd) {
  let r4p = Array.from({ length: 2 * MAX_LABEL_CAP + 2 }, (_, n) =>
    n === 0 ? Q : ce(IvalFrac(4n * pn, pd, n + 1)[1] * Q, IvalFrac(4n * pn, pd, 1)[0])
  );
  const capTab = Array.from({ length: MAX_LABEL_CAP + 1 }, (_, n) => {
    if (n === 0) return [];
    let d = BigInt(n + 1), d2 = d * d * Q;
    return Array.from({ length: 17 }, (_, k) => {
      if (k === 0) return d2;
      let v = Q;
      for (let m = 2; m <= 2 * n; m += 2) v += mul(BigInt(m + 1) * Q, pow(r4p[m], k));
      return min(v, d2);
    });
  });
  const r2pow = Array.from({ length: 17 }, (_, k) => pow(r4p[2], k));
  return { capTab, r2pow };
}

const beta1Cap = makeCapTabForP(1n, 1n);
const D4_V1 = beta1Cap.capTab[1][1];
const D4_SRV1 = srQ(D4_V1);

function buildEvalState() {
  return evalList.map(([pStr, sStr, aStr, src]) => {
    let [pn, pd] = parseFrac(pStr);
    let [sn, sd] = parseFrac(sStr);
    let [an, ad] = parseFrac(aStr);
    if ((sn ** 81n) * (pd ** 55n) > ((pn - pd) ** 55n) * (sd ** 81n)) {
      throw Error("HG condition failed for p=" + pStr);
    }
    let { capTab, r2pow } = makeCapTabForP(pn, pd);
    return {
      pStr, sStr, aStr, src, pn, pd, sn, sd, an, ad, capTab, r2pow,
      wMixN: 0n, wMixD: 0n,
      wPureSimN: 0n, wPureNsN: 0n,
      eMixSpN_raw: 0n, eMixSpD_raw: 0n,
      ePureSimN_raw: 0n, ePureNsN_raw: 0n,
    };
  });
}

// ==================== 4. Vgen, SPLIT MODES, & PAIRWISE UNIFORM-r4(4) D4 CROSS ====================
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

function evalSplitSum(Vgen, splits, t, r2pow) {
  if (!splits) return { modeSum: BigInt(t) * Vgen, Vmax: Vgen };
  let sm = 0n, Vmax = 0n;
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
    if (bestS > Vmax) Vmax = bestS;
  }
  if (splits.length < t && Vgen > Vmax) Vmax = Vgen;
  return { modeSum: sm + BigInt(t - splits.length) * Vgen, Vmax };
}

function attUniform5(f1, f2, f3, f4, f5) {
  if (!f1 && !f2 && !f3 && !f4 && !f5) return Q;
  let best = Q;
  for (let mode = 0; mode < 4; mode++) {
    let a1 = f1, a2 = f2, a3 = f3, a4 = f4, a5 = f5;
    let k1 = 0, k2 = 0, k3 = 0, k4 = 0, k5 = 0;
    while (a1 || a2 || a3 || a4 || a5) {
      let m = mode >= 2 ? (a5 || a4 || a3 || a2 || a1) : (a1 | a2 | a3 | a4 | a5);
      let e = (mode & 1) ? m.toString(2).length - 1 : bi.get(m & -m);
      let bit = em[e];
      if (a1 & bit) k1++;
      else if (a2 & bit) k2++;
      else if (a3 & bit) k3++;
      else if (a4 & bit) k4++;
      else k5++;
      let c = ~conf[e];
      a1 &= c; a2 &= c; a3 &= c; a4 &= c; a5 &= c;
    }
    let v = mul(mul(r4Pow[1][k1], r4Pow[2][k2]), mul(mul(r4Pow[3][k3], r4Pow[4][k4]), r4Pow[5][k5]));
    if (v < best) best = v;
  }
  return best;
}

// Pairwise centered uniform-r_n(4) cross against all 81 D4 plaquettes (q = 0 only)
function evalD4Pairwise(N, t, w, aM1, aV1, fm1, fm2, fm3, fm4, fm5) {
  let aSrV1 = srQ(aV1);
  let aAll = fm1 | fm2 | fm3 | fm4 | fm5;
  let aMu = min(aSrV1, mul(aM1, attUniform5(fm1, fm2, fm3, fm4, fm5)));
  let muProd = mul(aMu, D4_MU);
  let vCs = srQ(mul(aV1, D4_V1));
  let aM2 = 2n * aM1; // aM1 * bM1 where bM1 = 2*Q (so aM1 * 2)
  let sum = 0n;
  for (let biIdx = 0; biIdx < 81; biIdx++) {
    let bm = d4Masks[biIdx];
    let invB = ~bm;
    let fa1 = fm1 & invB, fa2 = fm2 & invB, fa3 = fm3 & invB, fa4 = fm4 & invB, fa5 = fm5 & invB;
    let fb1 = bm & ~aAll;
    let raw = mul(aM2, attUniform5(fa1 | fb1, fa2, fa3, fa4, fa5));
    let vA = mul(mul(aM1, attUniform5(fa1, fa2, fa3, fa4, fa5)), D4_SRV1);
    if (vA < raw) raw = vA;
    if (fb1) {
      // Every subset of a single plaquette has MIS = 1 -> attUniform(fb1) = r4_exact[1]
      let vB = mul(2n * r4_exact[1], aSrV1);
      if (vB < raw) raw = vB;
    }
    let cov = raw + muProd;
    if (vCs < cov) cov = vCs;
    sum += mul(r1_d4_w, sqQ(cov));
  }
  return BigInt(N * t) * mul(w, sum);
}

// Evaluate one mixed16 orbit: W_N^(p) (centered), W_D^(p), B34 p=3/2 self check, and q=0 D4 cross
function evalMixed16Orbit(acc, evalState, q, N, t, p, a, d4Rows) {
  acc.mixOrbs++;
  let pMap = new Map(), w = Q, degCheck = 0, f1 = 0, f2 = 0, f3 = false, f4 = false;
  let fm1 = 0n, fm2 = 0n, fm3 = 0n, fm4 = 0n, fm5 = 0n;
  for (let e = 0; e < E; e++) if (p[e]) {
    let pe = p[e];
    pMap.set(e, pe); degCheck += pe;
    if (pe > acc.maxLabel) acc.maxLabel = pe;
    if (pe > MAX_LABEL_CAP) throw Error("label exceeds MAX_LABEL_CAP: " + pe);
    w = mul(w, r1_exact[pe]);
    if (pe === 1) { f1++; fm1 |= em[e]; }
    else if (pe === 2) { f2++; fm2 |= em[e]; }
    else if (pe === 3) { f3 = true; fm3 |= em[e]; }
    else if (pe === 4) { f4 = true; fm4 |= em[e]; }
    else if (pe === 5) { f4 = true; fm5 |= em[e]; }
    else throw Error("unexpected label > 5 for D4 attUniform5: " + pe);
  }
  if (degCheck !== 16) throw Error("degree != 16");
  let w2 = pow(w, 2);

  let { out: A } = pathsOf(pMap);
  let M2 = Q;
  for (let x of A) { let d = BigInt(x.n + 1); M2 *= d; if (x.loop) M2 *= d; }
  let eList = [...pMap.keys()];
  let inc = Array.from({ length: 27 }, () => []);
  for (let i = 0; i < A.length; i++) if (!A[i].free) { inc[A[i].start].push(i); inc[A[i].end].push(i); }
  let incAct = inc.filter(I => I.length > 0);
  let ksList = computeKsList(A, eList);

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

  if (q === 0) { acc.suppN += N; acc.modesN += N * t; }
  else { acc.suppD += N; acc.modesD += N * t; }

  let K = A.map((_, i) => i).sort((i, j) => A[j].n - A[i].n);
  let bigN = BigInt(N);

  // Only q = 0 needs V_a^(1) (for centered 2V^(p)+2V^(1) and D4 pairwise cross)
  let b1Res = null;
  if (q === 0) {
    let Vgen1 = evalVgen(A, incAct, M2, ksList, K, beta1Cap.capTab);
    b1Res = evalSplitSum(Vgen1, splits, t, beta1Cap.r2pow);
  }

  let rawSelf32 = 0n;
  for (let si = 0; si < evalState.length; si++) {
    let st = evalState[si];
    let Vgen = evalVgen(A, incAct, M2, ksList, K, st.capTab);
    let { modeSum } = evalSplitSum(Vgen, splits, t, st.r2pow);
    if (q === 0) {
      // Rigorous centered variance bound: E_{mu_p}[(phi_a - m_a)^2] <= 2 V_a^(p) + 2 V_a^(1)
      let centeredSum = 2n * modeSum + 2n * b1Res.modeSum;
      st.wMixN += bigN * mul(w, centeredSum);
      if (si === P32_IDX) {
        rawSelf32 = bigN * mul(w2, modeSum);
        st.eMixSpN_raw += rawSelf32;
      }
    } else {
      // Exact zero mean m_a = 0 by Z_2^3 center symmetry
      st.wMixD += bigN * mul(w, modeSum);
      if (si === P32_IDX) st.eMixSpD_raw += bigN * mul(w2, modeSum);
    }
  }

  if (q === 0) {
    let c4 = evalD4Pairwise(N, t, w, srQ(M2), b1Res.Vmax, fm1, fm2, fm3, fm4, fm5);
    acc.c4MixN += c4;
    d4Rows.push([rawSelf32, c4]);
  }
}

// ==================== WORKER THREAD DISPATCHER ====================
if (!isMainThread) {
  const { task } = workerData;
  if (task === "mixed16_oc") {
    const { oc, bases } = workerData;
    const kAdd = (16 - oc) / 2;
    const evalState = buildEvalState();
    const acc = {
      mixOrbs: 0, splitEligible: 0, maxLabel: 0,
      suppN: 0, suppD: 0, modesN: 0, modesD: 0,
      c4MixN: 0n,
    };
    const d4Rows = [];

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
            evalMixed16Orbit(acc, evalState, q, N, t, p, a, d4Rows);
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
                evalMixed16Orbit(acc, evalState, q, N, t, p, a, d4Rows);
              }
              sums[u2] -= 2; sums[v2] -= 2; p[e2] -= 2;
            }
          }
          sums[u1] -= 2; sums[v1] -= 2; p[e1] -= 2;
        }
      } else {
        throw Error("unexpected kAdd in worker: " + kAdd);
      }
    }
    parentPort.postMessage({
      acc,
      d4Rows,
      evalAccs: evalState.map(st => ({
        wMixN: st.wMixN, wMixD: st.wMixD,
        eMixSpN_raw: st.eMixSpN_raw, eMixSpD_raw: st.eMixSpD_raw,
      })),
    });
  } else if (task === "pure16_simple_N") {
    const { items } = workerData;
    const hist = new Float64Array(17);
    const d4Rows = [];
    let c4Sum = 0n;
    const cap32 = makeCapTabForP(3n, 2n).capTab[1];
    for (let i = 0; i < items.length; i++) {
      let { m, N } = items[i];
      let k = mis(m);
      hist[k] += N;
      let rawSelf32 = BigInt(N) * mul(r1_pure16_w2, cap32[k]);
      let c4 = evalD4Pairwise(N, 1, r1_pure16_w1, 2n * Q, beta1Cap.capTab[1][k], m, 0n, 0n, 0n, 0n);
      c4Sum += c4;
      d4Rows.push([rawSelf32, c4]);
    }
    parentPort.postMessage({ hist: Array.from(hist), c4Sum, d4Rows });
  } else if (task === "pure16_ns_N") {
    const { items } = workerData;
    const evalState = buildEvalState();
    const wPureNsN = evalState.map(() => 0n);
    let ePureNsN_raw = 0n;
    let c4Sum = 0n;
    const d4Rows = [];
    for (let idx = 0; idx < items.length; idx++) {
      let { m, N, t } = items[idx];
      let a = maskToEdges(m);
      let pMap = new Map();
      for (let k = 0; k < 16; k++) pMap.set(a[k], 1);
      let { out: A } = pathsOf(pMap);
      let M2 = Q;
      for (let x of A) { M2 *= 2n; if (x.loop) M2 *= 2n; }
      let nt = BigInt(N * t);
      let inc = Array.from({ length: 27 }, () => []);
      for (let i = 0; i < A.length; i++) if (!A[i].free) { inc[A[i].start].push(i); inc[A[i].end].push(i); }
      let incAct = inc.filter(I => I.length > 0);
      let ksList = computeKsList(A, a);
      let K = A.map((_, i) => i);
      let Vgen1 = evalVgen(A, incAct, M2, ksList, K, beta1Cap.capTab);
      let rawSelf32 = 0n;
      for (let si = 0; si < evalState.length; si++) {
        let VgenP = evalVgen(A, incAct, M2, ksList, K, evalState[si].capTab);
        wPureNsN[si] += nt * mul(r1_pure16_w1, 2n * VgenP + 2n * Vgen1);
        if (si === P32_IDX) {
          rawSelf32 = nt * mul(r1_pure16_w2, VgenP);
          ePureNsN_raw += rawSelf32;
        }
      }
      let c4 = evalD4Pairwise(N, t, r1_pure16_w1, srQ(M2), Vgen1, m, 0n, 0n, 0n, 0n);
      c4Sum += c4;
      d4Rows.push([rawSelf32, c4]);
    }
    parentPort.postMessage({ wPureNsN, ePureNsN_raw, c4Sum, d4Rows });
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

// Exact greedy row-partition PSD split using unscaled raw HG(3/2) weights (zero drift!)
function greedyRowPsdSplitRaw(d4Rows, scale32Fn, E4_N) {
  const n = d4Rows.length;
  const order = Array.from({ length: n }, (_, i) => i);
  order.sort((i, j) => {
    let ri = Number(d4Rows[i][1]) / Math.max(1, Number(d4Rows[i][0]));
    let rj = Number(d4Rows[j][1]) / Math.max(1, Number(d4Rows[j][0]));
    return ri - rj;
  });
  let remRaw = 0n;
  for (let i = 0; i < n; i++) remRaw += d4Rows[i][0];
  let wholePsd = psdQ(scale32Fn(remRaw), E4_N);
  let directSum = 0n;
  let best = wholePsd, bestK = 0;
  for (let k = 0; k < n; k++) {
    let row = d4Rows[order[k]];
    remRaw -= row[0];
    directSum += row[1];
    let cand = directSum + psdQ(scale32Fn(remRaw), E4_N);
    if (cand < best) { best = cand; bestK = k + 1; }
  }
  return { best, bestK, totalRows: n, rawDirect: directSum, wholePsd };
}

async function main() {
  log(`D4 exact certified 1-point bound mu_b = ${fmtQ(D4_MU)} (V1=${fmtQ(D4_V1)})`);

  // Build full symmetry group ts (1296) and q=3 stabilizer ts3 (432)
  const ts = [], ts3 = [];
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
        if (p[2] === 2) ts3.push(tr);
      }
  if (ts.length !== 1296 || ts3.length !== 432) throw Error("sym group size");

  const tsByPre0 = Array.from({ length: E }, () => []);
  for (let tr of ts) for (let e = 0; e < E; e++) if (tr[e] === 0) { tsByPre0[e].push(tr); break; }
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

  // ==================== 5. BUILD EVEN BASE ORBITS [4, 6, 8, 10, 12, 14] ====================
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
  const evenSets = {
    4: new Set(loops[4].map(x => x.m)),
    6: new Set(loops[6].map(x => x.m)),
    8: new Set(loops[8].map(x => x.m)),
    10: new Set(loops[10].map(x => x.m)),
  };
  addUnion2Set(evenSets[6], 3, 3);
  addUnion2Set(evenSets[8], 3, 5);
  addUnion2Set(evenSets[8], 4, 4);
  addUnion2Set(evenSets[10], 3, 7);
  addUnion2Set(evenSets[10], 4, 6);
  addUnion2Set(evenSets[10], 5, 5);
  for (let i = 0; i < loops[3].length; i++)
    for (let j = i + 1; j < loops[3].length; j++) if (!(loops[3][i].m & loops[3][j].m)) {
      let m2 = loops[3][i].m | loops[3][j].m;
      for (let lp4 of loops[4]) if (!(m2 & lp4.m)) evenSets[10].add(m2 | lp4.m);
    }

  function extractEvenBaseOrbits(S) {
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
      out.push({ m, a, q, Osize: O.size, stab });
    }
    return out;
  }
  const evenBaseOrbs = {
    4: extractEvenBaseOrbits(evenSets[4]),
    6: extractEvenBaseOrbits(evenSets[6]),
    8: extractEvenBaseOrbits(evenSets[8]),
    10: extractEvenBaseOrbits(evenSets[10]),
  };

  function extractOrbitsFromE0(shSet, q, ocLen, needStab) {
    const isQ3 = (q === 3);
    const byPre0 = isQ3 ? ts3ByPre0 : tsByPre0;
    const preLen = isQ3 ? 8 : 16;
    const E0size = isQ3 ? 54 : 81;
    const multQ = isQ3 ? 3 : 1;
    const grpOrder = isQ3 ? 432 : 1296;
    const out = [];
    for (let sh of shSet.shards) {
      for (let m of sh) {
        let a = maskToEdges(m);
        let e0List = isQ3 ? a.filter(e => e % 3 !== 2) : a;
        let denom = e0List.length;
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
        out.push({ m, a, q, Osize: multQ * OsizeQ, OsizeQ, stab });
      }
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

  // even[12]
  {
    const s12_q0 = new ShardedSet(16), s12_q3 = new ShardedSet(16);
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
    const s12O0 = extractOrbitsFromE0(s12_q0, 0, 12, true);
    const s12O3 = extractOrbitsFromE0(s12_q3, 3, 12, true);
    const ns12Parts = [[3,9],[4,8],[5,7],[6,6],[3,3,6],[3,4,5],[4,4,4],[3,3,3,3]];
    const ns12_q0 = new ShardedSet(16), ns12_q3 = new ShardedSet(16);
    fillPartitionsAtE0SingleQ(ns12Parts, 0, ns12_q0);
    fillPartitionsAtE0SingleQ(ns12Parts, 3, ns12_q3);
    const ns12O0 = extractOrbitsFromE0(ns12_q0, 0, 12, true);
    const ns12O3 = extractOrbitsFromE0(ns12_q3, 3, 12, true);
    evenBaseOrbs[12] = [...s12O0, ...ns12O0, ...s12O3, ...ns12O3];
    if (evenBaseOrbs[12].length !== 5769) throw Error("even[12] orbit count mismatch");
    log("[PASS] Verified even[12]: 5,769 base orbits");
  }

  // even[14]
  {
    const s14_q0 = new ShardedSet(16), s14_q3 = new ShardedSet(16);
    function dfs14e0(v, seen, len, mask, q) {
      if (len === 13) {
        for (let [u, e] of nb[v]) {
          if (u === 0 && e !== 0) {
            let qf = q ^ charge[e];
            if (qf === 0) s14_q0.add(mask | em[e]);
            else if (qf === 3) s14_q3.add(mask | em[e]);
            break;
          }
        }
        return;
      }
      for (let [u, e] of nb[v]) if (!(seen & (1 << u))) dfs14e0(u, seen | (1 << u), len + 1, mask | em[e], q ^ charge[e]);
    }
    dfs14e0(1, 3, 1, 1n, charge[0]);
    const s14O0 = extractOrbitsFromE0(s14_q0, 0, 14, true);
    const s14O3 = extractOrbitsFromE0(s14_q3, 3, 14, true);
    const ns14Parts = [
      [3,11],[4,10],[5,9],[6,8],[7,7],
      [3,3,8],[3,4,7],[3,5,6],[4,4,6],[4,5,5],
      [3,3,3,5],[3,3,4,4],
    ];
    const ns14_q0 = new ShardedSet(32), ns14_q3 = new ShardedSet(32);
    fillPartitionsAtE0SingleQ(ns14Parts, 0, ns14_q0);
    fillPartitionsAtE0SingleQ(ns14Parts, 3, ns14_q3);
    const ns14O0 = extractOrbitsFromE0(ns14_q0, 0, 14, true);
    const ns14O3 = extractOrbitsFromE0(ns14_q3, 3, 14, true);
    evenBaseOrbs[14] = [...s14O0, ...ns14O0, ...s14O3, ...ns14O3];
    if (evenBaseOrbs[14].length !== 70423) throw Error("even[14] orbit count mismatch");
    log("[PASS] Verified even[14]: 70,423 base orbits");
  }

  // ==================== 6. MIXED16 CENTERED W_N^(p), W_D^(p) + D4 CROSS ====================
  const evalState = buildEvalState();
  const mixAcc = {
    mixOrbs: 0, splitEligible: 0, maxLabel: 0,
    suppN: 0, suppD: 0, modesN: 0, modesD: 0,
    c4MixN: 0n,
  };
  const d4RowsMix = [];
  const exkey = arr => arr.slice().sort((x, y) => x - y).join(",");

  // 6A. oc = 0
  {
    const kAdd = 8;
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
          let d = (2 * mx - s) >> 1;
          def += d;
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
      evalMixed16Orbit(mixAcc, evalState, 0, N, t, p, [], d4RowsMix);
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
    log(`  Finished mixed16 oc= 0: mixOrbs=${mixAcc.mixOrbs}`);
  }

  // 6B. oc in {4, 6, 8, 10}
  for (let oc of [4, 6, 8, 10]) {
    const kAdd = (16 - oc) / 2;
    for (let base of evenBaseOrbs[oc]) {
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
        let N = Osize * EO.size, t = 1;
        for (let v = 0; v < V; v++) {
          if (sums[v] === 0) continue;
          let ns = []; for (let e of vvEdges[v]) if (p[e]) ns.push(p[e]);
          t *= mult(ns);
        }
        if (t <= 0) throw Error("zero intertwiner");
        evalMixed16Orbit(mixAcc, evalState, q, N, t, p, a, d4RowsMix);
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
    log(`  Finished mixed16 oc=${String(oc).padStart(2)}: cumOrbs=${mixAcc.mixOrbs}`);
  }

  // 6C. oc in {12, 14} in parallel across 12 workers
  for (let oc of [12, 14]) {
    const slimBases = evenBaseOrbs[oc].map(({ a, q, Osize, stab }) => ({ a, q, Osize, stab }));
    const chunks = splitIntoChunks(slimBases, N_WORKERS).map(bases => ({ oc, bases }));
    const results = await runWorkerPool("mixed16_oc", chunks);
    for (let r of results) {
      let la = r.acc;
      mixAcc.mixOrbs += la.mixOrbs;
      mixAcc.splitEligible += la.splitEligible;
      if (la.maxLabel > mixAcc.maxLabel) mixAcc.maxLabel = la.maxLabel;
      mixAcc.suppN += la.suppN; mixAcc.suppD += la.suppD;
      mixAcc.modesN += la.modesN; mixAcc.modesD += la.modesD;
      mixAcc.c4MixN += la.c4MixN;
      for (let row of r.d4Rows) d4RowsMix.push(row);
      for (let si = 0; si < evalState.length; si++) {
        evalState[si].wMixN += r.evalAccs[si].wMixN;
        evalState[si].wMixD += r.evalAccs[si].wMixD;
        evalState[si].eMixSpN_raw += r.evalAccs[si].eMixSpN_raw;
        evalState[si].eMixSpD_raw += r.evalAccs[si].eMixSpD_raw;
      }
    }
    evenBaseOrbs[oc] = null;
    log(`  Finished mixed16 oc=${oc} (${N_WORKERS} workers): cumOrbs=${mixAcc.mixOrbs}`);
  }

  // Exact Batch 34 mixed16 census & p=3/2 self regression assertions!
  if (mixAcc.mixOrbs !== 985406 || mixAcc.splitEligible !== 843224 || mixAcc.maxLabel !== 5 ||
      mixAcc.suppN !== 343714752 || mixAcc.suppD !== 904468923 ||
      mixAcc.modesN !== 507055302 || mixAcc.modesD !== 1361584728) {
    throw Error(`mixed16 census mismatch vs B34: ${JSON.stringify(mixAcc)}`);
  }
  const st32 = evalState[P32_IDX];
  const s16_num32 = st32.sn ** 16n, s16_den32 = st32.sd ** 16n;
  const scale32 = sumQ => ce(st32.an * s16_den32 * sumQ, st32.ad * s16_num32);
  const eMixSpN_check = scale32(st32.eMixSpN_raw);
  const eMixSpD_check = scale32(st32.eMixSpD_raw);
  if (eMixSpN_check !== 669678777081168773584076587n || eMixSpD_check !== 1467902946764669978072180902n) {
    throw Error(`mixed16 p=3/2 self mismatch vs B34: N=${eMixSpN_check}, D=${eMixSpD_check}`);
  }
  log(`[PASS] EXACT BIT-FOR-BIT Batch 34 mixed16 census & p=3/2 self match! (N=${fmtQ(eMixSpN_check)}, D=${fmtQ(eMixSpD_check)})`);

  // ==================== 7. PURE16 NEUTRAL (q = 0 ONLY!) W_pure16_N^(p) + D4 CROSS ====================
  log("Starting pure16_N (q = 0 ONLY) for exact centered W_pure16_N^(p) + unified D16_N x D4...");
  const d4RowsPure = [];
  let c4PureSimN = 0n, c4PureNsN = 0n;
  let p16sOrbsN = 0, p16sSuppN = 0, p16nOrbsN = 0, p16nSuppN = 0, p16nModesN = 0;

  // 7A. pure16_simple (q = 0 only)
  {
    let s16_q0 = new ShardedSet(32);
    function dfs16_q0(v, seen, len, mask, q) {
      if (len === 15) {
        for (let [u, e] of nb[v]) {
          if (u === 0 && e !== 0) {
            if ((q ^ charge[e]) === 0) s16_q0.add(mask | em[e]);
            break;
          }
        }
        return;
      }
      for (let [u, e] of nb[v]) if (!(seen & (1 << u))) dfs16_q0(u, seen | (1 << u), len + 1, mask | em[e], q ^ charge[e]);
    }
    dfs16_q0(1, 3, 1, 1n, charge[0]);

    const reps = [];
    for (let sh of s16_q0.shards) {
      for (let m of sh) {
        let a = maskToEdges(m);
        let O0 = new Set();
        for (let ei = 0; ei < 16; ei++) {
          let trs = tsByPre0[a[ei]];
          for (let ti = 0; ti < 16; ti++) {
            let tr = trs[ti], z = 0n;
            for (let k = 0; k < 16; k++) z |= em[tr[a[k]]];
            O0.add(z);
          }
        }
        for (let z of O0) s16_q0.delete(z);
        let num = 81 * O0.size;
        if (num % 16 !== 0) throw Error("simple16_N div fail");
        let N = num / 16;
        p16sSuppN += N;
        reps.push({ m, N });
      }
    }
    s16_q0 = null;
    p16sOrbsN = reps.length;
    if (p16sOrbsN !== 34810 || p16sSuppN !== 44672634) {
      throw Error(`pure16_simple_N mismatch: orbs=${p16sOrbsN}, supps=${p16sSuppN}`);
    }

    const res0 = await runWorkerPool("pure16_simple_N", splitIntoChunks(reps, N_WORKERS).map(items => ({ items })));
    const misHistN = new Float64Array(17);
    for (let r of res0) {
      for (let k = 0; k < 17; k++) misHistN[k] += r.hist[k];
      c4PureSimN += r.c4Sum;
      for (let row of r.d4Rows) d4RowsPure.push(row);
    }
    for (let si = 0; si < evalState.length; si++) {
      let st = evalState[si];
      let wSum = 0n, eSum = 0n;
      for (let k = 1; k < 17; k++) {
        if (misHistN[k] > 0) {
          let cnt = BigInt(misHistN[k]);
          wSum += cnt * mul(r1_pure16_w1, 2n * st.capTab[1][k] + 2n * beta1Cap.capTab[1][k]);
          if (si === P32_IDX) eSum += cnt * mul(r1_pure16_w2, st.capTab[1][k]);
        }
      }
      st.wPureSimN = wSum;
      if (si === P32_IDX) st.ePureSimN_raw = eSum;
    }
    const ePureSimN_check = scale32(st32.ePureSimN_raw);
    if (ePureSimN_check !== 20051918642825707554691411n) {
      throw Error(`pure16_simple_N p=3/2 mismatch: ${ePureSimN_check}`);
    }
    log(`[PASS] pure16_simple_N: 34,810 orbits, 44,672,634 supps, B34 p=3/2 EXACT match! c4Dir=${fmtQ(c4PureSimN)}`);
  }

  // 7B. pure16_nonsimple (q = 0 only)
  {
    const ns16PartsNo12_13 = [
      [5,11],[6,10],[7,9],[8,8],
      [3,3,10],[3,4,9],[3,5,8],[3,6,7],[4,4,8],[4,5,7],[4,6,6],[5,5,6],
      [3,3,3,7],[3,3,4,6],[3,3,5,5],[3,4,4,5],[4,4,4,4],
      [3,3,3,3,4],
    ];
    const c3_at0 = loopsAt0[3][0];
    const L3arr = loops[3], L4at0 = loopsAt0[4], L4arr = loops[4];
    let shSet = new ShardedSet(64);
    fillPartitionsAtE0SingleQ(ns16PartsNo12_13, 0, shSet);

    // [4, 12] streamed
    for (let start = 0; start < V; start++) {
      function dfs12(i, seen, len, firstV, mask, q) {
        if (len === 11) {
          for (let [j, e] of nb[i]) {
            if (j === start && firstV < i) {
              if ((q ^ charge[e]) === 0) {
                let m12 = mask | em[e];
                for (let c4 of L4at0) if (!(m12 & c4.m)) shSet.add(m12 | c4.m);
                if (m12 & 1n) for (let c4 of L4arr) if (!(m12 & c4.m)) shSet.add(m12 | c4.m);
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

    // [3, 13] streamed
    for (let start = 0; start < V; start++) {
      function dfs13(i, seen, len, firstV, mask, q) {
        if (len === 12) {
          for (let [j, e] of nb[i]) {
            if (j === start && firstV < i) {
              let m13 = mask | em[e], q13 = q ^ charge[e];
              if (q13 === 1 && !(m13 & c3_at0.m)) shSet.add(m13 | c3_at0.m);
              if (m13 & 1n) {
                for (let c3 of L3arr) if ((q13 ^ c3.q) === 0 && !(m13 & c3.m)) shSet.add(m13 | c3.m);
              }
              break;
            }
          }
          return;
        }
        for (let [j, e] of nb[i]) {
          if (j <= start || (seen >> j & 1)) continue;
          dfs13(j, seen | (1 << j), len + 1, len === 0 ? j : firstV, mask | em[e], q ^ charge[e]);
        }
      }
      dfs13(start, 1 << start, 0, -1, 0n, 0);
    }

    const reps = [];
    let deg = new Uint8Array(V);
    for (let sh of shSet.shards) {
      for (let m of sh) {
        let a = maskToEdges(m);
        let O0 = new Set();
        for (let ei = 0; ei < 16; ei++) {
          let trs = tsByPre0[a[ei]];
          for (let ti = 0; ti < 16; ti++) {
            let tr = trs[ti], z = 0n;
            for (let k = 0; k < 16; k++) z |= em[tr[a[k]]];
            O0.add(z);
          }
        }
        for (let z of O0) shSet.delete(z);
        let num = 81 * O0.size;
        if (num % 16 !== 0) throw Error("ns16_N div fail");
        let N = num / 16;
        deg.fill(0);
        for (let k = 0; k < 16; k++) { deg[edges[a[k]][0]]++; deg[edges[a[k]][1]]++; }
        let t = 1;
        for (let v = 0; v < V; v++) {
          if (deg[v] === 4) t *= 2;
          else if (deg[v] === 6) t *= 5;
          else if (deg[v] !== 0 && deg[v] !== 2) throw Error("ns16_N bad deg");
        }
        p16nSuppN += N; p16nModesN += N * t;
        reps.push({ m, N, t });
      }
    }
    shSet = null;
    p16nOrbsN = reps.length;
    if (p16nOrbsN !== 167260 || p16nSuppN !== 211232448 || p16nModesN !== 480895380) {
      throw Error(`pure16_ns_N mismatch: orbs=${p16nOrbsN}, supps=${p16nSuppN}, modes=${p16nModesN}`);
    }

    const resNs = await runWorkerPool("pure16_ns_N", splitIntoChunks(reps, N_WORKERS).map(items => ({ items })));
    for (let r of resNs) {
      for (let si = 0; si < evalState.length; si++) evalState[si].wPureNsN += r.wPureNsN[si];
      st32.ePureNsN_raw += r.ePureNsN_raw;
      c4PureNsN += r.c4Sum;
      for (let row of r.d4Rows) d4RowsPure.push(row);
    }
    const ePureNsN_check = scale32(st32.ePureNsN_raw);
    if (ePureNsN_check !== 1395734032428790763343711218n) {
      throw Error(`pure16_ns_N p=3/2 mismatch: ${ePureNsN_check}`);
    }
    log(`[PASS] pure16_ns_N: 167,260 orbits, 211,232,448 supps, 480,895,380 modes, B34 p=3/2 EXACT match! c4Dir=${fmtQ(c4PureNsN)}`);
  }

  // ==================== 8. UNIFIED D16_N x D4 GREEDY ROW-PARTITION PSD SPLIT ====================
  const E4_N = P(".000751942676");
  const allD4Rows = d4RowsMix.concat(d4RowsPure);
  const d4SplitAll = greedyRowPsdSplitRaw(allD4Rows, scale32, E4_N);
  const d4SplitMix = greedyRowPsdSplitRaw(d4RowsMix, scale32, E4_N);
  const d4SplitPure = greedyRowPsdSplitRaw(d4RowsPure, scale32, E4_N);

  const D16_N_check = scale32(st32.eMixSpN_raw + st32.ePureSimN_raw + st32.ePureNsN_raw);
  if (D16_N_check !== 2085464728152785244482479215n) {
    throw Error(`Unified D16_N p=3/2 mismatch vs B34: ${D16_N_check}`);
  }
  log(`[PASS] Unified D16_N p=3/2 replay EXACT === ${D16_N_check}`);
  console.log("\n=== UNIFIED D16_N x D4 PAIRWISE + GREEDY ROW-PARTITION PSD SPLIT ===");
  console.log(`  mixed16_N x D4:  PSD=${fmtQ(d4SplitMix.wholePsd)}, rawDir=${fmtQ(d4SplitMix.rawDirect)}, split=${fmtQ(d4SplitMix.best)} (dir=${d4SplitMix.bestK}/${d4SplitMix.totalRows})`);
  console.log(`  pure16_N  x D4:  PSD=${fmtQ(d4SplitPure.wholePsd)}, rawDir=${fmtQ(d4SplitPure.rawDirect)}, split=${fmtQ(d4SplitPure.best)} (dir=${d4SplitPure.bestK}/${d4SplitPure.totalRows})`);
  console.log(`  >>> UNIFIED D16_N x D4: PSD=${fmtQ(d4SplitAll.wholePsd)}, rawDir=${fmtQ(d4SplitAll.rawDirect)}, BEST=${fmtQ(d4SplitAll.best)} (dir=${d4SplitAll.bestK}/${d4SplitAll.totalRows})`);

  // ==================== 9. EXPORT EXACT Q30 JSON ====================
  const wpTable = evalState.map(st => ({
    pStr: st.pStr,
    sStr: st.sStr,
    aStr: st.aStr,
    src: st.src,
    W_mix_N: String(st.wMixN),
    W_mix_D: String(st.wMixD),
    W_pure_N: String(st.wPureSimN + st.wPureNsN),
    W_pureSim_N: String(st.wPureSimN),
    W_pureNs_N: String(st.wPureNsN),
  }));

  const outObj = {
    scale: "10^30",
    runtimeSec: Number(((Date.now() - t0) / 1000).toFixed(1)),
    census: {
      mixOrbs: mixAcc.mixOrbs,
      mixSplitEligible: mixAcc.splitEligible,
      mixMaxLabel: mixAcc.maxLabel,
      mixSuppN: mixAcc.suppN,
      mixSuppD: mixAcc.suppD,
      mixModesN: mixAcc.modesN,
      mixModesD: mixAcc.modesD,
      pureSimOrbsN: p16sOrbsN,
      pureSimSuppN: p16sSuppN,
      pureNsOrbsN: p16nOrbsN,
      pureNsSuppN: p16nSuppN,
      pureNsModesN: p16nModesN,
    },
    b34RegressionP32: {
      eMixSpN: String(eMixSpN_check),
      eMixSpD: String(eMixSpD_check),
      ePureSimN: String(scale32(st32.ePureSimN_raw)),
      ePureNsN: String(scale32(st32.ePureNsN_raw)),
      D16_N: String(D16_N_check),
    },
    D4_mu: String(D4_MU),
    C_D16_D4_N_best: String(d4SplitAll.best),
    C_D16_D4_N_psd: String(d4SplitAll.wholePsd),
    C_D16_D4_N_rawDir: String(d4SplitAll.rawDirect),
    C_D16_D4_N_directRows: d4SplitAll.bestK,
    C_D16_D4_N_totalRows: d4SplitAll.totalRows,
    C_mix16_D4_N_split: String(d4SplitMix.best),
    C_mix16_D4_N_rawDir: String(d4SplitMix.rawDirect),
    C_pure16_D4_N_split: String(d4SplitPure.best),
    C_pure16_D4_N_rawDir: String(d4SplitPure.rawDirect),
    wpTable,
  };

  const outPath = path.join(__dirname, "mixed16_batch43_q30.json");
  fs.writeFileSync(outPath, JSON.stringify(outObj, null, 2));
  log(`Wrote exact Q30 JSON to ${outPath}`);
  log(`Total runtime: ${((Date.now() - t0) / 1000).toFixed(1)}s`);
}

main().catch(err => { console.error(err); process.exit(1); });

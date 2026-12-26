#!/usr/bin/env node
"use strict";
/**
 * Batch 34 — Exact Directed-Rounding Upper Bound for Full `D16` (`pure16` + `mixed16`)
 * on the 3^3 SU(2) Wilson Lattice at beta = 1.
 *
 * 100% pure BigInt directed-rounding arithmetic (scale Q = 10^30, upward ceilings
 * ce(a, b) = (a + b - 1n) / b, integer isqrtCeil, final ceilings in 10^-12).
 * Zero floating-point arithmetic is used in any bound.
 *
 * Proof ingredients:
 *   1. Clean-room verification of:
 *        - simple loops L[3..11]
 *        - `even[12]` (5,769 base orbits / 6,631,956 supports)
 *        - `mixed12` census (2,322 support orbits / 2,812,806 modes — exact match with Dot)
 *        - `even[14]` via exact e0-incidence orbit extraction (`q=0` under `ts`, E0=81;
 *          `q=3` under `ts3`, E0=54 x/y-edges): exact match with Batch 22 `pure14`
 *          (`s14`: 4,447 N / 15,145 D orbs; `ns14`: 14,260 N / 36,571 D orbs;
 *           total 87,634,143 supports).
 *   2. Exact exhaustive orbit census & unified global AM-GM + Parseval + Gauge-Tree
 *      Poisson Hypercontractivity bound for ALL of `D16 = pure16 U mixed16`
 *      (even-popcount center charges q = 0 Neutral x1 and q in {3, 5, 6} Double x3;
 *      PSD trace dominance 0 <= D^{1/2} Cov D^{1/2} <= D^{1/2} Gram D^{1/2} in q = 0):
 *        E_cov(D16_q, D16_q) <= N_p * s^{-16} * (sum_{a in pure16_q} lambda_a^2 * V_a^(p)
 *                                              + sum_{a in mixed16_q} lambda_a^2 * V_a^(p)),
 *      valid for any (p, s, N_p) with p in (1, 2], s^81 <= (p - 1)^55, N_p >= ||mu||_p^2.
 *      Bounding `pure16` and `mixed16` inside the same linear HG(V^(p)) sum eliminates
 *      any 2*sqrt(pure16 * mixed16) cross penalty!
 *   3. Exact e0-incidence double-counting orbit extraction for `pure16` (`simple16`
 *      and `nonsimple16`, all 20 Eulerian partitions of 16 into >=2 parts >= 3, with
 *      [4, 12] and [3, 13] streamed via dfs12/dfs13 at zero RAM for L[12]/L[13]).
 *   4. Exact sector-by-sector isqrtCeil PSD crosses C(D16, D4..D14), exact bit-for-bit
 *      10^30 replay of E(D >= 16) and E(D >= 17) from `far-tail-independent-output.txt`,
 *      and deterministic JSON export of exact Q30 values for `high_low_hc_cross_d16_batch34.py`.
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
const MAX_N_TABLE = 17;
const r1_exact = Array.from({ length: MAX_N_TABLE }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(1n, 1n, n + 1)[1] * Q, IvalFrac(1n, 1n, 1)[0])
);
const r1_pure16_w2 = pow(pow(r1_exact[1], 16), 2); // exact directed ceiling of r_1(1)^32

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
  if (misCache.size < 2000000) misCache.set(m, k);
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

// ==================== 3. PRECOMPUTE HG(V^(p)) TABLES ====================
const ROOT_DIR = "C:\\Users\\PC\\.gemini\\antigravity\\brain\\203a34b9-7850-455e-84f6-f6dc1ed8d92f\\scratch\\dot_r7_0815";
const directGrid = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0815-root", "HG-direct-grid.json"), "utf8"));
const interpGrid = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0815-root", "HG-grid.json"), "utf8"));

// Evaluate directly pressure-certified points: 29/20, 3/2, 31/20, 33/20
const evalList = directGrid.slice(0, 4).map(x => [...x, "0815-direct"]);
const MAX_LABEL_CAP = 8;
const sqrtD = Array.from({ length: MAX_LABEL_CAP + 2 }, (_, d) => d ? srQ(BigInt(d) * Q) - 1n : 0n);

function buildEvalState() {
  return evalList.map(([pStr, sStr, aStr, src]) => {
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
      return Array.from({ length: 17 }, (_, k) => {
        if (k === 0) return d2;
        let v = Q;
        for (let m = 2; m <= 2 * n; m += 2) v += mul(BigInt(m + 1) * Q, pow(r4p[m], k));
        return min(v, d2);
      });
    });
    const r2pow = Array.from({ length: 17 }, (_, k) => pow(r4p[2], k));
    return {
      pStr, sStr, aStr, src, pn, pd, sn, sd, an, ad, capTab, r2pow,
      mGenN: 0n, mGenD: 0n, mSpN: 0n, mSpD: 0n,
      pSimpleN: 0n, pSimpleD: 0n, pNsN: 0n, pNsD: 0n,
    };
  });
}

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

// Evaluate one mixed16 orbit and accumulate into `acc`
function evalMixed16Orbit(acc, evalState, q, N, t, p, a) {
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
  if (degCheck !== 16) throw Error("degree != 16");
  let w2 = pow(w, 2);

  let bestM = 0;
  for (let ax = 0; ax < 3; ax++) {
    if ((q >> ax) & 1) continue;
    let occ = 0;
    for (let e = 0; e < E; e++) if (p[e] && (e % 3 === ax)) occ |= (1 << co(e / 3 | 0)[ax]);
    let miss = 3 - ((occ & 1) + ((occ >> 1) & 1) + ((occ >> 2) & 1));
    if (miss > bestM) bestM = miss;
  }
  if (q === 0) acc.byM_N[bestM] += N; else acc.byM_D[bestM] += N;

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

  let nt = BigInt(N * t);
  if (q === 0) {
    acc.suppN += N; acc.modesN += N * t;
    acc.sumW2M2_mN += nt * mul(w2, M2);
  } else {
    acc.suppD += N; acc.modesD += N * t;
    acc.sumW2M2_mD += nt * mul(w2, M2);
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
    if (q === 0) { st.mGenN += genTerm; st.mSpN += spTerm; }
    else { st.mGenD += genTerm; st.mSpD += spTerm; }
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
      byM_N: [0, 0, 0, 0], byM_D: [0, 0, 0, 0],
      sumW2M2_mN: 0n, sumW2M2_mD: 0n,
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
            evalMixed16Orbit(acc, evalState, q, N, t, p, a);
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
                evalMixed16Orbit(acc, evalState, q, N, t, p, a);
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
      evalAccs: evalState.map(st => ({ mGenN: st.mGenN, mGenD: st.mGenD, mSpN: st.mSpN, mSpD: st.mSpD })),
    });
  } else if (task === "pure16_simple") {
    const { items } = workerData;
    const hist = new Float64Array(17);
    for (let i = 0; i < items.length; i++) {
      let { m, N } = items[i];
      hist[mis(m)] += N;
    }
    parentPort.postMessage({ hist: Array.from(hist) });
  } else if (task === "pure16_ns") {
    const { items } = workerData;
    const evalState = buildEvalState();
    let sumW2M2 = 0n;
    const pNs = evalState.map(() => 0n);
    for (let idx = 0; idx < items.length; idx++) {
      let { m, N, t } = items[idx];
      let a = maskToEdges(m);
      let pMap = new Map();
      for (let k = 0; k < 16; k++) pMap.set(a[k], 1);
      let { out: A } = pathsOf(pMap);
      let M2 = Q;
      for (let x of A) { M2 *= 2n; if (x.loop) M2 *= 2n; }
      let nt = BigInt(N * t);
      sumW2M2 += nt * mul(r1_pure16_w2, M2);
      let inc = Array.from({ length: 27 }, () => []);
      for (let i = 0; i < A.length; i++) if (!A[i].free) { inc[A[i].start].push(i); inc[A[i].end].push(i); }
      let incAct = inc.filter(I => I.length > 0);
      let ksList = computeKsList(A, a);
      let K = A.map((_, i) => i);
      for (let si = 0; si < evalState.length; si++) {
        let Vgen = evalVgen(A, incAct, M2, ksList, K, evalState[si].capTab);
        pNs[si] += nt * mul(r1_pure16_w2, Vgen);
      }
    }
    parentPort.postMessage({ sumW2M2, pNs });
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
  // Build full symmetry group ts (1296) and q=3 stabilizer ts3 (432, fixes z-axis)
  const ts = [];
  const ts3 = [];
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

  // Pre-bucket ts and ts3 by preimage of edge 0
  const tsByPre0 = Array.from({ length: E }, () => []);
  for (let tr of ts) {
    for (let e = 0; e < E; e++) if (tr[e] === 0) { tsByPre0[e].push(tr); break; }
  }
  for (let e = 0; e < E; e++) if (tsByPre0[e].length !== 16) throw Error("tsByPre0 size");

  const ts3ByPre0 = Array.from({ length: E }, () => []);
  for (let tr of ts3) {
    for (let e = 0; e < E; e++) if (tr[e] === 0) { ts3ByPre0[e].push(tr); break; }
  }
  for (let e = 0; e < E; e++) {
    let expect = (e % 3 !== 2) ? 8 : 0;
    if (ts3ByPre0[e].length !== expect) throw Error("ts3ByPre0 size");
  }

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
    if (loops[n].length !== sz) throw Error(`L[${n}] mismatch: ${loops[n].length} != ${sz}`);
  }
  log("[PASS] Enumerated simple loops L[3..11]:", [3,4,5,6,7,8,9,10,11].map(n => `${n}:${loops[n].length}`).join(", "));

  // ==================== 4. BUILD EVEN BASE ORBITS [4, 6, 8, 10, 12, 14] ====================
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
      if (q !== 0 && q !== 3 && q !== 5 && q !== 6) throw Error("unexpected even charge " + q);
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

  // Extract orbits from e0-filtered ShardedSet for q=0 (ts, E0=81, 1x) or q=3 (ts3, E0=54, 3x)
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
        if (denom === 0) throw Error("no E0 edge in m");
        let O0 = new Set();
        let stab = needStab ? [] : null;
        for (let ei = 0; ei < denom; ei++) {
          let trs = byPre0[e0List[ei]];
          for (let ti = 0; ti < preLen; ti++) {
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

  // Fill partitions at e0 for a single target charge targetQ in {0, 3}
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

  // Build even[12] via e0-incidence and verify exact match with Batch 12 / 26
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
      for (let [u, e] of nb[v]) {
        if (!(seen & (1 << u))) dfs12e0(u, seen | (1 << u), len + 1, mask | em[e], q ^ charge[e]);
      }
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
    const sN = s12O0.reduce((s, o) => s + o.OsizeQ, 0);
    const sD = s12O3.reduce((s, o) => s + o.OsizeQ, 0);
    const nN = ns12O0.reduce((s, o) => s + o.OsizeQ, 0);
    const nD = ns12O3.reduce((s, o) => s + o.OsizeQ, 0);
    if (sN !== 566730 || sD !== 672012 || nN !== 1238004 || nD !== 937062) {
      throw Error(`even[12] mismatch: sN=${sN}, sD=${sD}, nN=${nN}, nD=${nD}`);
    }
    evenBaseOrbs[12] = [...s12O0, ...ns12O0, ...s12O3, ...ns12O3];
    log(`[PASS] Verified even[12]: ${evenBaseOrbs[12].length} base orbits, total supports=${sN + nN + 3 * (sD + nD)} (EXACT match with Batch 12/26)`);
  }

  // Build even[14] via e0-incidence and verify EXACT match with Batch 22 pure14!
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
      for (let [u, e] of nb[v]) {
        if (!(seen & (1 << u))) dfs14e0(u, seen | (1 << u), len + 1, mask | em[e], q ^ charge[e]);
      }
    }
    dfs14e0(1, 3, 1, 1n, charge[0]);
    const s14O0 = extractOrbitsFromE0(s14_q0, 0, 14, true);
    const s14O3 = extractOrbitsFromE0(s14_q3, 3, 14, true);
    const s14N = s14O0.reduce((s, o) => s + o.OsizeQ, 0);
    const s14D = s14O3.reduce((s, o) => s + o.OsizeQ, 0);
    if (s14O0.length !== 4447 || s14N !== 5585760 || s14O3.length !== 15145 || s14D !== 6484644) {
      throw Error(`simple14 mismatch: N=(${s14O0.length},${s14N}), D=(${s14O3.length},${s14D})`);
    }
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
    const ns14N = ns14O0.reduce((s, o) => s + o.OsizeQ, 0);
    const ns14D = ns14O3.reduce((s, o) => s + o.OsizeQ, 0);
    if (ns14O0.length !== 14260 || ns14N !== 17081442 || ns14O3.length !== 36571 || ns14D !== 15171003) {
      throw Error(`ns14 mismatch: N=(${ns14O0.length},${ns14N}), D=(${ns14O3.length},${ns14D})`);
    }
    evenBaseOrbs[14] = [...s14O0, ...ns14O0, ...s14O3, ...ns14O3];
    log(`[PASS] Verified even[14]: ${evenBaseOrbs[14].length} base orbits (s14=${s14O0.length}+${s14O3.length}, ns14=${ns14O0.length}+${ns14O3.length}), total supports=${s14N + ns14N + 3 * (s14D + ns14D)} (EXACT match with Batch 22 pure14!)`);
  }

  // ==================== 5. EXACT MIXED16 CENSUS & PARALLEL HG(V^(p)) ====================
  const evalState = buildEvalState();
  const censusByOc = {};
  for (let oc of [0, 4, 6, 8, 10, 12, 14]) {
    censusByOc[oc] = {
      kAdd: (16 - oc) / 2,
      baseOrbs: oc === 0 ? 1 : evenBaseOrbs[oc].length,
      mixOrbs: 0, suppN: 0, suppD: 0, modesN: 0, modesD: 0,
    };
  }
  const mixAcc = {
    mixOrbs: 0, splitEligible: 0, maxLabel: 0,
    suppN: 0, suppD: 0, modesN: 0, modesD: 0,
    byM_N: [0, 0, 0, 0], byM_D: [0, 0, 0, 0],
    sumW2M2_mN: 0n, sumW2M2_mD: 0n,
  };
  const exkey = arr => arr.slice().sort((x, y) => x - y).join(",");

  // 5A. oc = 0 (all spins even, kAdd = 8, q = 0) on main thread
  {
    const kAdd = 8;
    const p = new Uint8Array(E), sums = new Uint8Array(V);
    const es = [0]; p[0] = 2;
    for (let v of edges[0]) sums[v] += 2;
    const Exseen = new Set();
    const localAcc = {
      mixOrbs: 0, splitEligible: 0, maxLabel: 0,
      suppN: 0, suppD: 0, modesN: 0, modesD: 0,
      byM_N: [0, 0, 0, 0], byM_D: [0, 0, 0, 0],
      sumW2M2_mN: 0n, sumW2M2_mD: 0n,
    };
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
      let k = exkey(es);
      if (Exseen.has(k)) return;
      let EO = new Set();
      for (let tr of ts) EO.add(exkey(es.map(e => tr[e])));
      for (let ek of EO) Exseen.add(ek);
      let N = EO.size;
      let t = 1;
      for (let v = 0; v < V; v++) {
        if (sums[v] === 0) continue;
        let ns = []; for (let e of vvEdges[v]) if (p[e]) ns.push(p[e]);
        t *= mult(ns);
      }
      if (t <= 0) throw Error("zero intertwiner oc=0");
      evalMixed16Orbit(localAcc, evalState, 0, N, t, p, []);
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
    censusByOc[0].mixOrbs = localAcc.mixOrbs;
    censusByOc[0].suppN = localAcc.suppN; censusByOc[0].modesN = localAcc.modesN;
    mixAcc.mixOrbs += localAcc.mixOrbs; mixAcc.splitEligible += localAcc.splitEligible;
    if (localAcc.maxLabel > mixAcc.maxLabel) mixAcc.maxLabel = localAcc.maxLabel;
    mixAcc.suppN += localAcc.suppN; mixAcc.modesN += localAcc.modesN;
    mixAcc.sumW2M2_mN += localAcc.sumW2M2_mN;
    for (let m = 0; m < 4; m++) mixAcc.byM_N[m] += localAcc.byM_N[m];
    log(`  Finished mixed16 oc= 0: mixOrbs=${censusByOc[0].mixOrbs}, suppN=${censusByOc[0].suppN}`);
  }

  // 5B. oc in {4, 6, 8, 10} on main thread
  for (let oc of [4, 6, 8, 10]) {
    const kAdd = (16 - oc) / 2;
    const localAcc = {
      mixOrbs: 0, splitEligible: 0, maxLabel: 0,
      suppN: 0, suppD: 0, modesN: 0, modesD: 0,
      byM_N: [0, 0, 0, 0], byM_D: [0, 0, 0, 0],
      sumW2M2_mN: 0n, sumW2M2_mD: 0n,
    };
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
        let N = Osize * EO.size;
        let t = 1;
        for (let v = 0; v < V; v++) {
          if (sums[v] === 0) continue;
          let ns = []; for (let e of vvEdges[v]) if (p[e]) ns.push(p[e]);
          t *= mult(ns);
        }
        if (t <= 0) throw Error("zero intertwiner");
        evalMixed16Orbit(localAcc, evalState, q, N, t, p, a);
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
    censusByOc[oc].suppN = localAcc.suppN; censusByOc[oc].suppD = localAcc.suppD;
    censusByOc[oc].modesN = localAcc.modesN; censusByOc[oc].modesD = localAcc.modesD;
    mixAcc.mixOrbs += localAcc.mixOrbs; mixAcc.splitEligible += localAcc.splitEligible;
    if (localAcc.maxLabel > mixAcc.maxLabel) mixAcc.maxLabel = localAcc.maxLabel;
    mixAcc.suppN += localAcc.suppN; mixAcc.suppD += localAcc.suppD;
    mixAcc.modesN += localAcc.modesN; mixAcc.modesD += localAcc.modesD;
    mixAcc.sumW2M2_mN += localAcc.sumW2M2_mN; mixAcc.sumW2M2_mD += localAcc.sumW2M2_mD;
    for (let m = 0; m < 4; m++) { mixAcc.byM_N[m] += localAcc.byM_N[m]; mixAcc.byM_D[m] += localAcc.byM_D[m]; }
    log(`  Finished mixed16 oc=${String(oc).padStart(2)}: mixOrbs=${censusByOc[oc].mixOrbs}, suppN=${censusByOc[oc].suppN}, suppD=${censusByOc[oc].suppD}`);
  }

  // 5C. oc in {12, 14} in parallel across N_WORKERS
  for (let oc of [12, 14]) {
    const slimBases = evenBaseOrbs[oc].map(({ a, q, Osize, stab }) => ({ a, q, Osize, stab }));
    const chunks = splitIntoChunks(slimBases, N_WORKERS).map(bases => ({ oc, bases }));
    const results = await runWorkerPool("mixed16_oc", chunks);
    for (let r of results) {
      let la = r.acc;
      censusByOc[oc].mixOrbs += la.mixOrbs;
      censusByOc[oc].suppN += la.suppN; censusByOc[oc].suppD += la.suppD;
      censusByOc[oc].modesN += la.modesN; censusByOc[oc].modesD += la.modesD;
      mixAcc.mixOrbs += la.mixOrbs; mixAcc.splitEligible += la.splitEligible;
      if (la.maxLabel > mixAcc.maxLabel) mixAcc.maxLabel = la.maxLabel;
      mixAcc.suppN += la.suppN; mixAcc.suppD += la.suppD;
      mixAcc.modesN += la.modesN; mixAcc.modesD += la.modesD;
      mixAcc.sumW2M2_mN += la.sumW2M2_mN; mixAcc.sumW2M2_mD += la.sumW2M2_mD;
      for (let m = 0; m < 4; m++) { mixAcc.byM_N[m] += la.byM_N[m]; mixAcc.byM_D[m] += la.byM_D[m]; }
      for (let si = 0; si < evalState.length; si++) {
        evalState[si].mGenN += r.evalAccs[si].mGenN;
        evalState[si].mGenD += r.evalAccs[si].mGenD;
        evalState[si].mSpN += r.evalAccs[si].mSpN;
        evalState[si].mSpD += r.evalAccs[si].mSpD;
      }
    }
    evenBaseOrbs[oc] = null; // reclaim RAM
    log(`  Finished mixed16 oc=${oc} (${N_WORKERS} workers): mixOrbs=${censusByOc[oc].mixOrbs}, suppN=${censusByOc[oc].suppN}, suppD=${censusByOc[oc].suppD}`);
  }

  // ==================== 6. EXACT PURE16 (SIMPLE16 + NS16) CENSUS & PARALLEL HG(V^(p)) ====================
  // 6A. simple16 at edge 0
  log("Starting pure16_simple enumeration at edge 0...");
  let p16sOrbsN = 0, p16sOrbsD = 0, p16sSuppN = 0, p16sSuppD = 0;
  const misHistN = new Float64Array(17), misHistD = new Float64Array(17);
  {
    let s16_q0 = new ShardedSet(32);
    let s16_q3 = new ShardedSet(32);
    function dfs16(v, seen, len, mask, q) {
      if (len === 15) {
        for (let [u, e] of nb[v]) {
          if (u === 0 && e !== 0) {
            let qf = q ^ charge[e];
            if (qf === 0) s16_q0.add(mask | em[e]);
            else if (qf === 3) s16_q3.add(mask | em[e]);
            break;
          }
        }
        return;
      }
      for (let [u, e] of nb[v]) {
        if (!(seen & (1 << u))) dfs16(u, seen | (1 << u), len + 1, mask | em[e], q ^ charge[e]);
      }
    }
    dfs16(1, 3, 1, 1n, charge[0]);
    log(`  Generated simple16 at e0: q0=${s16_q0.size}, q3=${s16_q3.size}`);

    function extractSimple16Reps(shSet, q) {
      const isQ3 = (q === 3);
      const byPre0 = isQ3 ? ts3ByPre0 : tsByPre0;
      const preLen = isQ3 ? 8 : 16;
      const E0size = isQ3 ? 54 : 81;
      const multQ = isQ3 ? 3 : 1;
      const reps = [];
      let supps = 0;
      for (let sh of shSet.shards) {
        for (let m of sh) {
          let a = maskToEdges(m);
          let e0List = isQ3 ? a.filter(e => e % 3 !== 2) : a;
          let denom = e0List.length;
          let O0 = new Set();
          for (let ei = 0; ei < denom; ei++) {
            let trs = byPre0[e0List[ei]];
            for (let ti = 0; ti < preLen; ti++) {
              let tr = trs[ti], z = 0n;
              for (let k = 0; k < 16; k++) z |= em[tr[a[k]]];
              O0.add(z);
            }
          }
          for (let z of O0) shSet.delete(z);
          let num = E0size * O0.size;
          if (num % denom !== 0) throw Error(`simple16 div fail: ${num} % ${denom}`);
          let N = multQ * (num / denom);
          supps += N;
          reps.push({ m, N });
        }
      }
      return { reps, supps };
    }

    let r0 = extractSimple16Reps(s16_q0, 0); s16_q0 = null;
    let r3 = extractSimple16Reps(s16_q3, 3); s16_q3 = null;
    p16sOrbsN = r0.reps.length; p16sSuppN = r0.supps;
    p16sOrbsD = r3.reps.length; p16sSuppD = r3.supps;

    const res0 = await runWorkerPool("pure16_simple", splitIntoChunks(r0.reps, N_WORKERS).map(items => ({ items })));
    for (let x of res0) for (let k = 0; k < 17; k++) misHistN[k] += x.hist[k];
    const res3 = await runWorkerPool("pure16_simple", splitIntoChunks(r3.reps, N_WORKERS).map(items => ({ items })));
    for (let x of res3) for (let k = 0; k < 17; k++) misHistD[k] += x.hist[k];

    for (let st of evalState) {
      let sumN = 0n, sumD = 0n;
      for (let k = 1; k < 17; k++) {
        if (misHistN[k] > 0) sumN += BigInt(misHistN[k]) * mul(r1_pure16_w2, st.capTab[1][k]);
        if (misHistD[k] > 0) sumD += BigInt(misHistD[k]) * mul(r1_pure16_w2, st.capTab[1][k]);
      }
      st.pSimpleN = sumN;
      st.pSimpleD = sumD;
    }
    log(`  Finished pure16_simple: orbsN=${p16sOrbsN} (suppN=${p16sSuppN}), orbsD=${p16sOrbsD} (suppD=${p16sSuppD})`);
  }

  // 6B. nonsimple16 at edge 0 -> all 20 Eulerian partitions of 16 into >=2 parts >=3
  // Process q = 0 first, then q = 3 sequentially to keep peak RAM < 4 GB!
  const ns16PartsNo12_13 = [
    [5,11],[6,10],[7,9],[8,8],
    [3,3,10],[3,4,9],[3,5,8],[3,6,7],[4,4,8],[4,5,7],[4,6,6],[5,5,6],
    [3,3,3,7],[3,3,4,6],[3,3,5,5],[3,4,4,5],[4,4,4,4],
    [3,3,3,3,4],
  ];
  const c3_at0 = loopsAt0[3][0];
  if (loopsAt0[3].length !== 1 || c3_at0.q !== 1) throw Error("c3_at0");
  const L3arr = loops[3];
  const L4at0 = loopsAt0[4];
  if (L4at0.length !== 4) throw Error("L4at0");
  const L4arr = loops[4];

  let p16nOrbsN = 0, p16nOrbsD = 0, p16nSuppN = 0, p16nSuppD = 0, p16nModesN = 0, p16nModesD = 0;
  let sumW2M2_pN = BigInt(p16sSuppN) * mul(r1_pure16_w2, 4n * Q);
  let sumW2M2_pD = BigInt(p16sSuppD) * mul(r1_pure16_w2, 4n * Q);

  async function processNs16ForQ(targetQ) {
    const isQ3 = (targetQ === 3);
    const lbl = isQ3 ? "q=3 (Double 3x)" : "q=0 (Neutral 1x)";
    log(`Starting pure16_nonsimple ${lbl} (20 partitions)...`);
    let shSet = new ShardedSet(64);

    // 1) 18 partitions using L[3..11]
    fillPartitionsAtE0SingleQ(ns16PartsNo12_13, targetQ, shSet);
    log(`  [${lbl}] after 18 partitions (no 12/13): e0 size=${shSet.size}`);

    // 2) Partition [4, 12] streamed via dfs12 (every 4-cycle has q=0!)
    for (let start = 0; start < V; start++) {
      function dfs12(i, seen, len, firstV, mask, q) {
        if (len === 11) {
          for (let [j, e] of nb[i]) {
            if (j === start && firstV < i) {
              let q12 = q ^ charge[e];
              if (q12 === targetQ) {
                let m12 = mask | em[e];
                for (let c4 of L4at0) if (!(m12 & c4.m)) shSet.add(m12 | c4.m);
                if (m12 & 1n) {
                  for (let idx = 0; idx < L4arr.length; idx++) {
                    let c4 = L4arr[idx];
                    if (!(m12 & c4.m)) shSet.add(m12 | c4.m);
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
    log(`  [${lbl}] after [4,12]: e0 size=${shSet.size}`);

    // 3) Partition [3, 13] streamed via dfs13
    const needQ13ForC3At0 = targetQ ^ 1; // c3_at0 has q = 1
    for (let start = 0; start < V; start++) {
      function dfs13(i, seen, len, firstV, mask, q) {
        if (len === 12) {
          for (let [j, e] of nb[i]) {
            if (j === start && firstV < i) {
              let m13 = mask | em[e], q13 = q ^ charge[e];
              if (q13 === needQ13ForC3At0 && !(m13 & c3_at0.m)) {
                shSet.add(m13 | c3_at0.m);
              }
              if (m13 & 1n) {
                for (let idx = 0; idx < L3arr.length; idx++) {
                  let c3 = L3arr[idx];
                  if ((q13 ^ c3.q) === targetQ && !(m13 & c3.m)) shSet.add(m13 | c3.m);
                }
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
    log(`  [${lbl}] after [3,13]: e0 size=${shSet.size}`);

    // 4) Extract orbit reps from shSet and IMMEDIATELY release shSet!
    const byPre0 = isQ3 ? ts3ByPre0 : tsByPre0;
    const preLen = isQ3 ? 8 : 16;
    const E0size = isQ3 ? 54 : 81;
    const multQ = isQ3 ? 3 : 1;
    const reps = [];
    let supps = 0, modes = 0;
    let deg = new Uint8Array(V);
    for (let sh of shSet.shards) {
      for (let m of sh) {
        let a = maskToEdges(m);
        let e0List = isQ3 ? a.filter(e => e % 3 !== 2) : a;
        let denom = e0List.length;
        let O0 = new Set();
        for (let ei = 0; ei < denom; ei++) {
          let trs = byPre0[e0List[ei]];
          for (let ti = 0; ti < preLen; ti++) {
            let tr = trs[ti], z = 0n;
            for (let k = 0; k < 16; k++) z |= em[tr[a[k]]];
            O0.add(z);
          }
        }
        for (let z of O0) shSet.delete(z);
        let num = E0size * O0.size;
        if (num % denom !== 0) throw Error(`ns16 div fail: ${num} % ${denom}`);
        let N = multQ * (num / denom);
        deg.fill(0);
        for (let k = 0; k < 16; k++) { deg[edges[a[k]][0]]++; deg[edges[a[k]][1]]++; }
        let t = 1;
        for (let v = 0; v < V; v++) {
          if (deg[v] === 4) t *= 2;
          else if (deg[v] === 6) t *= 5;
          else if (deg[v] !== 0 && deg[v] !== 2) throw Error("ns16 bad deg " + deg[v]);
        }
        supps += N; modes += N * t;
        reps.push({ m, N, t });
      }
    }
    shSet = null;
    log(`  [${lbl}] extracted ${reps.length} orbits (${supps} supps, ${modes} modes); running ${N_WORKERS} workers...`);

    // 5) Evaluate Vgen across N_WORKERS
    const chunks = splitIntoChunks(reps, N_WORKERS).map(items => ({ items }));
    const results = await runWorkerPool("pure16_ns", chunks);
    let totW2M2 = 0n;
    const totPNs = evalState.map(() => 0n);
    for (let r of results) {
      totW2M2 += r.sumW2M2;
      for (let si = 0; si < evalState.length; si++) totPNs[si] += r.pNs[si];
    }
    log(`  [${lbl}] finished pure16_nonsimple!`);
    return { orbs: reps.length, supps, modes, totW2M2, totPNs };
  }

  const nsResN = await processNs16ForQ(0);
  p16nOrbsN = nsResN.orbs; p16nSuppN = nsResN.supps; p16nModesN = nsResN.modes;
  sumW2M2_pN += nsResN.totW2M2;
  for (let si = 0; si < evalState.length; si++) evalState[si].pNsN = nsResN.totPNs[si];

  const nsResD = await processNs16ForQ(3);
  p16nOrbsD = nsResD.orbs; p16nSuppD = nsResD.supps; p16nModesD = nsResD.modes;
  sumW2M2_pD += nsResD.totW2M2;
  for (let si = 0; si < evalState.length; si++) evalState[si].pNsD = nsResD.totPNs[si];

  // ==================== 7. SUMMARY OF CENSUS & DIRECTED HG(V^(p)) BOUNDS ====================
  const pOrbs = p16sOrbsN + p16sOrbsD + p16nOrbsN + p16nOrbsD;
  const pSuppN = p16sSuppN + p16nSuppN;
  const pSuppD = p16sSuppD + p16nSuppD;
  const pModesN = p16sSuppN + p16nModesN;
  const pModesD = p16sSuppD + p16nModesD;

  console.log(`\n=== 1. EXACT FULL D16 CENSUS (${((Date.now() - t0) / 1000).toFixed(1)}s) ===`);
  for (let oc of [0, 4, 6, 8, 10, 12, 14]) {
    let c = censusByOc[oc];
    console.log(`  mixed16 oc=${String(oc).padStart(2)} (k=${c.kAdd}): baseOrbs=${String(c.baseOrbs).padStart(5)}, mixOrbs=${String(c.mixOrbs).padStart(6)}, suppN=${c.suppN}, suppD=${c.suppD}, modesN=${c.modesN}, modesD=${c.modesD}`);
  }
  console.log(`  MIXED16 TOTAL: orbs=${mixAcc.mixOrbs} (splitEligible=${mixAcc.splitEligible}, maxLabel=${mixAcc.maxLabel})`);
  console.log(`                 suppN(1x)=${mixAcc.suppN}, suppD(3x)=${mixAcc.suppD}, totalSupp=${mixAcc.suppN + mixAcc.suppD}`);
  console.log(`                 modesN(1x)=${mixAcc.modesN}, modesD(3x)=${mixAcc.modesD}, totalModes=${mixAcc.modesN + mixAcc.modesD}`);
  console.log(`                 M-strata mixed16 Neutral: ${JSON.stringify(mixAcc.byM_N)}, Double: ${JSON.stringify(mixAcc.byM_D)}`);
  console.log(`  PURE16 SIMPLE: orbsN=${p16sOrbsN}, orbsD=${p16sOrbsD}, suppN(1x)=${p16sSuppN}, suppD(3x)=${p16sSuppD}`);
  console.log(`  PURE16 NS:     orbsN=${p16nOrbsN}, orbsD=${p16nOrbsD}, suppN(1x)=${p16nSuppN}, suppD(3x)=${p16nSuppD}, modesN(1x)=${p16nModesN}, modesD(3x)=${p16nModesD}`);
  console.log(`  PURE16 TOTAL:  orbs=${pOrbs}, suppN(1x)=${pSuppN}, suppD(3x)=${pSuppD}, totalSupp=${pSuppN + pSuppD}`);
  console.log(`                 modesN(1x)=${pModesN}, modesD(3x)=${pModesD}, totalModes=${pModesN + pModesD}`);
  console.log(`  FULL D16:      orbs=${mixAcc.mixOrbs + pOrbs}, totalSupp=${mixAcc.suppN + mixAcc.suppD + pSuppN + pSuppD}, totalModes=${mixAcc.modesN + mixAcc.modesD + pModesN + pModesD}`);

  console.log("\n=== 2. EXACT DIRECTED HG(V^(p)) BOUNDS FOR PURE16, MIXED16, AND UNIFIED D16 ===");
  let bestN = null, bestD = null;
  const hgTable = [];
  for (let st of evalState) {
    let s16_num = st.sn ** 16n, s16_den = st.sd ** 16n;
    const scale = sumQ => ce(st.an * s16_den * sumQ, st.ad * s16_num);

    let eM2_mN = scale(mixAcc.sumW2M2_mN), eM2_mD = scale(mixAcc.sumW2M2_mD);
    let eM2_pN = scale(sumW2M2_pN), eM2_pD = scale(sumW2M2_pD);
    let eMixGenN = scale(st.mGenN), eMixGenD = scale(st.mGenD);
    let eMixSpN = scale(st.mSpN), eMixSpD = scale(st.mSpD);
    let ePureSimN = scale(st.pSimpleN), ePureSimD = scale(st.pSimpleD);
    let ePureNsN = scale(st.pNsN), ePureNsD = scale(st.pNsD);
    let ePureN = scale(st.pSimpleN + st.pNsN);
    let ePureD = scale(st.pSimpleD + st.pNsD);
    let eD16N = scale(st.pSimpleN + st.pNsN + st.mSpN);
    let eD16D = scale(st.pSimpleD + st.pNsD + st.mSpD);

    let res = {
      pStr: st.pStr, sStr: st.sStr, aStr: st.aStr, src: st.src,
      eM2_mN, eM2_mD, eM2_pN, eM2_pD,
      eMixGenN, eMixGenD, eMixSpN, eMixSpD,
      ePureSimN, ePureSimD, ePureNsN, ePureNsD, ePureN, ePureD,
      eD16N, eD16D,
    };
    hgTable.push(res);
    console.log(`  p=${st.pStr} (${st.src}, s=${st.sStr}, Np=${st.aStr}):`);
    console.log(`    L^inf M^2 D16:      N=${fmtQ(eM2_mN + eM2_pN)}, D=${fmtQ(eM2_mD + eM2_pD)}, TOT=${fmtQ(eM2_mN + eM2_pN + eM2_mD + eM2_pD)}`);
    console.log(`    pure16 simple:      N=${fmtQ(ePureSimN)}, D=${fmtQ(ePureSimD)}, TOT=${fmtQ(ePureSimN + ePureSimD)}`);
    console.log(`    pure16 nonsimple:   N=${fmtQ(ePureNsN)}, D=${fmtQ(ePureNsD)}, TOT=${fmtQ(ePureNsN + ePureNsD)}`);
    console.log(`    pure16 total:       N=${fmtQ(ePureN)}, D=${fmtQ(ePureD)}, TOT=${fmtQ(ePureN + ePureD)}`);
    console.log(`    mixed16 forest:     N=${fmtQ(eMixGenN)}, D=${fmtQ(eMixGenD)}, TOT=${fmtQ(eMixGenN + eMixGenD)}`);
    console.log(`    mixed16 + split:    N=${fmtQ(eMixSpN)}, D=${fmtQ(eMixSpD)}, TOT=${fmtQ(eMixSpN + eMixSpD)}`);
    console.log(`    >>> UNIFIED D16:    N=${fmtQ(eD16N)}, D=${fmtQ(eD16D)}, TOT=${fmtQ(eD16N + eD16D)}`);

    if (!bestN || eD16N < bestN.eD16N) bestN = res;
    if (!bestD || eD16D < bestD.eD16D) bestD = res;
  }

  const D16_N = bestN.eD16N;
  const D16_D = bestD.eD16D;
  const D16_TOT = D16_N + D16_D;

  // ==================== 8. C(D16, D4..D14) & FULL D16 LOWER INCREMENT ====================
  const E4_N = P(".000751942676");
  const E6_N = P(".000119114495693"), E6_D = P(".000045760793146");
  const E8_N = P(".000141959109"), E8_D = P(".000019847331850");
  const E10_ns_N = P(".000038524545960"), E10_ns_D = P(".000063617115654");
  const E10_s_N = P(".000005700261"), E10_s_D = P(".000005235431");
  const C10_s_ns_N = min(psdQ(E10_s_N, E10_ns_N), P(".000059434961"));
  const C10_s_ns_D = min(psdQ(E10_s_D, E10_ns_D), P(".000006721188"));
  const E10_pure_N = E10_ns_N + E10_s_N + 2n * C10_s_ns_N;
  const E10_pure_D = E10_ns_D + E10_s_D + 2n * C10_s_ns_D;
  const E10_mixed_N = P(".000084613196"), E10_mixed_D = P(".000051247680");
  const E12_pure_N = P(".000225858376"), E12_pure_D = P(".000062421851");
  const E12_mixed_N = P(".000326298401"), E12_mixed_D = P(".000142733931");
  const D14_N = P(".003437130149"), D14_D = P(".005693732515");

  const C_D16_D4 = psdQ(D16_N, E4_N);
  const C_D16_D6_N = psdQ(D16_N, E6_N), C_D16_D6_D = psdQ(D16_D, E6_D);
  const C_D16_D6 = C_D16_D6_N + C_D16_D6_D;
  const C_D16_D8_N = psdQ(D16_N, E8_N), C_D16_D8_D = psdQ(D16_D, E8_D);
  const C_D16_D8 = C_D16_D8_N + C_D16_D8_D;
  const C_D16_D10_N = psdQ(D16_N, E10_pure_N) + psdQ(D16_N, E10_mixed_N);
  const C_D16_D10_D = psdQ(D16_D, E10_pure_D) + psdQ(D16_D, E10_mixed_D);
  const C_D16_D10 = C_D16_D10_N + C_D16_D10_D;
  const C_D16_D12_N = psdQ(D16_N, E12_pure_N) + psdQ(D16_N, E12_mixed_N);
  const C_D16_D12_D = psdQ(D16_D, E12_pure_D) + psdQ(D16_D, E12_mixed_D);
  const C_D16_D12 = C_D16_D12_N + C_D16_D12_D;
  const C_D16_D14_N = psdQ(D16_N, D14_N), C_D16_D14_D = psdQ(D16_D, D14_D);
  const C_D16_D14 = C_D16_D14_N + C_D16_D14_D;

  const C_D16_lower_sum = C_D16_D4 + C_D16_D6 + C_D16_D8 + C_D16_D10 + C_D16_D12 + C_D16_D14;
  const D16_INC = D16_TOT + 2n * C_D16_lower_sum;

  console.log("\n=== 3. FULL D16 SELF & LOWER-DEGREE CROSSES (10^-12 DIRECTED CEILINGS) ===");
  console.log(`  >>> UNIFIED E(D16, D16):         N=${fmtQ(D16_N)} (p=${bestN.pStr}), D=${fmtQ(D16_D)} (p=${bestD.pStr}), TOT=${fmtQ(D16_TOT)}`);
  console.log(`      (pure16 share at best p:     N=${fmtQ(bestN.ePureN)}, D=${fmtQ(bestD.ePureD)}, TOT=${fmtQ(bestN.ePureN + bestD.ePureD)})`);
  console.log(`      (mixed16 share at best p:    N=${fmtQ(bestN.eMixSpN)}, D=${fmtQ(bestD.eMixSpD)}, TOT=${fmtQ(bestN.eMixSpN + bestD.eMixSpD)})`);
  console.log(`  C(D16, D4)  [N]:                 ${fmtQ(C_D16_D4)}`);
  console.log(`  C(D16, D6)  [N+D]:               ${fmtQ(C_D16_D6)} (N=${fmtQ(C_D16_D6_N)}, D=${fmtQ(C_D16_D6_D)})`);
  console.log(`  C(D16, D8)  [N+D]:               ${fmtQ(C_D16_D8)} (N=${fmtQ(C_D16_D8_N)}, D=${fmtQ(C_D16_D8_D)})`);
  console.log(`  C(D16, D10) [N+D]:               ${fmtQ(C_D16_D10)} (N=${fmtQ(C_D16_D10_N)}, D=${fmtQ(C_D16_D10_D)})`);
  console.log(`  C(D16, D12) [N+D]:               ${fmtQ(C_D16_D12)} (N=${fmtQ(C_D16_D12_N)}, D=${fmtQ(C_D16_D12_D)})`);
  console.log(`  C(D16, D14) [N+D]:               ${fmtQ(C_D16_D14)} (N=${fmtQ(C_D16_D14_N)}, D=${fmtQ(C_D16_D14_D)})`);
  console.log(`  SUM C(D16, D4..D14) [1-way]:     ${fmtQ(C_D16_lower_sum)} (2*C=${fmtQ(2n * C_D16_lower_sum)})`);
  console.log(`  >>> FULL D16 LOWER INC:          ${fmtQ(D16_INC)}`);

  // Export exact Q30 summary JSON to artifact scratch dir for high_low_hc_cross_d16_batch34.py
  const outJsonPath = "C:\\Users\\PC\\.gemini\\antigravity\\brain\\88146aff-4e50-4c3a-ab5f-d04a8a0a5f9a\\scratch\\d16_batch34_q30.json";
  fs.mkdirSync(path.dirname(outJsonPath), { recursive: true });
  const exportObj = {
    scale: "1e30",
    runtime_sec: Number(((Date.now() - t0) / 1000).toFixed(1)),
    D16_N: String(D16_N),
    D16_D: String(D16_D),
    D16_TOT: String(D16_TOT),
    D16_INC: String(D16_INC),
    C_D16_lower_sum: String(C_D16_lower_sum),
    bestN_p: bestN.pStr,
    bestD_p: bestD.pStr,
    hgTable: hgTable.map(x => ({
      pStr: x.pStr, sStr: x.sStr, aStr: x.aStr, src: x.src,
      ePureSimN: String(x.ePureSimN), ePureSimD: String(x.ePureSimD),
      ePureNsN: String(x.ePureNsN), ePureNsD: String(x.ePureNsD),
      ePureN: String(x.ePureN), ePureD: String(x.ePureD),
      eMixGenN: String(x.eMixGenN), eMixGenD: String(x.eMixGenD),
      eMixSpN: String(x.eMixSpN), eMixSpD: String(x.eMixSpD),
      eD16N: String(x.eD16N), eD16D: String(x.eD16D),
    })),
  };
  fs.writeFileSync(outJsonPath, JSON.stringify(exportObj, null, 2));
  log(`Exported exact Q30 JSON to ${outJsonPath}`);
  log(`Total runtime: ${((Date.now() - t0) / 1000).toFixed(1)}s`);
}

main().catch(err => { console.error(err); process.exit(1); });

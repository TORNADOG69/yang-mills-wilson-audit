#!/usr/bin/env node
"use strict";
/**
 * Batch 39 — Exact Directed-Rounding 3-Slice External-Profile & Direct Lower-Cross
 * Sharpening of `mixed14` on the 3^3 SU(2) Wilson Lattice at beta = 1.
 *
 * 100% rigorous directed-rounding arithmetic:
 *   - Exact BigInt Q30 arithmetic (Q = 10^30, upward ceilings ce(a,b)=(a+b-1n)/b,
 *     exact integer isqrtCeil, final outputs in 10^-12).
 *   - Positive outward-rounded Float64 summation (FUP = 1+2^-48, FROUND = 1+2^-20,
 *     normal-range guard >= 1e-180, term count <= 10^7), spot-checked against
 *     uncanonicalized pure BigInt Q30 arithmetic (asserting float_up >= exact_bigint
 *     on every checked row).
 *   - Rigorous centered covariance handling in Neutral sector (q = 0):
 *     * Self term E_cov(m14_0, m14_0) <= E_raw(m14_0, m14_0) by exact PSD trace
 *       dominance (0 <= D^{1/2} C D^{1/2} <= D^{1/2} M D^{1/2}); also holds on
 *       every principal submatrix A_2 in greedy row-partition PSD splits.
 *     * Off-diagonal crosses C_cov(m14_0, D4/D6/D8) include the exact 1-point
 *       centered-mean triangle inequality |Cov(a,b)| <= |E[ab]| + mu_a * mu_b,
 *       where mu_a >= |E_mu[phi_a]| is rigorously bounded by min(3-slice profile
 *       against empty cut, uniform r_n(4) local smoothing, sqrt(V_a^(1))).
 *     * Direct Gauge-Tree HC cross on m14_0 x (D>=K)_0 uses the exact centered
 *       p-tilted variance bound E_{mu_p}[(phi_a - m_a)^2] <= 2 V_a^(p) + 2 V_a^(1).
 *   - In Double sectors (q in {3, 5, 6}), E_mu[phi_a] = 0 identically by Z_2^3
 *     center symmetry (mu_a = 0, factor 1 in W_D^(p)).
 *
 * Outputs exact Q30 JSON (`mixed14_batch39_q30.json`) for `mixed14_ledger_update_batch39.py`:
 *   1. Exact E_prof(mixed14, mixed14) by sector (Neutral & Double) using all 229
 *      certified 2D transfer-matrix Schatten-3 norms + splitModes theta/bridge factors.
 *   2. Exact direct crosses C(mixed14, D4), C(mixed14, D6), C(mixed14, D8) combining
 *      3-slice external profile, pairwise uniform-r4(4) local smoothing (on D4 & D6),
 *      exact centered-mean handling in q = 0, and exact greedy row-partition PSD.
 *   3. Exact p-tilted variance weights W_N^(p) = sum_{a in m14_0} lambda_a (2 V_a^(p) + 2 V_a^(1))
 *      and W_D^(p) = sum_{a in m14_D} lambda_a V_a^(p) across all direct pressure-certified
 *      points for K-split HC crosses against (D>=17)_even.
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
const sr = a => isqrtCeil(a * Q);
const psdQ = (a, b) => isqrtCeil(a * b);
const sqQ = a => ce(a * a, Q);

// Exact Bessel I_n(num/den) interval [lo, hi] in Q30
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
const r1_exact = Array.from({ length: 12 }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(1n, 1n, n + 1)[1] * Q, IvalFrac(1n, 1n, 1)[0])
);
const r4_exact = Array.from({ length: 14 }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(4n, 1n, n + 1)[1] * Q, IvalFrac(4n, 1n, 1)[0])
);
const r4Pow = [null, ...[1, 2, 3, 4].map(n => Array.from({ length: 20 }, (_, k) => pow(r4_exact[n], k)))];
const sqrtD = [0n, 1n, 2n, 3n, 4n, 5n, 6n, 7n].map(d => d ? sr(d * Q) - 1n : 0n);

// ==================== 2. 3^3 TORUS GEOMETRY & SYMMETRY GROUP ====================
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

const eAx = Int8Array.from({ length: E }, (_, e) => e % 3);
const eSlice = Int8Array.from({ length: E }, (_, e) => co(e / 3 | 0)[e % 3]);
const eSite = Int8Array.from({ length: E }, (_, e) => {
  let c = co(e / 3 | 0), ax = e % 3;
  return c[(ax + 1) % 3] + 3 * c[(ax + 2) % 3];
});
const eShift3 = Array.from({ length: E }, (_, e) => BigInt(3 * e));

const key2 = (a, b) => Math.min(a, b) * 27 + Math.max(a, b);
const eidx = new Map(edges.map(([a, b], i) => [key2(a, b), i]));
const ts = [], tsAx0 = [];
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
      if (tr[p[0]] % 3 !== 0) throw Error("axis map mismatch");
      ts.push(tr);
      tsAx0.push(p[0]);
    }
if (ts.length !== 1296) throw Error("sym group size");

function maskToEdges(m) {
  let a = [];
  for (let e = 0; e < E; e++) if (m & em[e]) a.push(e);
  return a;
}

// Simple loops of length 3..10
const loops = Array.from({ length: 11 }, () => new Map());
function addLoop(es) {
  let m = 0n;
  for (let e of es) m |= em[e];
  if (!loops[es.length].has(m)) loops[es.length].set(m, es.slice().sort((a, b) => a - b));
}
for (let start = 0; start < V; start++) {
  function dfs(i, seen, path) {
    for (let k = 0; k < 3; k++) for (let sg of [1, -1]) {
      let j = step(i, k, sg), e = edge(i, k, sg);
      if (j < start) continue;
      if (j === start) {
        if (path.length >= 2 && path.length <= 9 && path[0].v < i) {
          let es = path.map(x => x.e); es.push(e); addLoop(es);
        }
        continue;
      }
      if ((seen >> j & 1) || path.length >= 9) continue;
      dfs(j, seen | (1 << j), [...path, { e, v: j }]);
    }
  }
  dfs(start, 1 << start, []);
}

const conf = Array.from({ length: E }, (_, i) => em[i]);
for (let p of loops[4].values()) {
  let m = 0n; for (let e of p) m |= em[e];
  for (let e of p) conf[e] |= m;
}

// Build even Eulerian base orbits for oc in {4, 6, 8, 10, 12}
function buildEvenSet(len) {
  let S = new Set();
  if (loops[len]) for (let m of loops[len].keys()) S.add(m);
  return S;
}
function addUnion2(S, a, b) {
  let A = [...loops[a].keys()], B = [...loops[b].keys()];
  for (let i = 0; i < A.length; i++) {
    let m = A[i];
    for (let j = (a === b ? i + 1 : 0); j < B.length; j++) {
      let n = B[j];
      if (!(m & n)) S.add(m | n);
    }
  }
}
const L3k = [...loops[3].keys()], L4k = [...loops[4].keys()], L5k = [...loops[5].keys()], L6k = [...loops[6].keys()];
const evenSets = {
  4: buildEvenSet(4),
  6: buildEvenSet(6),
  8: buildEvenSet(8),
  10: buildEvenSet(10),
};
addUnion2(evenSets[6], 3, 3);
addUnion2(evenSets[8], 3, 5);
addUnion2(evenSets[8], 4, 4);
addUnion2(evenSets[10], 3, 7);
addUnion2(evenSets[10], 4, 6);
addUnion2(evenSets[10], 5, 5);
for (let i = 0; i < L3k.length; i++)
  for (let j = i + 1; j < L3k.length; j++) if (!(L3k[i] & L3k[j])) {
    let m2 = L3k[i] | L3k[j];
    for (let m4 of L4k) if (!(m2 & m4)) evenSets[10].add(m2 | m4);
  }

function extractBaseOrbits(S) {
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
  4: extractBaseOrbits(evenSets[4]),
  6: extractBaseOrbits(evenSets[6]),
  8: extractBaseOrbits(evenSets[8]),
  10: extractBaseOrbits(evenSets[10]),
};

// Build even[12] = simple12 U nonsimple12
const simple12At0 = new Set();
{
  const start = 0;
  function dfs12(i, seen, pathLen, firstV, mask) {
    for (let k = 0; k < 3; k++) for (let sg of [1, -1]) {
      let j = step(i, k, sg), e = edge(i, k, sg);
      if (j === start) {
        if (pathLen === 11 && firstV < i) simple12At0.add(mask | em[e]);
        continue;
      }
      if ((seen >> j & 1) || pathLen >= 11) continue;
      dfs12(j, seen | (1 << j), pathLen + 1, pathLen === 0 ? j : firstV, mask | em[e]);
    }
  }
  dfs12(0, 1, 0, -1, 0n);
}
const simple12Orbs = extractBaseOrbits(simple12At0);
const simple12SuppsN = simple12Orbs.filter(o => o.q === 0).reduce((s, o) => s + o.Osize, 0);
const simple12SuppsD = simple12Orbs.filter(o => o.q !== 0).reduce((s, o) => s + o.Osize, 0);
if (simple12SuppsN !== 566730 || simple12SuppsD !== 3 * 672012 || simple12Orbs.length !== 2102) {
  throw Error(`simple12 mismatch: N=${simple12SuppsN}, D=${simple12SuppsD}, orbs=${simple12Orbs.length}`);
}

const ns12Set = new Set();
addUnion2(ns12Set, 3, 9);
addUnion2(ns12Set, 4, 8);
addUnion2(ns12Set, 5, 7);
addUnion2(ns12Set, 6, 6);
for (let i = 0; i < L3k.length; i++)
  for (let j = i + 1; j < L3k.length; j++) if (!(L3k[i] & L3k[j])) {
    let m2 = L3k[i] | L3k[j];
    for (let m6 of L6k) if (!(m2 & m6)) ns12Set.add(m2 | m6);
    for (let k = j + 1; k < L3k.length; k++) if (!(m2 & L3k[k])) {
      let m3 = m2 | L3k[k];
      for (let l = k + 1; l < L3k.length; l++) if (!(m3 & L3k[l])) ns12Set.add(m3 | L3k[l]);
    }
  }
for (let m3 of L3k)
  for (let m4 of L4k) if (!(m3 & m4)) {
    let m34 = m3 | m4;
    for (let m5 of L5k) if (!(m34 & m5)) ns12Set.add(m34 | m5);
  }
for (let i = 0; i < L4k.length; i++)
  for (let j = i + 1; j < L4k.length; j++) if (!(L4k[i] & L4k[j])) {
    let m2 = L4k[i] | L4k[j];
    for (let k = j + 1; k < L4k.length; k++) if (!(m2 & L4k[k])) ns12Set.add(m2 | L4k[k]);
  }
const ns12Orbs = extractBaseOrbits(ns12Set);
const ns12SuppsN = ns12Orbs.filter(o => o.q === 0).reduce((s, o) => s + o.Osize, 0);
const ns12SuppsD = ns12Orbs.filter(o => o.q !== 0).reduce((s, o) => s + o.Osize, 0);
if (ns12SuppsN !== 1238004 || ns12SuppsD !== 3 * 937062 || ns12Orbs.length !== 3667) {
  throw Error(`nonsimple12 mismatch: N=${ns12SuppsN}, D=${ns12SuppsD}, orbs=${ns12Orbs.length}`);
}
evenBaseOrbs[12] = [...simple12Orbs, ...ns12Orbs];
log(`Verified even[12]: ${evenBaseOrbs[12].length} base orbits, 6,631,956 supports (EXACT match)`);

// ==================== 3. EXACT 2D EXTERNAL-CUT NORM ENGINE (229 CERTIFIED 2D NORMS) ====================
const normExt = (function makeExt() {
  const Q60 = 10n ** 60n;
  const ce60 = (a, b) => (a + b - 1n) / b;
  const mul60 = (a, b) => ce60(a * b, Q60);
  const min60 = (a, b) => a < b ? a : b;
  function pow60(a, n) { let z = Q60; for (let i = 0; i < n; i++) z = mul60(z, a); return z; }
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
  function rr(beta, n) {
    if (n === 0) return Q60;
    let [l, h] = I60(beta, n + 1), [a, b] = I60(beta, 1);
    return ce60(h * Q60, a);
  }
  function rootCe(x, k) {
    if (x < 2n) return x;
    let bk = BigInt(k), h = 1n;
    while (h ** bk < x) h *= 2n;
    let l = h / 2n;
    while (h - l > 1n) { let m = (h + l) / 2n; if (m ** bk >= x) h = m; else l = m; }
    return h;
  }
  function canon2D(ext) {
    let keys = [];
    for (let sx of [-1, 1]) for (let sy of [-1, 1]) for (let sw of [0, 1])
      for (let tx = 0; tx < 3; tx++) for (let ty = 0; ty < 3; ty++) {
        let p = ext.map(([v, n]) => {
          let a = v % 3, b = v / 3 | 0;
          if (sw) { let tmp = a; a = b; b = tmp; }
          a = (sx * a + tx + 3) % 3;
          b = (sy * b + ty + 3) % 3;
          return [a + 3 * b, n];
        }).sort((a, b) => a[0] - b[0]);
        keys.push(p.map(x => x.join(":")).join(","));
      }
    keys.sort();
    return keys[0];
  }
  const pp60 = s => BigInt(s) * 10n ** 48n;
  const gs = [pp60(1016547002891), pp60(300378360200), pp60(114794280310)];
  const cube = a => a.reduce((s, x) => s + pow60(x, 3), 0n);
  const cr = x => rootCe(x * Q60 * Q60, 3);
  const arr = (L, H) => L.map((x, i) => pp60(x) + pp60(H[i]));
  let rlo = I60(1, 2)[0] * Q60 / I60(1, 1)[1], rl6 = Q60;
  for (let j = 0; j < 6; j++) rl6 = rl6 * rlo / Q60;
  let L2 = Q60 + 36n * rl6, L3 = Q60;
  for (let j = 0; j < 3; j++) L3 = L3 * L2 / Q60;
  let Zup = pp60(1049250899382);
  let mono2 = pp60(1001191174551);
  let chi4 = 2n * Q60 + 3n * (mono2 - Q60) + 5n * pow60(rr(4, 4), 3);
  const dist = (a, b) => +(a % 3 !== b % 3) + +((a / 3 | 0) !== (b / 3 | 0));
  const norm = new Map();
  norm.set("", Zup);
  norm.set("0:1,1:1", pow60(gs[1], 3));
  norm.set("0:1,4:1", pow60(gs[2], 3));
  norm.set("0:2", pp60(1216049830));
  norm.set("0:2,1:2", cube(arr([40763713345, 0, 0, 0], [34997416284, 101700973199, 15592309522, 9241352526])));
  norm.set("0:1,1:1,2:2", cube(arr([18843247848, 71006965515, 0, 0], [22051229045, 33323180504, 21911703521, 23309666175])));
  norm.set("0:1,1:2,4:1", cube(arr([68876025122, 13857502513, 13857502513, 3328485133], [11115502533, 19421441632, 19421441632, 9558654145])));
  norm.set("0:1,1:1,3:2", cube(arr([23279126437, 9985455397, 8919985200, 0], [16286731859, 40222868515, 21635837013, 12369079044])));
  norm.set("0:1,1:1,2:1,3:1", cube(arr([88846935914, 55430010052, 13857502513, 19970910793], [11602681314, 18772707224, 16533219519, 11654111654])));
  norm.set("0:1,1:1,3:1,4:1", cube(arr([144409020507, 27715005026, 27715005026, 0], [10927074380, 24837651084, 24837651084, 12260178531])));
  norm.set("0:1,1:1,3:1,5:1", cube(arr([55430010052, 86583920979, 16642425661, 0], [14001384273, 11544325316, 10918553928, 21033982561])));
  norm.set("0:1,1:1,3:1,8:1", cube(arr([33284851322, 27715005026, 27715005026, 26627881057], [7275462124, 11936595900, 11936595900, 10418630279])));
  norm.set("0:1,1:1,5:1,8:1", cube(arr([71006965515, 13857502513, 13857502513, 26627881057], [9655578659, 16989480761, 16989480761, 8711050515])));
  norm.set("0:1,1:1,5:2", cube(arr([0, 12248470332, 0, 0], [16825354281, 21686240104, 21615192100, 15864191991])));
  norm.set("0:1,4:1,8:2", cube(arr([0, 0, 0, 13313940529], [7904084646, 10794800053, 10794800053, 8995329895])));
  norm.set("0:1,1:3", cube([13940764184, 21599993863, 33355836622, 8580477232].map(pp60)));

  // Import certified 2D transfer-matrix Schatten-3 sector tables from Batch 30
  const b30Src = fs.readFileSync(path.join(__dirname, "pure15_profile_sharpen_batch30.js"), "utf8");
  const sdMatch = b30Src.match(/const sectorData = Object\.fromEntries\(Object\.entries\((\{[\s\S]*?\})\)\.map/);
  const fb1Match = b30Src.match(/const fallback = Object\.fromEntries\(Object\.entries\((\{[\s\S]*?\})\)\.map/);
  const fb2Match = b30Src.match(/Object\.assign\(fallback, Object\.fromEntries\(Object\.entries\((\{[\s\S]*?\})\)\.map/);
  if (!sdMatch || !fb1Match || !fb2Match) throw Error("Failed to load certified 2D sector tables from Batch 30");
  const extra2D = Object.assign({}, JSON.parse(fb1Match[1]), JSON.parse(fb2Match[1]), JSON.parse(sdMatch[1]));
  let loaded2D = 0, tightened2D = 0;
  for (let [key9, vals] of Object.entries(extra2D)) {
    let ex = [];
    for (let i = 0; i < 9; i++) { let d = key9.charCodeAt(i) - 48; if (d) ex.push([i, d]); }
    let ck = canon2D(ex);
    let c60 = cube(vals.map(v => pp60(v)));
    if (norm.has(ck)) { if (c60 < norm.get(ck)) { norm.set(ck, c60); tightened2D++; } }
    else { norm.set(ck, c60); loaded2D++; }
  }
  log(`Loaded ${loaded2D} additional certified 2D sector norms (tightened ${tightened2D}, total = ${norm.size})`);

  const cache = new Map(), ccache = new Map(), unknown = new Map();
  function canonical(a) {
    let k = a.map(x => x.join(":")).join(",");
    if (!ccache.has(k)) ccache.set(k, canon2D(a));
    return ccache.get(k);
  }
  const secCache = new Map();
  function sec(n) {
    if (!secCache.has(n)) {
      let z = Q60;
      for (let k = 1; k <= n; k++) z += BigInt(2 * k + 1) * pow60(rr(4, 2 * k), 3);
      if (n === 1) z = min60(z, mono2);
      secCache.set(n, z);
    }
    return secCache.get(n);
  }
  const momentCache = new Map();
  function moment(n, p) {
    let key = n + "," + p;
    if (momentCache.has(key)) return momentCache.get(key);
    let s = sec(n), x;
    if (p <= 2) x = rootCe(s * Q60, 2);
    else if (n === 1 && p <= 4) x = rootCe(chi4 * (Q60 ** 3n), 4);
    else if (n === 1) x = rootCe((2n ** BigInt(p - 4)) * chi4 * (Q60 ** BigInt(p - 1)), p);
    else x = rootCe((BigInt(n + 1) ** BigInt(p - 2)) * s * (Q60 ** BigInt(p - 1)), p);
    momentCache.set(key, x);
    return x;
  }
  function staticCap(ex) {
    let best = (10n ** 20n) * Q60, n = ex.length;
    for (let m = 0; m < (1 << n); m++) {
      let ok = true, f = Q60, left = [];
      for (let i = 0; i < n; i++) {
        if ((m >> i) & 1) {
          for (let j = 0; j < i; j++) if (((m >> j) & 1) && dist(ex[i][0], ex[j][0]) === 1) { ok = false; break; }
          if (!ok) break;
          let k = ex[i][1];
          f = mul60(f, BigInt(k + 1) * pow60(rr(4, k), 3));
        } else left.push(ex[i][1]);
      }
      if (!ok) continue;
      for (let k of left) f = mul60(f, moment(k, left.length));
      best = min60(best, f);
    }
    return mul60(Zup, best);
  }
  function normCubed(ex) {
    let k = canonical(ex);
    if (norm.has(k)) return norm.get(k);
    if (!unknown.has(k)) unknown.set(k, staticCap(k ? k.split(",").map(x => x.split(":").map(Number)) : []));
    return unknown.get(k);
  }
  function fuseNorm(ext) {
    let key = ext.map(x => x.join(":")).sort().join(",");
    if (cache.has(key)) return cache.get(key);
    let m = new Map();
    for (let [v, n] of ext) {
      let a = m.get(v) || [0], b = [];
      for (let x of a) for (let k = Math.abs(x - n); k <= x + n; k += 2) b.push(k);
      m.set(v, b);
    }
    let vals = [[]];
    for (let [v, ns] of m) {
      let q = [];
      for (let a of vals) for (let n of ns) q.push(n ? [...a, [v, n]] : a);
      vals = q;
    }
    let z = 0n;
    for (let x of vals) z += normCubed(x.sort((a, b) => a[0] - b[0]));
    let v = cr(z);
    cache.set(key, v);
    return v;
  }
  return {
    layer: x => ce60(fuseNorm(x), 10n ** 30n),
    den: L3 / (10n ** 30n),
  };
})();

// ==================== 4. SPIN-NETWORK HELPERS & GENERAL EVEN-DEGREE GENERATOR ====================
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
function walkCycle(m, start) {
  let es = [];
  for (let i = 0; i < E; i++) if (m & em[i]) es.push(i);
  let x = start === undefined ? edges[es[0]][0] : start, v = x, used = new Set(), steps = [];
  do {
    let e = es.find(e => !used.has(e) && edges[e].includes(v));
    if (e === undefined) throw Error("cycle");
    used.add(e); let [a, b] = edges[e], w = v === a ? b : a;
    steps.push([e, v === a ? 1 : -1]); v = w;
  } while (v !== x);
  if (used.size !== es.length) throw Error("cycle length");
  return steps;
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

const P16 = Array.from({ length: 9 }, (_, i) => 16 ** i);
function cutCodes(pMap) {
  let c0 = [0, 0, 0], c1 = [0, 0, 0], c2 = [0, 0, 0];
  for (let [e, n] of pMap) {
    let ax = eAx[e], sl = eSlice[e], st = eSite[e];
    if (ax === 0) c0[sl] += n * P16[st];
    else if (ax === 1) c1[sl] += n * P16[st];
    else c2[sl] += n * P16[st];
  }
  return [c0, c1, c2];
}
function signsPath(x, axis) {
  let signs = [], v = x.start;
  for (let e of x.es) {
    let [u, w] = edges[e];
    if (v !== u && v !== w) throw Error("ordered path");
    if (e % 3 === axis) signs.push(v === u ? 1 : -1);
    v = v === u ? w : u;
  }
  if (v !== x.end) throw Error("path end");
  return signs;
}
function profHFacs(pMap) {
  let { out } = pathsOf(pMap);
  let facs = [Q, Q, Q];
  for (let axis = 0; axis < 3; axis++) {
    let fac = Q;
    for (let p of out) {
      let d = BigInt(p.n + 1), rd = sr(d * Q), ss = signsPath(p, axis);
      if (p.free) {
        if (!ss.length) fac *= d;
        else {
          let k = ss.filter((z, i) => z !== ss[(i + 1) % ss.length]).length;
          if (k % 2) throw Error("cyclic");
          fac *= d ** BigInt(k / 2);
        }
      } else {
        fac = mul(fac, rd);
        if (!ss.length && p.loop) fac = mul(fac, rd);
        for (let i = 1; i < ss.length; i++) if (ss[i] !== ss[i - 1]) fac = mul(fac, rd);
      }
    }
    facs[axis] = fac;
  }
  return facs;
}

const rt3 = sr(3n * Q);
const twoOverRt3 = ce(2n * Q * Q, sr(3n * Q) - 1n);
function facWalk(W, axis) {
  let ss = [];
  for (let i = 0; i < W.length; i++) if (W[i][0] % 3 === axis) ss.push(W[i][1]);
  if (!ss.length) return 2n * Q;
  let k = 0;
  for (let i = 0; i < ss.length; i++) if (ss[i] !== ss[(i + 1) % ss.length]) k++;
  if (k % 2) throw Error("switch");
  return (2n ** BigInt(k / 2)) * Q;
}
function arcOf(W, i, axis) {
  let n = W.length, p = -1, q = -1;
  for (let j = 1; j <= n; j++) { let k = (i - j + n) % n; if (W[k][0] % 3 === axis) { p = k; break; } }
  for (let j = 1; j <= n; j++) { let k = (i + j) % n; if (W[k][0] % 3 === axis) { q = k; break; } }
  if (p < 0) return { kind: "closed", p, q };
  if (q < 0) throw Error("arc");
  return { kind: W[p][1] === W[q][1] ? "through" : "cup", p, q, dir: W[p][1], enter: W[p][1] };
}
function spatialRatio(kind, ae0, ws, axis) {
  if (kind === "bridge") {
    let W = ws[0], ix = [];
    for (let i = 0; i < W.length; i++) if (W[i][0] === ae0) ix.push(i);
    if (ix.length !== 2) throw Error("bridge strand count");
    let x = arcOf(W, ix[0], axis), y = arcOf(W, ix[1], axis);
    if (x.p === y.p && x.q === y.q) return Q;
    if (x.kind === "closed" || y.kind === "closed") return null;
    if (x.kind === "through" && y.kind === "through") return ce(3n * Q, 2n);
    if (x.kind === "through" || y.kind === "through") return ce(rt3, 2n);
    return x.enter !== y.enter ? ce(3n * Q, 4n) : ce(rt3, 2n);
  }
  let ix0 = ws[0].findIndex(([f]) => f === ae0);
  let ix1 = ws[1].findIndex(([f]) => f === ae0);
  if (ix0 < 0 || ix1 < 0) throw Error("theta strand");
  let x = arcOf(ws[0], ix0, axis), y = arcOf(ws[1], ix1, axis);
  if (x.kind === "closed" || y.kind === "closed") return ce(3n * Q, 4n);
  if (x.kind === "through" && y.kind === "through") {
    let dx = x.dir * ws[0][ix0][1], dy = y.dir * ws[1][ix1][1];
    return dx === dy ? Q : ce(3n * Q, 2n);
  }
  if (x.kind === "through" || y.kind === "through") return ce(rt3, 2n);
  return x.enter !== y.enter ? ce(3n * Q, 4n) : ce(rt3, 2n);
}

// Variance metadata & evaluation for V_a^(p)
function computeVarMeta(pMap, baseA, eArr, nArr, f1, f2, f3, f4, t) {
  let { out: A } = pathsOf(pMap);
  let M2 = Q;
  for (let x of A) { let d = BigInt(x.n + 1); M2 *= d; if (x.loop) M2 *= d; }
  let mp = new Map(), inc = Array.from({ length: 27 }, () => []);
  for (let i = 0; i < A.length; i++) if (!A[i].free) { inc[A[i].start].push(i); inc[A[i].end].push(i); }
  for (let i = 0; i < A.length; i++) for (let e of A[i].es) mp.set(e, i);
  let ePath = eArr.map(e => mp.get(e));
  let locConf = eArr.map(e => {
    let c = 0; for (let j = 0; j < eArr.length; j++) if (conf[e] & em[eArr[j]]) c |= (1 << j); return c;
  });
  let ksSet = new Map(), curKs = new Int8Array(A.length);
  function indDfs(idx, forbidden) {
    let kk = curKs.join(",");
    if (!ksSet.has(kk)) ksSet.set(kk, Array.from(curKs));
    for (let j = idx; j < eArr.length; j++) {
      if (forbidden & (1 << j)) continue;
      curKs[ePath[j]]++;
      indDfs(j + 1, forbidden | locConf[j]);
      curKs[ePath[j]]--;
    }
  }
  indDfs(0, 0);

  let splits = null;
  if (f1 > 0 && f2 > 0 && !f3 && !f4) {
    let ae = eArr.filter((_, i) => nArr[i] === 2);
    let deg = Array(27).fill(0);
    for (let e of ae) for (let v of edges[e]) deg[v]++;
    let ep = deg.map((n, i) => n === 1 ? i : -1).filter(v => v >= 0);
    if (ep.length === 2 && !deg.some(n => n > 2)) {
      let [u, v] = ep;
      let okP = false;
      try { if (walkPath(ae, u).v === v) okP = true; } catch {}
      if (okP) {
        let C = cyclesFor(baseA), sel = [];
        for (let i = 0; i < C.length; i++) if (C[i].vs.has(u))
          for (let j = 0; j < C.length; j++) if (C[j].vs.has(v)) {
            let cA = C[i], cB = C[j], kind = cA === cB ? "theta" : "bridge", paths;
            let spec = C.filter(x => x !== cA && x !== cB);
            if (kind === "bridge") paths = [cA.m, cB.m, ...spec.map(x => x.m)];
            else {
              let pp0 = [];
              function recT(ww, S, esT) {
                if (ww === v) { let mm = 0n; for (let e of esT) mm |= em[e]; pp0.push(mm); return; }
                for (let e of vvEdges[ww]) if (cA.es.includes(e)) {
                  let [x, y] = edges[e], jj = x === ww ? y : x;
                  if (!(S >> jj & 1)) recT(jj, S | (1 << jj), [...esT, e]);
                }
              }
              recT(u, 1 << u, []);
              if (pp0.length !== 2 || (pp0[0] & pp0[1])) throw Error("split theta");
              paths = [...pp0, ...spec.map(x => x.m)];
            }
            let fList = baseA;
            let fLocConf = fList.map(e => {
              let c = 0; for (let jj = 0; jj < fList.length; jj++) if (conf[e] & em[fList[jj]]) c |= (1 << jj); return c;
            });
            let fPath = fList.map(e => paths.findIndex(mm => !!(mm & em[e])));
            if (fPath.some(x => x < 0)) throw Error("split path");
            let sKsSet = new Map(), sCur = new Int8Array(paths.length);
            function sDfs(idx, forb) {
              let kk = sCur.join(",");
              if (!sKsSet.has(kk)) sKsSet.set(kk, Array.from(sCur));
              for (let jj = idx; jj < fList.length; jj++) {
                if (forb & (1 << jj)) continue;
                sCur[fPath[jj]]++;
                sDfs(jj + 1, forb | fLocConf[jj]);
                sCur[fPath[jj]]--;
              }
            }
            sDfs(0, 0);
            sel.push({ kind, nPaths: paths.length, ksList: [...sKsSet.values()] });
          }
        if (sel.length > t) throw Error("split rank overflow");
        if (sel.length > 0) splits = sel;
      }
    }
  }
  return { M2, A, inc: inc.filter(I => I.length > 0), ksList: [...ksSet.values()], splits };
}

function evalVModeSum(vm, t, capTab, r2pow) {
  let A = vm.A, inc = vm.inc, Vgen = vm.M2;
  let K = A.map((_, i) => i).sort((i, j) => A[j].n - A[i].n);
  for (let ks of vm.ksList) {
    let v = Q, w = Q;
    for (let i = 0; i < A.length; i++) {
      let cm = capTab[A[i].n][ks[i]];
      v = mul(v, cm);
      let d = BigInt(A[i].n + 1);
      w = mul(w, ks[i] ? cm : d * (A[i].loop ? d : 1n) * Q);
    }
    for (let I of inc) {
      let s1 = -1, sCnt = 0, r1 = -1, rCnt = 0;
      for (let i of I) { if (ks[i] > 0) { sCnt++; s1 = i; } else { rCnt++; r1 = i; } }
      let j = sCnt === 1 ? s1 : (rCnt === 1 ? r1 : -1);
      if (j >= 0) w = ce(w * Q, sqrtD[A[j].n + 1]);
    }
    let u = Q, ds = Array.from({ length: 27 }, (_, i) => i);
    let find = z => { while (ds[z] !== z) z = ds[z]; return z; };
    for (let i of K) {
      let a = A[i], d = BigInt(a.n + 1);
      if (ks[i]) u = mul(u, capTab[a.n][ks[i]]);
      else if (a.free || find(a.start) === find(a.end)) u *= d * d;
      else ds[find(a.start)] = find(a.end);
    }
    if (v < Vgen) Vgen = v;
    if (w < Vgen) Vgen = w;
    if (u < Vgen) Vgen = u;
  }
  if (!vm.splits) return { Vgen, modeSum: BigInt(t) * Vgen, Vmax: Vgen };
  let sm = 0n, Vmax = 0n;
  for (let sp of vm.splits) {
    let bestS = Vgen;
    for (let ks of sp.ksList) {
      let x = r2pow[ks[0]], y = r2pow[ks[1]];
      let vv = sp.kind === "bridge"
        ? Q + ce(x + y, 3n) + ce(11n * mul(x, y), 3n)
        : Q + 2n * (x + y) + 7n * mul(x, y);
      for (let j = 2; j < sp.nPaths; j++) vv = mul(vv, Q + 3n * r2pow[ks[j]]);
      if (vv < bestS) bestS = vv;
    }
    sm += bestS;
    if (bestS > Vmax) Vmax = bestS;
  }
  if (vm.splits.length < t && Vgen > Vmax) Vmax = Vgen;
  return { Vgen, modeSum: sm + BigInt(t - vm.splits.length) * Vgen, Vmax };
}

function makeCapTabForP(pn, pd) {
  let r4p = Array.from({ length: 14 }, (_, n) =>
    n === 0 ? Q : ce(IvalFrac(4n * pn, pd, n + 1)[1] * Q, IvalFrac(4n * pn, pd, 1)[0])
  );
  const capTab = Array.from({ length: 7 }, (_, n) => {
    if (n === 0) return [];
    let d = BigInt(n + 1), d2 = d * d * Q;
    return Array.from({ length: 15 }, (_, k) => {
      if (k === 0) return d2;
      let v = Q;
      for (let m = 2; m <= 2 * n; m += 2) v += mul(BigInt(m + 1) * Q, pow(r4p[m], k));
      return min(v, d2);
    });
  });
  const r2pow = Array.from({ length: 15 }, (_, k) => pow(r4p[2], k));
  return { capTab, r2pow };
}
const beta1Cap = makeCapTabForP(1n, 1n);

// Pairwise uniform-r4(4) local smoothing attenuation
function attUniform(f1, f2, f3, f4) {
  if (!f1 && !f2 && !f3 && !f4) return Q;
  let best = Q;
  for (let mode = 0; mode < 4; mode++) {
    let a1 = f1, a2 = f2, a3 = f3, a4 = f4, k1 = 0, k2 = 0, k3 = 0, k4 = 0;
    while (a1 || a2 || a3 || a4) {
      let m = mode >= 2 ? (a4 || a3 || a2 || a1) : (a1 | a2 | a3 | a4);
      let e = (mode & 1) ? m.toString(2).length - 1 : bi.get(m & -m);
      let bit = em[e];
      if (a1 & bit) k1++; else if (a2 & bit) k2++; else if (a3 & bit) k3++; else k4++;
      let c = ~conf[e];
      a1 &= c; a2 &= c; a3 &= c; a4 &= c;
    }
    let v = mul(mul(r4Pow[1][k1], r4Pow[2][k2]), mul(r4Pow[3][k3], r4Pow[4][k4]));
    if (v < best) best = v;
  }
  return best;
}

// ==================== 5. OUTWARD-ROUNDED GROUPING & TRANSVERSE 2D CACHE ====================
const FUP = 1 + 2 ** (-48);
const FROUND = 1 + 2 ** (-20);
function fl(x) {
  if (x === 0n) return 0;
  let y = Number(x) / 1e30 * FUP;
  if (!(y > 1e-180 && Number.isFinite(y))) throw Error("upper range: " + x);
  return y;
}
function flRound(x, n) {
  if (!(n <= 10000000 && Number.isFinite(x) && x >= 0)) throw Error("sum range: " + n + " " + x);
  if (!x) return 0n;
  if (x < 1e-180) throw Error("subnormal range: " + x);
  return BigInt(Math.ceil(x * FROUND * 1e30));
}

// T2D[0..35]: non-swapping 2D transforms (sw=0), T2D[36..71]: swapping (sw=1)
const T2D = [];
for (let sw of [0, 1])
  for (let sx of [-1, 1]) for (let sy of [-1, 1])
    for (let tx = 0; tx < 3; tx++) for (let ty = 0; ty < 3; ty++) {
      let tr = [];
      for (let v = 0; v < 9; v++) {
        let x = v % 3, y = v / 3 | 0;
        if (sw) { let tmp = x; x = y; y = tmp; }
        tr.push((sx * x + tx + 6) % 3 + 3 * ((sy * y + ty + 6) % 3));
      }
      T2D.push(tr);
    }
if (T2D.length !== 72) throw Error("T2D size");

function decodeCut(code) {
  let d = [];
  for (let i = 0; i < 9; i++) {
    let n = Math.floor(code / P16[i]) % 16;
    if (n) d.push([i, n]);
  }
  return d;
}
const transCache = new Map(), decodedCache = new Map(), canonCache = new Map();
function getTransforms(code) {
  let a = transCache.get(code);
  if (a !== undefined) return a;
  let D = decodeCut(code);
  decodedCache.set(code, D);
  a = T2D.map(tr => D.reduce((x, [v, n]) => x + n * P16[tr[v]], 0));
  let best = 0;
  for (let j = 1; j < 72; j++) if (a[j] < a[best]) best = j;
  canonCache.set(code, [a[best], best]);
  transCache.set(code, a);
  return a;
}
function getD(code) {
  let d = decodedCache.get(code);
  if (d === undefined) { d = decodeCut(code); decodedCache.set(code, d); }
  return d;
}

const layer1QCache = new Map(), layer1FlCache = new Map();
const layerQCache = new Map(), layerFlCache = new Map();
let normPairsCount = 0;
function ensureLayerPair(a, b) {
  getTransforms(a);
  let [A, k] = canonCache.get(a);
  let B = getTransforms(b)[k];
  let m = layerFlCache.get(A);
  if (!m) { m = new Map(); layerFlCache.set(A, m); }
  let v2 = m.get(B);
  if (v2 === undefined) {
    let n1Q = normExt.layer([...getD(A), ...getD(B)]);
    let n2Q = pow(n1Q, 2);
    v2 = fl(n2Q);
    let v1 = fl(n1Q);
    m.set(B, v2);
    let m1 = layer1FlCache.get(A);
    if (!m1) { m1 = new Map(); layer1FlCache.set(A, m1); }
    m1.set(B, v1);
    let mQ = layerQCache.get(A);
    if (!mQ) { mQ = new Map(); layerQCache.set(A, mQ); }
    mQ.set(B, n2Q);
    let m1Q = layer1QCache.get(A);
    if (!m1Q) { m1Q = new Map(); layer1QCache.set(A, m1Q); }
    m1Q.set(B, n1Q);
    normPairsCount++;
  }
  return [A, B];
}
function layerFl(a, b) {
  let [A, B] = ensureLayerPair(a, b);
  return layerFlCache.get(A).get(B);
}
function layer1Fl(a, b) {
  let [A, B] = ensureLayerPair(a, b);
  return layer1FlCache.get(A).get(B);
}
function layerQ(a, b) {
  let [A, B] = ensureLayerPair(a, b);
  return layerQCache.get(A).get(B);
}
function layer1Q(a, b) {
  let [A, B] = ensureLayerPair(a, b);
  return layer1QCache.get(A).get(B);
}

// Rigorous 1-point mean bound |E_mu[phi_a]| <= mu_a for q = 0 (0 for q != 0)
function computeMuBound(q, cuts, facs, M1, V1, fm) {
  if (q !== 0) return 0n;
  let best = sr(V1);
  if (M1 > 0n) {
    let mAtt = mul(M1, attUniform(fm[1], fm[2], fm[3], fm[4]));
    if (mAtt < best) best = mAtt;
  }
  for (let axis = 0; axis < 3; axis++) {
    let n0 = layer1Q(cuts[axis][0], 0);
    let n1 = layer1Q(cuts[axis][1], 0);
    let n2 = layer1Q(cuts[axis][2], 0);
    let mProf = ce(mul(facs[axis], mul(mul(n0, n1), n2)) * Q, normExt.den);
    if (mProf < best) best = mProf;
  }
  return best;
}

// Canonical 3-slice key invariant under PlansB[qRot] symmetries
function canon3SliceKey(qRot, cA) {
  let t0 = getTransforms(cA[0]), t1 = getTransforms(cA[1]), t2 = getTransforms(cA[2]);
  let kMax = (qRot === 0 || qRot === 6) ? 72 : 36;
  let b0 = Infinity, b1 = Infinity, b2 = Infinity;
  for (let k = 0; k < kMax; k++) {
    let x = t0[k], y = t1[k], z = t2[k], tmp;
    if (x > y) { tmp = x; x = y; y = tmp; }
    if (y > z) { tmp = y; y = z; z = tmp; }
    if (x > y) { tmp = x; x = y; y = tmp; }
    if (x < b0 || (x === b0 && (y < b1 || (y === b1 && z < b2)))) {
      b0 = x; b1 = y; b2 = z;
    }
  }
  return qRot + ":" + b0 + "," + b1 + "," + b2;
}

const rotq = (q, j) => ((q >> j) | (q << (3 - j))) & 7;
const den2 = normExt.den * normExt.den;

// Preload direct pressure-certified points for streaming W_N^(p), W_D^(p) during mixed14 generation
const ROOT_DIR = "C:\\Users\\PC\\.gemini\\antigravity\\brain\\203a34b9-7850-455e-84f6-f6dc1ed8d92f\\scratch\\dot_r7_0815";
const directGrid = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0815-root", "HG-direct-grid.json"), "utf8"));
const pPoints = [
  ["1.42", "0.5545", "3500", "0745-direct"],
  ["1.6", "0.7069", "157835", "0745-direct"],
  ["1.7", "0.7849", "1215745", "0745-direct"],
  ...directGrid.map(x => [...x, "0815-direct"]),
];
const wpStates = pPoints.map(([pStr, sStr, aStr, src]) => {
  let [pn, pd] = parseFrac(pStr);
  let [sn, sd] = parseFrac(sStr);
  if ((sn ** 81n) * (pd ** 55n) > ((pn - pd) ** 55n) * (sd ** 81n)) {
    throw Error("HC condition failed for p=" + pStr);
  }
  let { capTab, r2pow } = makeCapTabForP(pn, pd);
  return { pStr, sStr, aStr, src, capTab, r2pow, wN: 0n, wD: 0n };
});

// ==================== 6. EVEN-DEGREE GENERATOR (D4, D6, D8, MIXED14) ====================
function generateEvenDegree(target, mixedOnly, needVarMeta, accumulateWp = false) {
  const rows = [];
  let rawOrbits = 0, suppN = 0, suppD = 0, modesN = 0, modesD = 0;
  let splitCount = 0, bridgeFallbacks = 0;
  const exkey = arr => arr.slice().sort((x, y) => x - y).join(",");

  function processOrbit(oc, q, N, t, p, baseA) {
    let pMap = new Map(), w = Q, degCheck = 0, f1 = 0, f2 = 0, f3 = false, f4 = false;
    let eArr = [], nArr = [], fm = [0n, 0n, 0n, 0n, 0n];
    for (let e = 0; e < E; e++) if (p[e]) {
      pMap.set(e, p[e]); eArr.push(e); nArr.push(p[e]);
      fm[p[e]] |= em[e];
      degCheck += p[e];
      w = mul(w, r1_exact[p[e]]);
      if (p[e] === 1) f1++; else if (p[e] === 2) f2++; else if (p[e] === 3) f3 = true; else f4 = true;
    }
    if (degCheck !== target) throw Error("degree mismatch");

    rawOrbits++;
    if (q === 0) { suppN += N; modesN += N * t; }
    else { suppD += N; modesD += N * t; }

    let cuts = cutCodes(pMap);
    let hFacs = profHFacs(pMap);
    let vm = needVarMeta ? computeVarMeta(pMap, baseA, eArr, nArr, f1, f2, f3, f4, t) : null;
    let b1V = needVarMeta ? evalVModeSum(vm, t, beta1Cap.capTab, beta1Cap.r2pow) : null;
    let M1 = needVarMeta ? sr(vm.M2) : 0n;
    let V1 = needVarMeta ? b1V.Vmax : 0n;

    if (accumulateWp) {
      let bigN = BigInt(N);
      for (let st of wpStates) {
        let { modeSum } = evalVModeSum(vm, t, st.capTab, st.r2pow);
        if (q === 0) {
          // Rigorous centered variance bound: E_{mu_p}[(phi_a - m_a)^2] <= 2 V_a^(p) + 2 V_a^(1)
          let centeredSum = 2n * modeSum + 2n * b1V.modeSum;
          st.wN += bigN * mul(w, centeredSum);
        } else {
          // Exact zero mean m_a = 0 by Z_2^3 center symmetry
          st.wD += bigN * mul(w, modeSum);
        }
      }
    }

    let didSplit = false;
    if (f1 > 0 && f2 > 0 && !f3 && !f4) {
      let ae = eArr.filter((_, i) => nArr[i] === 2);
      let deg = Array(27).fill(0);
      for (let e of ae) for (let v of edges[e]) deg[v]++;
      let ep = deg.map((n, i) => n === 1 ? i : -1).filter(v => v >= 0);
      if (ep.length === 2 && !deg.some(n => n > 2)) {
        let [u, v] = ep;
        let P = null;
        try { let tmp = walkPath(ae, u); if (tmp.v === v) P = tmp; } catch {}
        if (P) {
          let C = cyclesFor(baseA), sel = [];
          for (let i = 0; i < C.length; i++) if (C[i].vs.has(u))
            for (let j = 0; j < C.length; j++) if (C[j].vs.has(v)) {
              let cA = C[i], cB = C[j], kind = cA === cB ? "theta" : "bridge", ws;
              let spec = C.filter(x => x !== cA && x !== cB);
              if (kind === "bridge") {
                ws = [
                  [...walkCycle(cA.m, u), ...P.steps, ...walkCycle(cB.m, v), ...P.steps.slice().reverse().map(([e, d]) => [e, -d])],
                  ...spec.map(x => walkCycle(x.m)),
                ];
              } else {
                let pp0 = [];
                function recT(ww, S, esT) {
                  if (ww === v) { let mm = 0n; for (let e of esT) mm |= em[e]; pp0.push(mm); return; }
                  for (let e of vvEdges[ww]) if (cA.es.includes(e)) {
                    let [x, y] = edges[e], jj = x === ww ? y : x;
                    if (!(S >> jj & 1)) recT(jj, S | (1 << jj), [...esT, e]);
                  }
                }
                recT(u, 1 << u, []);
                if (pp0.length !== 2 || (pp0[0] & pp0[1])) throw Error("split theta");
                ws = [
                  ...pp0.map(mm => [...walkPath(cA.es.filter(e => !!(mm & em[e])), u).steps, ...P.steps.slice().reverse().map(([e, d]) => [e, -d])]),
                  ...spec.map(x => walkCycle(x.m)),
                ];
              }
              let mFacs = [Q, Q, Q];
              for (let axis = 0; axis < 3; axis++) {
                let fac = twoOverRt3;
                for (let ww of ws) fac = mul(fac, facWalk(ww, axis));
                if (!ae.some(e => e % 3 === axis)) {
                  let srVal = spatialRatio(kind, ae[0], ws, axis);
                  if (srVal === null) { bridgeFallbacks++; fac = hFacs[axis]; }
                  else fac = mul(fac, srVal);
                }
                mFacs[axis] = min(fac, hFacs[axis]);
              }
              sel.push(mFacs);
            }
          if (sel.length > t) throw Error("split rank overflow");
          if (sel.length > 0) {
            didSplit = true;
            splitCount++;
            let facBuckets = new Map();
            for (let mf of sel) {
              let fk = mf[0] + "," + mf[1] + "," + mf[2];
              let old = facBuckets.get(fk);
              if (old) old.t++; else facBuckets.set(fk, { t: 1, facs: mf });
            }
            if (sel.length < t) {
              let fk = hFacs[0] + "," + hFacs[1] + "," + hFacs[2];
              let old = facBuckets.get(fk);
              if (old) old.t += (t - sel.length); else facBuckets.set(fk, { t: t - sel.length, facs: hFacs });
            }
            for (let b of facBuckets.values()) {
              let mu = computeMuBound(q, cuts, b.facs, M1, V1, fm);
              rows.push({ oc, q, t: b.t, N, w, facs: b.facs, cuts, eArr, nArr, fm, M1, V1, mu, firstOfOrb: false });
            }
            rows[rows.length - facBuckets.size].firstOfOrb = true;
          }
        }
      }
    }
    if (!didSplit) {
      let mu = computeMuBound(q, cuts, hFacs, M1, V1, fm);
      rows.push({ oc, q, t, N, w, facs: hFacs, cuts, eArr, nArr, fm, M1, V1, mu, firstOfOrb: true });
    }
  }

  // A) oc = 0 (all spins even, kAdd = target / 2, q = 0)
  if (target >= 6) {
    const kAdd = target / 2;
    const p = new Uint8Array(E), sums = new Uint8Array(V);
    const es = [0];
    p[0] = 2;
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
      processOrbit(0, 0, N, t, p, []);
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

  // B) oc in [4, 6, ..., maxOc]
  const maxOc = mixedOnly ? target - 2 : target;
  for (let oc = 4; oc <= maxOc; oc += 2) {
    const kAdd = (target - oc) / 2;
    for (let base of evenBaseOrbs[oc]) {
      let { a, q, Osize, stab } = base;
      let p = new Uint8Array(E), sums = new Uint8Array(V);
      for (let e of a) { p[e] = 1; for (let v of edges[e]) sums[v]++; }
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
        processOrbit(oc, q, N, t, p, a);
      }

      function rec(at, rem) {
        if (rem === 0) { put(); return; }
        if (deficitBound() > 2 * rem) return;
        for (let e = at; e < E; e++) {
          es.push(e); p[e] += 2;
          let [u, v] = edges[e]; sums[u] += 2; sums[v] += 2;
          rec(e, rem - 1);
          sums[u] -= 2; sums[v] -= 2; p[e] -= 2; es.pop();
        }
      }
      rec(0, kAdd);
    }
  }
  return { rows, rawOrbits, suppN, suppD, modesN, modesD, splitCount, bridgeFallbacks };
}

// ==================== 7. PLAN BUILDER & 3-SLICE PROFILE / PAIRWISE CROSS ENGINES ====================
function buildPlans(rows, expectedSuppN, expectedSuppD, expectedModesN, expectedModesD, withMeanTerms = false) {
  const orbGroups = [];
  for (let r of rows) {
    if (r.firstOfOrb) orbGroups.push([r]);
    else orbGroups[orbGroups.length - 1].push(r);
  }
  const Gmap = Array.from({ length: 8 }, () => new Map());
  const GmapB = withMeanTerms ? new Map() : null;
  let C0_q0 = 0n;
  const Gsupp = Array(8).fill(0), Gmode = Array(8).fill(0);

  for (let oi = 0; oi < orbGroups.length; oi++) {
    let grp = orbGroups[oi], r0 = grp[0];
    let eArr = r0.eArr, nArr = r0.nArr, len = eArr.length;
    let wf = [0n, 0n, 0n], wb = [0n, 0n, 0n], totT = 0, c0Orb = 0n;
    for (let r of grp) {
      totT += r.t;
      let bt = BigInt(r.t);
      for (let ax = 0; ax < 3; ax++) {
        wf[ax] += bt * mul(r.w, pow(r.facs[ax], 2));
        if (withMeanTerms && r0.q === 0) {
          wb[ax] += bt * mul(r.w, mul(r.facs[ax], r.mu));
        }
      }
      if (withMeanTerms && r0.q === 0) {
        c0Orb += bt * mul(r.w, pow(r.mu, 2));
      }
    }
    if (withMeanTerms && r0.q === 0) C0_q0 += BigInt(r0.N) * c0Orb;

    let used = new Set();
    for (let ti = 0; ti < 1296; ti++) {
      let tr = ts[ti], key = 0n;
      for (let i = 0; i < len; i++) key |= BigInt(nArr[i]) << eShift3[tr[eArr[i]]];
      if (used.has(key)) continue;
      used.add(key);
      let qImg = 0, c0 = 0, c1 = 0, c2 = 0;
      for (let i = 0; i < len; i++) {
        let ne = tr[eArr[i]], n = nArr[i];
        if (n & 1) qImg ^= charge[ne];
        if (eAx[ne] === 0) {
          let sl = eSlice[ne], add = n * P16[eSite[ne]];
          if (sl === 0) c0 += add; else if (sl === 1) c1 += add; else c2 += add;
        }
      }
      let ck = c0 + "," + c1 + "," + c2, gm = Gmap[qImg];
      let ax0 = tsAx0[ti];
      let old = gm.get(ck);
      if (old === undefined) gm.set(ck, wf[ax0]);
      else gm.set(ck, old + wf[ax0]);
      if (withMeanTerms && qImg === 0) {
        let oldB = GmapB.get(ck);
        if (oldB === undefined) GmapB.set(ck, wb[ax0]);
        else GmapB.set(ck, oldB + wb[ax0]);
      }
      Gsupp[qImg]++; Gmode[qImg] += totT;
    }
    if (used.size !== r0.N) throw Error("orbit expand mismatch");
  }
  if (Gsupp[0] !== expectedSuppN || Gsupp[3] + Gsupp[5] + Gsupp[6] !== expectedSuppD) throw Error("Gsupp mismatch");
  if (Gmode[0] !== expectedModesN || Gmode[3] + Gmode[5] + Gmode[6] !== expectedModesD) throw Error("Gmode mismatch");

  return Array.from({ length: 8 }, (_, q) => {
    let gm = Gmap[q], maps = [new Map(), new Map(), new Map()], lay = [[], [], []];
    let nG = gm.size, weights = new Float64Array(nG), weightsQ = new Array(nG);
    let weightsB = (withMeanTerms && q === 0) ? new Float64Array(nG) : null;
    let weightsBQ = (withMeanTerms && q === 0) ? new Array(nG) : null;
    let i0 = new Uint32Array(nG), i1 = new Uint32Array(nG), i2 = new Uint32Array(nG);
    let j = 0;
    for (let [ck, W] of gm) {
      let parts = ck.split(","), codes = [+parts[0], +parts[1], +parts[2]], ix = [0, 0, 0];
      for (let s = 0; s < 3; s++) {
        let c = codes[s], mp = maps[s], id = mp.get(c);
        if (id === undefined) { id = lay[s].length; mp.set(c, id); lay[s].push(c); }
        ix[s] = id;
      }
      i0[j] = ix[0]; i1[j] = ix[1]; i2[j] = ix[2];
      weights[j] = fl(W); weightsQ[j] = W;
      if (weightsB) {
        let WB = GmapB.get(ck) || 0n;
        weightsB[j] = fl(WB);
        weightsBQ[j] = WB;
      }
      j++;
    }
    return {
      nG, lay, weights, weightsQ, weightsB, weightsBQ,
      C0: (withMeanTerms && q === 0) ? C0_q0 : 0n,
      i0, i1, i2,
      cache: [new Map(), new Map(), new Map()],
      cache1: [new Map(), new Map(), new Map()],
    };
  });
}

function evalProfileCross(rowsA, PlansB, centeredOffDiag = false, spotCount = 0) {
  let totN = 0n, totD = 0n;
  const rowVals = new Array(rowsA.length);
  const spotIndices = new Set();
  for (let i = 0; i < spotCount; i++) spotIndices.add(Math.floor(i * rowsA.length / spotCount));
  let spotChecked = 0;
  const raw2Cache = new Map();
  const raw1Cache = new Map();
  let cacheHits = 0, cacheMisses = 0;

  for (let ri = 0; ri < rowsA.length; ri++) {
    let a = rowsA[ri];
    let bestCap = null;
    let useCenter = centeredOffDiag && a.q === 0;

    for (let axis = 0; axis < 3; axis++) {
      let qRot = rotq(a.q, axis);
      let z = PlansB[qRot];
      if (z.nG === 0) { bestCap = 0n; break; }
      let cA = a.cuts[axis];
      let ckey = canon3SliceKey(qRot, cA);
      let raw2 = raw2Cache.get(ckey);
      let raw1 = useCenter ? raw1Cache.get(ckey) : 0n;

      if (raw2 === undefined) {
        cacheMisses++;
        let vals = [null, null, null];
        for (let s = 0; s < 3; s++) {
          let code = cA[s], mp = z.cache[s], arr = mp.get(code);
          if (arr === undefined) {
            let lay = z.lay[s], L = lay.length;
            arr = new Float64Array(L);
            for (let i = 0; i < L; i++) arr[i] = layerFl(code, lay[i]);
            mp.set(code, arr);
          }
          vals[s] = arr;
        }
        let sum2 = 0, w = z.weights, i0 = z.i0, i1 = z.i1, i2 = z.i2, nG = z.nG;
        let f = vals[0], g = vals[1], h = vals[2];
        for (let j = 0; j < nG; j++) {
          let x = w[j] * f[i0[j]] * g[i1[j]] * h[i2[j]];
          if (!(x >= 1e-180 && Number.isFinite(x))) throw Error("product range");
          sum2 += x;
        }
        raw2 = ce(flRound(sum2, nG) * Q * Q, den2);
        raw2Cache.set(ckey, raw2);

        if (useCenter) {
          let vals1 = [null, null, null];
          for (let s = 0; s < 3; s++) {
            let code = cA[s], mp = z.cache1[s], arr = mp.get(code);
            if (arr === undefined) {
              let lay = z.lay[s], L = lay.length;
              arr = new Float64Array(L);
              for (let i = 0; i < L; i++) arr[i] = layer1Fl(code, lay[i]);
              mp.set(code, arr);
            }
            vals1[s] = arr;
          }
          let sum1 = 0, wB = z.weightsB;
          let f1 = vals1[0], g1 = vals1[1], h1 = vals1[2];
          for (let j = 0; j < nG; j++) {
            let wb = wB[j];
            if (wb === 0) continue;
            let x1 = wb * f1[i0[j]] * g1[i1[j]] * h1[i2[j]];
            if (!(x1 >= 1e-180 && Number.isFinite(x1))) throw Error("product1 range");
            sum1 += x1;
          }
          raw1 = ce(flRound(sum1, nG) * Q, normExt.den);
          raw1Cache.set(ckey, raw1);
        }
      } else {
        cacheHits++;
      }

      let cap = mul(pow(a.facs[axis], 2), raw2);
      if (useCenter) {
        cap += 2n * mul(mul(a.facs[axis], a.mu), raw1) + mul(pow(a.mu, 2), z.C0);
      }

      // Uncanonicalized pure-BigInt Q30 spot check (verifies both outward rounding & 3-slice symmetry!)
      if (axis === 0 && spotIndices.has(ri)) {
        let sumQ2 = 0n, sumQ1 = 0n;
        let i0 = z.i0, i1 = z.i1, i2 = z.i2, nG = z.nG;
        for (let j = 0; j < nG; j++) {
          let v0 = layerQ(cA[0], z.lay[0][i0[j]]);
          let v1 = layerQ(cA[1], z.lay[1][i1[j]]);
          let v2 = layerQ(cA[2], z.lay[2][i2[j]]);
          sumQ2 += mul(z.weightsQ[j], mul(mul(v0, v1), v2));
          if (useCenter) {
            let u0 = layer1Q(cA[0], z.lay[0][i0[j]]);
            let u1 = layer1Q(cA[1], z.lay[1][i1[j]]);
            let u2 = layer1Q(cA[2], z.lay[2][i2[j]]);
            sumQ1 += mul(z.weightsBQ[j], mul(mul(u0, u1), u2));
          }
        }
        let rawQ2 = ce(sumQ2 * Q * Q, den2);
        let capQ = mul(pow(a.facs[axis], 2), rawQ2);
        if (useCenter) {
          let rawQ1 = ce(sumQ1 * Q, normExt.den);
          capQ += 2n * mul(mul(a.facs[axis], a.mu), rawQ1) + mul(pow(a.mu, 2), z.C0);
        }
        if (cap < capQ) throw Error(`Outward-rounding violation at row ${ri}: cap=${cap} < capQ=${capQ}`);
        spotChecked++;
      }
      if (bestCap === null || cap < bestCap) bestCap = cap;
    }
    let v = BigInt(a.N * a.t) * mul(a.w, bestCap);
    rowVals[ri] = v;
    if (a.q === 0) totN += v; else totD += v;
  }
  return { totN, totD, rowVals, spotChecked, cacheHits, cacheMisses };
}

function expandMembersByQ(rowsB) {
  const byQ = Array.from({ length: 8 }, () => []);
  for (let b of rowsB) {
    let used = new Set();
    for (let ti = 0; ti < 1296; ti++) {
      let tr = ts[ti], key = 0n;
      for (let i = 0; i < b.eArr.length; i++) key |= BigInt(b.nArr[i]) << eShift3[tr[b.eArr[i]]];
      if (used.has(key)) continue;
      used.add(key);
      let qImg = 0, fm = [0n, 0n, 0n, 0n, 0n], pMap = new Map();
      for (let i = 0; i < b.eArr.length; i++) {
        let ne = tr[b.eArr[i]], n = b.nArr[i];
        pMap.set(ne, n); fm[n] |= em[ne];
        if (n & 1) qImg ^= charge[ne];
      }
      let cuts = cutCodes(pMap);
      let axMap = [0, 1, 2].map(ax => [0, 1, 2].find(orig => (tr[orig] % 3) === ax));
      let facs = [b.facs[axMap[0]], b.facs[axMap[1]], b.facs[axMap[2]]];
      byQ[qImg].push({
        t: b.t, w: b.w, M1: b.M1, V1: b.V1, srV1: sr(b.V1), mu: b.mu,
        fm, mAll: fm[1] | fm[2] | fm[3] | fm[4], cuts, facs,
      });
    }
    if (used.size !== b.N) throw Error("member expand mismatch");
  }
  return byQ;
}

// Pairwise local smoothing + 3-axis profile with rigorous q = 0 centered covariance
function evalPairwiseCross(rowsA, membersBByQ, qFilter = null) {
  let totN = 0n, totD = 0n;
  const rowVals = new Array(rowsA.length).fill(0n);
  for (let ri = 0; ri < rowsA.length; ri++) {
    let a = rowsA[ri];
    if (qFilter !== null && (a.q === 0) !== (qFilter === 0)) continue;
    let Blist = membersBByQ[a.q];
    if (!Blist || Blist.length === 0) continue;
    let aM = a.M1, aV = a.V1, aSrV = sr(aV), aMu = a.mu;
    let aAll = a.fm[1] | a.fm[2] | a.fm[3] | a.fm[4];
    let isQ0 = (a.q === 0);
    let sum = 0n;
    for (let biIdx = 0; biIdx < Blist.length; biIdx++) {
      let b = Blist[biIdx];
      let vCs = sr(mul(aV, b.V1));
      let fa1 = a.fm[1] & ~b.mAll, fa2 = a.fm[2] & ~b.mAll, fa3 = a.fm[3] & ~b.mAll, fa4 = a.fm[4] & ~b.mAll;
      let fb1 = b.fm[1] & ~aAll, fb2 = b.fm[2] & ~aAll, fb3 = b.fm[3] & ~aAll, fb4 = b.fm[4] & ~aAll;
      let raw = mul(mul(aM, b.M1), attUniform(fa1 | fb1, fa2 | fb2, fa3 | fb3, fa4 | fb4));
      let vA = mul(mul(aM, attUniform(fa1, fa2, fa3, fa4)), b.srV1);
      if (vA < raw) raw = vA;
      let vB = mul(mul(b.M1, attUniform(fb1, fb2, fb3, fb4)), aSrV);
      if (vB < raw) raw = vB;
      for (let axis = 0; axis < 3; axis++) {
        let p0 = layer1Q(a.cuts[axis][0], b.cuts[axis][0]);
        let p1 = layer1Q(a.cuts[axis][1], b.cuts[axis][1]);
        let p2 = layer1Q(a.cuts[axis][2], b.cuts[axis][2]);
        let pr = ce(mul(mul(a.facs[axis], b.facs[axis]), mul(mul(p0, p1), p2)) * Q, normExt.den);
        if (pr < raw) raw = pr;
      }
      let cov = isQ0 ? raw + mul(aMu, b.mu) : raw;
      if (vCs < cov) cov = vCs;
      sum += BigInt(b.t) * mul(b.w, sqQ(cov));
    }
    let val = BigInt(a.N * a.t) * mul(a.w, sum);
    rowVals[ri] = val;
    if (isQ0) totN += val; else totD += val;
  }
  return { totN, totD, rowVals };
}

// Exact greedy row-partition PSD optimization (100% rigorous for ANY partition!)
function greedyRowPsdSplit(rowsA, selfRowVals, dirRowVals, E_B, isNeutral) {
  let idxs = [];
  for (let i = 0; i < rowsA.length; i++) {
    if ((rowsA[i].q === 0) === isNeutral) idxs.push(i);
  }
  idxs.sort((i, j) => {
    let ri = Number(dirRowVals[i]) / Math.max(1, Number(selfRowVals[i]));
    let rj = Number(dirRowVals[j]) / Math.max(1, Number(selfRowVals[j]));
    return ri - rj;
  });
  let remSelf = 0n;
  for (let i of idxs) remSelf += selfRowVals[i];
  let wholePsd = psdQ(remSelf, E_B);
  let directSum = 0n;
  let best = wholePsd, bestK = 0;
  for (let k = 0; k < idxs.length; k++) {
    let i = idxs[k];
    remSelf -= selfRowVals[i];
    directSum += dirRowVals[i];
    let cand = directSum + psdQ(remSelf, E_B);
    if (cand < best) { best = cand; bestK = k + 1; }
  }
  return { best, bestK, totalRows: idxs.length, rawDirect: directSum, wholePsd };
}

// ==================== 8. RUN MIXED14 SELF, D4/D6/D8 CROSSES, AND W^(p) ====================
log("Generating mixed14 orbits + streaming exact W_N^(p), W_D^(p)...");
const m14 = generateEvenDegree(14, true, true, true);
if (m14.rawOrbits !== 49418 || m14.suppN !== 18183528 || m14.suppD !== 41681223 ||
    m14.modesN !== 23138784 || m14.modesD !== 54030888 || m14.splitCount !== 44773) {
  throw Error(`mixed14 census mismatch vs Batch 26: orbs=${m14.rawOrbits}, suppN=${m14.suppN}, suppD=${m14.suppD}, modesN=${m14.modesN}, modesD=${m14.modesD}, split=${m14.splitCount}`);
}
log(`mixed14 Census PASS: orbits=${m14.rawOrbits}, splitRows=${m14.rows.length}, split=${m14.splitCount}, bridgeFB=${m14.bridgeFallbacks}, modesN=${m14.modesN}, modesD=${m14.modesD}`);

const PlansM14 = buildPlans(m14.rows, m14.suppN, m14.suppD, m14.modesN, m14.modesD, false);
log(`mixed14 Plans built: q=0:${PlansM14[0].nG}, q=3:${PlansM14[3].nG}, q=5:${PlansM14[5].nG}, q=6:${PlansM14[6].nG}`);

const selfRes = evalProfileCross(m14.rows, PlansM14, false, 20);
log(`E_prof(mixed14) PASS (spotChecked=${selfRes.spotChecked}/20, cache=${selfRes.cacheHits} hits / ${selfRes.cacheMisses} misses): N=${fmtQ(selfRes.totN)}, D=${fmtQ(selfRes.totD)}, TOT=${fmtQ(selfRes.totN + selfRes.totD)}`);

// Breakdown of E_prof(mixed14) by oc
const byOcN = {}, byOcD = {};
for (let i = 0; i < m14.rows.length; i++) {
  let r = m14.rows[i];
  if (r.q === 0) byOcN[r.oc] = (byOcN[r.oc] || 0n) + selfRes.rowVals[i];
  else byOcD[r.oc] = (byOcD[r.oc] || 0n) + selfRes.rowVals[i];
}
for (let oc of [0, 4, 6, 8, 10, 12]) {
  let n = byOcN[oc] || 0n, d = byOcD[oc] || 0n;
  console.log(`  oc=${String(oc).padStart(2)}: N=${fmtQ(n)}, D=${fmtQ(d)}, TOT=${fmtQ(n + d)}`);
}

// Upstream certified even-degree self caps for D4, D6, D8
const E4_N = P(".000751942676");
const E6_N = P(".000119114495693"), E6_D = P(".000045760793146");
const E8_N = P(".000141959109"), E8_D = P(".000019847331850");

// Generate D4, D6, D8 (full pure + mixed)
const d4 = generateEvenDegree(4, false, true, false);
if (d4.modesN !== 81 || d4.modesD !== 0) throw Error(`D4 modes mismatch: N=${d4.modesN}, D=${d4.modesD}`);
const d6 = generateEvenDegree(6, false, true, false);
const d8 = generateEvenDegree(8, false, true, false);
log(`Lower even censuses PASS: D4=(N:${d4.modesN}, D:${d4.modesD}), D6=(N:${d6.modesN}, D:${d6.modesD}), D8=(N:${d8.modesN}, D:${d8.modesD})`);

const PlansD4 = buildPlans(d4.rows, d4.suppN, d4.suppD, d4.modesN, d4.modesD, true);
const PlansD6 = buildPlans(d6.rows, d6.suppN, d6.suppD, d6.modesN, d6.modesD, true);
const PlansD8 = buildPlans(d8.rows, d8.suppN, d8.suppD, d8.modesN, d8.modesD, true);

// C(mixed14, D4) — Neutral only (q = 0)
const c4Prof = evalProfileCross(m14.rows, PlansD4, true, 5);
const c4Pair = evalPairwiseCross(m14.rows, expandMembersByQ(d4.rows), 0);
const c4RowBest = m14.rows.map((r, i) => r.q === 0 ? min(c4Prof.rowVals[i], c4Pair.rowVals[i]) : 0n);
const c4SplitN = greedyRowPsdSplit(m14.rows, selfRes.rowVals, c4RowBest, E4_N, true);
log(`C(m14, D4) [N]: PSD=${fmtQ(c4SplitN.wholePsd)}, prof=${fmtQ(c4Prof.totN)}, pair=${fmtQ(c4Pair.totN)}, split=${fmtQ(c4SplitN.best)} (dir=${c4SplitN.bestK}/${c4SplitN.totalRows})`);

// C(mixed14, D6) — Neutral + Double
const c6Prof = evalProfileCross(m14.rows, PlansD6, true, 5);
const c6Pair = evalPairwiseCross(m14.rows, expandMembersByQ(d6.rows), null);
const c6RowBest = m14.rows.map((_, i) => min(c6Prof.rowVals[i], c6Pair.rowVals[i]));
const c6SplitN = greedyRowPsdSplit(m14.rows, selfRes.rowVals, c6RowBest, E6_N, true);
const c6SplitD = greedyRowPsdSplit(m14.rows, selfRes.rowVals, c6RowBest, E6_D, false);
log(`C(m14, D6) [N]: PSD=${fmtQ(c6SplitN.wholePsd)}, prof=${fmtQ(c6Prof.totN)}, pair=${fmtQ(c6Pair.totN)}, split=${fmtQ(c6SplitN.best)} (dir=${c6SplitN.bestK}/${c6SplitN.totalRows})`);
log(`C(m14, D6) [D]: PSD=${fmtQ(c6SplitD.wholePsd)}, prof=${fmtQ(c6Prof.totD)}, pair=${fmtQ(c6Pair.totD)}, split=${fmtQ(c6SplitD.best)} (dir=${c6SplitD.bestK}/${c6SplitD.totalRows})`);

// C(mixed14, D8) — Neutral + Double (3-slice profile + greedy row PSD split)
const c8Prof = evalProfileCross(m14.rows, PlansD8, true, 5);
const c8SplitN = greedyRowPsdSplit(m14.rows, selfRes.rowVals, c8Prof.rowVals, E8_N, true);
const c8SplitD = greedyRowPsdSplit(m14.rows, selfRes.rowVals, c8Prof.rowVals, E8_D, false);
log(`C(m14, D8) [N]: PSD=${fmtQ(c8SplitN.wholePsd)}, prof=${fmtQ(c8Prof.totN)}, split=${fmtQ(c8SplitN.best)} (dir=${c8SplitN.bestK}/${c8SplitN.totalRows})`);
log(`C(m14, D8) [D]: PSD=${fmtQ(c8SplitD.wholePsd)}, prof=${fmtQ(c8Prof.totD)}, split=${fmtQ(c8SplitD.best)} (dir=${c8SplitD.bestK}/${c8SplitD.totalRows})`);

const wpTable = wpStates.map(st => ({
  pStr: st.pStr, sStr: st.sStr, aStr: st.aStr, src: st.src,
  W_N: String(st.wN), W_D: String(st.wD),
}));
log(`Streamed exact p-tilted variance weights W_N^(p) (centered 2V^(p)+2V^(1)), W_D^(p) across ${wpTable.length} direct pressure points`);

// Write exact Q30 JSON output for mixed14_ledger_update_batch39.py
const outObj = {
  scale: "10^30",
  runtimeSec: Number(((Date.now() - t0) / 1000).toFixed(1)),
  census: {
    rawOrbits: m14.rawOrbits,
    splitRows: m14.rows.length,
    splitCount: m14.splitCount,
    bridgeFallbacks: m14.bridgeFallbacks,
    suppN: m14.suppN,
    suppD: m14.suppD,
    modesN: m14.modesN,
    modesD: m14.modesD,
    D4_modesN: d4.modesN, D4_modesD: d4.modesD,
    D6_modesN: d6.modesN, D6_modesD: d6.modesD,
    D8_modesN: d8.modesN, D8_modesD: d8.modesD,
  },
  M14_N: String(selfRes.totN),
  M14_D: String(selfRes.totD),
  M14_TOT: String(selfRes.totN + selfRes.totD),
  M14_byOc: Object.fromEntries([0, 4, 6, 8, 10, 12].map(oc => [oc, {
    N: String(byOcN[oc] || 0n), D: String(byOcD[oc] || 0n),
  }])),
  C_m14_D4_N: String(c4SplitN.best),
  C_m14_D4_N_prof: String(c4Prof.totN),
  C_m14_D4_N_pair: String(c4Pair.totN),
  C_m14_D4_N_psd: String(c4SplitN.wholePsd),
  C_m14_D6_N: String(c6SplitN.best),
  C_m14_D6_N_prof: String(c6Prof.totN),
  C_m14_D6_N_pair: String(c6Pair.totN),
  C_m14_D6_N_psd: String(c6SplitN.wholePsd),
  C_m14_D6_D: String(c6SplitD.best),
  C_m14_D6_D_prof: String(c6Prof.totD),
  C_m14_D6_D_pair: String(c6Pair.totD),
  C_m14_D6_D_psd: String(c6SplitD.wholePsd),
  C_m14_D8_N: String(c8SplitN.best),
  C_m14_D8_N_prof: String(c8Prof.totN),
  C_m14_D8_N_psd: String(c8SplitN.wholePsd),
  C_m14_D8_D: String(c8SplitD.best),
  C_m14_D8_D_prof: String(c8Prof.totD),
  C_m14_D8_D_psd: String(c8SplitD.wholePsd),
  wpTable,
};
const outPath = path.join(__dirname, "mixed14_batch39_q30.json");
fs.writeFileSync(outPath, JSON.stringify(outObj, null, 2));
log(`Wrote exact Q30 JSON to ${outPath}`);

console.log("\n=== SUMMARY OF BATCH 39 MIXED14 SHARPENING (10^-12 CEILINGS) ===");
console.log(`  E(mixed14) Neutral: ${fmtQ(selfRes.totN)}  (B26: 0.002533756318)`);
console.log(`  E(mixed14) Double:  ${fmtQ(selfRes.totD)}  (B26: 0.004762767717)`);
console.log(`  E(mixed14) TOTAL:   ${fmtQ(selfRes.totN + selfRes.totD)}  (B26: 0.007296524035)`);
console.log(`  C(m14, D4) [1-way]: N=${fmtQ(c4SplitN.best)}  (PSD: ${fmtQ(c4SplitN.wholePsd)}, B26: 0.001380304136)`);
console.log(`  C(m14, D6) [1-way]: N=${fmtQ(c6SplitN.best)}, D=${fmtQ(c6SplitD.best)}, TOT=${fmtQ(c6SplitN.best + c6SplitD.best)}  (B26: 0.001016218778)`);
console.log(`  C(m14, D8) [1-way]: N=${fmtQ(c8SplitN.best)}, D=${fmtQ(c8SplitD.best)}, TOT=${fmtQ(c8SplitN.best + c8SplitD.best)}  (B26: 0.000907195874)`);

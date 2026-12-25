#!/usr/bin/env node
"use strict";
/**
 * Batch 37 — Exact Directed-Rounding 3-Slice External-Profile & Direct Lower-Cross
 * Sharpening of `mixed13` on the 3^3 SU(2) Wilson Lattice at beta = 1.
 *
 * 100% rigorous directed-rounding arithmetic:
 *   - Exact BigInt Q30 arithmetic (Q = 10^30, upward ceilings ce(a,b)=(a+b-1n)/b,
 *     exact integer isqrtCeil, final outputs in 10^-12).
 *   - Positive outward-rounded Float64 summation (FUP = 1+2^-48, FROUND = 1+2^-20,
 *     normal-range guard >= 1e-180, term count <= 10^7), spot-checked against pure
 *     BigInt Q30 arithmetic (asserting float_up >= exact_bigint on every checked row).
 *
 * Outputs exact Q30 JSON (`mixed13_batch37_q30.json`) for `mixed13_ledger_update_batch37.py`:
 *   1. Exact E_prof(mixed13, mixed13) by sector (Single & Triple) using all 229
 *      certified 2D transfer-matrix Schatten-3 norms + splitModes theta/bridge factors.
 *   2. Exact direct crosses C(mixed13, D3), C(mixed13, D5), C(mixed13, D7) combining
 *      3-slice external profile, pairwise uniform-r4(4) local smoothing (on D3 & D5),
 *      and exact greedy row-partition PSD optimization.
 *   3. Exact p-tilted variance weights W_S^(p) = sum_{a in mixed13_S} lambda_a V_a^(p)
 *      and W_T^(p) across all direct pressure-certified points for K-split HC crosses
 *      against (D>=17)_odd.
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
function combineQ(...xs) { let s = 0n; for (let x of xs) s += sr(x); return sqQ(s); }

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
const r1_exact = Array.from({ length: 10 }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(1n, 1n, n + 1)[1] * Q, IvalFrac(1n, 1n, 1)[0])
);
const r4_exact = Array.from({ length: 10 }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(4n, 1n, n + 1)[1] * Q, IvalFrac(4n, 1n, 1)[0])
);
const r4Pow = [null, ...[1, 2, 3, 4].map(n => Array.from({ length: 20 }, (_, k) => pow(r4_exact[n], k)))];
const sqrtD = [0n, 1n, 2n, 3n, 4n, 5n].map(d => d ? sr(d * Q) - 1n : 0n);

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

// Simple loops of length 3..11
const loops = Array.from({ length: 12 }, () => new Map());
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
        if (path.length >= 2 && path.length <= 10 && path[0].v < i) {
          let es = path.map(x => x.e); es.push(e); addLoop(es);
        }
        continue;
      }
      if ((seen >> j & 1) || path.length >= 10) continue;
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

const odd = { 3: new Map(loops[3]), 5: new Map(loops[5]), 7: new Map(loops[7]), 9: new Map(loops[9]), 11: new Map(loops[11]) };
function union2(a, b, target) {
  let A = [...loops[a]], B = [...loops[b]];
  for (let i = 0; i < A.length; i++) {
    let [m, x] = A[i];
    for (let j = (a === b ? i + 1 : 0); j < B.length; j++) {
      let [n, y] = B[j];
      if (!(m & n)) { let z = m | n; if (!odd[target].has(z)) odd[target].set(z, [...x, ...y]); }
    }
  }
}
union2(3, 4, 7); union2(3, 6, 9); union2(4, 5, 9);
union2(3, 8, 11); union2(4, 7, 11); union2(5, 6, 11);
const L3 = [...loops[3]], L4 = [...loops[4]], L5 = [...loops[5]];
for (let i = 0; i < L3.length; i++)
  for (let j = i + 1; j < L3.length; j++) if (!(L3[i][0] & L3[j][0])) {
    let m2 = L3[i][0] | L3[j][0];
    for (let k = j + 1; k < L3.length; k++) if (!(m2 & L3[k][0])) {
      let z = m2 | L3[k][0]; if (!odd[9].has(z)) odd[9].set(z, [...L3[i][1], ...L3[j][1], ...L3[k][1]]);
    }
    for (let [m5, x5] of L5) if (!(m2 & m5)) {
      let z = m2 | m5; if (!odd[11].has(z)) odd[11].set(z, [...L3[i][1], ...L3[j][1], ...x5]);
    }
  }
for (let i = 0; i < L4.length; i++)
  for (let j = i + 1; j < L4.length; j++) if (!(L4[i][0] & L4[j][0])) {
    let m2 = L4[i][0] | L4[j][0];
    for (let [m3, x3] of L3) if (!(m2 & m3)) {
      let z = m2 | m3; if (!odd[11].has(z)) odd[11].set(z, [...L4[i][1], ...L4[j][1], ...x3]);
    }
  }
if (odd[11].size !== 1748223) throw Error("odd[11] mismatch: " + odd[11].size);
log("Enumerated odd Eulerian bases (odd[11] = 1,748,223 verified)");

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

// ==================== 4. SPIN-NETWORK HELPERS & GENERAL ODD-DEGREE GENERATOR ====================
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

// Compute M2, ksList, and splitInfo for variance V_a^(p) at any p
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
  let r4p = Array.from({ length: 10 }, (_, n) =>
    n === 0 ? Q : ce(IvalFrac(4n * pn, pd, n + 1)[1] * Q, IvalFrac(4n * pn, pd, 1)[0])
  );
  const capTab = Array.from({ length: 5 }, (_, n) => {
    if (n === 0) return [];
    let d = BigInt(n + 1), d2 = d * d * Q;
    return Array.from({ length: 14 }, (_, k) => {
      if (k === 0) return d2;
      let v = Q;
      for (let m = 2; m <= 2 * n; m += 2) v += mul(BigInt(m + 1) * Q, pow(r4p[m], k));
      return min(v, d2);
    });
  });
  const r2pow = Array.from({ length: 14 }, (_, k) => pow(r4p[2], k));
  return { capTab, r2pow };
}
const beta1Cap = makeCapTabForP(1n, 1n);

function generateOddDegree(target, mixedOnly, needVarMeta) {
  const rows = [], orbMetas = [];
  let rawOrbits = 0, suppS = 0, suppT = 0, modesS = 0, modesT = 0;
  let splitCount = 0, bridgeFallbacks = 0;
  const ocs = [3, 5, 7, 9, 11].filter(oc => mixedOnly ? oc < target : oc <= target);

  for (let oc of ocs) {
    const kAdd = (target - oc) / 2;
    const seenBase = new Set();
    for (let [m, a] of odd[oc]) {
      if (seenBase.has(m)) continue;
      let O = new Set(), stab = [];
      for (let tr of ts) {
        let z = 0n; for (let e of a) z |= em[tr[e]];
        O.add(z); if (z === m) stab.push(tr);
      }
      for (let z of O) seenBase.add(z);
      if (O.size * stab.length !== ts.length) throw Error("stabilizer");
      let q = 0; for (let e of a) q ^= charge[e];
      if (q !== 1 && q !== 2 && q !== 4 && q !== 7) throw Error("odd charge " + q);

      let p = new Uint8Array(E), sums = new Uint8Array(V);
      for (let e of a) { p[e] = 1; for (let v of edges[e]) sums[v]++; }
      let es = [], Exseen = new Set();
      const exkey = arr => arr.slice().sort((x, y) => x - y).join(",");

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
        let N = O.size * EO.size;

        let t = 1;
        for (let v = 0; v < V; v++) {
          if (sums[v] === 0) continue;
          let ns = []; for (let e of vvEdges[v]) if (p[e]) ns.push(p[e]);
          t *= mult(ns);
        }
        if (t <= 0) throw Error("zero intertwiner");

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
        if (q === 7) { suppT += N; modesT += N * t; }
        else { suppS += N; modesS += N * t; }

        let cuts = cutCodes(pMap);
        let hFacs = profHFacs(pMap);
        let vm = needVarMeta ? computeVarMeta(pMap, a, eArr, nArr, f1, f2, f3, f4, t) : null;
        let b1V = needVarMeta ? evalVModeSum(vm, t, beta1Cap.capTab, beta1Cap.r2pow) : null;
        let M1 = needVarMeta ? sr(vm.M2) : 0n;
        let V1 = needVarMeta ? b1V.Vmax : 0n;
        if (needVarMeta) orbMetas.push({ q, t, N, w, vm });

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
              let C = cyclesFor(a), sel = [];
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
                  rows.push({ oc, q, t: b.t, N, w, facs: b.facs, cuts, eArr, nArr, fm, M1, V1, firstOfOrb: false });
                }
                rows[rows.length - facBuckets.size].firstOfOrb = true;
              }
            }
          }
        }
        if (!didSplit) {
          rows.push({ oc, q, t, N, w, facs: hFacs, cuts, eArr, nArr, fm, M1, V1, firstOfOrb: true });
        }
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
  return { rows, orbMetas, rawOrbits, suppS, suppT, modesS, modesT, splitCount, bridgeFallbacks };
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

const T2D = [];
for (let sx of [-1, 1]) for (let sy of [-1, 1]) for (let sw of [0, 1])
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
const layerFlCache = new Map(), layerQCache = new Map();
let normPairsCount = 0;
function layerFl(a, b) {
  getTransforms(a);
  let [A, k] = canonCache.get(a);
  let B = getTransforms(b)[k];
  let m = layerFlCache.get(A);
  if (!m) { m = new Map(); layerFlCache.set(A, m); }
  let v = m.get(B);
  if (v === undefined) {
    let nQ = pow(normExt.layer([...getD(A), ...getD(B)]), 2);
    v = fl(nQ);
    m.set(B, v);
    let mQ = layerQCache.get(A);
    if (!mQ) { mQ = new Map(); layerQCache.set(A, mQ); }
    mQ.set(B, nQ);
    normPairsCount++;
  }
  return v;
}
function layerQ(a, b) {
  layerFl(a, b);
  let [A, k] = canonCache.get(a);
  let B = getTransforms(b)[k];
  return layerQCache.get(A).get(B);
}
const rotq = (q, j) => ((q >> j) | (q << (3 - j))) & 7;
const den2 = normExt.den * normExt.den;

function buildPlans(rows, expectedSuppS, expectedSuppT, expectedModesS, expectedModesT) {
  const orbGroups = [];
  for (let r of rows) {
    if (r.firstOfOrb) orbGroups.push([r]);
    else orbGroups[orbGroups.length - 1].push(r);
  }
  const Gmap = Array.from({ length: 8 }, () => new Map());
  const Gsupp = Array(8).fill(0), Gmode = Array(8).fill(0);
  for (let oi = 0; oi < orbGroups.length; oi++) {
    let grp = orbGroups[oi], r0 = grp[0];
    let eArr = r0.eArr, nArr = r0.nArr, len = eArr.length;
    let wf = [0n, 0n, 0n], totT = 0;
    for (let r of grp) {
      totT += r.t;
      for (let ax = 0; ax < 3; ax++) wf[ax] += BigInt(r.t) * mul(r.w, pow(r.facs[ax], 2));
    }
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
      let old = gm.get(ck);
      if (old === undefined) gm.set(ck, wf[tsAx0[ti]]);
      else gm.set(ck, old + wf[tsAx0[ti]]);
      Gsupp[qImg]++; Gmode[qImg] += totT;
    }
    if (used.size !== r0.N) throw Error("orbit expand mismatch");
  }
  if (Gsupp[1] + Gsupp[2] + Gsupp[4] !== expectedSuppS || Gsupp[7] !== expectedSuppT) throw Error("Gsupp mismatch");
  if (Gmode[1] + Gmode[2] + Gmode[4] !== expectedModesS || Gmode[7] !== expectedModesT) throw Error("Gmode mismatch");

  return Array.from({ length: 8 }, (_, q) => {
    let gm = Gmap[q], maps = [new Map(), new Map(), new Map()], lay = [[], [], []];
    let nG = gm.size, weights = new Float64Array(nG), weightsQ = new Array(nG);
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
      weights[j] = fl(W); weightsQ[j] = W; j++;
    }
    return { nG, lay, weights, weightsQ, i0, i1, i2, cache: [new Map(), new Map(), new Map()] };
  });
}

function evalProfileCross(rowsA, PlansB, spotCount = 0) {
  let totS = 0n, totT = 0n;
  const rowVals = new Array(rowsA.length);
  const spotIndices = new Set();
  for (let i = 0; i < spotCount; i++) spotIndices.add(Math.floor(i * rowsA.length / spotCount));
  let spotChecked = 0;

  for (let ri = 0; ri < rowsA.length; ri++) {
    let a = rowsA[ri];
    let bestCap = null;
    for (let axis = 0; axis < 3; axis++) {
      let qRot = rotq(a.q, axis);
      let z = PlansB[qRot];
      if (z.nG === 0) { bestCap = 0n; break; }
      let cA = a.cuts[axis], vals = [null, null, null];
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
      let sum = 0, w = z.weights, i0 = z.i0, i1 = z.i1, i2 = z.i2, nG = z.nG;
      let f = vals[0], g = vals[1], h = vals[2];
      for (let j = 0; j < nG; j++) {
        let x = w[j] * f[i0[j]] * g[i1[j]] * h[i2[j]];
        if (!(x >= 1e-180 && Number.isFinite(x))) throw Error("product range");
        sum += x;
      }
      let raw = ce(flRound(sum, nG) * Q * Q, den2);
      let cap = mul(pow(a.facs[axis], 2), raw);

      if (axis === 0 && spotIndices.has(ri)) {
        let sumQ = 0n;
        for (let j = 0; j < nG; j++) {
          let v0 = layerQ(cA[0], z.lay[0][i0[j]]);
          let v1 = layerQ(cA[1], z.lay[1][i1[j]]);
          let v2 = layerQ(cA[2], z.lay[2][i2[j]]);
          sumQ += mul(z.weightsQ[j], mul(mul(v0, v1), v2));
        }
        let rawQ = ce(sumQ * Q * Q, den2);
        let capQ = mul(pow(a.facs[axis], 2), rawQ);
        if (cap < capQ) throw Error(`Outward-rounding violation at row ${ri}`);
        spotChecked++;
      }
      if (bestCap === null || cap < bestCap) bestCap = cap;
    }
    let v = BigInt(a.N * a.t) * mul(a.w, bestCap);
    rowVals[ri] = v;
    if (a.q === 7) totT += v; else totS += v;
  }
  return { totS, totT, rowVals, spotChecked };
}

// Pairwise uniform-r4(4) local smoothing + 3-axis profile for small target sets (D3, D5)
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
        t: b.t, w: b.w, M1: b.M1, V1: b.V1, srV1: sr(b.V1),
        fm, mAll: fm[1] | fm[2] | fm[3] | fm[4], cuts, facs,
      });
    }
    if (used.size !== b.N) throw Error("member expand mismatch");
  }
  return byQ;
}

function evalPairwiseCross(rowsA, membersBByQ) {
  let totS = 0n;
  const rowVals = new Array(rowsA.length).fill(0n);
  for (let ri = 0; ri < rowsA.length; ri++) {
    let a = rowsA[ri];
    if (a.q === 7) continue;
    let Blist = membersBByQ[a.q];
    let aM = a.M1, aV = a.V1, aSrV = sr(aV);
    let aAll = a.fm[1] | a.fm[2] | a.fm[3] | a.fm[4];
    let sum = 0n;
    for (let biIdx = 0; biIdx < Blist.length; biIdx++) {
      let b = Blist[biIdx];
      let v = sr(mul(aV, b.V1));
      let fa1 = a.fm[1] & ~b.mAll, fa2 = a.fm[2] & ~b.mAll, fa3 = a.fm[3] & ~b.mAll, fa4 = a.fm[4] & ~b.mAll;
      let fb1 = b.fm[1] & ~aAll, fb2 = b.fm[2] & ~aAll, fb3 = b.fm[3] & ~aAll, fb4 = b.fm[4] & ~aAll;
      let vBoth = mul(mul(aM, b.M1), attUniform(fa1 | fb1, fa2 | fb2, fa3 | fb3, fa4 | fb4));
      if (vBoth < v) v = vBoth;
      let vA = mul(mul(aM, attUniform(fa1, fa2, fa3, fa4)), b.srV1);
      if (vA < v) v = vA;
      let vB = mul(mul(b.M1, attUniform(fb1, fb2, fb3, fb4)), aSrV);
      if (vB < v) v = vB;
      let v2 = sqQ(v);
      for (let axis = 0; axis < 3; axis++) {
        let p0 = layerQ(a.cuts[axis][0], b.cuts[axis][0]);
        let p1 = layerQ(a.cuts[axis][1], b.cuts[axis][1]);
        let p2 = layerQ(a.cuts[axis][2], b.cuts[axis][2]);
        let raw = ce(mul(mul(p0, p1), p2) * Q * Q, den2);
        let cap = mul(mul(pow(a.facs[axis], 2), pow(b.facs[axis], 2)), raw);
        if (cap < v2) v2 = cap;
      }
      sum += BigInt(b.t) * mul(b.w, v2);
    }
    let val = BigInt(a.N * a.t) * mul(a.w, sum);
    rowVals[ri] = val;
    totS += val;
  }
  return { totS, rowVals };
}

// Exact greedy row-partition PSD optimization (100% rigorous for ANY partition!)
function greedyRowPsdSplit(rowsA, selfRowVals, dirRowVals, E_B_S, isTriple = false) {
  let idxs = [];
  for (let i = 0; i < rowsA.length; i++) {
    if ((rowsA[i].q === 7) === isTriple) idxs.push(i);
  }
  // Sort by ratio dir / max(1, self) ascending (pure heuristic to choose the partition!)
  idxs.sort((i, j) => {
    let ri = Number(dirRowVals[i]) / Math.max(1, Number(selfRowVals[i]));
    let rj = Number(dirRowVals[j]) / Math.max(1, Number(selfRowVals[j]));
    return ri - rj;
  });
  let remSelf = 0n;
  for (let i of idxs) remSelf += selfRowVals[i];
  let directSum = 0n;
  let best = psdQ(remSelf, E_B_S), bestK = 0;
  for (let k = 0; k < idxs.length; k++) {
    let i = idxs[k];
    remSelf -= selfRowVals[i];
    directSum += dirRowVals[i];
    let cand = directSum + psdQ(remSelf, E_B_S);
    if (cand < best) { best = cand; bestK = k + 1; }
  }
  return { best, bestK, totalRows: idxs.length, rawDirect: directSum, wholePsd: psdQ(idxs.reduce((s, i) => s + selfRowVals[i], 0n), E_B_S) };
}

// ==================== 6. RUN MIXED13 SELF, D3/D5/D7 CROSSES, AND V^(p) WEIGHTS ====================
const m13 = generateOddDegree(13, true, true);
if (m13.rawOrbits !== 10607 || m13.suppS !== 10255167 || m13.suppT !== 2149254 ||
    m13.modesS !== 12416895 || m13.modesT !== 2634282) {
  throw Error("mixed13 census mismatch vs Batch 21");
}
log(`mixed13 Census PASS: orbits=${m13.rawOrbits}, splitRows=${m13.rows.length}, modesS=${m13.modesS}, modesT=${m13.modesT}`);

const PlansM13 = buildPlans(m13.rows, m13.suppS, m13.suppT, m13.modesS, m13.modesT);
log(`mixed13 Plans built: q=1:${PlansM13[1].nG}, q=2:${PlansM13[2].nG}, q=7:${PlansM13[7].nG}`);

const selfRes = evalProfileCross(m13.rows, PlansM13, 15);
log(`E_prof(mixed13) PASS (spotChecked=${selfRes.spotChecked}/15): S=${fmtQ(selfRes.totS)}, T=${fmtQ(selfRes.totT)}, TOT=${fmtQ(selfRes.totS + selfRes.totT)}`);

// Upstream Dot 08:15 odd self caps for D3, D5, D7
const E3_S = P(".005201613630");
const E5_S = P(".000251898627");
const E7_S = combineQ(P(".000036169235"), P(".000068879415"), P(".000002858439"), P(".000013951326"));

// D3 (all 27), D5 (all 324), D7 (all 7047)
const d3 = generateOddDegree(3, false, true);
if (d3.modesS !== 27 || d3.modesT !== 0) throw Error("D3 modes mismatch: " + d3.modesS);
const d5 = generateOddDegree(5, false, true);
if (d5.modesS !== 324 || d5.modesT !== 0) throw Error("D5 modes mismatch: " + d5.modesS);
const d7 = generateOddDegree(7, false, false);
if (d7.modesS !== 7047 || d7.modesT !== 0) throw Error("D7 modes mismatch: " + d7.modesS);
log(`Lower odd censuses PASS: D3=${d3.modesS}, D5=${d5.modesS}, D7=${d7.modesS}`);

const PlansD3 = buildPlans(d3.rows, d3.suppS, d3.suppT, d3.modesS, d3.modesT);
const PlansD5 = buildPlans(d5.rows, d5.suppS, d5.suppT, d5.modesS, d5.modesT);
const PlansD7 = buildPlans(d7.rows, d7.suppS, d7.suppT, d7.modesS, d7.modesT);

const c3Prof = evalProfileCross(m13.rows, PlansD3, 5);
const c3Pair = evalPairwiseCross(m13.rows, expandMembersByQ(d3.rows));
const c3RowBest = m13.rows.map((_, i) => min(c3Prof.rowVals[i], c3Pair.rowVals[i]));
const c3Split = greedyRowPsdSplit(m13.rows, selfRes.rowVals, c3RowBest, E3_S, false);
log(`C(mixed13, D3): PSD=${fmtQ(c3Split.wholePsd)}, prof=${fmtQ(c3Prof.totS)}, pair=${fmtQ(c3Pair.totS)}, split=${fmtQ(c3Split.best)} (directRows=${c3Split.bestK}/${c3Split.totalRows})`);

const c5Prof = evalProfileCross(m13.rows, PlansD5, 5);
const c5Pair = evalPairwiseCross(m13.rows, expandMembersByQ(d5.rows));
const c5RowBest = m13.rows.map((_, i) => min(c5Prof.rowVals[i], c5Pair.rowVals[i]));
const c5Split = greedyRowPsdSplit(m13.rows, selfRes.rowVals, c5RowBest, E5_S, false);
log(`C(mixed13, D5): PSD=${fmtQ(c5Split.wholePsd)}, prof=${fmtQ(c5Prof.totS)}, pair=${fmtQ(c5Pair.totS)}, split=${fmtQ(c5Split.best)} (directRows=${c5Split.bestK}/${c5Split.totalRows})`);

const c7Prof = evalProfileCross(m13.rows, PlansD7, 5);
const c7Split = greedyRowPsdSplit(m13.rows, selfRes.rowVals, c7Prof.rowVals, E7_S, false);
log(`C(mixed13, D7): PSD=${fmtQ(c7Split.wholePsd)}, prof=${fmtQ(c7Prof.totS)}, split=${fmtQ(c7Split.best)} (directRows=${c7Split.bestK}/${c7Split.totalRows})`);

// Compute exact W_S^(p) = sum_{a in mixed13_S} lambda_a V_a^(p) (and W_T^(p)) for direct pressure points
const ROOT_DIR = "C:\\Users\\PC\\.gemini\\antigravity\\brain\\203a34b9-7850-455e-84f6-f6dc1ed8d92f\\scratch\\dot_r7_0815";
const directGrid = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0815-root", "HG-direct-grid.json"), "utf8"));
const pPoints = [
  ["1.42", "0.5545", "3500", "0745-direct"],
  ["1.6", "0.7069", "157835", "0745-direct"],
  ["1.7", "0.7849", "1215745", "0745-direct"],
  ...directGrid.map(x => [...x, "0815-direct"]),
];
const wpTable = [];
for (let [pStr, sStr, aStr, src] of pPoints) {
  let [pn, pd] = parseFrac(pStr);
  let { capTab, r2pow } = makeCapTabForP(pn, pd);
  let wS = 0n, wT = 0n;
  for (let om of m13.orbMetas) {
    let { modeSum } = evalVModeSum(om.vm, om.t, capTab, r2pow);
    let term = BigInt(om.N) * mul(om.w, modeSum);
    if (om.q === 7) wT += term; else wS += term;
  }
  wpTable.push({ pStr, sStr, aStr, src, W_S: String(wS), W_T: String(wT) });
}
log(`Computed exact p-tilted variance weights W_S^(p), W_T^(p) across ${wpTable.length} direct pressure points`);

// Write exact Q30 JSON output for mixed13_ledger_update_batch37.py
const outObj = {
  scale: "10^30",
  census: {
    rawOrbits: m13.rawOrbits,
    splitRows: m13.rows.length,
    suppS: m13.suppS,
    suppT: m13.suppT,
    modesS: m13.modesS,
    modesT: m13.modesT,
    D3_modes: d3.modesS,
    D5_modes: d5.modesS,
    D7_modes: d7.modesS,
  },
  M13_S: String(selfRes.totS),
  M13_T: String(selfRes.totT),
  M13_TOT: String(selfRes.totS + selfRes.totT),
  C_m13_D3: String(c3Split.best),
  C_m13_D3_prof: String(c3Prof.totS),
  C_m13_D3_pair: String(c3Pair.totS),
  C_m13_D3_psd: String(c3Split.wholePsd),
  C_m13_D5: String(c5Split.best),
  C_m13_D5_prof: String(c5Prof.totS),
  C_m13_D5_pair: String(c5Pair.totS),
  C_m13_D5_psd: String(c5Split.wholePsd),
  C_m13_D7: String(c7Split.best),
  C_m13_D7_prof: String(c7Prof.totS),
  C_m13_D7_psd: String(c7Split.wholePsd),
  wpTable,
};
const outPath = path.join(__dirname, "mixed13_batch37_q30.json");
fs.writeFileSync(outPath, JSON.stringify(outObj, null, 2));
log(`Wrote exact Q30 JSON to ${outPath}`);

console.log("\n=== SUMMARY OF BATCH 37 MIXED13 SHARPENING (10^-12 CEILINGS) ===");
console.log(`  E(mixed13) Single: ${fmtQ(selfRes.totS)}  (B21: 0.010503030755)`);
console.log(`  E(mixed13) Triple: ${fmtQ(selfRes.totT)}  (B21: 0.001839087849)`);
console.log(`  E(mixed13) TOTAL:  ${fmtQ(selfRes.totS + selfRes.totT)}  (B21: 0.012342118603)`);
console.log(`  C(m13, D3) [1-way]: ${fmtQ(c3Split.best)}  (PSD: ${fmtQ(c3Split.wholePsd)}, B21: 0.007391394181)`);
console.log(`  C(m13, D5) [1-way]: ${fmtQ(c5Split.best)}  (PSD: ${fmtQ(c5Split.wholePsd)}, B21: 0.001626560490)`);
console.log(`  C(m13, D7) [1-way]: ${fmtQ(c7Split.best)}  (PSD: ${fmtQ(c7Split.wholePsd)}, B21: 0.002022967014)`);

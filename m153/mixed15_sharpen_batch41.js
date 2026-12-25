#!/usr/bin/env node
"use strict";
/**
 * Batch 41 — Exact Directed-Rounding 3-Slice External-Profile & Direct Lower-Cross
 * Sharpening of `mixed15` on the 3^3 SU(2) Wilson Lattice at beta = 1.
 *
 * 100% rigorous directed-rounding arithmetic (multi-threaded with 12 Node.js workers):
 *   - Exact BigInt Q30 arithmetic (Q = 10^30, upward ceilings ce(a,b)=(a+b-1n)/b,
 *     exact integer isqrtCeil, final outputs in 10^-12).
 *   - Positive outward-rounded Float64 summation (FUP = 1+2^-48, FROUND = 1+2^-20,
 *     normal-range guard >= 1e-180, term count <= 10^7), spot-checked against
 *     uncanonicalized pure-BigInt Q30 arithmetic (asserting float_up >= exact_bigint
 *     on 20/20 self rows and 5/5 rows per lower cross).
 *   - Incorporates Batch 38's free tightening: per-key min(fallback, sectorData)
 *     across all 229 certified 2D transfer-matrix Schatten-3 norm keys.
 *
 * Outputs exact Q30 JSON (`mixed15_batch41_q30.json`) for `mixed15_ledger_update_batch41.py`:
 *   1. Exact E_prof(mixed15, mixed15) by sector (Single & Triple) and by odd base oc.
 *   2. Exact direct crosses C(mixed15, D3), C(mixed15, D5), C(mixed15, D7) combining
 *      3-slice external profile, pairwise uniform-r4(4) local smoothing (on D3 & D5),
 *      and exact greedy row-partition PSD optimization.
 *   3. Exact p-tilted variance weights W_S^(p) = sum_{a in mixed15_S} lambda_a V_a^(p)
 *      and W_T^(p) across all 9 direct pressure-certified points for K-split HC crosses
 *      against (D>=17)_odd.
 */

const fs = require("fs");
const path = require("path");
const { Worker, isMainThread, parentPort, workerData } = require("worker_threads");

const t0 = Date.now();
const log = (...a) => console.log(`[${((Date.now() - t0) / 1000).toFixed(1)}s]`, ...a);
const N_WORKERS = 12;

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
const MAX_LABEL = 5;
const r1_exact = Array.from({ length: 14 }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(1n, 1n, n + 1)[1] * Q, IvalFrac(1n, 1n, 1)[0])
);
const r4_exact = Array.from({ length: 14 }, (_, n) =>
  n === 0 ? Q : ce(IvalFrac(4n, 1n, n + 1)[1] * Q, IvalFrac(4n, 1n, 1)[0])
);
const r4Pow = [null, ...[1, 2, 3, 4, 5].map(n => Array.from({ length: 20 }, (_, k) => pow(r4_exact[n], k)))];
const sqrtD = Array.from({ length: MAX_LABEL + 3 }, (_, d) => d ? sr(BigInt(d) * Q) - 1n : 0n);

// ==================== 2. 3^3 TORUS GEOMETRY & SYMMETRY GROUPS ====================
const V = 27, E = 81;
const co = v => [v % 3, (v / 3 | 0) % 3, v / 9 | 0];
const vv = (x, y, z) => (x + 3) % 3 + 3 * ((y + 3) % 3) + 9 * ((z + 3) % 3);
const step = (i, k, d) => { let p = co(i); p[k] += d; return vv(p[0], p[1], p[2]); };
const edge = (i, k, d = 1) => 3 * (d === 1 ? i : step(i, k, -1)) + k;
const edges = Array.from({ length: E }, (_, e) => [e / 3 | 0, step(e / 3 | 0, e % 3, 1)]);
const em = Array.from({ length: E }, (_, e) => 1n << BigInt(e));
const biMap = new Map(em.map((m, i) => [m, i]));
const charge = edges.map(([a, b], e) => co(a)[e % 3] === 2 ? 1 << (e % 3) : 0);
const vvEdges = Array.from({ length: V }, () => []);
for (let e = 0; e < E; e++) for (let v of edges[e]) vvEdges[v].push(e);
const nb = Array.from({ length: V }, () => []);
for (let i = 0; i < V; i++)
  for (let k = 0; k < 3; k++)
    for (let sg of [1, -1]) nb[i].push([step(i, k, sg), edge(i, k, sg)]);

const eAx = Int8Array.from({ length: E }, (_, e) => e % 3);
const eSlice = Int8Array.from({ length: E }, (_, e) => co(e / 3 | 0)[e % 3]);
const eSite = Int8Array.from({ length: E }, (_, e) => {
  let c = co(e / 3 | 0), ax = e % 3;
  return c[(ax + 1) % 3] + 3 * c[(ax + 2) % 3];
});
const eShift3 = Array.from({ length: E }, (_, e) => BigInt(3 * e));

const key2 = (a, b) => Math.min(a, b) * 27 + Math.max(a, b);
const eidx = new Map(edges.map(([a, b], i) => [key2(a, b), i]));
const ts = [], tsAx0 = [], ts1 = [];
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
      if (p[0] === 0) ts1.push(tr);
    }
if (ts.length !== 1296 || ts1.length !== 432) throw Error("sym group size");

// Plaquette conflict masks (built directly from all 81 4-cycles without needing full loops[3..11] in workers)
const conf = Array.from({ length: E }, (_, i) => em[i]);
{
  let pCount = 0;
  for (let v = 0; v < V; v++) {
    for (let k1 = 0; k1 < 3; k1++) for (let k2 = k1 + 1; k2 < 3; k2++) {
      let v1 = step(v, k1, 1), v2 = step(v, k2, 1);
      let m = em[edge(v, k1, 1)] | em[edge(v1, k2, 1)] | em[edge(v2, k1, 1)] | em[edge(v, k2, 1)];
      for (let e = 0; e < E; e++) if (m & em[e]) conf[e] |= m;
      pCount++;
    }
  }
  if (pCount !== 81) throw Error("plaquette count");
}

// ==================== 3. EXACT 2D EXTERNAL-CUT NORM ENGINE (229 CERTIFIED 2D NORMS) ====================
function makeExt(verbose = false) {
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

  // Import certified 2D transfer-matrix Schatten-3 sector tables from Batch 30,
  // applying Batch 38's per-key min(fallback, sectorData) tightening across all overlapping keys.
  const b30Src = fs.readFileSync(path.join(__dirname, "pure15_profile_sharpen_batch30.js"), "utf8");
  const sdMatch = b30Src.match(/const sectorData = Object\.fromEntries\(Object\.entries\((\{[\s\S]*?\})\)\.map/);
  const fb1Match = b30Src.match(/const fallback = Object\.fromEntries\(Object\.entries\((\{[\s\S]*?\})\)\.map/);
  const fb2Match = b30Src.match(/Object\.assign\(fallback, Object\.fromEntries\(Object\.entries\((\{[\s\S]*?\})\)\.map/);
  if (!sdMatch || !fb1Match || !fb2Match) throw Error("Failed to load certified 2D sector tables from Batch 30");
  let loaded2D = 0, tightened2D = 0;
  for (let table of [JSON.parse(fb1Match[1]), JSON.parse(fb2Match[1]), JSON.parse(sdMatch[1])]) {
    for (let [key9, vals] of Object.entries(table)) {
      let ex = [];
      for (let i = 0; i < 9; i++) { let d = key9.charCodeAt(i) - 48; if (d) ex.push([i, d]); }
      let ck = canon2D(ex);
      let c60 = cube(vals.map(v => pp60(v)));
      if (norm.has(ck)) { if (c60 < norm.get(ck)) { norm.set(ck, c60); tightened2D++; } }
      else { norm.set(ck, c60); loaded2D++; }
    }
  }
  if (verbose) log(`Loaded ${loaded2D} additional certified 2D sector norms (per-key min tightened ${tightened2D}, total = ${norm.size})`);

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
}

// ==================== 4. SPIN-NETWORK HELPERS & VARIANCE ENGINE ====================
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

function computeVarMeta(pMap, baseA, eArr, nArr, f1, f2, f3, f4, t) {
  let { out: A } = pathsOf(pMap);
  let M2 = Q;
  for (let x of A) { let d = BigInt(x.n + 1); M2 *= d; if (x.loop) M2 *= d; }
  let inc = Array.from({ length: 27 }, () => []);
  for (let i = 0; i < A.length; i++) if (!A[i].free) { inc[A[i].start].push(i); inc[A[i].end].push(i); }
  let incAct = inc.filter(I => I.length > 0);
  let ksList = computeKsList(A, eArr);
  let K = A.map((_, i) => i).sort((i, j) => A[j].n - A[i].n);

  let splits = null;
  if (f1 > 0 && f2 > 0 && !f3 && !f4) {
    let ae = eArr.filter((_, i) => nArr[i] === 2);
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
            let fList = baseA, nf = fList.length;
            let fLocConf = new Int32Array(nf), fPath = new Int8Array(nf);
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
        if (sel.length > 0) splits = sel;
      }
    }
  }
  return { M2, A, incAct, ksList, K, splits };
}

function evalVModeSum(vm, t, capTab, r2pow) {
  let A = vm.A, incAct = vm.incAct, K = vm.K, nA = A.length;
  let Vgen = vm.M2;
  for (let ki = 0; ki < vm.ksList.length; ki++) {
    let ks = vm.ksList[ki];
    let v = Q, w = Q;
    for (let i = 0; i < nA; i++) {
      let ai = A[i], k = ks[i];
      let cm = capTab[ai.n][k];
      v = mul(v, cm);
      let d = BigInt(ai.n + 1);
      w = mul(w, k ? cm : d * (ai.loop ? d : 1n) * Q);
    }
    for (let ii = 0; ii < incAct.length; ii++) {
      let I = incAct[ii];
      let s1 = -1, sCnt = 0, r1 = -1, rCnt = 0;
      for (let idx = 0; idx < I.length; idx++) {
        let i = I[idx];
        if (ks[i] > 0) { sCnt++; s1 = i; } else { rCnt++; r1 = i; }
      }
      let j = sCnt === 1 ? s1 : (rCnt === 1 ? r1 : -1);
      if (j >= 0) w = ce(w * Q, sqrtD[A[j].n + 1]);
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
    if (w < Vgen) Vgen = w;
    if (u < Vgen) Vgen = u;
  }
  if (!vm.splits) return { Vgen, modeSum: BigInt(t) * Vgen, Vmax: Vgen };
  let sm = 0n, Vmax = 0n;
  for (let sp of vm.splits) {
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
  if (vm.splits.length < t && Vgen > Vmax) Vmax = Vgen;
  return { Vgen, modeSum: sm + BigInt(t - vm.splits.length) * Vgen, Vmax };
}

function makeCapTabForP(pn, pd) {
  let r4p = Array.from({ length: 2 * MAX_LABEL + 2 }, (_, n) =>
    n === 0 ? Q : ce(IvalFrac(4n * pn, pd, n + 1)[1] * Q, IvalFrac(4n * pn, pd, 1)[0])
  );
  const capTab = Array.from({ length: MAX_LABEL + 1 }, (_, n) => {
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
  return { capTab, r2pow };
}

function loadWpStates() {
  const ROOT_DIR = "C:\\Users\\PC\\.gemini\\antigravity\\brain\\203a34b9-7850-455e-84f6-f6dc1ed8d92f\\scratch\\dot_r7_0815";
  const directGrid = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0815-root", "HG-direct-grid.json"), "utf8"));
  const pPoints = [
    ["1.42", "0.5545", "3500", "0745-direct"],
    ["1.6", "0.7069", "157835", "0745-direct"],
    ["1.7", "0.7849", "1215745", "0745-direct"],
    ...directGrid.map(x => [...x, "0815-direct"]),
  ];
  return pPoints.map(([pStr, sStr, aStr, src]) => {
    let [pn, pd] = parseFrac(pStr);
    let [sn, sd] = parseFrac(sStr);
    if ((sn ** 81n) * (pd ** 55n) > ((pn - pd) ** 55n) * (sd ** 81n)) {
      throw Error("HC condition failed for p=" + pStr);
    }
    let { capTab, r2pow } = makeCapTabForP(pn, pd);
    return { pStr, sStr, aStr, src, capTab, r2pow, wS: 0n, wT: 0n };
  });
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
function makeLayerCache(normExt) {
  const transCache = new Map(), decodedCache = new Map(), canonCache = new Map();
  const layerFlCache = new Map(), layerQCache = new Map();
  let normPairsCount = 0;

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
  // Canonical 3-slice key invariant under PlansB[qRot] symmetries:
  // qRot in {1, 7}: y<->z swap preserves qRot => all 72 2D transforms x 6 slice perms
  // qRot in {2, 4}: y<->z swap flips 2<->4 => 36 non-swapping 2D transforms x 6 slice perms
  function canon3SliceKey(qRot, cA) {
    let t0 = getTransforms(cA[0]), t1 = getTransforms(cA[1]), t2 = getTransforms(cA[2]);
    let kMax = (qRot === 1 || qRot === 7) ? 72 : 36;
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
  return { layerFl, layerQ, canon3SliceKey, getNormPairsCount: () => normPairsCount };
}

const rotq = (q, j) => ((q >> j) | (q << (3 - j))) & 7;

// Pairwise uniform-r4(4) local smoothing (supports labels 1..5)
function attUniform(f1, f2, f3, f4, f5) {
  if (!f1 && !f2 && !f3 && !f4 && !f5) return Q;
  let best = Q;
  for (let mode = 0; mode < 4; mode++) {
    let a1 = f1, a2 = f2, a3 = f3, a4 = f4, a5 = f5;
    let k1 = 0, k2 = 0, k3 = 0, k4 = 0, k5 = 0;
    while (a1 || a2 || a3 || a4 || a5) {
      let m = mode >= 2 ? (a5 || a4 || a3 || a2 || a1) : (a1 | a2 | a3 | a4 | a5);
      let e = (mode & 1) ? m.toString(2).length - 1 : biMap.get(m & -m);
      let bit = em[e];
      if (a1 & bit) k1++; else if (a2 & bit) k2++; else if (a3 & bit) k3++; else if (a4 & bit) k4++; else k5++;
      let c = ~conf[e];
      a1 &= c; a2 &= c; a3 &= c; a4 &= c; a5 &= c;
    }
    let v = mul(mul(mul(r4Pow[1][k1], r4Pow[2][k2]), mul(r4Pow[3][k3], r4Pow[4][k4])), r4Pow[5][k5]);
    if (v < best) best = v;
  }
  return best;
}

// ==================== 6. WORKER THREAD DISPATCHER ====================
if (!isMainThread) {
  const { task } = workerData;

  if (task === "gen_mixed15") {
    const { bases } = workerData;
    const beta1Cap = makeCapTabForP(1n, 1n);
    const wpStates = loadWpStates();
    const rows = [];
    const Gmap = { 1: new Map(), 2: new Map(), 4: new Map(), 7: new Map() };
    const Gsupp = { 1: 0, 2: 0, 4: 0, 7: 0 };
    const Gmode = { 1: 0, 2: 0, 4: 0, 7: 0 };
    let rawOrbits = 0, suppS = 0, suppT = 0, modesS = 0, modesT = 0;
    let splitCount = 0, bridgeFallbacks = 0, maxLabel = 0;
    const exkey = arr => arr.slice().sort((x, y) => x - y).join(",");

    function processMixed15Orbit(oc, q, N, t, p, baseA) {
      let pMap = new Map(), w = Q, degCheck = 0, f1 = 0, f2 = 0, f3 = false, f4 = false;
      let eArr = [], nArr = [], fm = [0n, 0n, 0n, 0n, 0n, 0n];
      for (let e = 0; e < E; e++) if (p[e]) {
        let pe = p[e];
        pMap.set(e, pe); eArr.push(e); nArr.push(pe);
        fm[pe] |= em[e];
        degCheck += pe;
        if (pe > maxLabel) maxLabel = pe;
        if (pe > MAX_LABEL) throw Error("label exceeds MAX_LABEL: " + pe);
        w = mul(w, r1_exact[pe]);
        if (pe === 1) f1++; else if (pe === 2) f2++; else if (pe === 3) f3 = true; else f4 = true;
      }
      if (degCheck !== 15) throw Error("degree != 15");

      rawOrbits++;
      if (q === 7) { suppT += N; modesT += N * t; }
      else { suppS += N; modesS += N * t; }

      let cuts = cutCodes(pMap);
      let hFacs = profHFacs(pMap);
      let vm = computeVarMeta(pMap, baseA, eArr, nArr, f1, f2, f3, f4, t);
      let b1V = evalVModeSum(vm, t, beta1Cap.capTab, beta1Cap.r2pow);
      let M1 = sr(vm.M2);
      let V1 = b1V.Vmax;

      let bigN = BigInt(N);
      for (let si = 0; si < wpStates.length; si++) {
        let st = wpStates[si];
        let { modeSum } = evalVModeSum(vm, t, st.capTab, st.r2pow);
        let term = bigN * mul(w, modeSum);
        if (q === 7) st.wT += term; else st.wS += term;
      }

      let grp = [];
      let didSplit = false;
      if (f1 > 0 && f2 > 0 && !f3 && !f4) {
        let ae = eArr.filter((_, i) => nArr[i] === 2);
        let deg = new Int8Array(27);
        for (let e of ae) { deg[edges[e][0]]++; deg[edges[e][1]]++; }
        let ep = [], badDeg = false;
        for (let v = 0; v < 27; v++) {
          if (deg[v] === 1) ep.push(v);
          else if (deg[v] > 2) { badDeg = true; break; }
        }
        if (!badDeg && ep.length === 2) {
          let [u, v] = ep;
          let Pwalk = null;
          try { let tmp = walkPath(ae, u); if (tmp.v === v) Pwalk = tmp; } catch {}
          if (Pwalk) {
            let C = cyclesFor(baseA), sel = [];
            for (let i = 0; i < C.length; i++) if (C[i].vs.has(u))
              for (let j = 0; j < C.length; j++) if (C[j].vs.has(v)) {
                let cA = C[i], cB = C[j], kind = cA === cB ? "theta" : "bridge", ws;
                let spec = C.filter(x => x !== cA && x !== cB);
                if (kind === "bridge") {
                  ws = [
                    [...walkCycle(cA.m, u), ...Pwalk.steps, ...walkCycle(cB.m, v), ...Pwalk.steps.slice().reverse().map(([e, d]) => [e, -d])],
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
                    ...pp0.map(mm => [...walkPath(cA.es.filter(e => !!(mm & em[e])), u).steps, ...Pwalk.steps.slice().reverse().map(([e, d]) => [e, -d])]),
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
                grp.push({ oc, q, t: b.t, N, w, facs: b.facs, cuts, fm, M1, V1 });
              }
            }
          }
        }
      }
      if (!didSplit) {
        grp.push({ oc, q, t, N, w, facs: hFacs, cuts, fm, M1, V1 });
      }
      for (let r of grp) rows.push(r);

      // Expand this orbit under ts (1296) into local Gmap[1, 2, 4, 7]
      let wf = [0n, 0n, 0n], totT = 0;
      for (let r of grp) {
        totT += r.t;
        let bt = BigInt(r.t);
        for (let ax = 0; ax < 3; ax++) wf[ax] += bt * mul(r.w, pow(r.facs[ax], 2));
      }
      let len = eArr.length, used = new Set();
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
        let addW = wf[tsAx0[ti]];
        let old = gm.get(ck);
        if (old === undefined) gm.set(ck, addW);
        else gm.set(ck, old + addW);
        Gsupp[qImg]++; Gmode[qImg] += totT;
      }
      if (used.size !== N) throw Error("orbit expand mismatch");
    }

    for (let bi = 0; bi < bases.length; bi++) {
      let { oc, a, q, Osize, stab } = bases[bi];
      let kAdd = (15 - oc) / 2;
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
            processMixed15Orbit(oc, q, N, t, p, a);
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
                processMixed15Orbit(oc, q, N, t, p, a);
              }
              sums[u2] -= 2; sums[v2] -= 2; p[e2] -= 2;
            }
          }
          sums[u1] -= 2; sums[v1] -= 2; p[e1] -= 2;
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
            let [u, v] = edges[e]; sums[u] += 2; sums[v] += 2;
            rec(e, rem - 1);
            sums[u] -= 2; sums[v] -= 2; p[e] -= 2; es.pop();
          }
        }
        rec(0, kAdd);
      }
    }

    const Gout = {};
    for (let q of [1, 2, 4, 7]) {
      let gm = Gmap[q], keys = new Array(gm.size), vals = new Array(gm.size), idx = 0;
      for (let [k, v] of gm) { keys[idx] = k; vals[idx] = v; idx++; }
      Gout[q] = { keys, vals };
    }
    parentPort.postMessage({
      rows, rawOrbits, suppS, suppT, modesS, modesT, splitCount, bridgeFallbacks, maxLabel,
      Gsupp, Gmode, Gout,
      wpAccs: wpStates.map(st => ({ wS: st.wS, wT: st.wT })),
    });
  } else if (task === "eval_prof_tasks") {
    const { tasks, sharedPlans } = workerData;
    const normExt = makeExt(false);
    const { layerFl } = makeLayerCache(normExt);
    const den2 = normExt.den * normExt.den;

    const plans = {};
    for (let q of [1, 2, 4, 7]) {
      let sp = sharedPlans[q];
      plans[q] = {
        nG: sp.nG,
        lay: sp.lay,
        weights: new Float64Array(sp.weightsBuf),
        i0: new Uint32Array(sp.i0Buf),
        i1: new Uint32Array(sp.i1Buf),
        i2: new Uint32Array(sp.i2Buf),
        cache: [new Map(), new Map(), new Map()],
      };
    }

    const results = new Array(tasks.length);
    for (let ti = 0; ti < tasks.length; ti++) {
      let { key, qRot, c0, c1, c2 } = tasks[ti];
      let z = plans[qRot];
      let cA = [c0, c1, c2], vals = [null, null, null];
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
      results[ti] = [key, raw];
    }
    parentPort.postMessage({ results });
  } else if (task === "eval_pairwise") {
    const { rowSlice, startIdx, membersBByQ } = workerData;
    const normExt = makeExt(false);
    const { layerQ } = makeLayerCache(normExt);
    const den2 = normExt.den * normExt.den;

    let totS = 0n;
    const rowVals = new Array(rowSlice.length);
    for (let ri = 0; ri < rowSlice.length; ri++) {
      let a = rowSlice[ri];
      if (a.q === 7) { rowVals[ri] = 0n; continue; }
      let Blist = membersBByQ[a.q];
      let aM = a.M1, aV = a.V1, aSrV = sr(aV);
      let aAll = a.fm[1] | a.fm[2] | a.fm[3] | a.fm[4] | a.fm[5];
      let sum = 0n;
      for (let biIdx = 0; biIdx < Blist.length; biIdx++) {
        let b = Blist[biIdx];
        let v = sr(mul(aV, b.V1));
        let fa1 = a.fm[1] & ~b.mAll, fa2 = a.fm[2] & ~b.mAll, fa3 = a.fm[3] & ~b.mAll, fa4 = a.fm[4] & ~b.mAll, fa5 = a.fm[5] & ~b.mAll;
        let fb1 = b.fm[1] & ~aAll, fb2 = b.fm[2] & ~aAll, fb3 = b.fm[3] & ~aAll, fb4 = b.fm[4] & ~aAll, fb5 = b.fm[5] & ~aAll;
        let vBoth = mul(mul(aM, b.M1), attUniform(fa1 | fb1, fa2 | fb2, fa3 | fb3, fa4 | fb4, fa5 | fb5));
        if (vBoth < v) v = vBoth;
        let vA = mul(mul(aM, attUniform(fa1, fa2, fa3, fa4, fa5)), b.srV1);
        if (vA < v) v = vA;
        let vB = mul(mul(b.M1, attUniform(fb1, fb2, fb3, fb4, fb5)), aSrV);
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
    parentPort.postMessage({ startIdx, totS, rowVals });
  }
  return;
}

// ==================== 7. MAIN THREAD ORCHESTRATION ====================
function runWorkerPool(task, chunks) {
  return Promise.all(chunks.map(chunkData => new Promise((resolve, reject) => {
    const w = new Worker(__filename, { workerData: { task, ...chunkData } });
    w.on("message", resolve);
    w.on("error", reject);
    w.on("exit", code => { if (code !== 0) reject(new Error(`Worker stopped with exit code ${code}`)); });
  })));
}

function maskToEdges(m) {
  let a = [];
  for (let e = 0; e < E; e++) if (m & em[e]) a.push(e);
  return a;
}

class ShardedSet {
  constructor(nShards = 16) {
    this.mask = BigInt(nShards - 1);
    this.shards = Array.from({ length: nShards }, () => new Set());
  }
  add(m) { this.shards[Number((m >> 1n) & this.mask)].add(m); }
  delete(m) { return this.shards[Number((m >> 1n) & this.mask)].delete(m); }
}

const tsByPre0 = Array.from({ length: E }, () => []);
for (let tr of ts) {
  for (let e = 0; e < E; e++) if (tr[e] === 0) { tsByPre0[e].push(tr); break; }
}
const ts1ByPre0 = Array.from({ length: E }, () => []);
for (let tr of ts1) {
  for (let e = 0; e < E; e++) if (tr[e] === 0) { ts1ByPre0[e].push(tr); break; }
}

async function main() {
  const normExt = makeExt(true);
  const { layerFl, layerQ, canon3SliceKey } = makeLayerCache(normExt);
  const den2 = normExt.den * normExt.den;

  // --- Phase 1: Enumerate simple loops L[3..11] and odd base orbits [3, 5, 7, 9, 11, 13] ---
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
  const EXPECTED_L = { 3: 27, 4: 81, 5: 324, 6: 972, 7: 4536, 8: 18387, 9: 65088, 10: 228744 };
  for (let [n, sz] of Object.entries(EXPECTED_L)) {
    if (loops[n].length !== sz) throw Error(`L[${n}] mismatch: ${loops[n].length} != ${sz}`);
  }
  log("Enumerated simple loops L[3..11] PASS");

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

  function extractOddBaseOrbits(S, oc) {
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
      out.push({ oc, m, a, q, Osize: O.size, stab });
    }
    return out;
  }
  const oddBaseOrbs = {
    3: extractOddBaseOrbits(oddSets[3], 3),
    5: extractOddBaseOrbits(oddSets[5], 5),
    7: extractOddBaseOrbits(oddSets[7], 7),
    9: extractOddBaseOrbits(oddSets[9], 9),
    11: extractOddBaseOrbits(oddSets[11], 11),
  };

  function extractOrbitsFromE0(shSet, q, ocLen) {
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
        let O0 = new Set(), stab = [];
        for (let ei = 0; ei < denom; ei++) {
          let trs = byPre0[e0List[ei]];
          for (let ti = 0; ti < 16; ti++) {
            let tr = trs[ti];
            let z = 0n;
            for (let k = 0; k < ocLen; k++) z |= em[tr[a[k]]];
            O0.add(z);
            if (z === m) stab.push(tr);
          }
        }
        for (let z of O0) shSet.delete(z);
        let num = E0size * O0.size;
        if (num % denom !== 0) throw Error("orbit divisibility");
        let OsizeQ = num / denom;
        if (OsizeQ * stab.length !== grpOrder) throw Error("stabilizer size");
        out.push({ oc: ocLen, m, a, q, Osize: multQ * OsizeQ, OsizeQ, stab });
      }
    }
    return out;
  }

  const simple13_q1 = new ShardedSet(16), simple13_q7 = new ShardedSet(16);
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
  const s13Orbs1 = extractOrbitsFromE0(simple13_q1, 1, 13);
  const s13Orbs7 = extractOrbitsFromE0(simple13_q7, 7, 13);
  const s13Supps1 = s13Orbs1.reduce((s, o) => s + o.OsizeQ, 0);
  const s13Supps7 = s13Orbs7.reduce((s, o) => s + o.OsizeQ, 0);
  if (s13Orbs1.length !== 4658 || s13Supps1 !== 1972512 || s13Orbs7.length !== 1858 || s13Supps7 !== 2349000) {
    throw Error("simple13 mismatch");
  }

  const ns13Parts = [[3,10],[4,9],[5,8],[6,7],[3,3,7],[3,4,6],[3,5,5],[4,4,5],[3,3,3,4]];
  const ns13_q1 = new ShardedSet(16), ns13_q7 = new ShardedSet(16);
  for (let part of ns13Parts) {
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
                let z = arr[j], qf = q ^ z.q;
                if ((qf === 1 || qf === 7) && !(m & z.m)) {
                  if (qf === 1) ns13_q1.add(m | z.m); else ns13_q7.add(m | z.m);
                }
              }
            } else {
              for (let target of [1, 7]) {
                let arr = loopsByQ[l][q ^ target];
                for (let j = 0; j < arr.length; j++) {
                  let z = arr[j];
                  if (!(m & z.m)) {
                    if (target === 1) ns13_q1.add(m | z.m); else ns13_q7.add(m | z.m);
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
  const ns13Orbs1 = extractOrbitsFromE0(ns13_q1, 1, 13);
  const ns13Orbs7 = extractOrbitsFromE0(ns13_q7, 7, 13);
  const ns13Supps1 = ns13Orbs1.reduce((s, o) => s + o.OsizeQ, 0);
  const ns13Supps7 = ns13Orbs7.reduce((s, o) => s + o.OsizeQ, 0);
  if (ns13Orbs1.length !== 10707 || ns13Supps1 !== 4252554 || ns13Orbs7.length !== 2869 || ns13Supps7 !== 3457323) {
    throw Error("ns13 mismatch");
  }
  oddBaseOrbs[13] = [...s13Orbs1, ...ns13Orbs1, ...s13Orbs7, ...ns13Orbs7];
  log(`Verified odd[3..13] base orbits: ${[3,5,7,9,11,13].map(oc => `${oc}:${oddBaseOrbs[oc].length}`).join(", ")} (total 21,839 PASS)`);

  // --- Phase 2: Generate mixed15 + W^(p) + partial PlansM15 across 12 workers ---
  const workerBases = Array.from({ length: N_WORKERS }, () => []);
  let rrIdx = 0;
  for (let oc of [3, 5, 7, 9, 11, 13]) {
    for (let b of oddBaseOrbs[oc]) {
      workerBases[rrIdx % N_WORKERS].push({ oc: b.oc, a: b.a, q: b.q, Osize: b.Osize, stab: b.stab });
      rrIdx++;
    }
  }
  log(`Launching ${N_WORKERS} workers for mixed15 generation, W^(p), and 3-slice plan expansion...`);
  const genResults = await runWorkerPool("gen_mixed15", workerBases.map(bases => ({ bases })));

  // Merge worker results
  const wpStates = loadWpStates();
  const rowsM15 = [];
  let rawOrbits = 0, suppS = 0, suppT = 0, modesS = 0, modesT = 0;
  let splitCount = 0, bridgeFallbacks = 0, maxLabel = 0;
  const Gmap = { 1: new Map(), 2: new Map(), 4: new Map(), 7: new Map() };
  const Gsupp = { 1: 0, 2: 0, 4: 0, 7: 0 };
  const Gmode = { 1: 0, 2: 0, 4: 0, 7: 0 };

  for (let res of genResults) {
    for (let r of res.rows) rowsM15.push(r);
    rawOrbits += res.rawOrbits;
    suppS += res.suppS; suppT += res.suppT;
    modesS += res.modesS; modesT += res.modesT;
    splitCount += res.splitCount;
    bridgeFallbacks += res.bridgeFallbacks;
    if (res.maxLabel > maxLabel) maxLabel = res.maxLabel;
    for (let si = 0; si < wpStates.length; si++) {
      wpStates[si].wS += res.wpAccs[si].wS;
      wpStates[si].wT += res.wpAccs[si].wT;
    }
    for (let q of [1, 2, 4, 7]) {
      Gsupp[q] += res.Gsupp[q];
      Gmode[q] += res.Gmode[q];
      let gm = Gmap[q], { keys, vals } = res.Gout[q];
      for (let i = 0; i < keys.length; i++) {
        let k = keys[i], v = vals[i];
        let old = gm.get(k);
        if (old === undefined) gm.set(k, v);
        else gm.set(k, old + v);
      }
    }
  }

  // Exact bit-for-bit Batch 27 mixed15 census assertions
  if (rawOrbits !== 222994 || suppS !== 219209760 || suppT !== 59668515 ||
      modesS !== 301558302 || modesT !== 83832354 || splitCount !== 197572 || maxLabel !== 5) {
    throw Error(`mixed15 census mismatch: raw=${rawOrbits}, suppS=${suppS}, suppT=${suppT}, modesS=${modesS}, modesT=${modesT}, split=${splitCount}, maxL=${maxLabel}`);
  }
  if (Gsupp[1] + Gsupp[2] + Gsupp[4] !== suppS || Gsupp[7] !== suppT ||
      Gmode[1] + Gmode[2] + Gmode[4] !== modesS || Gmode[7] !== modesT) {
    throw Error("Gsupp/Gmode mismatch vs mixed15 census");
  }
  log(`mixed15 Census PASS (EXACT Batch 27 match): orbits=${rawOrbits}, splitRows=${rowsM15.length}, splitOrbs=${splitCount}, bridgeFB=${bridgeFallbacks}, supp=${suppS + suppT}, modes=${modesS + modesT}`);

  // --- Phase 3: Build SharedArrayBuffer PlansM15[1, 2, 4, 7] ---
  const PlansM15 = {};
  const sharedPlansM15 = {};
  for (let q of [1, 2, 4, 7]) {
    let gm = Gmap[q], nG = gm.size;
    let maps = [new Map(), new Map(), new Map()], lay = [[], [], []];
    let weightsBuf = new SharedArrayBuffer(nG * 8);
    let i0Buf = new SharedArrayBuffer(nG * 4);
    let i1Buf = new SharedArrayBuffer(nG * 4);
    let i2Buf = new SharedArrayBuffer(nG * 4);
    let weights = new Float64Array(weightsBuf);
    let i0 = new Uint32Array(i0Buf), i1 = new Uint32Array(i1Buf), i2 = new Uint32Array(i2Buf);
    let weightsQ = new Array(nG);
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
    gm.clear();
    PlansM15[q] = { nG, lay, weights, weightsQ, i0, i1, i2 };
    sharedPlansM15[q] = { nG, lay, weightsBuf, i0Buf, i1Buf, i2Buf };
  }
  if (PlansM15[2].nG !== PlansM15[4].nG) throw Error("q=2 vs q=4 plan size asymmetry");
  log(`PlansM15 built in SharedArrayBuffer: q=1:${PlansM15[1].nG}, q=2:${PlansM15[2].nG}, q=4:${PlansM15[4].nG}, q=7:${PlansM15[7].nG}`);

  // --- Phase 4: Evaluate E_prof(mixed15, mixed15) via Canonical 3-Slice Tasks across 12 workers ---
  const uniqueTasksMap = new Map();
  const rowAxisKeys = new Array(rowsM15.length * 3);
  for (let ri = 0; ri < rowsM15.length; ri++) {
    let a = rowsM15[ri];
    for (let axis = 0; axis < 3; axis++) {
      let qRot = rotq(a.q, axis);
      let cA = a.cuts[axis];
      let ck = canon3SliceKey(qRot, cA);
      rowAxisKeys[ri * 3 + axis] = ck;
      if (!uniqueTasksMap.has(ck)) {
        uniqueTasksMap.set(ck, { key: ck, qRot, c0: cA[0], c1: cA[1], c2: cA[2] });
      }
    }
  }
  const uniqueTasks = [...uniqueTasksMap.values()];
  log(`Canonical 3-slice deduplication: ${rowsM15.length * 3} row-axes -> ${uniqueTasks.length} unique canonical profiles (${rowsM15.length * 3 - uniqueTasks.length} cache hits)`);

  const taskBuckets = Array.from({ length: N_WORKERS }, () => []);
  for (let i = 0; i < uniqueTasks.length; i++) taskBuckets[i % N_WORKERS].push(uniqueTasks[i]);
  const profResults = await runWorkerPool("eval_prof_tasks", taskBuckets.map(tasks => ({ tasks, sharedPlans: sharedPlansM15 })));

  const rawByKey = new Map();
  for (let res of profResults) {
    for (let [key, raw] of res.results) rawByKey.set(key, raw);
  }

  // Assemble selfRes and run 20 uncanonicalized pure-BigInt Q30 spot checks
  let totS = 0n, totT = 0n;
  const selfRowVals = new Array(rowsM15.length);
  const byOcS = {}, byOcT = {};
  for (let oc of [3, 5, 7, 9, 11, 13]) { byOcS[oc] = 0n; byOcT[oc] = 0n; }
  const spotIndices = new Set();
  for (let i = 0; i < 20; i++) spotIndices.add(Math.floor(i * rowsM15.length / 20));
  let spotChecked = 0;

  for (let ri = 0; ri < rowsM15.length; ri++) {
    let a = rowsM15[ri];
    let bestCap = null;
    for (let axis = 0; axis < 3; axis++) {
      let ck = rowAxisKeys[ri * 3 + axis];
      let raw = rawByKey.get(ck);
      let cap = mul(pow(a.facs[axis], 2), raw);

      if (axis === 0 && spotIndices.has(ri)) {
        let qRot = rotq(a.q, 0), z = PlansM15[qRot], cA = a.cuts[0];
        let v0Arr = z.lay[0].map(c => layerQ(cA[0], c));
        let v1Arr = z.lay[1].map(c => layerQ(cA[1], c));
        let v2Arr = z.lay[2].map(c => layerQ(cA[2], c));
        let sumQ = 0n, wQ = z.weightsQ, i0 = z.i0, i1 = z.i1, i2 = z.i2, nG = z.nG;
        for (let j = 0; j < nG; j++) {
          sumQ += mul(wQ[j], mul(mul(v0Arr[i0[j]], v1Arr[i1[j]]), v2Arr[i2[j]]));
        }
        let rawQ = ce(sumQ * Q * Q, den2);
        let capQ = mul(pow(a.facs[0], 2), rawQ);
        if (cap < capQ) throw Error(`Self outward-rounding violation at row ${ri}: ${cap} < ${capQ}`);
        spotChecked++;
      }
      if (bestCap === null || cap < bestCap) bestCap = cap;
    }
    let v = BigInt(a.N * a.t) * mul(a.w, bestCap);
    selfRowVals[ri] = v;
    if (a.q === 7) { totT += v; byOcT[a.oc] += v; }
    else { totS += v; byOcS[a.oc] += v; }
  }
  log(`E_prof(mixed15) PASS (spotChecked=${spotChecked}/20): S=${fmtQ(totS)}, T=${fmtQ(totT)}, TOT=${fmtQ(totS + totT)}`);
  for (let oc of [3, 5, 7, 9, 11, 13]) {
    log(`  oc=${oc}: S=${fmtQ(byOcS[oc])}, T=${fmtQ(byOcT[oc])}, TOT=${fmtQ(byOcS[oc] + byOcT[oc])}`);
  }

  // Free PlansM15 memory before lower crosses
  for (let q of [1, 2, 4, 7]) { PlansM15[q] = null; sharedPlansM15[q] = null; }

  // --- Phase 5: Lower Odd Degrees D3, D5, D7 & Direct Lower Crosses ---
  function generateSmallOdd(target, needVarMeta) {
    const beta1Cap = makeCapTabForP(1n, 1n);
    const rows = [];
    let suppS = 0, suppT = 0, modesS = 0, modesT = 0;
    const exkey = arr => arr.slice().sort((x, y) => x - y).join(",");
    for (let oc of [3, 5, 7].filter(x => x <= target)) {
      const kAdd = (target - oc) / 2;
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
          let pMap = new Map(), w = Q, eArr = [], nArr = [], fm = [0n, 0n, 0n, 0n, 0n, 0n];
          let f1 = 0, f2 = 0, f3 = false, f4 = false;
          for (let e = 0; e < E; e++) if (p[e]) {
            pMap.set(e, p[e]); eArr.push(e); nArr.push(p[e]);
            fm[p[e]] |= em[e]; w = mul(w, r1_exact[p[e]]);
            if (p[e] === 1) f1++; else if (p[e] === 2) f2++; else if (p[e] === 3) f3 = true; else f4 = true;
          }
          if (q === 7) { suppT += N; modesT += N * t; } else { suppS += N; modesS += N * t; }
          let cuts = cutCodes(pMap), hFacs = profHFacs(pMap);
          let vm = needVarMeta ? computeVarMeta(pMap, a, eArr, nArr, f1, f2, f3, f4, t) : null;
          let b1V = needVarMeta ? evalVModeSum(vm, t, beta1Cap.capTab, beta1Cap.r2pow) : null;
          rows.push({
            oc, q, t, N, w, facs: hFacs, cuts, eArr, nArr, fm,
            M1: needVarMeta ? sr(vm.M2) : 0n, V1: needVarMeta ? b1V.Vmax : 0n,
          });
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
    return { rows, suppS, suppT, modesS, modesT };
  }

  function buildSmallPlans(rows, expectedSuppS, expectedModesS) {
    const Gmap = Array.from({ length: 8 }, () => new Map());
    const Gsupp = Array(8).fill(0), Gmode = Array(8).fill(0);
    for (let r of rows) {
      let eArr = r.eArr, nArr = r.nArr, len = eArr.length;
      let wf = [0, 1, 2].map(ax => BigInt(r.t) * mul(r.w, pow(r.facs[ax], 2)));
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
        Gsupp[qImg]++; Gmode[qImg] += r.t;
      }
      if (used.size !== r.N) throw Error("small orbit expand mismatch");
    }
    if (Gsupp[1] + Gsupp[2] + Gsupp[4] !== expectedSuppS || Gmode[1] + Gmode[2] + Gmode[4] !== expectedModesS) {
      throw Error("small plan census mismatch");
    }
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

  function evalSmallProfileCross(PlansB, spotCount = 5) {
    const rawCache = new Map();
    for (let u of uniqueTasks) {
      let z = PlansB[u.qRot];
      if (z.nG === 0) { rawCache.set(u.key, 0n); continue; }
      let cA = [u.c0, u.c1, u.c2], vals = [null, null, null];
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
      rawCache.set(u.key, ce(flRound(sum, nG) * Q * Q, den2));
    }

    let totS = 0n;
    const rowVals = new Array(rowsM15.length).fill(0n);
    const spotIndices = new Set();
    for (let i = 0; i < spotCount; i++) spotIndices.add(Math.floor(i * rowsM15.length / spotCount));
    let spotChecked = 0;

    for (let ri = 0; ri < rowsM15.length; ri++) {
      let a = rowsM15[ri];
      if (a.q === 7) continue;
      let bestCap = null;
      for (let axis = 0; axis < 3; axis++) {
        let raw = rawCache.get(rowAxisKeys[ri * 3 + axis]);
        let cap = mul(pow(a.facs[axis], 2), raw);
        if (axis === 0 && spotIndices.has(ri)) {
          let z = PlansB[rotq(a.q, 0)], cA = a.cuts[0];
          let sumQ = 0n;
          for (let j = 0; j < z.nG; j++) {
            let v0 = layerQ(cA[0], z.lay[0][z.i0[j]]);
            let v1 = layerQ(cA[1], z.lay[1][z.i1[j]]);
            let v2 = layerQ(cA[2], z.lay[2][z.i2[j]]);
            sumQ += mul(z.weightsQ[j], mul(mul(v0, v1), v2));
          }
          let capQ = mul(pow(a.facs[0], 2), ce(sumQ * Q * Q, den2));
          if (cap < capQ) throw Error(`Small cross outward-rounding violation at row ${ri}`);
          spotChecked++;
        }
        if (bestCap === null || cap < bestCap) bestCap = cap;
      }
      let v = BigInt(a.N * a.t) * mul(a.w, bestCap);
      rowVals[ri] = v;
      totS += v;
    }
    return { totS, rowVals, spotChecked };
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
        let qImg = 0, fm = [0n, 0n, 0n, 0n, 0n, 0n], pMap = new Map();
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
          fm, mAll: fm[1] | fm[2] | fm[3] | fm[4] | fm[5], cuts, facs,
        });
      }
      if (used.size !== b.N) throw Error("member expand mismatch");
    }
    return byQ;
  }

  async function evalPairwiseParallel(membersBByQ) {
    const chunks = [];
    for (let i = 0; i < N_WORKERS; i++) {
      let startIdx = Math.floor(i * rowsM15.length / N_WORKERS);
      let endIdx = Math.floor((i + 1) * rowsM15.length / N_WORKERS);
      if (endIdx > startIdx) chunks.push({ rowSlice: rowsM15.slice(startIdx, endIdx), startIdx, membersBByQ });
    }
    const resList = await runWorkerPool("eval_pairwise", chunks);
    let totS = 0n;
    const rowVals = new Array(rowsM15.length);
    for (let res of resList) {
      totS += res.totS;
      for (let i = 0; i < res.rowVals.length; i++) rowVals[res.startIdx + i] = res.rowVals[i];
    }
    return { totS, rowVals };
  }

  function greedyRowPsdSplit(selfVals, dirVals, E_B_S) {
    let idxs = [];
    for (let i = 0; i < rowsM15.length; i++) if (rowsM15[i].q !== 7) idxs.push(i);
    idxs.sort((i, j) => {
      let ri = Number(dirVals[i]) / Math.max(1, Number(selfVals[i]));
      let rj = Number(dirVals[j]) / Math.max(1, Number(selfVals[j]));
      return ri - rj;
    });
    let remSelf = 0n;
    for (let i of idxs) remSelf += selfVals[i];
    let wholePsd = psdQ(remSelf, E_B_S);
    let directSum = 0n, best = wholePsd, bestK = 0;
    for (let k = 0; k < idxs.length; k++) {
      let i = idxs[k];
      remSelf -= selfVals[i];
      directSum += dirVals[i];
      let cand = directSum + psdQ(remSelf, E_B_S);
      if (cand < best) { best = cand; bestK = k + 1; }
    }
    return { best, bestK, totalRows: idxs.length, rawDirect: directSum, wholePsd };
  }

  const E3_S = P(".005201613630");
  const E5_S = P(".000251898627");
  const E7_S = combineQ(P(".000036169235"), P(".000068879415"), P(".000002858439"), P(".000013951326"));

  const d3 = generateSmallOdd(3, true);
  if (d3.modesS !== 27 || d3.modesT !== 0) throw Error("D3 modes mismatch");
  const d5 = generateSmallOdd(5, true);
  if (d5.modesS !== 324 || d5.modesT !== 0) throw Error("D5 modes mismatch");
  const d7 = generateSmallOdd(7, false);
  if (d7.modesS !== 7047 || d7.modesT !== 0) throw Error("D7 modes mismatch");
  log(`Lower odd censuses PASS: D3=${d3.modesS}, D5=${d5.modesS}, D7=${d7.modesS}`);

  const PlansD3 = buildSmallPlans(d3.rows, d3.suppS, d3.modesS);
  const PlansD5 = buildSmallPlans(d5.rows, d5.suppS, d5.modesS);
  const PlansD7 = buildSmallPlans(d7.rows, d7.suppS, d7.modesS);

  const c3Prof = evalSmallProfileCross(PlansD3, 5);
  const c3Pair = await evalPairwiseParallel(expandMembersByQ(d3.rows));
  const c3RowBest = rowsM15.map((_, i) => min(c3Prof.rowVals[i], c3Pair.rowVals[i]));
  const c3Split = greedyRowPsdSplit(selfRowVals, c3RowBest, E3_S);
  log(`C(mixed15, D3): PSD=${fmtQ(c3Split.wholePsd)}, prof=${fmtQ(c3Prof.totS)}, pair=${fmtQ(c3Pair.totS)}, split=${fmtQ(c3Split.best)} (directRows=${c3Split.bestK}/${c3Split.totalRows})`);

  const c5Prof = evalSmallProfileCross(PlansD5, 5);
  const c5Pair = await evalPairwiseParallel(expandMembersByQ(d5.rows));
  const c5RowBest = rowsM15.map((_, i) => min(c5Prof.rowVals[i], c5Pair.rowVals[i]));
  const c5Split = greedyRowPsdSplit(selfRowVals, c5RowBest, E5_S);
  log(`C(mixed15, D5): PSD=${fmtQ(c5Split.wholePsd)}, prof=${fmtQ(c5Prof.totS)}, pair=${fmtQ(c5Pair.totS)}, split=${fmtQ(c5Split.best)} (directRows=${c5Split.bestK}/${c5Split.totalRows})`);

  const c7Prof = evalSmallProfileCross(PlansD7, 5);
  const c7Split = greedyRowPsdSplit(selfRowVals, c7Prof.rowVals, E7_S);
  log(`C(mixed15, D7): PSD=${fmtQ(c7Split.wholePsd)}, prof=${fmtQ(c7Prof.totS)}, split=${fmtQ(c7Split.best)} (directRows=${c7Split.bestK}/${c7Split.totalRows})`);

  // --- Phase 6: Write exact Q30 JSON output ---
  const wpTable = wpStates.map(st => ({
    pStr: st.pStr, sStr: st.sStr, aStr: st.aStr, src: st.src,
    W_S: String(st.wS), W_T: String(st.wT),
  }));
  const outObj = {
    scale: "10^30",
    census: {
      rawOrbits,
      splitRows: rowsM15.length,
      splitOrbits: splitCount,
      bridgeFallbacks,
      maxLabel,
      suppS, suppT,
      modesS, modesT,
      D3_modes: d3.modesS,
      D5_modes: d5.modesS,
      D7_modes: d7.modesS,
      uniqueCanon3SliceTasks: uniqueTasks.length,
    },
    M15_S: String(totS),
    M15_T: String(totT),
    M15_TOT: String(totS + totT),
    byOc: Object.fromEntries([3, 5, 7, 9, 11, 13].map(oc => [oc, { S: String(byOcS[oc]), T: String(byOcT[oc]) }])),
    C_m15_D3: String(c3Split.best),
    C_m15_D3_prof: String(c3Prof.totS),
    C_m15_D3_pair: String(c3Pair.totS),
    C_m15_D3_psd: String(c3Split.wholePsd),
    C_m15_D3_directRows: c3Split.bestK,
    C_m15_D5: String(c5Split.best),
    C_m15_D5_prof: String(c5Prof.totS),
    C_m15_D5_pair: String(c5Pair.totS),
    C_m15_D5_psd: String(c5Split.wholePsd),
    C_m15_D5_directRows: c5Split.bestK,
    C_m15_D7: String(c7Split.best),
    C_m15_D7_prof: String(c7Prof.totS),
    C_m15_D7_psd: String(c7Split.wholePsd),
    C_m15_D7_directRows: c7Split.bestK,
    wpTable,
  };
  const outPath = path.join(__dirname, "mixed15_batch41_q30.json");
  fs.writeFileSync(outPath, JSON.stringify(outObj, null, 2));
  log(`Wrote exact Q30 JSON to ${outPath}`);

  console.log("\n=== SUMMARY OF BATCH 41 MIXED15 SHARPENING (10^-12 CEILINGS) ===");
  console.log(`  E(mixed15) Single: ${fmtQ(totS)}  (B27: 0.003232402871)`);
  console.log(`  E(mixed15) Triple: ${fmtQ(totT)}  (B27: 0.000740486831)`);
  console.log(`  E(mixed15) TOTAL:  ${fmtQ(totS + totT)}  (B27: 0.003972889701)`);
  console.log(`  C(m15, D3) [1-way]: ${fmtQ(c3Split.best)}  (PSD: ${fmtQ(c3Split.wholePsd)})`);
  console.log(`  C(m15, D5) [1-way]: ${fmtQ(c5Split.best)}  (PSD: ${fmtQ(c5Split.wholePsd)})`);
  console.log(`  C(m15, D7) [1-way]: ${fmtQ(c7Split.best)}  (PSD: ${fmtQ(c7Split.wholePsd)})`);
}

main().catch(err => { console.error(err); process.exit(1); });

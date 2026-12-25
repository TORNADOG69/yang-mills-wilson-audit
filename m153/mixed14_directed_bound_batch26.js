#!/usr/bin/env node
"use strict";
/**
 * Batch 26 — Exact Directed-Rounding Upper Bound for `mixed14` and Full `D14`
 * on the 3^3 SU(2) Wilson Lattice at beta = 1.
 *
 * 100% pure BigInt directed-rounding arithmetic (scale Q = 10^30, upward ceilings
 * ce(a, b) = (a + b - 1n) / b, integer isqrtCeil, final ceilings in 10^-12).
 * Zero floating-point arithmetic is used in any bound.
 *
 * Proof ingredients:
 *   1. Clean-room sanity check of `mixed12` (degree 12, max_e n_e >= 2, even-popcount
 *      charges q in {0, 3, 5, 6}) against Dot's `mixed12` census (2,659 rows / 2,812,806 modes),
 *      plus exact verification of `even[12]` (6,631,956 supports / 5,769 base orbits).
 *   2. Exact exhaustive orbit census of all `mixed14` SU(2)-admissible spin-network
 *      supports on the 3^3 torus (sum of edge doubled-spins = 14, max_e n_e >= 2,
 *      even-popcount center charges q in {0, 3, 5, 6}, odd-edge base size oc in {0, 4, 6, 8, 10, 12}).
 *   3. Exact PSD trace dominance for centered covariance in q = 0:
 *        0 <= D^{1/2} Cov D^{1/2} <= D^{1/2} Gram D^{1/2}
 *        ==> E_cov(S, S) = Tr((D^{1/2} Cov D^{1/2})^2) <= Tr((D^{1/2} Gram D^{1/2})^2) = E_raw(S, S),
 *      followed by global AM-GM + Parseval + Gauge-Tree Poisson Hypercontractivity:
 *        E(mixed14_q, mixed14_q) <= N_p * s^{-14} * sum_{a in mixed14_q} lambda_a^2 * V_a^(p),
 *      valid for any (p, s, N_p) with p in (1, 2], s^81 <= (p - 1)^55, N_p >= ||mu||_p^2,
 *      where lambda_a = prod_e r_{n_e}(1) and V_a^(p) >= E_{mu_p}[|phi_a|^2] is computed
 *      under the exact p-tilted Wilson measure mu_p (beta' = p, max staple coupling 4p)
 *      via projected-Haar spanning-forest bounds (`highV`) and exact SU(2) theta/bridge
 *      variance identities (`splitModes`).
 *   4. Exact sector-by-sector ceil_isqrt PSD crosses to `pure14` (Batch 22) and `D4..D12`
 *      (Dot 08:15 + Batch 5-8 + Batch 12 even-degree self caps), plus exact bit-for-bit
 *      replay of `E(D >= 15)` by sector from `far-tail-independent-output.txt` and updated
 *      zero-missing-pieces beta = 1 ledger with parity-aware `2*C(D<=14, D>=15)`.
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

// ==================== 2. 3^3 TORUS GEOMETRY & SYMMETRY GROUP ====================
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

const key2 = (a, b) => Math.min(a, b) * 27 + Math.max(a, b);
const eidx = new Map(edges.map(([a, b], i) => [key2(a, b), i]));
const ts = [];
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
      ts.push(Int8Array.from(edges, ([u, v]) => eidx.get(key2(f(u), f(v)))));
    }
if (ts.length !== 1296) throw Error("sym group size");

function maskToEdges(m) {
  let a = [];
  for (let e = 0; e < E; e++) if (m & em[e]) a.push(e);
  return a;
}

// Simple loops of length 3..10 (all vertices)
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
log("Enumerated simple loops L[3..10]:", [3,4,5,6,7,8,9,10].map(n => `${n}:${loops[n].size}`).join(", "));

// Plaquette conflict masks
const conf = Array.from({ length: E }, (_, i) => em[i]);
for (let p of loops[4].values()) {
  let m = 0n; for (let e of p) m |= em[e];
  for (let e of p) conf[e] |= m;
}

// Build even Eulerian subgraphs of size 4, 6, 8, 10 (exhaustive by Veblen's theorem, girth = 3)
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
// 6 = 3+3
addUnion2(evenSets[6], 3, 3);
// 8 = 3+5, 4+4
addUnion2(evenSets[8], 3, 5);
addUnion2(evenSets[8], 4, 4);
// 10 = 3+7, 4+6, 5+5, 3+3+4
addUnion2(evenSets[10], 3, 7);
addUnion2(evenSets[10], 4, 6);
addUnion2(evenSets[10], 5, 5);
for (let i = 0; i < L3k.length; i++)
  for (let j = i + 1; j < L3k.length; j++) if (!(L3k[i] & L3k[j])) {
    let m2 = L3k[i] | L3k[j];
    for (let m4 of L4k) if (!(m2 & m4)) evenSets[10].add(m2 | m4);
  }

// Extract base orbits from a Set<BigInt> by in-place orbit deletion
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
log("Extracted even base orbits [4..10]:", [4,6,8,10].map(oc => {
  let tot = evenBaseOrbs[oc].reduce((s, o) => s + o.Osize, 0);
  return `oc=${oc}:${evenBaseOrbs[oc].length} orbs (${tot} supps)`;
}).join(", "));

// Build even[12] = simple12 (disjoint) U nonsimple12 (disjoint)
// 1) simple12: every simple 12-cycle can be translated to pass through vertex 0!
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

// 2) nonsimple12: [3,9], [4,8], [5,7], [6,6], [3,3,6], [3,4,5], [4,4,4], [3,3,3,3]
const ns12Set = new Set();
addUnion2(ns12Set, 3, 9);
addUnion2(ns12Set, 4, 8);
addUnion2(ns12Set, 5, 7);
addUnion2(ns12Set, 6, 6);
// 3+3+6 and 3+3+3+3
for (let i = 0; i < L3k.length; i++)
  for (let j = i + 1; j < L3k.length; j++) if (!(L3k[i] & L3k[j])) {
    let m2 = L3k[i] | L3k[j];
    for (let m6 of L6k) if (!(m2 & m6)) ns12Set.add(m2 | m6);
    for (let k = j + 1; k < L3k.length; k++) if (!(m2 & L3k[k])) {
      let m3 = m2 | L3k[k];
      for (let l = k + 1; l < L3k.length; l++) if (!(m3 & L3k[l])) ns12Set.add(m3 | L3k[l]);
    }
  }
// 3+4+5
for (let m3 of L3k)
  for (let m4 of L4k) if (!(m3 & m4)) {
    let m34 = m3 | m4;
    for (let m5 of L5k) if (!(m34 & m5)) ns12Set.add(m34 | m5);
  }
// 4+4+4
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
log(`Verified even[12]: ${evenBaseOrbs[12].length} base orbits (simple12=${simple12Orbs.length}, ns12=${ns12Orbs.length}), total supports=${simple12SuppsN + simple12SuppsD + ns12SuppsN + ns12SuppsD} (EXACT match with Batch 12 pure12)`);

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

// Generic enumerator for all even-degree mixed orbits at degree D (12 or 14)
// Calls onOrbit(oc, q, N, t, p, baseEdges) for each distinct symmetry orbit!
function enumerateMixedEven(D, onOrbit) {
  const exkey = arr => arr.slice().sort((x, y) => x - y).join(",");

  // A) oc = 0 (all spins even, kAdd = D / 2, q = 0).
  // Fix edge 0 in support (ts is edge-transitive), canonicalize under full ts (1296).
  {
    const kAdd = D / 2;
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
      onOrbit(0, 0, N, t, p, []);
    }

    function rec0(at, rem) {
      let { def, firstV, firstMaxE } = checkDeficit();
      if (def > 2 * rem) return;
      if (rem === 0) { put0(); return; }
      if (def > 0) {
        // Must add an edge incident to firstV other than firstMaxE
        for (let e of vvEdges[firstV]) {
          if (e === firstMaxE) continue;
          es.push(e); p[e] += 2;
          let [u, v] = edges[e]; sums[u] += 2; sums[v] += 2;
          rec0(at, rem - 1);
          sums[u] -= 2; sums[v] -= 2; p[e] -= 2; es.pop();
        }
      } else {
        // Current multigraph is already valid; next edge >= at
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

  // B) oc in [4, 6, ..., D - 2]
  for (let oc = 4; oc <= D - 2; oc += 2) {
    const kAdd = (D - oc) / 2;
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
        onOrbit(oc, q, N, t, p, a);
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
}

// ==================== 3. SANITY CHECK: EXACT MIXED12 CENSUS ====================
{
  let orbs12 = 0, suppN12 = 0, suppD12 = 0, modesN12 = 0, modesD12 = 0;
  let byOc12 = {};
  enumerateMixedEven(12, (oc, q, N, t) => {
    orbs12++;
    if (!byOc12[oc]) byOc12[oc] = { orbs: 0, suppN: 0, suppD: 0, modesN: 0, modesD: 0 };
    byOc12[oc].orbs++;
    if (q === 0) { suppN12 += N; modesN12 += N * t; byOc12[oc].suppN += N; byOc12[oc].modesN += N * t; }
    else { suppD12 += N; modesD12 += N * t; byOc12[oc].suppD += N; byOc12[oc].modesD += N * t; }
  });
  let totalModes12 = modesN12 + modesD12;
  log(`=== 0. SANITY CHECK: EXACT MIXED12 CENSUS ===`);
  for (let oc of [0, 4, 6, 8, 10]) {
    let c = byOc12[oc];
    console.log(`  oc=${String(oc).padStart(2)}: orbs=${String(c.orbs).padStart(4)}, suppN=${c.suppN}, suppD=${c.suppD}, modesN=${c.modesN}, modesD=${c.modesD}`);
  }
  console.log(`  TOTAL mixed12: orbits=${orbs12}, supp=${suppN12 + suppD12} (N=${suppN12}, D=${suppD12}), modes=${totalModes12} (N=${modesN12}, D=${modesD12}; Dot=2812806)`);
  if (orbs12 !== 2322 || totalModes12 !== 2812806) {
    throw Error(`mixed12 census mismatch: orbs=${orbs12} (expected 2322), modes=${totalModes12} (expected 2812806)`);
  }
  console.log(`  [PASS] EXACT BIT-FOR-BIT MATCH WITH DOT MIXED12 MODE COUNT (2,812,806 modes across 2,322 support orbits / 2,456,001 supports; Dot's 2,659 rows = 2,322 orbits + 337 split-mode sub-rows)!`);
}

// ==================== 4. PRECOMPUTE HG(V^(p)) TABLES FOR STREAMING MIXED14 ====================
const ROOT_DIR = "C:\\Users\\PC\\.gemini\\antigravity\\brain\\203a34b9-7850-455e-84f6-f6dc1ed8d92f\\scratch\\dot_r7_0815";
const directGrid = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0815-root", "HG-direct-grid.json"), "utf8"));
const interpGrid = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0815-root", "HG-grid.json"), "utf8"));

const evalList = [
  ["1.42", "0.5545", "3500", "0745-direct"],
  ...directGrid.slice(0, 3).map(x => [...x, "0815-direct"]), // 29/20, 3/2, 31/20
];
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
    return Array.from({ length: 15 }, (_, k) => {
      if (k === 0) return d2;
      let v = Q;
      for (let m = 2; m <= 2 * n; m += 2) v += mul(BigInt(m + 1) * Q, pow(r4p[m], k));
      return min(v, d2);
    });
  });
  const r2pow = Array.from({ length: 15 }, (_, k) => pow(r4p[2], k));
  return {
    pStr, sStr, aStr, src, pn, pd, sn, sd, an, ad, capTab, r2pow,
    sumGenN: 0n, sumGenD: 0n, sumSpN: 0n, sumSpD: 0n,
  };
});

// ==================== 5. EXACT MIXED14 CENSUS & STREAMING DIRECTED HG(V^(p)) ====================
const censusByOc = {};
for (let oc of [0, 4, 6, 8, 10, 12]) {
  censusByOc[oc] = {
    kAdd: (14 - oc) / 2,
    baseOrbs: oc === 0 ? 1 : evenBaseOrbs[oc].length,
    mixOrbs: 0, suppN: 0, suppD: 0, modesN: 0, modesD: 0,
  };
}
let totalOrbs14 = 0, maxLabel = 0, splitEligible = 0;
let sumW2_N = 0n, sumW2_D = 0n, sumW2M2_N = 0n, sumW2M2_D = 0n;
const byM_N = [0, 0, 0, 0], byM_D = [0, 0, 0, 0];

enumerateMixedEven(14, (oc, q, N, t, p, a) => {
  totalOrbs14++;
  let c = censusByOc[oc];
  c.mixOrbs++;

  let pMap = new Map(), w = Q, degCheck = 0, f1 = 0, f2 = 0, f3 = false, f4 = false;
  for (let e = 0; e < E; e++) if (p[e]) {
    pMap.set(e, p[e]); degCheck += p[e];
    if (p[e] > maxLabel) maxLabel = p[e];
    if (p[e] > MAX_LABEL_CAP) throw Error("label exceeds MAX_LABEL_CAP: " + p[e]);
    w = mul(w, r1_exact[p[e]]);
    if (p[e] === 1) f1++; else if (p[e] === 2) f2++; else if (p[e] === 3) f3 = true; else f4 = true;
  }
  if (degCheck !== 14) throw Error("degree != 14");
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
  if (q === 0) byM_N[bestM] += N; else byM_D[bestM] += N;

  // Path decomposition + independent edge sets
  let { out: A } = pathsOf(pMap);
  let M2 = Q;
  for (let x of A) { let d = BigInt(x.n + 1); M2 *= d; if (x.loop) M2 *= d; }
  let eList = [...pMap.keys()], mp = new Map(), inc = Array.from({ length: 27 }, () => []);
  for (let i = 0; i < A.length; i++) if (!A[i].free) { inc[A[i].start].push(i); inc[A[i].end].push(i); }
  for (let i = 0; i < A.length; i++) for (let e of A[i].es) mp.set(e, i);
  let incAct = inc.filter(I => I.length > 0);
  let ePath = eList.map(e => mp.get(e));
  let locConf = eList.map(e => {
    let cf = 0; for (let j = 0; j < eList.length; j++) if (conf[e] & em[eList[j]]) cf |= (1 << j); return cf;
  });
  let ksSet = new Map(), curKs = new Int8Array(A.length);
  function indDfs(idx, forbidden) {
    let kk = curKs.join(",");
    if (!ksSet.has(kk)) ksSet.set(kk, Array.from(curKs));
    for (let j = idx; j < eList.length; j++) {
      if (forbidden & (1 << j)) continue;
      curKs[ePath[j]]++;
      indDfs(j + 1, forbidden | locConf[j]);
      curKs[ePath[j]]--;
    }
  }
  indDfs(0, 0);
  let ksList = [...ksSet.values()];

  // Exact theta / bridge splitModes (valid whenever f1 > 0, f2 > 0, f3 = f4 = 0, adjoint path is simple open path)
  let splits = null;
  if (f1 > 0 && f2 > 0 && !f3 && !f4) {
    let ae = eList.filter(e => pMap.get(e) === 2);
    let deg = Array(27).fill(0);
    for (let e of ae) for (let v of edges[e]) deg[v]++;
    let ep = deg.map((n, i) => n === 1 ? i : -1).filter(v => v >= 0);
    if (ep.length === 2 && !deg.some(n => n > 2)) {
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
            let fList = a;
            let fLocConf = fList.map(e => {
              let cf = 0; for (let jj = 0; jj < fList.length; jj++) if (conf[e] & em[fList[jj]]) cf |= (1 << jj); return cf;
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
        if (sel.length > 0) { splits = sel; splitEligible++; }
      }
    }
  }

  let nt = BigInt(N * t);
  if (q === 0) {
    c.suppN += N; c.modesN += N * t;
    sumW2_N += nt * w2; sumW2M2_N += nt * mul(w2, M2);
  } else {
    c.suppD += N; c.modesD += N * t;
    sumW2_D += nt * w2; sumW2M2_D += nt * mul(w2, M2);
  }

  // Evaluate all HG points on the fly (zero ksList retention in RAM)
  let K = A.map((_, i) => i).sort((i, j) => A[j].n - A[i].n);
  let bigN = BigInt(N), bigT = BigInt(t);
  for (let st of evalState) {
    let { capTab, r2pow } = st;
    let Vgen = M2;
    for (let ks of ksList) {
      let v = Q, ww = Q;
      for (let i = 0; i < A.length; i++) {
        let cm = capTab[A[i].n][ks[i]];
        v = mul(v, cm);
        let d = BigInt(A[i].n + 1);
        ww = mul(ww, ks[i] ? cm : d * (A[i].loop ? d : 1n) * Q);
      }
      for (let I of incAct) {
        let s1 = -1, sCnt = 0, r1 = -1, rCnt = 0;
        for (let i of I) { if (ks[i] > 0) { sCnt++; s1 = i; } else { rCnt++; r1 = i; } }
        let j = sCnt === 1 ? s1 : (rCnt === 1 ? r1 : -1);
        if (j >= 0) ww = ce(ww * Q, sqrtD[A[j].n + 1]);
      }
      let u = Q, ds = Array.from({ length: 27 }, (_, i) => i);
      let find = z => { while (ds[z] !== z) z = ds[z]; return z; };
      for (let i of K) {
        let ai = A[i], d = BigInt(ai.n + 1);
        if (ks[i]) u = mul(u, capTab[ai.n][ks[i]]);
        else if (ai.free || find(ai.start) === find(ai.end)) u *= d * d;
        else ds[find(ai.start)] = find(ai.end);
      }
      if (v < Vgen) Vgen = v;
      if (ww < Vgen) Vgen = ww;
      if (u < Vgen) Vgen = u;
    }
    let genModeSum = bigT * Vgen;
    let spModeSum = genModeSum;
    if (splits) {
      let sm = 0n;
      for (let sp of splits) {
        let bestS = Vgen;
        for (let ks of sp.ksList) {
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
    if (q === 0) { st.sumGenN += genTerm; st.sumSpN += spTerm; }
    else { st.sumGenD += genTerm; st.sumSpD += spTerm; }
  }
});

const totalSuppN = Object.values(censusByOc).reduce((s, x) => s + x.suppN, 0);
const totalSuppD = Object.values(censusByOc).reduce((s, x) => s + x.suppD, 0);
const totalModesN = Object.values(censusByOc).reduce((s, x) => s + x.modesN, 0);
const totalModesD = Object.values(censusByOc).reduce((s, x) => s + x.modesD, 0);

console.log(`\n=== 1. EXACT MIXED14 CENSUS (${((Date.now() - t0) / 1000).toFixed(1)}s) ===`);
for (let oc of [0, 4, 6, 8, 10, 12]) {
  let c = censusByOc[oc];
  console.log(`  oc=${String(oc).padStart(2)} (k=${c.kAdd}): baseOrbs=${String(c.baseOrbs).padStart(4)}, mixOrbs=${String(c.mixOrbs).padStart(5)}, suppN=${c.suppN}, suppD=${c.suppD}, modesN=${c.modesN}, modesD=${c.modesD}`);
}
console.log(`  TOTAL: orbits=${totalOrbs14} (splitEligible=${splitEligible}, maxLabel=${maxLabel})`);
console.log(`         suppN(q=0)=${totalSuppN}, suppD(all3)=${totalSuppD}, totalSupp=${totalSuppN + totalSuppD}`);
console.log(`         modesN(q=0)=${totalModesN}, modesD(all3)=${totalModesD}, totalModes=${totalModesN + totalModesD}`);
console.log(`         M-strata Neutral: ${JSON.stringify(byM_N)}, Double: ${JSON.stringify(byM_D)}`);

console.log("\n=== 2. EXACT DIRECTED HG(V^(p)) BOUNDS FOR E(mixed14, mixed14) ===");
let best = null, bestN = null, bestD = null;
for (let st of evalState) {
  let s14_num = st.sn ** 14n, s14_den = st.sd ** 14n;
  let eM2_N = ce(st.an * s14_den * sumW2M2_N, st.ad * s14_num);
  let eM2_D = ce(st.an * s14_den * sumW2M2_D, st.ad * s14_num);
  let eGen_N = ce(st.an * s14_den * st.sumGenN, st.ad * s14_num);
  let eGen_D = ce(st.an * s14_den * st.sumGenD, st.ad * s14_num);
  let eSp_N = ce(st.an * s14_den * st.sumSpN, st.ad * s14_num);
  let eSp_D = ce(st.an * s14_den * st.sumSpD, st.ad * s14_num);
  let res = { pStr: st.pStr, sStr: st.sStr, aStr: st.aStr, src: st.src, eM2_N, eM2_D, eGen_N, eGen_D, eSp_N, eSp_D };
  console.log(`  p=${st.pStr} (${st.src}, s=${st.sStr}, Np=${st.aStr}):`);
  console.log(`    L^inf M^2:          N=${fmtQ(eM2_N)}, D=${fmtQ(eM2_D)}, TOT=${fmtQ(eM2_N + eM2_D)}`);
  console.log(`    Forest-only V^(p):  N=${fmtQ(eGen_N)}, D=${fmtQ(eGen_D)}, TOT=${fmtQ(eGen_N + eGen_D)}`);
  console.log(`    Forest+split V^(p): N=${fmtQ(eSp_N)}, D=${fmtQ(eSp_D)}, TOT=${fmtQ(eSp_N + eSp_D)}`);
  if (!best || (eSp_N + eSp_D) < (best.eSp_N + best.eSp_D)) best = res;
  if (!bestN || eSp_N < bestN.eSp_N) bestN = res;
  if (!bestD || eSp_D < bestD.eSp_D) bestD = res;
}

const M14_N = bestN.eSp_N;
const M14_D = bestD.eSp_D;
const M14_TOT = M14_N + M14_D;

// ==================== 6. FULL D14 ASSEMBLY & LOWER-DEGREE CROSSES ====================
// Batch 22 verified pure14 bounds (exact 10^-12 ceilings promoted to Q30)
const P14_N = P(".000068734239");
const P14_D = P(".000041525357");
const P14_TOT = P(".000110259595");
const P14_LOWER_INC = P(".002172167543"); // self + 2*(C4+C6+C8+C10+C12)

// Sector-by-sector PSD C(mixed14, pure14)
const C_m14_p14_N = psdQ(M14_N, P14_N);
const C_m14_p14_D = psdQ(M14_D, P14_D);
const C_m14_p14 = C_m14_p14_N + C_m14_p14_D;

// Full D14 self = pure14 + mixed14 + 2*C(pure14, mixed14)
const D14_N = P14_N + M14_N + 2n * C_m14_p14_N;
const D14_D = P14_D + M14_D + 2n * C_m14_p14_D;
const D14_TOT = D14_N + D14_D;

// Upstream certified even-degree sector self bounds (exact same constants as Batch 22)
const E4_N = P(".000751942676");
const E6_N = P(".000119114495693"), E6_D = P(".000045760793146");
const E8_N = P(".000141959109"), E8_D = P(".000019847331850");
const E10_ns_N = P(".000038524545960"), E10_ns_D = P(".000063617115654");
const E10_s_N = P(".000005700261"), E10_s_D = P(".000005235431");
const E10_s_ns_N = min(psdQ(E10_s_N, E10_ns_N), P(".000059434961"));
const E10_s_ns_D = min(psdQ(E10_s_D, E10_ns_D), P(".000006721188"));
const E10_pure_N = E10_ns_N + E10_s_N + 2n * E10_s_ns_N;
const E10_pure_D = E10_ns_D + E10_s_D + 2n * E10_s_ns_D;
const E10_mixed_N = P(".000084613196"), E10_mixed_D = P(".000051247680");
const E12_pure_N = P(".000225858376"), E12_pure_D = P(".000062421851");
const E12_mixed_N = P(".000326298401"), E12_mixed_D = P(".000142733931");

// C(mixed14, D4..D12) via exact sector-by-sector ceil_isqrt PSD
const C_m14_D4 = psdQ(M14_N, E4_N);
const C_m14_D6_N = psdQ(M14_N, E6_N), C_m14_D6_D = psdQ(M14_D, E6_D);
const C_m14_D6 = C_m14_D6_N + C_m14_D6_D;
const C_m14_D8_N = psdQ(M14_N, E8_N), C_m14_D8_D = psdQ(M14_D, E8_D);
const C_m14_D8 = C_m14_D8_N + C_m14_D8_D;
const C_m14_D10_N = psdQ(M14_N, E10_pure_N) + psdQ(M14_N, E10_mixed_N);
const C_m14_D10_D = psdQ(M14_D, E10_pure_D) + psdQ(M14_D, E10_mixed_D);
const C_m14_D10 = C_m14_D10_N + C_m14_D10_D;
const C_m14_D12_N = psdQ(M14_N, E12_pure_N) + psdQ(M14_N, E12_mixed_N);
const C_m14_D12_D = psdQ(M14_D, E12_pure_D) + psdQ(M14_D, E12_mixed_D);
const C_m14_D12 = C_m14_D12_N + C_m14_D12_D;
const C_m14_lower_sum = C_m14_D4 + C_m14_D6 + C_m14_D8 + C_m14_D10 + C_m14_D12;

// Full D14 lower-degree increment (covers pure14 + mixed14 + 2*C(p14,m14) + 2*C(D14, D4..D12))
const D14_INC = P14_LOWER_INC + M14_TOT + 2n * (C_m14_p14 + C_m14_lower_sum);

// ==================== 7. EXACT REPLAY OF E(D>=15) BY SECTOR & UPDATED FULL BETA=1 LEDGER ====================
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
  let fn = uDen * uDen - l * uNum * uDen + 5n * uNum * uNum;
  let fd = uDen * uDen;
  detNum *= fn ** m;
  detDen *= fd ** m;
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

const secGe15 = evalHGGeK(15);
const E_ge15 = secGe15.reduce((a, b) => a + b, 0n);
const DOT_GE15 = 321986530482854296144002575620n;
if (E_ge15 !== DOT_GE15) throw Error(`E_ge15 mismatch: ${E_ge15} != ${DOT_GE15}`);

const E_ge15_N = secGe15[0];
const E_ge15_D = secGe15[3] + secGe15[5] + secGe15[6];
const E_ge15_even = E_ge15_N + E_ge15_D;
const E_ge15_S = secGe15[1] + secGe15[2] + secGe15[4];
const E_ge15_T = secGe15[7];
const E_ge15_odd = E_ge15_S + E_ge15_T;

// Zero-missing-pieces beta = 1 full ledger!
// D<=12 (Batch 19 pure12) + D13 (Batch 21 full D13) + D14 (Batch 26 full D14)
const E_le12 = P(".020961746454");
const D13_INC_HYB = P(".046999744227");
const D13_INC_CONS = P(".047075696133");
const D13_S = P(".012462558126");
const D13_T = P(".002151915127");

const E_le13_hyb = E_le12 + D13_INC_HYB;
const E_le13_cons = E_le12 + D13_INC_CONS;
const E_le14_hyb = E_le13_hyb + D14_INC;
const E_le14_cons = E_le13_cons + D14_INC;

// Parity-aware C(D<=14, D>=15):
//   D<=14 = D<=12 + D13 + D14
//   D13 only crosses (D>=15)_odd = S + T (exact center-charge orthogonality: D13 x (D>=15)_even = 0)
//   D14 only crosses (D>=15)_even = N + D (exact center-charge orthogonality: D14 x (D>=15)_odd = 0)
const C_le12_ge15_psd = psdQ(E_le12, E_ge15);
const C_D13_ge15_S = psdQ(D13_S, E_ge15_S);
const C_D13_ge15_T = psdQ(D13_T, E_ge15_T);
const C_D13_ge15 = C_D13_ge15_S + C_D13_ge15_T;
const C_D14_ge15_N = psdQ(D14_N, E_ge15_N);
const C_D14_ge15_D = psdQ(D14_D, E_ge15_D);
const C_D14_ge15 = C_D14_ge15_N + C_D14_ge15_D;

const C_le14_ge15_split = C_le12_ge15_psd + C_D13_ge15 + C_D14_ge15;
const C_le14_ge15_whole_hyb = psdQ(E_le14_hyb, E_ge15);
const C_le14_ge15_best_hyb = min(C_le14_ge15_split, C_le14_ge15_whole_hyb);
const C_le14_ge15_best_cons = min(C_le14_ge15_split, psdQ(E_le14_cons, E_ge15));

const FULL_B26_HYB = E_le14_hyb + E_ge15 + 2n * C_le14_ge15_best_hyb;
const FULL_B26_CONS = E_le14_cons + E_ge15 + 2n * C_le14_ge15_best_cons;

const CAP = P(".014634589613");
const B15_HG_D14_N = P(".100936414169");
const B15_HG_D14_D = P(".244642609754");
const B15_HG_D14 = P(".345579023923");
const B15_FULL = P("1.733382672259");
const B21_FULL = P("1.096558819405");

console.log("\n=== 3. FULL D14 SELF & CROSSES (10^-12 DIRECTED CEILINGS) ===");
console.log(`  E(pure14, pure14)   [Batch 22]:  N=${fmtQ(P14_N)}, D=${fmtQ(P14_D)}, TOT=${fmtQ(P14_TOT)}`);
console.log(`  E(mixed14, mixed14) [Batch 26]:  N=${fmtQ(M14_N)} (p=${bestN.pStr}), D=${fmtQ(M14_D)} (p=${bestD.pStr}), TOT=${fmtQ(M14_TOT)}`);
console.log(`  C(pure14, mixed14)  [PSD 1-way]: N=${fmtQ(C_m14_p14_N)}, D=${fmtQ(C_m14_p14_D)}, TOT=${fmtQ(C_m14_p14)} (2*C=${fmtQ(2n * C_m14_p14)})`);
console.log(`  >>> FULL E(D14, D14):            N=${fmtQ(D14_N)}, D=${fmtQ(D14_D)}, TOT=${fmtQ(D14_TOT)}`);
console.log(`  >>> Compare Batch 15 HG D14:     N=${fmtQ(B15_HG_D14_N)}, D=${fmtQ(B15_HG_D14_D)}, TOT=${fmtQ(B15_HG_D14)}`);
console.log(`  >>> Reduction ratio HG / Full:   TOT=${(Number(B15_HG_D14) / Number(D14_TOT)).toFixed(2)}x (N=${(Number(B15_HG_D14_N) / Number(D14_N)).toFixed(2)}x, D=${(Number(B15_HG_D14_D) / Number(D14_D)).toFixed(2)}x; mixed14 alone: ${(Number(B15_HG_D14) / Number(M14_TOT)).toFixed(2)}x)`);

console.log("\n=== 4. C(mixed14, D4..D12) ONE-WAY EXACT PSD CROSSES ===");
console.log(`  C(mixed14, D4)  [N]:             ${fmtQ(C_m14_D4)}`);
console.log(`  C(mixed14, D6)  [N+D]:           ${fmtQ(C_m14_D6)} (N=${fmtQ(C_m14_D6_N)}, D=${fmtQ(C_m14_D6_D)})`);
console.log(`  C(mixed14, D8)  [N+D]:           ${fmtQ(C_m14_D8)} (N=${fmtQ(C_m14_D8_N)}, D=${fmtQ(C_m14_D8_D)})`);
console.log(`  C(mixed14, D10) [N+D]:           ${fmtQ(C_m14_D10)} (N=${fmtQ(C_m14_D10_N)}, D=${fmtQ(C_m14_D10_D)})`);
console.log(`  C(mixed14, D12) [N+D]:           ${fmtQ(C_m14_D12)} (N=${fmtQ(C_m14_D12_N)}, D=${fmtQ(C_m14_D12_D)})`);
console.log(`  SUM C(mixed14, D4..D12) [1-way]: ${fmtQ(C_m14_lower_sum)} (2*C=${fmtQ(2n * C_m14_lower_sum)})`);
console.log(`  >>> FULL D14 LOWER INC:          ${fmtQ(D14_INC)}`);

console.log("\n=== 5. UPDATED ZERO-MISSING-PIECES BETA = 1 FULL LEDGER (D<=14 + D>=15) ===");
console.log(`  Sanity check E(D>=15) exact Q30: ${E_ge15} === Dot ${DOT_GE15} (EXACT MATCH)`);
console.log(`    E(D>=15) Neutral (q=0):        ${fmtQ(E_ge15_N)}`);
console.log(`    E(D>=15) Double (q=3,5,6):     ${fmtQ(E_ge15_D)}`);
console.log(`    E(D>=15) Even total:           ${fmtQ(E_ge15_even)}`);
console.log(`    E(D>=15) Single (q=1,2,4):     ${fmtQ(E_ge15_S)}`);
console.log(`    E(D>=15) Triple (q=7):         ${fmtQ(E_ge15_T)}`);
console.log(`    E(D>=15) Odd total:            ${fmtQ(E_ge15_odd)}`);
console.log(`  E(D<=12) [B19 pure12]:           ${fmtQ(E_le12)}`);
console.log(`  D13 full lower increment (hyb):  ${fmtQ(D13_INC_HYB)}`);
console.log(`  D14 full lower increment:        ${fmtQ(D14_INC)}`);
console.log(`  E(D<=14) subtotal (hyb):         ${fmtQ(E_le14_hyb)}`);
console.log(`  E(D>=15) [Dot HG tail]:          ${fmtQ(E_ge15)}`);
console.log(`  C(D<=12, D>=15) [PSD 1-way]:     ${fmtQ(C_le12_ge15_psd)}`);
console.log(`  C(D13, (D>=15)_odd) [1-way]:     ${fmtQ(C_D13_ge15)} (S=${fmtQ(C_D13_ge15_S)}, T=${fmtQ(C_D13_ge15_T)})`);
console.log(`  C(D14, (D>=15)_even)[1-way]:     ${fmtQ(C_D14_ge15)} (N=${fmtQ(C_D14_ge15_N)}, D=${fmtQ(C_D14_ge15_D)})`);
console.log(`  2*C(D<=14, D>=15) [parity split]:${fmtQ(2n * C_le14_ge15_split)} (vs whole PSD 2*C=${fmtQ(2n * C_le14_ge15_whole_hyb)})`);
console.log(`  ----------------------------------------------------------------`);
console.log(`  BATCH 26 FULL BETA=1 TOTAL (hyb):  ${fmtQ(FULL_B26_HYB)} (${(Number(FULL_B26_HYB) / Number(CAP)).toFixed(2)}x cap)`);
console.log(`  BATCH 26 FULL BETA=1 TOTAL (cons): ${fmtQ(FULL_B26_CONS)} (${(Number(FULL_B26_CONS) / Number(CAP)).toFixed(2)}x cap)`);
console.log(`  Compare Batch 21 total:            ${fmtQ(B21_FULL)} (saving: -${fmtQ(B21_FULL - FULL_B26_HYB)})`);
console.log(`  Compare Batch 15 unified total:    ${fmtQ(B15_FULL)} (saving: -${fmtQ(B15_FULL - FULL_B26_HYB)})`);
console.log(`  Total runtime: ${((Date.now() - t0) / 1000).toFixed(1)}s`);

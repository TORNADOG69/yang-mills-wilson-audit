#!/usr/bin/env node
"use strict";
/**
 * Batch 21 — Exact Directed-Rounding Upper Bound for `mixed13` and Full `D13`
 * on the 3^3 SU(2) Wilson Lattice at beta = 1.
 *
 * 100% pure BigInt directed-rounding arithmetic (scale Q = 10^30, upward ceilings
 * ce(a, b) = (a + b - 1n) / b, integer ceil_isqrt, final ceilings in 10^-12).
 * Zero floating-point arithmetic is used in any bound.
 *
 * Proof ingredients:
 *   1. Exact exhaustive orbit census of all `mixed13` SU(2)-admissible spin-network
 *      supports on the 3^3 torus (sum of edge doubled-spins = 13, max_e n_e >= 2,
 *      odd-popcount center charges q in {1, 2, 4, 7}).
 *   2. Exact global AM-GM + Parseval + Gauge-Tree Poisson Hypercontractivity bound:
 *        E(mixed13_q, mixed13_q) <= N_p * s^{-13} * sum_{a in mixed13_q} lambda_a^2 * V_a^(p),
 *      valid for any (p, s, N_p) with p in (1, 2], s^81 <= (p - 1)^55, N_p >= ||mu||_p^2,
 *      where lambda_a = prod_e r_{n_e}(1) and V_a^(p) >= E_{mu_p}[|phi_a|^2] is computed
 *      under the exact p-tilted Wilson measure mu_p (beta' = p, max staple coupling 4p)
 *      via projected-Haar spanning-forest bounds (`highV`) and exact SU(2) theta/bridge
 *      variance identities (`splitModes`).
 *   3. Exact sector-by-sector ceil_isqrt PSD crosses to `pure13` (Batch 17) and `D3..D11`
 *      (Dot 08:15 odd-degree self caps), plus exact replay of `E(D >= 14)` by sector from
 *      `far-tail-independent-output.txt` and updated zero-missing-pieces beta = 1 ledger.
 */

const fs = require("fs");
const path = require("path");
const t0 = Date.now();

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
const r1_exact = Array.from({ length: 10 }, (_, n) =>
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

// Plaquette conflict masks
const conf = Array.from({ length: E }, (_, i) => em[i]);
for (let p of loops[4].values()) {
  let m = 0n; for (let e of p) m |= em[e];
  for (let e of p) conf[e] |= m;
}

// All odd Eulerian subgraphs of size 3, 5, 7, 9, 11 (exhaustive by Veblen's theorem, girth = 3)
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

// ==================== 3. EXACT MIXED13 ORBIT CENSUS & PRECOMPUTATION ====================
const orbits = [];
const censusByOc = {};
let maxLabel = 0, splitEligible = 0;
let sumW2_S = 0n, sumW2_T = 0n, sumW2M2_S = 0n, sumW2M2_T = 0n;
const byM_S = [0, 0, 0, 0], byM_T = [0, 0, 0, 0];

for (let oc of [3, 5, 7, 9, 11]) {
  const kAdd = (13 - oc) / 2;
  const seenBase = new Set();
  let baseOrbs = 0, mixOrbs = 0, suppS = 0, suppT = 0, modesS = 0, modesT = 0;
  for (let [m, a] of odd[oc]) {
    if (seenBase.has(m)) continue;
    baseOrbs++;
    let O = new Set(), stab = [];
    for (let tr of ts) {
      let z = 0n; for (let e of a) z |= em[tr[e]];
      O.add(z); if (z === m) stab.push(tr);
    }
    for (let z of O) seenBase.add(z);
    if (O.size * stab.length !== ts.length) throw Error("stabilizer");

    let q = 0; for (let e of a) q ^= charge[e];
    if (q !== 1 && q !== 2 && q !== 4 && q !== 7) throw Error("unexpected odd charge " + q);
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
      for (let e = 0; e < E; e++) if (p[e]) {
        pMap.set(e, p[e]); degCheck += p[e];
        if (p[e] > maxLabel) maxLabel = p[e];
        w = mul(w, r1_exact[p[e]]);
        if (p[e] === 1) f1++; else if (p[e] === 2) f2++; else if (p[e] === 3) f3 = true; else f4 = true;
      }
      if (degCheck !== 13) throw Error("degree != 13");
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
      if (q === 7) byM_T[bestM] += N; else byM_S[bestM] += N;

      // Path decomposition + independent edge sets
      let { out: A } = pathsOf(pMap);
      let M2 = Q;
      for (let x of A) { let d = BigInt(x.n + 1); M2 *= d; if (x.loop) M2 *= d; }
      let eList = [...pMap.keys()], mp = new Map(), inc = Array.from({ length: 27 }, () => []);
      for (let i = 0; i < A.length; i++) if (!A[i].free) { inc[A[i].start].push(i); inc[A[i].end].push(i); }
      for (let i = 0; i < A.length; i++) for (let e of A[i].es) mp.set(e, i);
      let ePath = eList.map(e => mp.get(e));
      let locConf = eList.map(e => {
        let c = 0; for (let j = 0; j < eList.length; j++) if (conf[e] & em[eList[j]]) c |= (1 << j); return c;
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
                  function recT(w, S, esT) {
                    if (w === v) { let mm = 0n; for (let e of esT) mm |= em[e]; pp0.push(mm); return; }
                    for (let e of vvEdges[w]) if (cA.es.includes(e)) {
                      let [x, y] = edges[e], jj = x === w ? y : x;
                      if (!(S >> jj & 1)) recT(jj, S | (1 << jj), [...esT, e]);
                    }
                  }
                  recT(u, 1 << u, []);
                  if (pp0.length !== 2 || (pp0[0] & pp0[1])) throw Error("split theta");
                  paths = [...pp0, ...spec.map(x => x.m)];
                }
                let fList = a;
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
            if (sel.length > 0) { splits = sel; splitEligible++; }
          }
        }
      }

      orbits.push({ q, t, N, w2, M2, A, inc: inc.filter(I => I.length > 0), ksList: [...ksSet.values()], splits });
      let nt = BigInt(N * t);
      mixOrbs++;
      if (q === 7) {
        suppT += N; modesT += N * t;
        sumW2_T += nt * w2; sumW2M2_T += nt * mul(w2, M2);
      } else {
        suppS += N; modesS += N * t;
        sumW2_S += nt * w2; sumW2M2_S += nt * mul(w2, M2);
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
  censusByOc[oc] = { kAdd, baseOrbs, mixOrbs, suppS, suppT, modesS, modesT };
}

const totalSuppS = Object.values(censusByOc).reduce((s, x) => s + x.suppS, 0);
const totalSuppT = Object.values(censusByOc).reduce((s, x) => s + x.suppT, 0);
const totalModesS = Object.values(censusByOc).reduce((s, x) => s + x.modesS, 0);
const totalModesT = Object.values(censusByOc).reduce((s, x) => s + x.modesT, 0);

console.log(`=== 1. EXACT MIXED13 CENSUS (${((Date.now() - t0) / 1000).toFixed(1)}s) ===`);
for (let oc of [3, 5, 7, 9, 11]) {
  let c = censusByOc[oc];
  console.log(`  oc=${String(oc).padStart(2)} (k=${c.kAdd}): baseOrbs=${String(c.baseOrbs).padStart(4)}, mixOrbs=${String(c.mixOrbs).padStart(4)}, suppS=${c.suppS}, suppT=${c.suppT}, modesS=${c.modesS}, modesT=${c.modesT}`);
}
console.log(`  TOTAL: orbits=${orbits.length} (splitEligible=${splitEligible}, maxLabel=${maxLabel})`);
console.log(`         suppS(all3)=${totalSuppS}, suppT=${totalSuppT}, totalSupp=${totalSuppS + totalSuppT}`);
console.log(`         modesS(all3)=${totalModesS}, modesT=${totalModesT}, totalModes=${totalModesS + totalModesT}`);
console.log(`         M-strata Single: ${JSON.stringify(byM_S)}, Triple: ${JSON.stringify(byM_T)}`);

// ==================== 4. EXACT DIRECTED HG(V^(p)) EVALUATION ====================
const ROOT_DIR = "C:\\Users\\PC\\.gemini\\antigravity\\brain\\203a34b9-7850-455e-84f6-f6dc1ed8d92f\\scratch\\dot_r7_0815";
const directGrid = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0815-root", "HG-direct-grid.json"), "utf8"));
const interpGrid = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0815-root", "HG-grid.json"), "utf8"));

const evalList = [
  ["1.42", "0.5545", "3500", "0745-direct"],
  ...directGrid.slice(0, 2).map(x => [...x, "0815-direct"]), // 29/20 and 3/2
];
const sqrtD = [0n, 1n, 2n, 3n, 4n, 5n].map(d => d ? srQ(d * Q) - 1n : 0n);

function evalMixed13HG(pStr, sStr, aStr) {
  let [pn, pd] = parseFrac(pStr);
  let [sn, sd] = parseFrac(sStr);
  let [an, ad] = parseFrac(aStr);
  // Assert exact gauge-tree HG condition: s^81 <= (p - 1)^55
  if ((sn ** 81n) * (pd ** 55n) > ((pn - pd) ** 55n) * (sd ** 81n)) {
    throw Error("HG condition failed for p=" + pStr);
  }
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

  let sumGenS = 0n, sumGenT = 0n;
  let sumSpS = 0n, sumSpT = 0n;
  for (let o of orbits) {
    let A = o.A, inc = o.inc;
    let Vgen = o.M2;
    let K = A.map((_, i) => i).sort((i, j) => A[j].n - A[i].n);
    for (let ks of o.ksList) {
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
    let genModeSum = BigInt(o.t) * Vgen;
    let spModeSum = genModeSum;
    if (o.splits) {
      let sm = 0n;
      for (let sp of o.splits) {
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
      }
      spModeSum = sm + BigInt(o.t - o.splits.length) * Vgen;
    }
    let genTerm = BigInt(o.N) * mul(o.w2, genModeSum);
    let spTerm = BigInt(o.N) * mul(o.w2, spModeSum);
    if (o.q === 7) { sumGenT += genTerm; sumSpT += spTerm; }
    else { sumGenS += genTerm; sumSpS += spTerm; }
  }
  let s13_num = sn ** 13n, s13_den = sd ** 13n;
  let eM2_S = ce(an * s13_den * sumW2M2_S, ad * s13_num);
  let eM2_T = ce(an * s13_den * sumW2M2_T, ad * s13_num);
  let eGen_S = ce(an * s13_den * sumGenS, ad * s13_num);
  let eGen_T = ce(an * s13_den * sumGenT, ad * s13_num);
  let eSp_S = ce(an * s13_den * sumSpS, ad * s13_num);
  let eSp_T = ce(an * s13_den * sumSpT, ad * s13_num);
  return { pStr, sStr, aStr, eM2_S, eM2_T, eGen_S, eGen_T, eSp_S, eSp_T };
}

console.log("\n=== 2. EXACT DIRECTED HG(V^(p)) BOUNDS FOR E(mixed13, mixed13) ===");
let best = null;
for (let [pStr, sStr, aStr, src] of evalList) {
  let res = evalMixed13HG(pStr, sStr, aStr);
  console.log(`  p=${pStr} (${src}, s=${sStr}, Np=${aStr}):`);
  console.log(`    L^inf M^2:          S=${fmtQ(res.eM2_S)}, T=${fmtQ(res.eM2_T)}, TOT=${fmtQ(res.eM2_S + res.eM2_T)}`);
  console.log(`    Forest-only V^(p):  S=${fmtQ(res.eGen_S)}, T=${fmtQ(res.eGen_T)}, TOT=${fmtQ(res.eGen_S + res.eGen_T)}`);
  console.log(`    Forest+split V^(p): S=${fmtQ(res.eSp_S)}, T=${fmtQ(res.eSp_T)}, TOT=${fmtQ(res.eSp_S + res.eSp_T)}`);
  if (!best || (res.eSp_S + res.eSp_T) < (best.eSp_S + best.eSp_T)) best = { ...res, src };
}

const M13_S = best.eSp_S;
const M13_T = best.eSp_T;
const M13_TOT = M13_S + M13_T;

// ==================== 5. FULL D13 ASSEMBLY & LOWER-DEGREE CROSSES ====================
// Batch 17 verified pure13 bounds (exact 10^-12 ceilings promoted to Q30)
const P13_S = P(".000083750556");
const P13_T = P(".000012279079");
const P13_TOT = P(".000096029634");
const P13_LOWER_INC_HYB = P(".001315779585");   // self + 2*(C3+C5+C7+C9_hyb+C11)
const P13_LOWER_INC_CONS = P(".001391731491");  // self + 2*(C3+C5+C7+C9_cons+C11)

// Sector-by-sector PSD C(mixed13, pure13)
const C_m13_p13_S = psdQ(M13_S, P13_S);
const C_m13_p13_T = psdQ(M13_T, P13_T);
const C_m13_p13 = C_m13_p13_S + C_m13_p13_T;

// Full D13 self = pure13 + mixed13 + 2*C(pure13, mixed13)
const D13_S = P13_S + M13_S + 2n * C_m13_p13_S;
const D13_T = P13_T + M13_T + 2n * C_m13_p13_T;
const D13_TOT = D13_S + D13_T;

// Upstream Dot 08:15 odd-degree self caps (exact same constants as Batch 17)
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
const E11_mixed_tot = P(".000076300616");
if (E11_mixed_S + E11_mixed_T !== E11_mixed_tot) throw Error("E11_mixed split sum mismatch");

// C(mixed13, D3..D11) via exact sector-by-sector ceil_isqrt PSD
const C_m13_D3 = psdQ(M13_S, E3_S);
const C_m13_D5 = psdQ(M13_S, E5_S);
const C_m13_D7 = psdQ(M13_S, E7_S);
const C_m13_D9_S = psdQ(M13_S, E9_S);
const C_m13_D9_T = psdQ(M13_T, E9_T);
const C_m13_D9 = C_m13_D9_S + C_m13_D9_T;
const C_m13_D11_S = psdQ(M13_S, E11_pure_S) + psdQ(M13_S, E11_mixed_S);
const C_m13_D11_T = psdQ(M13_T, E11_pure_T) + psdQ(M13_T, E11_mixed_T);
const C_m13_D11 = C_m13_D11_S + C_m13_D11_T;
const C_m13_lower_sum = C_m13_D3 + C_m13_D5 + C_m13_D7 + C_m13_D9 + C_m13_D11;

// Full D13 lower-degree increment (covers pure13 + mixed13 + 2*C(p13,m13) + 2*C(D13, D3..D11))
const D13_INC_HYB = P13_LOWER_INC_HYB + M13_TOT + 2n * (C_m13_p13 + C_m13_lower_sum);
const D13_INC_CONS = P13_LOWER_INC_CONS + M13_TOT + 2n * (C_m13_p13 + C_m13_lower_sum);

// ==================== 6. EXACT REPLAY OF E(D>=14) BY SECTOR & UPDATED FULL BETA=1 LEDGER ====================
// Replay Dot's exact HG-stratified D>=14 by center sector q=0..7 in pure BigInt Q30!
const farTxt = fs.readFileSync(path.join(ROOT_DIR, "r7-dec25-0615-root", "far-tail-independent-output.txt"), "utf8").trim().split(/\r?\n/);
// Preserve exact arbitrary-precision integers (> 2^53) in JSON before JSON.parse!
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
// u = 15/100 = 3/20
const uNum = 3n, uDen = 20n;
// det = (1 - u^2)^54 * prod (1 - l*u + 5*u^2)^m
let detNum = (uDen * uDen - uNum * uNum) ** 54n;
let detDen = (uDen * uDen) ** 54n;
for (let [l, m] of [[6n, 1n], [3n, 6n], [0n, 12n], [-3n, 8n]]) {
  let fn = uDen * uDen - l * uNum * uDen + 5n * uNum * uNum;
  let fd = uDen * uDen;
  detNum *= fn ** m;
  detDen *= fd ** m;
}
// gas = 1 / det^2 = detDen^2 / detNum^2
const gasNum = detDen * detDen, gasDen = detNum * detNum;
function tailFrac(tNum, tDen) {
  // (t / u)^90 * gas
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
  // Precompute powers for validPar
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

const secGe14 = evalHGGeK(14);
const E_ge14 = secGe14.reduce((a, b) => a + b, 0n);
const DOT_GE14 = 676869294486087075614794613748n;
if (E_ge14 !== DOT_GE14) throw Error(`E_ge14 mismatch: ${E_ge14} != ${DOT_GE14}`);
const E_ge14_S = secGe14[1] + secGe14[2] + secGe14[4];
const E_ge14_T = secGe14[7];
const E_ge14_even = secGe14[0] + secGe14[3] + secGe14[5] + secGe14[6];

// Zero-missing-pieces beta = 1 full ledger!
// D<=12: Dot 08:15 D<=11 + Dot 08:15 mixed12 + Batch 19 sharpened pure12
const E_le11 = P(".014396635984");
const E_m12 = P(".003401670976");
const E_p12_b19 = P(".003163439494");
const E_le12 = E_le11 + E_m12 + E_p12_b19; // 0.020961746454
const E_le13_hyb = E_le12 + D13_INC_HYB;
const E_le13_cons = E_le12 + D13_INC_CONS;

// Cross C(D<=13, D>=14):
// Since D<=13 = D<=12 + D13, by triangle inequality and center-charge orthogonality
// (D13 has ONLY odd-popcount sectors S and T, so D13 x (D>=14)_even = 0 identically!):
//   C(D<=13, D>=14) <= C(D<=12, D>=14) + C(D13_S, (D>=14)_S) + C(D13_T, (D>=14)_T)
const C_le12_ge14_psd = psdQ(E_le12, E_ge14);
const C_D13_ge14_S = psdQ(D13_S, E_ge14_S);
const C_D13_ge14_T = psdQ(D13_T, E_ge14_T);
const C_D13_ge14 = C_D13_ge14_S + C_D13_ge14_T;
const C_le13_ge14_split = C_le12_ge14_psd + C_D13_ge14;
const C_le13_ge14_whole_hyb = psdQ(E_le13_hyb, E_ge14);
const C_le13_ge14_best_hyb = min(C_le13_ge14_split, C_le13_ge14_whole_hyb);

const FULL_B21_HYB = E_le13_hyb + E_ge14 + 2n * C_le13_ge14_best_hyb;
const FULL_B21_CONS = E_le13_cons + E_ge14 + 2n * min(C_le13_ge14_split, psdQ(E_le13_cons, E_ge14));
const CAP = P(".014634589613");
const B15_HG_D13 = P(".659854832896");
const B15_FULL = P("1.733382672259");
const B18_FULL = P("1.732648659735");

console.log("\n=== 3. FULL D13 SELF & CROSSES (10^-12 DIRECTED CEILINGS) ===");
console.log(`  E(pure13, pure13)   [Batch 17]:  S=${fmtQ(P13_S)}, T=${fmtQ(P13_T)}, TOT=${fmtQ(P13_TOT)}`);
console.log(`  E(mixed13, mixed13) [Batch 21]:  S=${fmtQ(M13_S)}, T=${fmtQ(M13_T)}, TOT=${fmtQ(M13_TOT)} (at p=${best.pStr} ${best.src})`);
console.log(`  C(pure13, mixed13)  [PSD 1-way]: S=${fmtQ(C_m13_p13_S)}, T=${fmtQ(C_m13_p13_T)}, TOT=${fmtQ(C_m13_p13)} (2*C=${fmtQ(2n * C_m13_p13)})`);
console.log(`  >>> FULL E(D13, D13):            S=${fmtQ(D13_S)}, T=${fmtQ(D13_T)}, TOT=${fmtQ(D13_TOT)}`);
console.log(`  >>> Compare Batch 15 HG D13:     S=0.526094992250, T=0.133759840647, TOT=${fmtQ(B15_HG_D13)}`);
console.log(`  >>> Reduction ratio HG / Full:   ${(Number(B15_HG_D13) / Number(D13_TOT)).toFixed(2)}x (mixed13 alone: ${(Number(B15_HG_D13) / Number(M13_TOT)).toFixed(2)}x)`);

console.log("\n=== 4. C(mixed13, D3..D11) ONE-WAY EXACT PSD CROSSES ===");
console.log(`  C(mixed13, D3)  [S]:             ${fmtQ(C_m13_D3)}`);
console.log(`  C(mixed13, D5)  [S]:             ${fmtQ(C_m13_D5)}`);
console.log(`  C(mixed13, D7)  [S]:             ${fmtQ(C_m13_D7)}`);
console.log(`  C(mixed13, D9)  [S+T]:           ${fmtQ(C_m13_D9)} (S=${fmtQ(C_m13_D9_S)}, T=${fmtQ(C_m13_D9_T)})`);
console.log(`  C(mixed13, D11) [S+T]:           ${fmtQ(C_m13_D11)} (S=${fmtQ(C_m13_D11_S)}, T=${fmtQ(C_m13_D11_T)})`);
console.log(`  SUM C(mixed13, D3..D11) [1-way]: ${fmtQ(C_m13_lower_sum)} (2*C=${fmtQ(2n * C_m13_lower_sum)})`);
console.log(`  >>> FULL D13 LOWER INC (hyb D9): ${fmtQ(D13_INC_HYB)}`);
console.log(`  >>> FULL D13 LOWER INC (consD9): ${fmtQ(D13_INC_CONS)}`);

console.log("\n=== 5. UPDATED ZERO-MISSING-PIECES BETA = 1 FULL LEDGER ===");
console.log(`  Sanity check E(D>=14) exact Q30: ${E_ge14} === Dot ${DOT_GE14} (EXACT MATCH)`);
console.log(`    E(D>=14) even (q=0,3,5,6):     ${fmtQ(E_ge14_even)}`);
console.log(`    E(D>=14) Single (q=1,2,4):     ${fmtQ(E_ge14_S)}`);
console.log(`    E(D>=14) Triple (q=7):         ${fmtQ(E_ge14_T)}`);
console.log(`  E(D<=12) [B19 pure12]:           ${fmtQ(E_le12)}`);
console.log(`  D13 full lower increment (hyb):  ${fmtQ(D13_INC_HYB)}`);
console.log(`  E(D<=13) subtotal (hyb):         ${fmtQ(E_le13_hyb)}`);
console.log(`  E(D>=14) [Dot HG tail]:          ${fmtQ(E_ge14)}`);
console.log(`  C(D<=12, D>=14) [PSD 1-way]:     ${fmtQ(C_le12_ge14_psd)}`);
console.log(`  C(D13, D>=14)   [odd PSD 1-way]: ${fmtQ(C_D13_ge14)} (S=${fmtQ(C_D13_ge14_S)}, T=${fmtQ(C_D13_ge14_T)})`);
console.log(`  2*C(D<=13, D>=14) [split]:       ${fmtQ(2n * C_le13_ge14_best_hyb)} (vs whole PSD 2*C=${fmtQ(2n * C_le13_ge14_whole_hyb)})`);
console.log(`  ----------------------------------------------------------------`);
console.log(`  BATCH 21 FULL BETA=1 TOTAL (hyb):  ${fmtQ(FULL_B21_HYB)} (${(Number(FULL_B21_HYB) / Number(CAP)).toFixed(2)}x cap)`);
console.log(`  BATCH 21 FULL BETA=1 TOTAL (cons): ${fmtQ(FULL_B21_CONS)} (${(Number(FULL_B21_CONS) / Number(CAP)).toFixed(2)}x cap)`);
console.log(`  Compare Batch 15 unified total:    ${fmtQ(B15_FULL)} (saving: -${fmtQ(B15_FULL - FULL_B21_HYB)})`);
console.log(`  Compare Batch 18 hybrid total:     ${fmtQ(B18_FULL)} (saving: -${fmtQ(B18_FULL - FULL_B21_HYB)})`);
console.log(`  Total runtime: ${((Date.now() - t0) / 1000).toFixed(1)}s`);

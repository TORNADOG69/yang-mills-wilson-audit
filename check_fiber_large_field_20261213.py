#!/usr/bin/env python3
"""Checker for Fiber-Large-Field-Reduction-2026-12-13.md (NumPy + SciPy, about 20 s).

Builds on #92's checker (imports its Lat class, which rebuilds #78's comb-gauge block spin).
  1. plaquette-swap identity: hol(A) hol(B)^-1 = ordered product of conjugated plaquettes for monotone
     step lists A, B with the same steps (random pairs and every block decomposition used below)
  2. areas: internal fiber links <= 3 plaquettes, crossing fiber links <= 6, pivot path pairs average 3
  3. the pivot recovered from plaquette holonomies, P = U_t^-1 conj(hbar)/|hbar| V0, equals #92's + root,
     and |P - P0| <= sbar/(1 - sbar)
  4. every fiber link: |U_l - U0_l| <= its plaquette sum (+ pivot bound for crossing links); ratio reaches 1
  5. uniform form: max deviation in a block <= 6 eps + 3 eps/(1 - 3 eps) <= 12 eps for eps <= 1/6
  6. a pivot on the other root forces sbar >= 1, so some plaquette in its neighborhood has |U_p - 1| >= 1/3
  7. neighborhood N(Y) has 62 plaquettes and each plaquette lies in at most K = 2 neighborhoods (6^4, 8^4)
"""
import itertools, sys, os, time, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_pivot_analyticity_20261213 as G
Lat, qmul, qconj, qexp, ONE = G.Lat, G.qmul, G.qconj, G.qexp, G.ONE
def qnorm(q): return np.sqrt(np.sum(q*q))
def cdirs(r): return [i for i in range(4) if r[i]]

class LF(Lat):
    def steps_hol(self, x, dirs, U):
        P = ONE.copy()
        for d in dirs: P = qmul(P, U[self.lid(x, d)]); x = self.add(x, d)
        return P
    def plaq_hol(self, x, a, b, U):
        return qmul(qmul(U[self.lid(x,a)], U[self.lid(self.add(x,a),b)]),
                    qmul(qconj(U[self.lid(self.add(x,b),a)]), qconj(U[self.lid(x,b)])))
    def bubble(self, x, A, B):
        """adjacent swaps turning step list A into B; each swap of two different directions is one plaquette"""
        A = list(A); moves = []
        for pos in range(len(B)):
            j = A.index(B[pos], pos)
            while j > pos:
                a, b = A[j-1], A[j]
                if a != b:
                    y = x
                    for d in A[:j-1]: y = self.add(y, d)
                    moves.append((tuple(A[:j-1]), y, a, b))
                A[j-1], A[j] = b, a; j -= 1
        assert A == list(B)
        return moves
    def decomp(self, x, A, B, U):
        H = qmul(self.steps_hol(x, A, U), qconj(self.steps_hol(x, B, U)))
        prod = ONE.copy(); pl = []
        for pre, y, a, b in self.bubble(x, A, B):
            g = self.steps_hol(x, pre, U)
            prod = qmul(prod, qmul(qmul(g, self.plaq_hol(y, a, b, U)), qconj(g))); pl.append((y, a, b))
        return H, np.abs(H - prod).max(), pl
    def block_data(self, Y):
        items = []; fset = set(self.fiber)
        for r in itertools.product(range(2), repeat=4):
            x = tuple(Y[k]+r[k] for k in range(4))
            for i in range(4):
                l = self.lid(x, i)
                if l not in fset: continue
                r2 = list(r)
                if r[i] == 0: r2[i] = 1; items.append(('int', l, cdirs(r)+[i], cdirs(r2), None))
                else: r2[i] = 0; items.append(('cross', l, cdirs(r)+[i], [i,i]+cdirs(r2), (Y, i)))
        piv = {(Y,m): [(cdirs(r)+[m,m], [m,m]+cdirs(r)) for r in itertools.product(range(2), repeat=4)] for m in range(4)}
        return items, piv

PASS = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); PASS.append(ok)

def main():
    t0 = time.time(); rng = np.random.default_rng(14)
    lat = LF(4, 0.7)
    U = lat.U0.copy()
    for l in range(len(U)): U[l] = qmul(qexp(0.6*rng.normal(size=3)), U[l])
    err = 0
    for _ in range(60):
        x = tuple(rng.integers(0, 4, 4)); A = list(rng.permutation([0,0,1,2,2,3,3])); B = list(rng.permutation(A))
        err = max(err, lat.decomp(x, A, B, U)[1])
    # block decompositions on fiber configurations (tree fixed, pivots from #92's closed form)
    areas = {'int': 0, 'cross': 0}; parea = []; wid = 0; w3 = 0; w4 = 0; w5 = 0; okpiv = True; tight = 0
    used = 0
    for sig in (0.01, 0.05, 0.1):
        U = lat.U0.copy()
        for l in lat.fiber: U[l] = qmul(qexp(sig*rng.normal(size=3)), lat.U0[l])
        with np.errstate(invalid='ignore'): U, info = lat.solve_pivots(U)
        if not np.all(np.isfinite(U)): continue   # constraint has no real pivot: not a fiber point
        used += 1
        pn = lambda p: qnorm(lat.plaq_hol(*p, U) - ONE)
        for Y in itertools.product(range(0, 4, 2), repeat=4):
            items, piv = lat.block_data(Y); sbar = {}; Nset = set()
            for e, pairs in piv.items():
                hb = 0; s = 0; na = 0
                for A, B in pairs:
                    H, er, pl = lat.decomp(Y, A, B, U); wid = max(wid, er); hb = hb + H/16
                    s += sum(pn(p) for p in pl)/16; na += len(pl); Nset |= set(pl)
                parea.append(na/16); sbar[e] = s
                Ut = U[lat.lid(Y, e[1])]
                Pp = qmul(qconj(Ut), qmul(qconj(hb)/qnorm(hb), lat.Vt[e]))
                w3 = max(w3, np.abs(Pp - U[lat.pivot[e]]).max())
                if s < 1: okpiv &= qnorm(U[lat.pivot[e]] - lat.U0[lat.pivot[e]]) <= s/(1-s) + 1e-12
            dmax = 0
            for kind, l, A, B, e in items:
                H, er, pl = lat.decomp(Y, A, B, U); wid = max(wid, er); areas[kind] = max(areas[kind], len(pl)); Nset |= set(pl)
                bnd = sum(pn(p) for p in pl) + (sbar[e]/(1-sbar[e]) if kind == 'cross' else 0)
                dev = qnorm(U[l] - lat.U0[l]); dmax = max(dmax, dev)
                w4 = max(w4, dev/bnd); tight = max(tight, dev/bnd if len(pl) == 1 and kind == 'int' else 0)
            for e in piv: dmax = max(dmax, qnorm(U[lat.pivot[e]] - lat.U0[lat.pivot[e]]))
            eps = max(pn(p) for p in Nset)
            if eps <= 1/6: w5 = max(w5, dmax/(6*eps + 3*eps/(1-3*eps)))
    report(used == 3 and max(err, wid) < 1e-12, f"1 plaquette-swap identity holds (max err {max(err, wid):.1e})")
    report(areas['int'] == 3 and areas['cross'] == 6 and abs(np.mean(parea) - 3) < 1e-12,
           f"2 areas: internal {areas['int']}, crossing {areas['cross']}, pivot pairs average {np.mean(parea):.3f}")
    report(w3 < 1e-12 and okpiv, f"3 pivot from plaquette holonomies = #92's + root (err {w3:.1e}); |P - P0| <= sbar/(1 - sbar)")
    report(w4 <= 1 + 1e-12 and tight > 0.999, f"4 fiber link deviation / plaquette bound <= {w4:.6f} (single-plaquette links reach {tight:.6f})")
    report(0 < w5 <= 1, f"5 block max deviation / (6 eps + 3 eps/(1 - 3 eps)) <= {w5:.3f}")
    # 6. other root
    U = lat.U0.copy()
    for l in lat.fiber: U[l] = qmul(qexp(0.02*rng.normal(size=3)), lat.U0[l])
    Um, _ = lat.solve_pivots(U, branch=-1); ok = True; mins = 9; mineps = 9
    for Y in itertools.product(range(0, 4, 2), repeat=4):
        items, piv = lat.block_data(Y)
        for e, pairs in piv.items():
            s = 0; ep = 0
            for A, B in pairs:
                H, er, pl = lat.decomp(Y, A, B, Um)
                s += sum(qnorm(lat.plaq_hol(*p, Um) - ONE) for p in pl)/16
                ep = max([ep] + [qnorm(lat.plaq_hol(*p, Um) - ONE) for p in pl])
            mins = min(mins, s); mineps = min(mineps, ep)
    report(mins >= 1 and mineps >= 1/3, f"6 all pivots on the other root: sbar >= {mins:.3f} >= 1, max plaquette dev in each neighborhood >= {mineps:.3f}")
    # 7. neighborhood size and overlap
    ok = True
    for L in (6, 8):
        lt = LF(L, 0.0); owner = collections.defaultdict(set); size = []
        canon = lambda y, a, b: (tuple(c % L for c in y), min(a, b), max(a, b))
        for Y in itertools.product(range(0, L, 2), repeat=4):
            items, piv = lt.block_data(Y); N = set()
            for kind, l, A, B, e in items:
                N |= {canon(y, a, b) for _, y, a, b in lt.bubble(Y, A, B)}
            for e, pairs in piv.items():
                for A, B in pairs: N |= {canon(y, a, b) for _, y, a, b in lt.bubble(Y, A, B)}
            size.append(len(N))
            for p in N: owner[p].add(Y)
        K = max(len(v) for v in owner.values())
        print(f"   L = {L}: |N(Y)| = {max(size)}, overlap K = {K}")
        ok &= max(size) == 62 and K == 2
    report(ok, "7 |N(Y)| = 62, overlap K = 2, so a set B of bad blocks costs >= |B| beta eta^2 / 576")
    print(f"\n{sum(PASS)}/{len(PASS)} checks, {time.time()-t0:.1f}s")
    print("All checks passed." if all(PASS) else "SOME CHECKS FAILED"); sys.exit(0 if all(PASS) else 1)

if __name__ == "__main__":
    main()

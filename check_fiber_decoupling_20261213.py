#!/usr/bin/env python3
"""Checker for Fiber-Large-Field-Decoupling-2026-12-13.md (NumPy + SciPy, about 2 min).

Uses #78's build()/kernel(), #92's Lat class, #93's LF class and #95's constants.
  1. the linearized fiber map: plaquette rows at flat, pivots eliminated by #92's constraint, scalar in
     color; A^T A (x) I_3 equals #78's Hessian exactly on 4^4
  2. the two obstructions that rule out the naive routes (checked numbers): (a) sup-norm amplification
     of boundary data into the conditional mean is about 13 to 16 for cubes of blocks, so a link-ball
     small-field condition is not preserved by conditioning; (b) the quadratic form with the coupling
     plaquettes removed ("free boundary") has 9 s^3 exact zero modes for an s^4 cube of blocks
  3. dependence counts used in the Hessian bound, by exact enumeration on 10^4 (nonlinear pivot
     dependence included): max |D_p| = 42, sum_{p ni l} |D_p| <= 379, pivot sets 21, sum <= 42,
     7 pivots depend on a block, range 1 in block sup-distance, |N(Y)| = 62 within distance 1
  4. log-concavity: second directional derivatives of the true fiber potential (action + log Jacobian)
     at random small-field points differ from the flat Hessian by far less than the proved bound delta;
     global color rotation leaves the potential unchanged (used for the vanishing gradient)
  5. corridor constants on 8^4 (one bad block, its 80 neighbors as corridor): rest form >= symbol
     floor, Schur complement >= 0, ||harmonic extension||_2 = 4.24, ||M_CC|| = 66 <= Gershgorin 176
  6. evidence for hypothesis (H_J): Haar average of one pivot weight is about 1 (Monte Carlo)
  7. per-bad-block exponent a(beta) and the beta where Z/Z_SF <= (1 + e^-a)^N closes, with the
     proved constants and with the checked corridor norm
"""
import itertools, sys, os, time
import numpy as np, scipy.sparse as sp, scipy.linalg as sl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_flat_harmonic_parity_20261213 as F
import check_fiber_pivot_analyticity_20261213 as G
import check_fiber_large_field_20261213 as LFm
import check_fiber_normalization_20261213 as N
qmul, qconj, qexp = G.qmul, G.qconj, G.qexp
R, M = N.R, N.M
LAM = 0.11154                     # #95's numeric symbol floor (input, not proved)
GSUM, GJSUM = 379, 42             # check 3

PASS = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); PASS.append(bool(ok))

def build_A(L):
    """scalar linearized plaquette map at flat: rows = plaquettes, cols = fiber links"""
    sites = list(itertools.product(range(L), repeat=4)); sid = {s: i for i, s in enumerate(sites)}
    lid = lambda s, m: 4*sid[tuple(c % L for c in s)]+m
    add = lambda s, m, k=1: tuple(c+(k if i == m else 0) for i, c in enumerate(s))
    tree, pivot = set(), {}
    for Y in itertools.product(range(0, L, 2), repeat=4):
        for r in itertools.product(range(2), repeat=4):
            x = tuple(Y[i]+r[i] for i in range(4))
            for i in range(4):
                if r[i] == 0 and sum(r[i+1:]) == 0: tree.add(lid(x, i))
        for m in range(4): pivot[(Y, m)] = lid(add(Y, m), m)
    piv = set(pivot.values())
    fiber = [l for l in range(4*len(sites)) if l not in tree and l not in piv]; col = {l: k for k, l in enumerate(fiber)}
    def comb(Y, r):
        out, x = [], Y
        for i in range(4):
            if r[i]: out.append(lid(x, i)); x = add(x, i)
        return out
    lin = {l: {} for l in tree}
    for l in fiber: lin[l] = {col[l]: 1.0}
    for (Y, m), p in pivot.items():
        Y2 = add(Y, m, 2); acc = {}; cnt = 0
        for r in itertools.product(range(2), repeat=4):
            x = tuple(Y[i]+r[i] for i in range(4))
            pa = [(l, 1) for l in comb(Y, r)]+[(lid(x, m), 1), (lid(add(x, m), m), 1)]+[(l, -1) for l in reversed(comb(Y2, r))]
            for l, sg in pa:
                if l == p: cnt += 1; continue
                for c, v in lin[l].items(): acc[c] = acc.get(c, 0)+sg*v
        assert cnt == 2
        lin[p] = {c: -v/2 for c, v in acc.items() if abs(v) > 1e-15}
    rows, cols, vals, deps = [], [], [], []
    for s in sites:
        for m, nu in itertools.combinations(range(4), 2):
            acc = {}
            for l, sg in [(lid(s, m), 1), (lid(add(s, m), nu), 1), (lid(add(s, nu), m), -1), (lid(s, nu), -1)]:
                for c, v in lin[l].items(): acc[c] = acc.get(c, 0)+sg*v
            for c, v in acc.items():
                if abs(v) > 1e-15: rows.append(len(deps)); cols.append(c); vals.append(v)
            deps.append(set(acc))
    A = sp.csr_matrix((vals, (rows, cols)), shape=(len(deps), len(fiber)))
    blk = [tuple(c//2 for c in sites[l//4]) for l in fiber]
    return A, blk, deps

def j_fun(t):
    u = 1.5*t/16
    return (t*t/8)/(1-t*t/4) + 3*u/(1-u)

def delta_hess(beta, t):
    """proved bound on ||Hess V - K|| (action remainder + log Jacobian) on the small-field region"""
    if 3*t >= 1: return np.inf
    return 3*GSUM*54*M/R**2*t/(1-3*t) + 3*GJSUM*2*j_fun(t+0.5)/(R/4)**2/beta

def a_block(beta, rho, nE, kmax, cJ=2.0):
    """per-bad-block exponent: Z_B / Z_SF <= e^{-a |B|} (section 5 of the note)"""
    t = np.sqrt(3)*rho/(R*np.sqrt(beta)); d = delta_hess(beta, t)
    if not d < LAM/2: return -np.inf
    eps = d + LAM*d*nE**2/(LAM-d)
    s = np.sqrt(3/(2*kmax)); ts = np.sqrt(3)*s/(R*np.sqrt(beta)); nB, nC = 45, 45*80
    cost = 7*np.log(cJ*np.exp(j_fun(ts))/512) + 4*81*(j_fun(t)+j_fun(ts))
    cost += nC*(3*np.log(rho/s) + eps*rho**2/2 + 0.5*(2*kmax+d+1/beta)*s*s)
    cost += nB*(1.5*np.log(beta) - np.log(2*s**3/(3*np.pi)) + 0.5*kmax*s*s) + (nB+nC)*2*s*s/(3*beta)
    cost += 96*81*M*ts**3/(1-ts)
    return rho**2/1422 - cost

def main():
    t0 = time.time(); rng = np.random.default_rng(16)
    # 1. linearized map
    A4, _, _ = build_A(4); H4, _ = F.build(4, 0.0)
    err = np.abs(np.kron((A4.T@A4).toarray(), np.eye(3)) - H4).max()
    report(err < 1e-12, f"1 scalar linearized map: |A^T A (x) I_3 - H| = {err:.1e} on 4^4 ({A4.shape[0]} plaquettes)")
    # 2. obstructions
    K = F.kernel(6); kmax = max(sum(np.abs(Mo[i]).sum() for Mo in K.values()) for i in range(45))
    kap = []
    for s in (1, 2):
        blocks = list(itertools.product(range(s), repeat=4)); idx = {b: i for i, b in enumerate(blocks)}
        Ar = np.zeros((45*len(blocks),)*2); out = {}
        for b in blocks:
            for o, Mo in K.items():
                c = tuple(b[i]+o[i] for i in range(4))
                if c in idx: Ar[45*idx[b]:45*idx[b]+45, 45*idx[c]:45*idx[c]+45] += Mo
                else: out.setdefault(c, {})[b] = Mo
        Gi = np.linalg.inv(Ar); k = np.zeros(len(Ar))
        for c, d in out.items():
            Bm = np.zeros((len(Ar), 45))
            for b, Mo in d.items(): Bm[45*idx[b]:45*idx[b]+45] += Mo
            k += np.abs(Gi@Bm).sum(axis=1)
        kap.append(k.max())
    A10, blk10, deps10 = build_A(10); zm = []
    for s in (1, 2):
        S = {i for i, b in enumerate(blk10) if max(b) < s}; idx = np.array(sorted(S))
        inter = [p for p, d in enumerate(deps10) if d and d <= S]
        Kf = (A10[inter][:, idx].T@A10[inter][:, idx]).toarray()
        zm.append(int((np.linalg.eigvalsh(Kf) < 1e-9).sum()))
    report(min(kap) > 10 and zm == [9, 72],
           f"2 obstructions: sup-norm boundary amplification {kap[0]:.2f}, {kap[1]:.2f} (cubes 1^4, 2^4); free-boundary zero modes {zm} = 9 s^3")
    # 3. dependence counts (nonlinear, from the pivot paths)
    lat = LFm.LF(10, 0.0); fset = set(lat.fiber)
    pdep = {p: {l for pa in lat.paths[e] for l, _ in pa if l in fset} for e, p in lat.pivot.items()}
    def dset(path):
        d = set()
        for l in path:
            if l in fset: d.add(l)
            elif l in pdep: d |= pdep[l]
        return d
    deps = [dset([l for l, _ in pl]) for pl in lat.plaq]
    bl = lambda l: tuple(c//2 for c in lat.sites[l//4])
    dist = lambda a, b: max(min((a[i]-b[i]) % 5, (b[i]-a[i]) % 5) for i in range(4))
    gsum, cnt, rng1 = {}, {}, 0
    for d in deps:
        bs = {bl(l) for l in d}; rng1 = max([rng1]+[dist(x, y) for x in bs for y in bs])
        for v in d: gsum[v] = gsum.get(v, 0)+len(d); cnt[v] = cnt.get(v, 0)+1
    jsum = {}
    for d in pdep.values():
        for v in d: jsum[v] = jsum.get(v, 0)+len(d)
    Y0 = (0, 0, 0, 0); mine = {l for l in lat.fiber if bl(l) == Y0}
    npiv = sum(1 for d in pdep.values() if d & mine)
    items, piv = lat.block_data(Y0); NY = set()
    for it in items:
        for _, y, a, b in lat.bubble(Y0, it[2], it[3]): NY.add((tuple(c % 10 for c in y), min(a, b), max(a, b)))
    for lst in piv.values():
        for A_, B_ in lst:
            for _, y, a, b in lat.bubble(Y0, A_, B_): NY.add((tuple(c % 10 for c in y), min(a, b), max(a, b)))
    ndist = max(dist(bl(l), (0, 0, 0, 0)) for y, a, b in NY
                for l in dset([lat.lid(y, a), lat.lid(lat.add(y, a), b), lat.lid(lat.add(y, b), a), lat.lid(y, b)]))
    ok = (max(len(d) for d in deps) == 42 and max(gsum.values()) <= GSUM and max(cnt.values()) == 18 and
          max(len(d) for d in pdep.values()) == 21 and max(jsum.values()) <= GJSUM and npiv == 7 and rng1 == 1 and
          len(NY) == 62 and ndist == 1)
    report(ok, f"3 |D_p| <= {max(len(d) for d in deps)}, sum_p |D_p| <= {max(gsum.values())}, pivot sets {max(len(d) for d in pdep.values())} "
               f"(sum {max(jsum.values())}), {npiv} pivots per block, range {rng1}, |N(Y)| = {len(NY)} within distance {ndist}; Gershgorin row sum of K = {kmax:.0f}")
    # 4. log-concavity on the small-field region, and color-rotation invariance
    lat4 = G.Lat(4, 0.0); n = H4.shape[0]
    def V(b, beta):
        a = b/np.sqrt(beta); U = lat4.U0.copy()
        for k, l in enumerate(lat4.fiber): U[l] = qmul(qexp(a[3*k:3*k+3]), lat4.U0[l])
        U, info = lat4.solve_pivots(U)
        return beta*lat4.action(U) - sum(np.log(x**3/(4*np.sqrt(D))) for x, D in info.values())
    worst, msg = 0.0, []
    for beta, rho in ((1e4, 0.5), (1e6, 2.0)):
        t = np.sqrt(3)*rho/(R*np.sqrt(beta)); w = 0.0
        for _ in range(4):
            b = rng.normal(size=n)
            for k in range(n//3):
                v = b[3*k:3*k+3]; b[3*k:3*k+3] = v/np.linalg.norm(v)*rho*rng.random()**(1/3)
            v = rng.normal(size=n); v /= np.linalg.norm(v); h = 0.02
            w = max(w, abs((V(b+h*v, beta)-2*V(b, beta)+V(b-h*v, beta))/h**2 - v@H4@v))
        worst = max(worst, w); msg.append(f"beta {beta:.0e}, t {t:.2f}: {w:.1e} (bound {delta_hess(beta, t):.1e})")
    b = 0.3*rng.normal(size=n); Q, _ = np.linalg.qr(rng.normal(size=(3, 3))); Q *= np.sign(np.linalg.det(Q))
    br = np.concatenate([Q@b[3*k:3*k+3] for k in range(n//3)]); inv = abs(V(b, 1e4)-V(br, 1e4))
    s_ = np.linspace(1e-3, 3.0, 2000); g = -2*np.log(np.sin(s_)/s_); gp = np.gradient(g, s_); gpp = np.gradient(gp, s_)
    report(worst < 0.02 < LAM and inv < 1e-8 and (gp[2:-2] > 0).all() and (gpp[2:-2] > 0).all(),
           "4 |D^2 V - v.Hv| " + "; ".join(msg) + f"; rotation invariance {inv:.1e}; Haar potential convex on (0,3)")
    # 5. corridor constants on 8^4
    A8, blk8, deps8 = build_A(8)
    bd = lambda b: max(min(x % 4, (-x) % 4) for x in b)
    cls = np.array([min(bd(b), 2) for b in blk8]); r = np.where(cls == 2)[0]; c = np.where(cls == 1)[0]; Rs = set(r)
    rows = [p for p, d in enumerate(deps8) if d & Rs]; Am = A8[rows]
    Mrr = (Am[:, r].T@Am[:, r]).toarray(); MrC = (Am[:, r].T@Am[:, c]).toarray(); MCC = (Am[:, c].T@Am[:, c]).toarray()
    E = sl.solve(Mrr, MrC, assume_a='pos'); nE = np.sqrt(np.linalg.eigvalsh(E.T@E)[-1])
    Sch = np.linalg.eigvalsh(MCC - MrC.T@E); lr = np.linalg.eigvalsh(Mrr)[0]; nCC = np.linalg.eigvalsh(MCC)[-1]
    report(len(c) == 3600 and lr >= LAM - 1e-9 and Sch[0] > -1e-9 and nCC <= kmax and nE < kmax/LAM,
           f"5 corridor (1 bad block, 80 corridor blocks, 8^4): rest lambda_min {lr:.4f} >= {LAM}, Schur min {Sch[0]:.1e}, "
           f"||E||_2 = {nE:.3f} (proved <= {kmax/LAM:.0f}), ||M_CC|| = {nCC:.1f} <= {kmax:.0f}")
    # 6. (H_J) evidence
    lat6 = G.Lat(6, 0.0); e0 = next(iter(lat6.pivot)); vals = []
    for _ in range(1500):
        U = lat6.U0.copy()
        for l in lat6.fiber:
            q = rng.normal(size=4); U[l] = q/np.linalg.norm(q)
        a, _ = lat6.pivot_split(e0, U); ap = qmul(qconj(lat6.Vt[e0]), a); D = 4-np.sum(ap[1:]**2); wv = 0.0
        if D > 0:
            for sg in (1, -1):
                x = ap[0]+sg*np.sqrt(D)
                if x > 0: wv += x**3/(4*np.sqrt(D))
        vals.append(wv)
    vals = np.array(vals); m_, se = vals.mean(), vals.std()/np.sqrt(len(vals))
    report(abs(m_-1) < 4*se + 0.1,
           f"6 (H_J) evidence: Haar average of one pivot weight = {m_:.3f} +- {se:.3f} (flat value 512); P(real root) = {np.mean(vals > 0):.3f}")
    # 7. closing
    res = {}
    for name, nEv in (("proved", kmax/LAM), ("checked", nE)):
        for lb in np.arange(10, 120, 0.25):
            best = max((a_block(10.0**lb, 10.0**lr, nEv, kmax), lr) for lr in np.arange(0, lb/2, 0.05))
            if best[0] > np.log(10): res[name] = (lb, best[1], best[0]); break
    report("proved" in res and "checked" in res,
           f"7 a(beta) > log 10 per bad block from log10 beta = {res['proved'][0]:.2f} (rho = 10^{res['proved'][1]:.2f}) with proved constants, "
           f"{res['checked'][0]:.2f} with the checked corridor norm; assumes (H_J) with c_J = 2 and #95's symbol floor")
    print(f"{sum(PASS)}/{len(PASS)} checks passed, {time.time()-t0:.0f} s")
    return all(PASS)

if __name__ == "__main__":
    sys.exit(0 if main() else 1)

"""Checker for Fiber-Background-Bregman-2026-12-16.md: the large-field (bad block) action cost at a coarse background
without #158's tier split. Bregman form S(u) - S(u*) = sum_p D_p with D_p = 1/2|U_p - W_p|^2 + <w_p, R_p>.
1. Exact fiber action (#157's Vec, complex quaternions) on 2^4 blocks at a Newton minimizer u* of a random coarse field:
   the per-plaquette identity, the sum identity, and the vanishing of the B-part of the kept linear term (localization).
2. Relative witness ratio: block link deviation (fiber and pivot, chord) over the largest plaquette deviation
   |U_p - W_p| on the plaquettes the block feeds, against #93's 12 (random dense and single-coordinate moves).
3. Constants on 8^4 (#157's majorants): kept plaquettes per block, their outside fiber coordinates, changed links,
   c_q1(0), c_q2(r); the kept-plaquette ratio (Taylor below delta0, linear above) and the corridor ratio.
4. One-step route rerun (#155's twisted choice) with C_bad / (1 - delta_B), self-consistent in the coarse radius.
5. Lemma G: crude l_inf bound on the corridor gradient of the rest integral at u*_C (RW1 constants of #151/#152).
Run: python3 check_fiber_background_bregman_20261216.py   (numpy/scipy, about 3 minutes)."""
import sys, os, math, time
import numpy as np, scipy.sparse.linalg as sla
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_background_minimizer_20261216 as M
import check_flat_harmonic_parity_20261213 as F
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)
OMEGA = {1.8e-12: 1.03e-10, 3.0e-12: 1.71e-10, 4.0e-12: 2.28e-10}   # #158 line 6: |W_p - 1| <= omega at |x| <= xi
USTAR = {1.8e-12: 5.4e-8, 3.0e-12: 9.0e-8, 4.0e-12: 1.2e-7}         # #158 line 6: |u*|_inf
NC_96 = 3600          # #96 a_block: corridor coordinates charged per bad block (nC)
C_BAD = 576*math.pi**2/4

# ---------------- 1, 2. exact action on 2^4 blocks ----------------
def quats(v, U):
    pr = None
    for k in range(4):
        g = U[:, v.ql[:, k]]; g = np.where((v.qs[:, k] < 0)[None, :, None], g*M.CONJ, g)
        pr = g if pr is None else M.qmulv(pr, g)
    return pr
def check_exact():
    v = M.Vec(4); rng = np.random.default_rng(7); t = 1e-4
    X = t*rng.uniform(-1, 1, (len(v.edges), 3)); a = np.zeros((v.nf, 3))
    H, _ = F.build(4, 0.0, sparse_out=True); lu = sla.splu(H.tocsc()); g = v.grad(a, X)
    for _ in range(3): a = a - lu.solve(g).reshape(-1, 3); g = v.grad(a, X)
    lat = v.lat; blk = np.array([tuple(c//2 for c in lat.sites[l//4]) == (0, 0, 0, 0) for l in v.fiber])
    nb = np.array([sum(abs(c//2 - 0) % 2 for c in lat.sites[l//4]) == 1 for l in v.fiber])   # face-neighbour blocks
    def L(aa): return v.links(aa[None].astype(complex), X[None])[0][None]
    Us = L(a); qs_ = quats(v, Us)[0].real; om = np.abs(qs_ - [1, 0, 0, 0]).max()
    h = 1e-30
    def dq(Dl): return quats(v, v.links((a + 1j*h*Dl)[None], X[None]))[0].imag/h
    # kept set: plaquettes depending on the block's coordinates
    dB = dq(np.where(blk[:, None], rng.normal(size=(v.nf, 3)), 0)); P1 = np.abs(dB).max(1) > 1e-12*np.abs(dB).max()
    idres, sumres, loc = 0.0, 0.0, 0.0
    for s in (1e-3, 0.02, 0.1):
        DB = np.where(blk[:, None], s*rng.uniform(-1, 1, (v.nf, 3)), 0); DC = np.where(nb[:, None], 1e-3*s*rng.uniform(-1, 1, (v.nf, 3)), 0)
        D = DB + DC; qc = quats(v, L(a + D))[0]; assert np.abs(qc.imag).max() < 1e-12   # pivots real (D_e > 0)
        q = qc.real; dqD = dq(D)
        phi, phis, dphi = 1 - q[:, 0], 1 - qs_[:, 0], -dqD[:, 0]
        Dp = phi - phis - dphi; R = q - qs_ - dqD
        rhs = 0.5*((q - qs_)**2).sum(1) + ((qs_ - [1, 0, 0, 0])*R).sum(1)
        idres = max(idres, np.abs(Dp - rhs).max()/max(np.abs(Dp).max(), 1e-300))
        sumres = max(sumres, abs(Dp.sum() - (phi.sum() - phis.sum()))/abs(phi.sum() - phis.sum()))
        lin = -dq(DB)[:, 0]
        loc = max(loc, abs(lin[P1].sum())/np.abs(lin[P1]).sum())
    report(idres < 1e-9 and sumres < 1e-6 and loc < 1e-6,
           f"exact action, 2^4 blocks, Newton u* at |x| {t:.0e} (omega here {om:.1e}): D_p = 1/2|U_p-W_p|^2 + <w_p,R_p> to {idres:.0e} (relative); "
           f"sum_p D_p = S(u) - S(u*) to {sumres:.0e}; kept set {P1.sum()} plaquettes, B-part of its linear term / its absolute sum {loc:.0e}")
    # 2. witness ratio. Linear regime exactly: for each moved link component, maximize it over block moves with every kept
    # plaquette component <= 1 (LP); nonlinear sampling on top.
    from scipy.optimize import linprog
    cols = np.where(blk)[0]; JP, JL = [], []
    for r in cols:
        for c in range(3):
            Dl = np.zeros((v.nf, 3)); Dl[r, c] = 1.0
            Uc = v.links((a + 1j*h*Dl)[None], X[None])[0]; JL.append(Uc.imag.ravel()/h); JP.append(dq(Dl)[P1].ravel())
    JP = np.array(JP).T; JL = np.array(JL).T; nrm = np.abs(JL).max(1); rows = np.where(nrm > 1e-6*nrm.max())[0]   # the rest: scalar parts, second order
    smin = np.linalg.svd(JP, compute_uv=False)[-1]
    Kl = 0.0
    for r in rows:
        for sg in (1, -1):
            res = linprog(-sg*JL[r], A_ub=np.vstack([JP, -JP]), b_ub=np.ones(2*len(JP)), bounds=(None, None), method='highs')
            assert res.status == 0
            Kl = max(Kl, -res.fun)
    worst = 0.0; nt = 0; skip = 0
    for s in np.logspace(-6, -1.2, 10):
        for trial in range(10):
            if trial % 2: DB = np.where(blk[:, None], s*rng.uniform(-1, 1, (v.nf, 3)), 0)
            else:
                DB = np.zeros((v.nf, 3)); r = rng.choice(cols); DB[r] = s*rng.normal(size=3)/math.sqrt(3)
            Uc = L(a + DB)
            if np.abs(Uc.imag).max() > 1e-12: skip += 1; continue
            U = Uc.real; q = quats(v, U)[0]
            dl = np.sqrt(((U[0] - Us[0].real)**2).sum(1)); eps = np.sqrt(((q - qs_)**2).sum(1))[P1].max()
            if eps > 1/6 - om: continue
            worst = max(worst, dl.max()/eps); nt += 1
    report(math.sqrt(3)*Kl <= 12 and worst <= 12, f"relative witness, linear regime exact (LP over the block's {len(cols)*3} coordinates, {len(rows)} moved link "
           f"components incl. pivots): link component <= {Kl:.3f} x max kept plaquette component, smallest singular value {smin:.2f}; chord ratio <= sqrt3 x {Kl:.3f} = {math.sqrt(3)*Kl:.2f} to first order (#93 proves 12); "
           f"sampled nonlinear chord ratio <= {worst:.2f} ({nt} configurations up to 0.06)")
    return om

# ---------------- 3. constants on 8^4 ----------------
def check_constants(xi, ust):
    st = M.Struct(8); blk, bpp, bnp = M.block_tables(st); B = set(blk)
    PP = [P for P in st.pp if P['sup'] & B]; NP = [P for P in st.np_ if set(P['links']) & B]
    dep = set()
    for P in PP: dep |= set(P['sup'])
    for P in NP: dep |= set(P['links'])
    nout = len(dep - B)
    def moved(P, l):
        if l in B: return True
        return l in P.get('pv', []) and any(x in B for pa in P['paths'][l] for x in pa)
    nlk = sum(sum(moved(P, l) for l in P['links']) for P in PP) + sum(sum(l in B for l in P['links']) for P in NP)
    def c(r, k):
        return max(sum(M.rowvals(M.plaq_maj(P, l, r, r, xi, st.fib))[k] for P in bpp[l]) + sum(M.rowvals(M.np_maj(P, l, r, r))[k] for P in bnp[l]) for l in blk)
    c1 = c(ust, 0); c20 = c(ust, 1); c3 = c(ust + 1e-11, 2)
    tab = {d0: c(d0 + ust, 1) for d0 in (0.001, 0.002, 0.003, 0.004, 0.005, 0.0075, 0.01)}
    return dict(nk=len(PP) + len(NP), nB=len(B), nout=nout, nlk=nlk, c1=c1, c20=c20, c3=c3, tab=tab)
def delta_B(K, om, etaL):
    """ratios of the negative Bregman terms to the bad-block cost delta_c^2/1422 (Lie units; delta_ch^2/576 chord)"""
    corr = C_BAD*0.5*om*K['c20']*NC_96
    best = None
    for d0, c2 in K['tab'].items():
        tay = C_BAD*0.5*om*c2*(2*K['nB'] + K['nout'])*(1/(1 - d0**2/24))**2
        lin = (576*om*K['nlk']*math.pi/2 + C_BAD*om*K['c1']*(K['nB'] + K['nout']*etaL/d0))/d0
        kept = max(tay, lin)
        if best is None or kept < best[0]: best = (kept, d0, tay, lin)
    return corr, best

# ---------------- 4. route rerun ----------------
def route(f):
    import check_fiber_multistep_interface_20261216 as MI
    Sm = MI.S; base = Sm.C_bad; Sm.C_bad = base*f
    a = MI.route_dt(0.04, 0.0, 0.0345)[0]; b = MI.route_dt(0.04, 0.0, 0.0345/math.sqrt(2))[0]
    Sm.C_bad = base
    return a['logb'], b['logb'], b['rc']

def main():
    t0 = time.time()
    check_exact()
    base = route(1.0)
    out = None
    for xi in sorted(OMEGA):
        K = check_constants(xi, USTAR[xi]); om = OMEGA[xi]
        etaL = 1e-11
        corr, (kept, d0, tay, lin) = delta_B(K, om, etaL)
        dB = corr + kept; r = route(1/(1 - dB))
        xi_need = 10*r[2]/math.sqrt(10**r[1]); eta_true = r[2]/math.sqrt(10**r[1])
        out = (xi, K, om, corr, kept, d0, tay, lin, dB, r, xi_need, eta_true)
        if xi_need <= xi: break
    xi, K, om, corr, kept, d0, tay, lin, dB, r, xi_need, eta_true = out
    report(K['nk'] == 179 and K['nB'] == 45, f"8^4 counts: {K['nk']} kept plaquettes per block, {K['nB']} block coordinates, {K['nout']} outside fiber "
           f"coordinates in them, {K['nlk']} moved-link slots; c_q1(0) {K['c1']:.2f}, c_q2(0) {K['c20']:.1f}, c_q2(delta0) "
           + ", ".join(f"{d:g}: {v:.0f}" for d, v in K['tab'].items()))
    report(dB < 0.5 and eta_true <= etaL and xi_need <= xi,
           f"delta_B at |x| <= {xi:.1e} (omega {om:.2e}): corridor (#96 nC {NC_96}) {corr:.4f} + kept {kept:.4f} (split delta0 {d0:g}: Taylor {tay:.4f}, "
           f"linear {lin:.4f}) = {dB:.4f}; C_bad x {1/(1 - dB):.3f}: one step 10^{base[0]:.2f} / 10^{base[1]:.2f} -> 10^{r[0]:.2f} flat / "
           f"10^{r[1]:.2f} twisted (#158 tier route: 10^42.35 / 10^42.65); needed coarse radius there {xi_need:.2e} <= {xi:.1e}, eta {eta_true:.1e} <= {etaL:.0e}")
    # 5. Lemma G: gradient of the rest integral log F at u*_C (zero at flat background by SO(3); nonzero here).
    # Crude l_inf route: IBP E grad W = 0 (flux e^{-rho^2}), Taylor to second order with Brascamp-Lieb E Delta^2 <= 1/(beta lam),
    # and RW1 entrywise decay |G(x,y)| <= e^{-gamma d}/lam' for the rest-region Dirichlet inverse.
    lam = 0.1047 - 0.0063; half = 0.5*K['c3']/lam
    gradH = 1e3                                            # ASSUMED bound on |grad H(u*)| (Haar + pivot weights; 0 at flat)
    sqb = math.sqrt(10**r[1]); outG = []
    for name, gam, lamp in (("flat, #151 RW1 (0.07, 1/155.9)", 0.07, 1/155.9),
                            ("twisted, #152 (flat Schur sums and floor at any twist, so #151's RW1)", 0.07, 1/155.9),
                            ("twisted, old #117 RW1 at gamma 0.01 (for comparison)", 0.01, 2/121 - 74*math.sqrt(2)*(math.cosh(0.01) - 1))):
        nsum = 1.0 + sum(((2*d + 1)**4 - (2*d - 1)**4)*math.exp(-gam*d) for d in range(1, 40000))
        kapD = 135*nsum/lamp
        ga = gradH + 176*kapD*(gradH + half) + half
        outG.append((name, kapD, C_BAD*NC_96*math.sqrt(3)*ga/sqb/r[2]))
    report(outG[0][2] < 0.01 and outG[1][2] < 0.01, "Lemma G (crude l_inf route, |grad H(u*)| <= 1e3 assumed): share of a bad block's cost from the corridor "
           "gradient: " + "; ".join(f"{n}: kappa_D <= {k:.1e}, share <= {q:.1e}" for n, k, q in outG)
           + f" (c_q3 {K['c3']:.3g}); closes flat and twisted with #151/#152's RW1")
    print(f"{'ALL PASS' if not FAIL else 'FAILURES: ' + str(len(FAIL))}  ({time.time() - t0:.0f} s)")
if __name__ == '__main__':
    main()

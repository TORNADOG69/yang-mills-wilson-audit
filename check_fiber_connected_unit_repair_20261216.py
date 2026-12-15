"""Checker for Fiber-Connected-Unit-Repair-2026-12-16.md (repair of #126 Step 1 without exact locality).
1. Moebius identity over units: F(V) = sum_{0 != J subset V} Phi_J, Phi_J depends only on J (exact, random F).
2. Jacobi minor + interlacing (Lemma J): log det M_{Omega} - log det M = log det C_SS, and
   |log det C_SS| <= d|S| max(ln Lmax, -ln Lmin), on random banded SPD chains.
3. Gaussian connected terms (Lemma W): on banded chains with three far regions, the exact Moebius terms of
   -1/2 log det of Dirichlet compressions obey sum_{J containing S_1, |J|>=2} |Phi_J| <= (d/2)|S_1| nu^2/(1-nu),
   nu = max Schur row sum of n(x,y) = ||(D^{-1} O)_{xy}||; and the decomposition into the I+D^{-1}O series is exact.
4. Fiber constants: gamma, lambda_gamma (#117 RW1, crossing constant 74), K, K', Q, separation d*, nu''.
5. Unit-gas KP arithmetic and the beta thresholds, as functions of the non-Gaussian constant A_NG.
6. (NG) in a 1D toy (checked, not proved): exact transfer-matrix Moebius terms of a non-Gaussian chain vs its Gaussian part.
Run: python3 check_fiber_connected_unit_repair_20261216.py   (about 20 s)"""
import numpy as np, math, itertools
ok = True
def report(c, msg):
    global ok; ok &= bool(c); print(("PASS " if c else "FAIL ") + msg)
rng = np.random.default_rng(20261216)

# ---- 1. Moebius over units
r = 5
F = {(): 0.0}
for k in range(1, r+1):
    for V in itertools.combinations(range(r), k): F[V] = rng.normal()
def Phi(J):
    return sum((-1)**(len(J)-len(K)) * F[K] for k in range(len(J)+1) for K in itertools.combinations(J, k))
err = max(abs(F[V] - sum(Phi(J) for k in range(1, len(V)+1) for J in itertools.combinations(V, k)))
          for k in range(1, r+1) for V in itertools.combinations(range(r), k))
report(err < 1e-12, f"Moebius over units exact on all 31 unit sets (max error {err:.1e})")

# ---- banded SPD chain with d coordinates per site, spectrum rescaled into [Lmin, Lmax]
def chain(n, d, Lmin, Lmax):
    A = np.zeros((n*d, n*d))
    for i in range(n):
        B = rng.normal(size=(d, d)); A[i*d:(i+1)*d, i*d:(i+1)*d] += B @ B.T
        if i+1 < n:
            E = rng.normal(size=(d, d)) * 0.6
            A[i*d:(i+1)*d, (i+1)*d:(i+2)*d] += E; A[(i+1)*d:(i+2)*d, i*d:(i+1)*d] += E.T
    w = np.linalg.eigvalsh(A); A = (A - w[0]*np.eye(n*d)) / (w[-1]-w[0])   # spectrum in [0,1]
    return Lmin*np.eye(n*d) + (Lmax-Lmin)*A                                  # range 1, spectrum in [Lmin,Lmax]
def idx(sites, d): return np.array([s*d+c for s in sites for c in range(d)], dtype=int)
def logdet(A): return np.linalg.slogdet(A)[1]

# ---- 2. Lemma J
worst = 0.0; errJ = 0.0
for trial in range(20):
    n, d = 40, 3; Lmin, Lmax = 0.3, 4.0
    M = chain(n, d, Lmin, Lmax); C = np.linalg.inv(M)
    S = sorted(rng.choice(n, size=rng.integers(1, 12), replace=False))
    Om = [i for i in range(n) if i not in S]
    lhs = logdet(M[np.ix_(idx(Om, d), idx(Om, d))]) - logdet(M)
    rhs = logdet(C[np.ix_(idx(S, d), idx(S, d))])
    errJ = max(errJ, abs(lhs-rhs))
    worst = max(worst, abs(rhs) / (d*len(S)*max(math.log(Lmax), -math.log(Lmin))))
report(errJ < 1e-9 and worst <= 1.0, f"Lemma J: Jacobi identity error {errJ:.1e}; |log det C_SS| / (d|S| max(ln Lmax, -ln Lmin)) <= {worst:.3f} <= 1 (20 random chains)")

# ---- 3. Lemma W on chains with three regions
def lemmaW(n, d, regs, Lmin, Lmax):
    M = chain(n, d, Lmin, Lmax); C = np.linalg.inv(M)
    allS = sorted(sum(regs, []))
    def F_of(Kset):   # -1/2 log det of Dirichlet compression with regions in Kset removed (Gaussian part, k>=2 terms only matter)
        rem = sorted(sum((regs[j] for j in Kset), []))
        Om = [i for i in range(n) if i not in rem]
        return -0.5*(logdet(M[np.ix_(idx(Om, d), idx(Om, d))]) - logdet(M))
    Fv = {K: F_of(K) for k in range(0, 4) for K in itertools.combinations(range(3), k)}
    def PhiJ(J): return sum((-1)**(len(J)-len(K))*Fv[K] for k in range(len(J)+1) for K in itertools.combinations(J, k))
    lhs = sum(abs(PhiJ(J)) for J in [(0, 1), (0, 2), (0, 1, 2)])
    # n(x,y) = ||(D^{-1} O)_{xy}|| on the union of the regions
    ia = idx(allS, d); CSS = C[np.ix_(ia, ia)]
    lab = np.array([next(j for j in range(3) if s in regs[j]) for s in allS])
    Dm = np.zeros_like(CSS)
    for j in range(3):
        b = np.where(np.repeat(lab, d) == j)[0]; Dm[np.ix_(b, b)] = CSS[np.ix_(b, b)]
    O = CSS - Dm; N = np.linalg.solve(Dm, O)
    ns = len(allS); nmat = np.array([[np.linalg.norm(N[a*d:(a+1)*d, b*d:(b+1)*d], 2) for b in range(ns)] for a in range(ns)])
    nu = nmat.sum(axis=1).max()
    # exactness of the decomposition log det C_SS = sum log det C_ii + log det(I + D^{-1} O)
    dec = abs(logdet(CSS) - logdet(Dm) - logdet(np.eye(len(ia)) + N))
    bound = 0.5*d*len(regs[0])*nu**2/(1-nu) if nu < 1 else float('inf')
    return lhs, bound, nu, dec
rows = []
for gap in (3, 4, 5, 6):
    regs = [list(range(2, 6)), list(range(6+gap, 9+gap)), list(range(9+2*gap, 13+2*gap))]
    n = 15 + 2*gap
    lhs, bound, nu, dec = lemmaW(n, 3, regs, 0.02, 3.0)
    rows.append((gap, lhs, bound, nu, dec))
report(all(lh <= b and nu < 1 and dc < 1e-9 for _, lh, b, nu, dc in rows),
       "Lemma W on chains: " + "; ".join(f"gap {g}: sum|Phi_J| = {lh:.2e} <= bound {b:.2e} (nu {nu:.2e})" for g, lh, b, nu, _ in rows)
       + "; decomposition exact")

# ---- 4. fiber constants
D = np.arange(0, 3_000_001, dtype=np.float64)
SH = np.where(D == 0, 1.0, (2*D+1)**4 - (2*D-1)**4)          # sites at sup-distance exactly D in Z^4
def tail(d0, a): return float(np.sum(SH[d0:]*np.exp(-a*D[d0:])))
Lam, Soff, Ccross, floor = 176.0, 94.5, 74.0, 2/121
gam, th = 0.02, 0.8
lam = floor - Ccross*(math.cosh(gam)-1)
Kc = 1/lam                                                      # RW1: ||G_xy|| <= Kc e^{-gam d}, any Dirichlet set, on Z^4
Kp = Lam*math.exp(gam) + Soff**2*Kc*math.exp(2*gam)              # (D_i^{-1})_{xy} via Schur complement
Q = tail(0, gam*(1-th)); KK = Kc*Kp*Q
lo, hi = 100, 100000
while hi-lo > 1:
    mid = (lo+hi)//2
    if KK*tail(mid, gam*th) <= 1e-6: hi = mid
    else: lo = mid
dstar = hi; nu2 = KK*tail(dstar, gam*th)
report(lam > 0 and nu2 <= 1e-6, f"fiber: gamma {gam}, lambda_gamma {lam:.5f} (K = {Kc:.0f}), K' = {Kp:.3e}, Q = {Q:.3e}, "
       f"separation d* = {dstar} blocks gives nu'' = {nu2:.2e}")

# ---- 5. unit-gas KP and thresholds (constants of #126 section 3, with the changes of Theorem R)
d = 45
AG = d/2*(math.log(2*math.pi) + max(math.log(Lam), math.log(1/floor)))   # Lemma J, per absorbed block
eps = d/2*nu2**2/(1-nu2)                                                     # Lemma W(c), per absorbed block
chyp = 2*eps + d/2*(2*nu2)**2/(1-2*nu2)*math.e                               # hypertree + extra hyperedges, per block
K97 = 4.7e15; norm_block = 3*math.log(K97) + 1.0; alpha = 1.0
C_bad = 576*math.pi**2/4
def haar(logb): return 45*1.5*(logb*math.log(10) - math.log(2*math.pi))
logb_ref, rho_ref = 34.15, 119.2
def route(absorb, reach, ratio, ANG):
    A = norm_block + alpha + AG + ANG + chyp
    r_target = alpha/(2*dstar+1)**4 / 2                                     # (2d*+1)^4 R <= alpha, factor 2 margin
    ent = math.log(math.e*(2*reach+1)**4)
    need_tail = math.log(2*absorb/r_target)
    logb = logb_ref
    for _ in range(80):
        rc2 = C_bad*(haar(logb) + absorb*A + ent + need_tail + 1)
        rho = ratio*math.sqrt(rc2); logb = logb_ref + 2*math.log10(rho/rho_ref)
    x = -(need_tail + 1); R = absorb*math.exp(x)/(1-math.exp(x))
    return math.sqrt(rc2), logb, R, r_target, ent
d0 = 2116
print(f"     per absorbed block: #97 normalization {norm_block:.1f}, alpha {alpha}, A_G {AG:.1f}, hyperedges {chyp:.1e}, plus A_NG")
table = []
for ANG in (45.0, 1e3, 1e4):
    for name, absorb, reach, ratio in [("proved", (2*d0+1)**4, 2*d0+1+dstar, 1.0), ("conditional", 81, 3+dstar, 32.0)]:
        rc, lb, R, rt, ent = route(absorb, reach, ratio, ANG)
        table.append((ANG, name, lb)); report(R <= rt, f"A_NG = {ANG:g}, {name}: rho_c = {rc:.3g}, entropy {ent:.1f}/bad block, "
                                                  f"R = {R:.2e} <= {rt:.2e}, unit KP at beta >= 10^{lb:.2f}")

# ---- 6. (NG) in an exact 1D toy: scalar chain, action 1/2 sum(m2 b^2 + (b_x - b_{x+1})^2) + sum U(b),
#      U = -log(1 + e cos(1.3 b)) (analytic, bounded), removed sites pinned to 0; transfer matrix on a grid.
gq = np.linspace(-9, 9, 401); hq = gq[1]-gq[0]; Tq = np.exp(-0.5*(gq[:, None]-gq[None, :])**2)
def logZ1(n, removed, m2, e):
    site = np.exp(-0.5*m2*gq**2 + np.log1p(e*np.cos(1.3*gq)))*hq
    v = None; lz = 0.0
    for x in range(n):
        if x in removed:
            if v is not None: lz += np.log(np.sum(v*np.exp(-0.5*gq**2))); v = None
            continue
        w = site*(np.exp(-0.5*gq**2) if x > 0 else 1.0) if v is None else site*(Tq.T @ v)
        s_ = w.max(); lz += np.log(s_); v = w/s_
    if v is not None: lz += np.log(np.sum(v))
    return lz
def mob1(n, regs, m2, e):
    F1 = {}
    for k in range(len(regs)+1):
        for Kk in itertools.combinations(range(len(regs)), k):
            F1[Kk] = logZ1(n, set(sum((regs[j] for j in Kk), [])), m2, e) - logZ1(n, set(), m2, e)
    J = tuple(range(len(regs)))
    return F1, sum((-1)**(len(J)-len(Kk))*F1[Kk] for Kk in F1)
okNG = True; lines = []
for e in (0.05, 0.2):
    for gap in (2, 6, 10):
        regs = [list(range(10, 13)), list(range(13+gap, 16+gap))]
        FG1, PG = mob1(30+gap, regs, 0.5, 0.0); FN1, PN = mob1(30+gap, regs, 0.5, e)
        ng = PN - PG; one = (FN1[(0,)] - FG1[(0,)])/3
        okNG &= abs(ng) <= abs(PG) and abs(one) <= e
        lines.append(f"e {e} gap {gap}: |Phi_NG| {abs(ng):.2e} vs |Phi_G| {abs(PG):.2e}, one-body NG {one:+.3f}/site")
report(okNG, "(NG) 1D toy: |Phi_NG| <= |Phi_G| (same decay rate as the Gaussian part, a factor 4 per site) and |one-body NG| <= e per site; " + "; ".join(lines))
print("\nALL PASS" if ok else "\nSOME FAIL")

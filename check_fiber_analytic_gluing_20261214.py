#!/usr/bin/env python3
"""Analytic strip extension of the small-field fiber action and the gluing decomposition (stacked on #122).

Run:  python3 -W error::RuntimeWarning check_fiber_analytic_gluing_20261214.py     (~30 s, numpy only)

Checks
 1. Lemma A (strip certificate): T(b) = b g(b.b), g(u) = (1 + (u/s0^2)^m)^(-1/(2m)), m = 20, s0 = 2 rho.
    On the per-link complex strip |Im b| <= w = 6 (Euclidean, so every #91 coordinate strip with delta_f = w/sqrt3 fits),
    1 + (u/s0^2)^m stays in the right half plane, away from 0, so T is analytic there, and |T(b)| <= rho_T.
    Rotation reduction (x -> (X,0,0), y in the 1-2 plane) is checked against random points of C^3.
 2. Lemma A (analyticity, independent test): Cauchy integrals of T along small circles in the strip vanish; Cauchy formula
    reproduces T at the centre.
 3. Lemma A (real closeness): |T(b) - b| <= |b| (|b|/s0)^(2m) / (2m) for real |b| <= s0, sampled.
 4. Schwarz bounds: pivot Jacobian log-weight and Haar log-weight vanish to second order at flat (checked on random
    complex directions) so they obey |.| <= 0.439 t^2 and 4.1e-4 t^2 on the polydisc.
 5. #91 constants: (H1) by Combes-Thomas on any Dirichlet set (K = 1/lambda'(0.0177) = 578, m = 0.0177), (H3) global with delta_f = w/sqrt3 and
    eps_f from the #92 polydisc bounds at |a|_1 <= sqrt3 rho_T / sqrt(beta); KP condition e*lambda <= 1/2 gives beta threshold.
 7. Poisson constant ||K_GG^-1 K_GC||_inf on sample Dirichlet sets (half-space, pockets): about 16.
 6. Gluing remainders: the extension error xi on small-field windows and the per-link large-field insertion
    (Gaussian domination with the floor 2/121).
"""
import sys, math
import numpy as np

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

RHO = math.sqrt(14220.0); S0 = 2*RHO; MPOW = 20; WSTRIP = 6.0

def log1pz(u, m=MPOW):
    """principal log(1 + (u/s0^2)^m), overflow-safe"""
    u = np.asarray(u, dtype=complex)
    with np.errstate(divide='ignore', invalid='ignore'):
        Lz = m*np.log(np.where(u == 0, 1e-300, u)/S0**2)
    big = Lz.real > 0
    out = np.where(big, Lz + np.log1p(np.exp(-np.where(big, Lz, 0))), np.log1p(np.exp(np.where(big, 0, Lz))))
    return out.real + 1j*np.angle(np.exp(1j*out.imag))
def Tmap(b):                       # b: (...,3) complex
    u = (b*b).sum(-1)
    return b*np.exp(-log1pz(u)/(2*MPOW))[..., None]

def check_strip():
    X = np.concatenate([np.linspace(0, 3*S0, 3000), np.geomspace(3*S0, 1e8*S0, 3000)])
    Y = np.linspace(0, WSTRIP, 41); th = np.linspace(0, np.pi, 25)
    XX, YY, TT = np.meshgrid(X, Y, th, indexing='ij')
    u = XX**2 - YY**2 + 2j*XX*YY*np.cos(TT)
    L = log1pz(u)
    Tn = np.sqrt(XX**2 + YY**2)*np.exp(-L.real/(2*MPOW))
    rhoT = Tn.max()
    # random points of C^3 against the reduction
    rng = np.random.default_rng(1); n = 200000
    x = rng.normal(size=(n, 3))*rng.choice([1, 30, 300, 3000], size=(n, 1)); y = rng.normal(size=(n, 3))
    y *= (WSTRIP*rng.random((n, 1))**(1/3))/np.linalg.norm(y, axis=1, keepdims=True)
    b = x + 1j*y; Lr = log1pz((b*b).sum(-1)); Tr = np.linalg.norm(Tmap(b), axis=1)
    ok = L.real.min() > -1e-9 and np.abs(L.imag).max() < 0.95 and Lr.real.min() > -1e-9 and Tr.max() <= rhoT*(1 + 1e-9)
    report(ok, f"Lemma A strip (m = {MPOW}, s0 = 2 rho = {S0:.1f}, |Im b| <= {WSTRIP}): |1+z| >= {np.exp(L.real.min()):.6f}, "
               f"|arg(1+z)| <= {np.abs(L.imag).max():.3f} < pi/2, sup|T b| = rho_T = {rhoT:.2f}; 2e5 random points of C^3 agree (max {Tr.max():.2f})")
    return rhoT

def check_cauchy():
    rng = np.random.default_rng(2); worst = 0; worst2 = 0
    th = np.exp(2j*np.pi*np.arange(256)/256)
    for _ in range(60):
        b0 = rng.normal(size=3)*rng.choice([5, 100, 240, 400, 5000]) + 1j*rng.normal(size=3)*1.5
        v = rng.normal(size=3) + 1j*rng.normal(size=3); v /= np.linalg.norm(v)
        r = 1.0                                     # circle stays inside |Im b| <= w
        pts = b0[None, :] + r*th[:, None]*v[None, :]
        Tv = Tmap(pts)
        I0 = (Tv*th[:, None]).mean(0)               # (1/2 pi i) oint T dz  (dz = i r th dphi) -> mean(T*th)*r ... vanishes
        I1 = Tv.mean(0)                             # Cauchy: mean over circle = T(centre)
        sc = np.linalg.norm(Tmap(b0[None, :])[0]) + 1
        worst = max(worst, np.linalg.norm(I0)/sc); worst2 = max(worst2, np.linalg.norm(I1 - Tmap(b0[None, :])[0])/sc)
    report(worst < 1e-10 and worst2 < 1e-10, f"Lemma A analyticity: circle integrals vanish ({worst:.1e}) and the mean-value formula holds ({worst2:.1e}) on 60 random complex lines in the strip")

def check_real():
    r = np.linspace(0, S0, 20001)[1:]
    dev = -r*np.expm1(-np.log1p((r/S0)**(2*MPOW))/(2*MPOW))
    bnd = r*(r/S0)**(2*MPOW)/(2*MPOW)
    atrho = RHO*0.5**(2*MPOW)/(2*MPOW)
    report(np.all(dev <= bnd*(1 + 1e-12) + 1e-300), f"Lemma A real axis: |T b - b| <= |b|(|b|/s0)^(2m)/(2m); at |b| <= rho this is <= {atrho:.2e}")
    return atrho

# ---------------- quaternion pivot weight (closed form of #92) ----------------
def qmul(p, q):
    a0, a = p[..., :1], p[..., 1:]; b0, b = q[..., :1], q[..., 1:]
    return np.concatenate([a0*b0 - (a*b).sum(-1, keepdims=True), a0*b + b0*a + np.cross(a, b)], -1)
def qexp(v):                      # v complex 3-vector (Lie algebra, a.(-i sigma)/2 convention: quaternion i,j,k)
    s = np.sqrt((v*v).sum(-1, keepdims=True) + 0j)
    with np.errstate(invalid='ignore', divide='ignore'):
        c = np.where(np.abs(s) < 1e-12, 1 - (v*v).sum(-1, keepdims=True)/6, np.sin(s)/np.where(np.abs(s) < 1e-12, 1, s))
    return np.concatenate([np.cos(s), c*v], -1)
def logweight(vs):
    """14 paths, each a product of two perturbed links (#92 Lemma 4: at most 2 fiber links per path); flat V0 = 1."""
    a = np.zeros(4, complex)
    for k in range(14):
        a = a + qmul(qexp(vs[2*k]), qexp(vs[2*k+1]))
    a0, av = a[0], a[1:]; D = 4 - (av*av).sum(); x = a0 + np.sqrt(D)
    return 3*np.log(x/16) - 0.5*np.log(D/4)
def check_schwarz():
    rng = np.random.default_rng(3); ratios = []; quad = []
    for _ in range(40):
        v = rng.normal(size=(28, 3)) + 1j*rng.normal(size=(28, 3)); v /= np.abs(v).sum(-1, keepdims=True).max()
        for t in (1e-3, 2e-3):
            quad.append(abs(logweight(t*0.0345*v))/t**2)
        ratios.append(abs(logweight(1e-4*0.0345*v)/(1e-4)**2 - logweight(2e-4*0.0345*v)/(2e-4)**2))
    # sup over the polydisc of the full function (the Schwarz bound input)
    sup = 0
    for _ in range(400):
        v = rng.normal(size=(28, 3)) + 1j*rng.normal(size=(28, 3)); v /= np.abs(v).sum(-1, keepdims=True).max()
        sup = max(sup, abs(logweight(0.0345*v)))
    ss = 0.0345*np.exp(1j*np.linspace(0, 2*np.pi, 721)); haar = np.abs(2*np.log(np.sin(ss)/ss)).max()   # (sin s/s)^2, complex |s| = R: even, quadratic
    report(max(ratios) < 1e-3*max(quad) and sup <= 0.439 and haar <= 4.1e-4,
           f"Schwarz inputs: pivot log-weight has no linear term at flat (quadratic coefficient stable to {max(ratios):.1e}); "
           f"sup on the polydisc {sup:.3f} <= 0.439 (proved bound); Haar log-weight sup on |s| = R {haar:.2e} <= 4.1e-4")

# ---------------- #91 constants ----------------
def S1(delta):
    r = np.arange(0, 200000); cnt = (2*r + 1.0)**4 - np.maximum(2*r - 1.0, 0)**4
    return float((cnt*(1 + r)*np.exp(-delta*r)).sum())
def constants(rhoT, atrho):
    R = 0.0345; M = 4.42; NPL = 45*18; NPIV = 4; NLINK = 45
    Bsz, Ncomp = 81, 135; m1 = 0.0177; lamCT = 2/121 - 94.5*(math.cosh(m1) - 1); K1 = 1/lamCT; delta = 0.0088
    W = (Bsz*Ncomp)**2*K1*math.exp(2*m1*1); s1 = S1(delta); dfl = WSTRIP/math.sqrt(3)
    coef = 8*math.e**2*W*s1/dfl**2           # lambda = coef * eps_f
    def epsf(beta):
        t = math.sqrt(3)*rhoT/(R*math.sqrt(beta))
        E = NPL*M*t**3/(1 - t) + (NPIV*0.439 + NLINK*4.1e-4)*t**2
        return math.expm1(E), t
    lo, hi = 20.0, 80.0
    for _ in range(200):
        mid = (lo + hi)/2
        e_, t_ = epsf(10**mid)
        if t_ < 0.5 and math.e*coef*e_ <= 0.5 and e_*math.e/(1 - math.e*coef*e_) <= 0.5: hi = mid
        else: lo = mid
    beta = 10**hi; ef, t = epsf(beta)
    # extension error on small-field windows: |R_x(T b) - R_x(b)| <= sum over coordinates |grad R_x| |Tb - b|
    tS = math.sqrt(3)*RHO/(R*math.sqrt(beta))
    grad = NPL*math.sqrt(beta)*8*M*tS**2/(R*(1 - 2*tS)) + (NPIV*0.439 + NLINK*4.1e-4)*2*tS/(R*math.sqrt(beta))*4
    xi = math.expm1(grad*NLINK*math.sqrt(3)*atrho)
    # per-link large-field insertion under Gaussian domination: P(|b_e| > rho) <= (1 - 2t/lam)^(-3/2) e^{-t rho^2}, t = lam/4
    lam = 2/121; tt = lam/4; ins = (1 - 2*tt/lam)**-1.5*math.exp(-tt*RHO**2)
    print(f"   W = {W:.3e}, S1({delta}) = {s1:.3e}, delta_f = {dfl:.3f}, lambda = {coef:.3e} eps_f")
    print(f"   beta >= 10^{hi:.2f}: t = {t:.2e}, eps_f = {ef:.2e}, e*lambda = {math.e*coef*ef:.3f}; cluster rate m - delta = {m1 - delta:.3f}/block")
    print(f"   extension error sup|xi| <= {xi:.1e} per block window; large-field insertion <= e^-{-math.log(ins):.1f} per link (Gaussian domination, no boundary data)")
    # Prop L: conditional mean shift on a Dirichlet set, crude Poisson bound
    r = np.arange(0, 200000); cnt = (2*r + 1.0)**4 - np.maximum(2*r - 1.0, 0)**4
    Sexp = float((cnt*np.exp(-m1*r)).sum())
    Kinv_inf = math.sqrt(Ncomp)*K1*Sexp; pois = 176*Kinv_inf
    d0 = math.log(4*pois)/m1                     # up to polynomial factors in d
    print(f"   Combes-Thomas on any Dirichlet set: K = 1/lambda'({m1}) = {K1:.0f}; sum_y e^(-m|y|) = {Sexp:.3e};"
          f" ||K_GG^-1||_inf <= {Kinv_inf:.2e}, Poisson ||K_GG^-1 K_G,bd||_inf <= p = {pois:.2e} (torus value of ||K^-1||_inf is 22.24)")
    print(f"   conditional mean |m_e| <= p rho_c e^(-m d) (crude): interior large fields are suppressed only at distance d >~ log(4p)/m = {d0:.0f} blocks from the corridor (up to polynomial factors)")
    report(math.e*coef*ef <= 0.5 and xi < 1e-12 and -math.log(ins) > 50,
           f"#91 hypotheses hold globally on the good region at beta >= 10^{hi:.2f} (H1 by Combes-Thomas on any Dirichlet set, H3 from Lemma A with eps_f = {ef:.1e}); "
           f"extension error {xi:.0e}; per-link large-field insertion e^-{-math.log(ins):.0f}")

def check_poisson():
    """Prop L': the true Poisson constant ||K_GG^-1 K_GC||_inf on sample Dirichlet sets is ~16, not the crude 4.6e15."""
    import itertools, check_wilson_integer_flat_kernel_20261213 as K80
    KK = {d: np.array(A, float)/4 for d, A in K80.kernel4().items()}
    def pocket(Gset):
        Gs = sorted(Gset); gi = {q: k for k, q in enumerate(Gs)}
        Cs = sorted({tuple(np.add(q, d)) for q in Gs for d in KK} - set(Gs)); ci = {q: k for k, q in enumerate(Cs)}
        M = np.zeros((45*len(Gs), 45*len(Gs))); R = np.zeros((45*len(Gs), 45*len(Cs)))
        for q, a in gi.items():
            for d, A in KK.items():
                t = tuple(np.add(q, d))
                if t in gi: M[a*45:(a+1)*45, gi[t]*45:(gi[t]+1)*45] += A
                else: R[a*45:(a+1)*45, ci[t]*45:(ci[t]+1)*45] += A
        return np.abs(np.linalg.solve(M, R)).sum(1).max()
    def halfspace(L=6, D=10):
        ks = 2*np.pi*np.arange(L)/L
        P = np.stack(np.meshgrid(ks, ks, ks, indexing="ij"), -1).reshape(-1, 3)
        Ks = {sh: np.zeros((len(P), 45, 45), complex) for sh in (-1, 0, 1)}
        for d, A in KK.items(): Ks[d[0]] += np.exp(1j*P@np.array(d[1:]))[:, None, None]*A
        out = np.zeros((len(P), D, 45, 45), complex)
        for q in range(len(P)):
            M = np.zeros((D*45, D*45), complex)
            for i in range(D):
                for sh in (-1, 0, 1):
                    j = i + sh
                    if 0 <= j < D: M[i*45:(i+1)*45, j*45:(j+1)*45] = Ks[sh][q]
            rhs = np.zeros((D*45, 45), complex); rhs[:45] = Ks[-1][q]
            out[q] = np.linalg.solve(M, rhs).reshape(D, 45, 45)
        Pr = np.fft.ifftn(out.reshape(L, L, L, D, 45, 45), axes=(0, 1, 2)).real
        return np.abs(Pr).sum(axis=(0, 1, 2, 5)).max()
    vals = {"half-space": halfspace(), "1 block": pocket({(0, 0, 0, 0)}), "2 blocks": pocket({(0, 0, 0, 0), (1, 0, 0, 0)}),
            "2^4 cube": pocket(set(itertools.product((0, 1), repeat=4)))}
    report(max(vals.values()) < 20, "Poisson constant on sample Dirichlet sets: " + ", ".join(f"{k} {v:.2f}" for k, v in vals.items())
           + " (also, not in this checker: inner corner 7.87, 3^4 cube 15.04); crude bound was 4.6e15")

if __name__ == "__main__":
    rhoT = check_strip()
    check_cauchy()
    atrho = check_real()
    check_schwarz()
    constants(rhoT, atrho)
    check_poisson()
    print(f"\n{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'}")
    sys.exit(1 if FAIL else 0)

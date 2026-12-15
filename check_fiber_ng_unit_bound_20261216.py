"""Checker for Fiber-NG-Unit-Bound-2026-12-16.md: the non-Gaussian unit bound (NG) left open in #145.
1. Multi-affine interpolation of vertex covariances is PSD on [0,1]^J (random check) and the
   heat-equation / Cauchy bound for mixed differences (Lemma H), on exactly solvable trigonometric H.
2. Per-block constants: covariance reach c(d), mean-shift reach mu(d), near distance, A_NG(L), q_far, d*, nu_NG.
3. Boundary-energy multi-unit terms (Lemma E).
4. Threshold loop (#126 constants + #145 Lemma J/W + this note), proved route; the Poisson<=16 shortcut.
Run: python3 check_fiber_ng_unit_bound_20261216.py  (numpy only, about a minute)"""
import numpy as np, math, itertools
ok = True
def report(c, msg):
    global ok; ok &= bool(c); print(("PASS " if c else "FAIL ") + msg)
rng = np.random.default_rng(1216)

# ---- 1. Lemma H on exact trigonometric examples
def g_exact(S, m, ks, cs):
    # E[sum_k cs_k exp(i k.b)], b ~ N(m, S)
    return sum(c*np.exp(1j*k@m - 0.5*k@S@k) for k, c in zip(ks, cs)).real
worst = 0.0; psd_ok = True
for trial in range(300):
    n, J = 3, int(rng.integers(2, 4))
    verts = {}
    for Kset in itertools.product((0, 1), repeat=J):
        A = rng.normal(size=(n, n)); S = A@A.T/n + 0.2*np.eye(n)
        verts[Kset] = (S, rng.normal(size=n)*0.5)
    def Sm(z):
        S = np.zeros((n, n)); m = np.zeros(n)
        for Kset, (Sv, mv) in verts.items():
            w = np.prod([z[j] if Kset[j] else 1-z[j] for j in range(J)]); S += w*Sv; m += w*mv
        return S, m
    for _ in range(5):
        psd_ok &= np.linalg.eigvalsh(Sm(rng.random(J))[0])[0] > -1e-12
    # H(b) = prod_c (1 + a cos(b_c)): expand into exponentials
    a = 0.5; ks, cs = [], []
    for sgn in itertools.product((-1, 0, 1), repeat=n):
        ks.append(np.array(sgn, float)); cs.append(np.prod([1 if s == 0 else a/2 for s in sgn]))
    rho = 1.0; Hn = (1 + a*math.cosh(rho))**n      # sup of |H| on the strip |Im b| <= rho
    vals = {Kset: g_exact(verts[Kset][0], verts[Kset][1], ks, cs) for Kset in verts}
    Jall = tuple([1]*J)
    lhs = abs(sum((-1)**(J-sum(Kset))*vals[Kset] for Kset in verts))
    # bound: sup over z of sum over partitions of J of (2p)! rho^{-2p} prod (1/2 ||d_pi S||_1 + rho ||d_pi m||_1)
    def dpi(pi, z):   # mixed derivative of the multi-affine S, m in the coordinates pi
        S = np.zeros((n, n)); m = np.zeros(n)
        for Kset, (Sv, mv) in verts.items():
            w = 1.0
            for j in range(J):
                if j in pi: w *= (1 if Kset[j] else -1)
                else: w *= (z[j] if Kset[j] else 1-z[j])
            S += w*Sv; m += w*mv
        return np.abs(S).sum(), np.abs(m).sum()
    def partitions(s):
        if not s: yield []; return
        f, rest = s[0], s[1:]
        for p in partitions(rest):
            for i in range(len(p)): yield p[:i] + [[f]+p[i]] + p[i+1:]
            yield [[f]] + p
    bnd = 0.0
    for z in itertools.product((0, 0.5, 1), repeat=J):   # the multi-affine derivative norms are maximised at vertices
        tot = 0.0
        for p in partitions(list(range(J))):
            t = math.factorial(2*len(p))/rho**(2*len(p))
            for blk in p:
                sA, sv = dpi(blk, z); t *= 0.5*sA + rho*sv
            tot += t
        bnd = max(bnd, tot)
    worst = max(worst, lhs/(Hn*bnd))
report(psd_ok and worst <= 1.0, f"Lemma H: multi-affine interpolation PSD (1500 random points); |mixed difference| / bound <= {worst:.3f} on 300 exact trigonometric examples")

# ---- 2. per-block constants
Dm = 60001
D = np.arange(0, Dm, dtype=np.float64)
SH = np.where(D == 0, 1.0, (2*D+1)**4 - (2*D-1)**4)
gam = 0.02
lam = 2/121 - 74*(math.cosh(gam)-1); K = 1/lam
Kp = 176*math.exp(gam) + 94.5**2*K*math.exp(2*gam)
def rtail(a):
    w = SH*np.exp(-a*D); return np.cumsum(w[::-1])[::-1]
T1, T2 = rtail(gam), rtail(2*gam)
rowS = Kp*T1[0]
c = np.minimum(60.5, K*np.sqrt(T2))
rho = 3.0; sig1 = 0.19/(0.009*math.e)
def qhat(rho_c):
    mu = 45*2*rho_c*K*T1*rowS
    return 45*176*c**2/rho**2 + 2*mu/rho
def A_NG(L, q):
    NL = np.where(D == 0, 0.0, (L+2*D)**4 - (L+2*D-2)**4)
    return 0.19 + sig1*float(np.sum(NL*np.minimum(2.0, q)))/L**4
def qfar(q, dstar):
    nn = np.arange(1, 200); idx = np.minimum((nn*dstar/2).astype(int), Dm-1)
    return float(np.sum((nn+2)**4*q[idx]))
bell = [1, 1, 2, 5, 15, 52, 203, 877, 4140, 21147, 115975, 678570]
def series(qf): return sum(bell[m+1]*math.factorial(2*m+2)*qf**(m-1) for m in range(1, 10))
q0 = qhat(3.44e10)
dn = int(np.argmax(q0 <= 2))
print(f"     K {K:.1f}, K' {Kp:.3e}, crude Poisson row sum {rowS:.2e}, sigma' {sig1:.2f}; at rho_c 3.4e10 the near distance (qhat <= 2) is {dn} blocks")

# ---- 3./4. threshold loop
d = 45; AG = d/2*(math.log(2*math.pi)+math.log(176)); K97 = 4.7e15; nb = 3*math.log(K97)+1; alpha = 1.0
C_bad = 576*math.pi**2/4
def haar(lb): return 45*1.5*(lb*math.log(10)-math.log(2*math.pi))
lref, rref = 34.15, 119.2
def volfac(L, q):
    NL = np.where(D == 0, 0.0, (L+2*D)**4 - (L+2*D-2)**4)
    return 1.0 + float(np.sum(NL*np.minimum(2.0, q)))/L**4
def nu_parts(L, q, dstar, dn):
    qf = qfar(q, dstar); vf = volfac(L, q)
    far = vf*sum(bell[m+1]*math.factorial(2*m+2)*0.19*((2*m+2)/(0.009*math.e))**(2*m+2)*qf**m for m in range(1, 10))
    two = vf*4*0.19*math.exp(-0.009*max(0, dstar-2*dn))
    return far, two
def route(L, reach0, ratio, R_cost):
    lb = lref; rc = 1e4
    for _ in range(100):
        q = qhat(rc); ANG = A_NG(L, q); dn = int(np.argmax(q <= 2))
        dstar = 6139
        while sum(nu_parts(L, q, dstar, dn)) > 1e-7: dstar += 100
        nuNG = sum(nu_parts(L, q, dstar, dn))
        Ebd = 94.5**2*45*rc**2*K*T1[dstar]*Kp            # Lemma E, per corridor block
        A = nb + alpha + AG + ANG + nuNG + Ebd
        rt = alpha/(2*(2*dstar+1)**4)
        ent = math.log(math.e*(2*(reach0+dstar)+1)**4); need = math.log(2*L**4/rt)
        rc = math.sqrt(C_bad*(haar(lb) + L**4*A + ent + need + 1))
        lb = lref + 2*math.log10(ratio*rc/rref) + R_cost
    return dict(logb=lb, rho_c=rc, A_NG=ANG, dstar=dstar, nuNG=nuNG, Ebd=Ebd)
d0 = 2116; Lp = 2*d0+1
rp = route(Lp, Lp, 1.0, math.log10(4)); rp0 = route(Lp, Lp, 1.0, 0.0)
report(rp['nuNG'] <= 1e-7 and rp['Ebd'] < 1e-50,
       f"proved route: A_NG = {rp['A_NG']:.0f} per absorbed block, separation d* = {rp['dstar']}, nu_NG = {rp['nuNG']:.1e}, boundary-energy cross terms {rp['Ebd']:.0e}; "
       f"one step converges at beta >= 10^{rp['logb']:.2f} with the half-strip cost (R), 10^{rp0['logb']:.2f} without it")
best = min((route(L, 3, 32.0, math.log10(4))['logb'], L) for L in (3, 101, 1001, 2001, 4001, 8001))
report(best[0] > rp['logb'], f"the Poisson<=16 shortcut of #126 (absorb L^4, reach 3, ratio 32) no longer helps: best over L is 10^{best[0]:.2f} at L = {best[1]}")
print("\nALL PASS" if ok else "\nSOME FAIL")

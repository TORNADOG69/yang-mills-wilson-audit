#!/usr/bin/env python3
"""Checker for Holonomy-Twist-2026-12-22.md (exact identities; the Monte Carlo is separate, see sf_mc.py etc.).
Run: python3 -I check_holonomy_twist_20261222.py   (numpy only, a few seconds)"""
import numpy as np
rng = np.random.default_rng(22122026); ok = 0
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.array([a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0])
def qc(a): return np.array([a[0], -a[1], -a[2], -a[3]])
def rq(): v = rng.normal(size=4); return v/np.linalg.norm(v)
def qexp(th, axis): return np.concatenate([[np.cos(th)], np.sin(th)*np.asarray(axis, float)])
K = np.array([0., 0, 0, 1])                       # the twist generator k (unit imaginary quaternion)

# lattice: spatial torus L^3 (dirs 1,2,3), time t = 0..T; links U[mu][t,x1,x2,x3] as quaternions
def lattice(L, T, alpha, coef=None, U=None):
    """Wilson action S = sum_p c_p (1 - Re tr U_p /2) with Dirichlet slices; returns S for a given bulk config."""
    S = 0.0
    def link(mu, t, x):
        return U[mu][(t,) + tuple(xi % L for xi in x)]
    for t in range(T + 1):
        for x in np.ndindex(L, L, L):
            for mu in range(4):
                for nu in range(mu + 1, 4):
                    if mu == 0 and t == T: continue
                    if mu == 0 or nu == 0:
                        if t == T: continue
                    if mu != 0 and nu != 0 and (t == 0 or t == T):
                        continue                       # boundary spatial plaquettes are constants; drop them
                    def shift(t0, x0, d):
                        if d == 0: return t0 + 1, x0
                        x1 = list(x0); x1[d - 1] += 1; return t0, tuple(x1)
                    t1, x1 = shift(t, x, mu); t2, x2 = shift(t, x, nu)
                    P = qmul(qmul(link(mu, t, x), link(nu, t1, x1)), qmul(qc(link(mu, t2, x2)), qc(link(nu, t, x))))
                    c = 1.0 if coef is None else coef(mu, nu, t, x)
                    S += c*(1 - P[0])
    return S
def random_config(L, T, alpha):
    U = np.zeros((4, T + 1, L, L, L, 4))
    for idx in np.ndindex(4, T + 1, L, L, L): U[idx] = rq()
    U[1:, 0] = np.array([1., 0, 0, 0]); U[1:, T] = np.array([1., 0, 0, 0])
    U[1, T] = qexp(alpha/L, K[1:])
    U[0, T] = 0.0
    return [U[m] for m in range(4)]

# 1. alpha = pi boundary  ==  untwisted boundary + center-vortex sheet (coupling -1 on (1,4) plaquettes, t=0, x1=L-1)
for trial in range(3):
    L, T = 3, 3
    U = random_config(L, T, np.pi)
    S_pi = lattice(L, T, np.pi, U=U)
    # gauge transform at slice-T sites g(x1) = exp(pi x1 k / L): acts on slice-T links and on temporal links T-1 -> T
    V = [u.copy() for u in U]
    for x in np.ndindex(L, L, L):
        g = qexp(np.pi*x[0]/L, K[1:])
        V[0][(T - 1,) + x] = qmul(V[0][(T - 1,) + x], qc(g))
        xp = ((x[0] + 1) % L, x[1], x[2])
        V[1][(T,) + x] = qmul(qmul(g, V[1][(T,) + x]), qc(qexp(np.pi*xp[0]/L, K[1:])))
    assert np.allclose(V[1][T, L - 1], -np.array([1., 0, 0, 0])) and np.allclose(V[1][T, :L - 1], [1., 0, 0, 0])
    # center flip of every x1-link crossing x1 = L-1 -> 0 for t = 1..T
    for t in range(1, T + 1): V[1][t, L - 1] = -V[1][t, L - 1]
    assert np.allclose(V[1][T], [1., 0, 0, 0])            # slice T is now the untwisted boundary
    sheet = lambda mu, nu, t, x: -1.0 if (mu, nu) == (0, 1) and t == 0 and x[0] == L - 1 else 1.0
    S_vortex = lattice(L, T, 0.0, coef=sheet, U=V)
    # the sheet term: c(1 - t) with c = -1 equals -(1 - t); compare plaquette by plaquette via weights
    # exp(-beta S): with coefficient -1 the weight of a sheet plaquette is exp(+beta(1 - t')) = exp(2 beta) exp(-beta(1 + t'))
    # and t' = -t_pi on the sheet, so the two actions differ by the constant 2 * (number of sheet plaquettes).
    assert np.isclose(S_pi, S_vortex + 2.0*L*L), (S_pi, S_vortex)
    ok += 1
print('1. alpha=pi boundary == vortex sheet (action equal up to the constant 2*L^2) on random configs: PASS')

# 2. evenness: global conjugation by j maps k -> -k and fixes the slice-0 data (all identity)
J = np.array([0., 0, 1, 0])
for trial in range(3):
    L, T, a = 3, 2, rng.uniform(0, np.pi)
    U = random_config(L, T, a); S1 = lattice(L, T, a, U=U)
    V = [np.array([qmul(qmul(J, u), qc(J)) if np.linalg.norm(u) > 0 else u for u in m.reshape(-1, 4)]).reshape(m.shape) for m in U]
    assert np.allclose(V[1][T, 0, 0, 0], qexp(-a/L, K[1:]))
    S2 = lattice(L, T, -a, U=V)
    assert np.isclose(S1, S2); ok += 1
print('2. Z(alpha) = Z(-alpha) (exact action identity on random configs): PASS')

# 3. second derivative of g(eps) = 1/2 Re tr(e^{eps a k} W e^{-eps b k} V) at 0
for trial in range(200):
    W, Vv = rq(), rq(); a, b = rng.normal(size=2)
    g = lambda e: qmul(qmul(qmul(qexp(e*a, K[1:]), W), qexp(-e*b, K[1:])), Vv)[0]
    h = 1e-4; num = (g(h) - 2*g(0) + g(-h))/h**2
    tp = qmul(W, Vv)[0]; sp = qmul(qmul(qmul(K, W), K), Vv)[0]
    assert np.isclose(num, -(a*a + b*b)*tp - 2*a*b*sp, atol=1e-5); ok += 1
print('3. second-variation formula  g\'\' = -(a^2+b^2) t_p - 2ab s_p  (200 random cases): PASS')

# 4. gauge average: E_g (1/2) Re tr(k gW k gV)-type term vanishes, i.e. E_g g^{-1} k g = 0 over Haar SU(2)
G = np.array([rq() for _ in range(200000)])
m = np.mean([qmul(qmul(qc(gg), K), gg) for gg in G[:20000]], axis=0)
assert np.linalg.norm(m) < 0.03, m
# and for fixed W, V: E_g s_p with W -> g W, V -> V g^{-1} averages to 0
W, Vv = rq(), rq()
vals = [qmul(qmul(qmul(K, qmul(gg, W)), K), qmul(Vv, qc(gg)))[0] for gg in G[:20000]]
assert abs(np.mean(vals)) < 0.02, np.mean(vals); ok += 1
print('4. gauge averaging kills s_p (Monte Carlo over Haar, |mean| < 0.02): PASS')

# 5. twisted gauge transformation Omega (g(x1) = exp(pi x1 k / L), wrap factor -1) applied at every site of every slice
#    is a symmetry of the full action and maps the untwisted slice C_0 to C_{-pi}  (used in Prop. E: 0 < Z(pi) <= Z(0))
for trial in range(3):
    L, T = 3, 2
    U = random_config(L, T, 0.0); S1 = lattice(L, T, 0.0, U=U)
    V = [u.copy() for u in U]
    gs = [qexp(np.pi*x1/L, K[1:]) for x1 in range(L)]
    for t in range(T + 1):
        for x in np.ndindex(L, L, L):
            g = gs[x[0]]
            for mu in range(4):
                if np.linalg.norm(U[mu][(t,) + x]) == 0: continue
                if mu == 0:
                    V[0][(t,) + x] = qmul(qmul(g, U[0][(t,) + x]), qc(g))
                else:
                    y = list(x); y[mu - 1] = (y[mu - 1] + 1) % L
                    gy = gs[y[0]]
                    if mu == 1 and x[0] == L - 1: gy = -gy          # twisted: g(L) = -g(0)
                    V[mu][(t,) + x] = qmul(qmul(g, U[mu][(t,) + x]), qc(gy))
    assert np.allclose(V[1][0], qexp(-np.pi/L, K[1:])) and np.allclose(V[1][T], qexp(-np.pi/L, K[1:]))
    assert np.isclose(lattice(L, T, 0.0, U=V), S1); ok += 1
print('5. twisted gauge transformation Omega is an exact symmetry and maps C_0 to C_{-pi}: PASS')

# 6. Prop T (torus): Tr(U_g T^P)/Tr(T^P) = E_{V~mu_P}[ T^P(V,gV)/T^P(V,V) ] = (1-r)/(1+r), r = Tr(P_- T^P)/Tr(P_+ T^P),
#    |Tr(U_g T^P)| <= Tr(T^P), for a positive transfer commuting with an involution U_g (finite toy, exact algebra)
for trial in range(50):
    n = 6; perm = np.array([1, 0, 3, 2, 5, 4])                     # involution g on 6 "configurations"
    Ug = np.eye(n)[perm]
    X = rng.random((n, n)); M = X @ X.T; M = (M + Ug @ M @ Ug.T)/2 + 0.1*np.eye(n)   # positive, U_g-invariant
    P = rng.integers(2, 7); TP = np.linalg.matrix_power(M, P)
    lhs = np.trace(Ug @ TP)/np.trace(TP)
    diag = np.array([TP[v, v] for v in range(n)]); mu = diag/diag.sum()
    avg = sum(mu[v]*TP[v, perm[v]]/TP[v, v] for v in range(n))
    Pp, Pm = (np.eye(n) + Ug)/2, (np.eye(n) - Ug)/2
    r = np.trace(Pm @ TP)/np.trace(Pp @ TP)
    assert np.isclose(lhs, avg) and np.isclose(lhs, (1 - r)/(1 + r)) and abs(lhs) <= 1 + 1e-12 and r >= -1e-12
    ok += 1
print('6. torus single-twist ratio = average normalized sector weight = (1-r)/(1+r) (50 toys): PASS')

# 7. paired twists: the diagonal holonomy shift is a symmetry at alpha = pi (center) but NOT at alpha = pi/2
def paired(L, T, a, U):
    V = [u.copy() for u in U]
    V[1][0] = qexp(a/L, K[1:]); V[1][T] = qexp(a/L, K[1:])
    return V
L, T = 3, 2
U = random_config(L, T, 0.0)
S00 = lattice(L, T, 0.0, U=paired(L, T, 0.0, U))
# at alpha = pi: map back with Omega (twisted gauge transformation, wrap factor -1) applied at all sites: action equal
Vpi = paired(L, T, np.pi, U)
W = [u.copy() for u in Vpi]
gs = [qexp(np.pi*x1/L, K[1:]) for x1 in range(L)]
for t in range(T + 1):
    for x in np.ndindex(L, L, L):
        g = gs[x[0]]
        for mu in range(4):
            if np.linalg.norm(Vpi[mu][(t,) + x]) == 0: continue
            if mu == 0:
                W[0][(t,) + x] = qmul(qmul(g, Vpi[0][(t,) + x]), qc(g))
            else:
                y = list(x); y[mu - 1] = (y[mu - 1] + 1) % L
                gy = gs[y[0]]
                if mu == 1 and x[0] == L - 1: gy = -gy
                W[mu][(t,) + x] = qmul(qmul(g, Vpi[mu][(t,) + x]), qc(gy))
assert np.allclose(W[1][0], [1., 0, 0, 0]) and np.allclose(W[1][T], [1., 0, 0, 0])
assert np.isclose(lattice(L, T, 0.0, U=W), lattice(L, T, np.pi, U=Vpi)); ok += 1
print('7. paired (diagonal) center twist alpha=pi is mapped back to alpha=0 by Omega with equal action: PASS')

# 8. C2 frozen second variation of one (1,nu) plaquette under U_1(x) -> e^{eps a} U_1(x), U_1(x+nu) -> e^{eps c} U_1(x+nu):
#    Re P(eps) = Re(e^{eps a} P e^{-eps d}), d = Ad(U_nu(x)) c;  d^2/deps^2 at 0 = Re(a^2 P - 2 a P d + P d^2)
def qexp_v(v):
    n = np.linalg.norm(v); return np.concatenate([[np.cos(n)], (np.sin(n)/n if n > 0 else 1.0)*v])
for _ in range(200):
    P = rq(); a = np.concatenate([[0.], rng.normal(size=3)]); d = np.concatenate([[0.], rng.normal(size=3)])
    h = 1e-4
    f = lambda e: qmul(qmul(qexp_v(e*a[1:]), P), qexp_v(-e*d[1:]))[0]
    fd = (f(h) + f(-h) - 2*f(0))/h**2
    ex = qmul(qmul(a, a), P)[0] - 2*qmul(qmul(a, P), d)[0] + qmul(P, qmul(d, d))[0]
    assert abs(fd - ex) < 1e-5*(1 + abs(ex)); ok += 1
print('8. frozen second variation of a substituted (1,nu) plaquette = Re(a^2 P - 2aPd + P d^2) (200 cases): PASS')

# 9. spectrum of that 6x6 form in (a, c) (R orthogonal drops out): {1-p0 (x2), -1-p0 (x2), -p0+|p0|, -p0-|p0|};
#    so every non-flat plaquette has a POSITIVE direction 1 - Re P > 0 (no pointwise ceiling over frames)
Ei = np.eye(4)[1:]
for _ in range(200):
    P = rq()
    B = np.array([[qmul(qmul(Ei[i], P), Ei[j])[0] for j in range(3)] for i in range(3)])
    M = np.block([[-P[0]*np.eye(3), -B], [-B.T, -P[0]*np.eye(3)]])
    pred = sorted([1 - P[0]]*2 + [-1 - P[0]]*2 + [-P[0] + abs(P[0]), -P[0] - abs(P[0])])
    assert np.allclose(np.sort(np.linalg.eigvalsh(M)), pred, atol=1e-10); ok += 1
print('9. per-plaquette frozen form spectrum {1-p0 (2), -1-p0 (2), -p0+-|p0|} (200 cases): PASS')

# 10. flat configuration, linear frame Y(x,t) = (t/T) k/L (= transported = covariant-harmonic frame on flat links):
#     frozen G'' = -beta * L^3 * T * (1/(L T))^2 = -beta L / T  (the classical twist curvature)
for (L, T, beta) in [(4, 3, 1.7), (6, 6, 2.4), (5, 8, 0.9)]:
    kk = np.array([0., 0., 1.])
    G = lambda e: beta*sum(L**3*qmul(qexp_v(e*(t/T)*kk/L), qexp_v(-e*((t + 1)/T)*kk/L))[0] for t in range(T))
    h = 1e-3; fd = (G(h) + G(-h) - 2*G(0))/h**2
    assert abs(fd - (-beta*L/T)) < 1e-5*beta*L; ok += 1
print('10. flat links: linear (= transported = harmonic) frame gives the classical curvature -beta L/T: PASS')

# 11. C4: 't Hooft duality bookkeeping on Z2^3 (sectors e, time-like twists k). Toy: random positive sector partition
#     functions Z_e and filtered sector correlators F_e >= 0 (normalized by the untwisted Z). Twisted ensembles:
#     Z_k/Z = sum_e (-1)^{e.k} Z_e/Z,  (Z_k/Z) F^(k) = sum_e (-1)^{e.k} F_e.  Check:
#     (a) W := sum_{e!=0} Z_e/Z_0 = eb/(1-eb),  eb = 2^-3 sum_{k!=0} (1 - Z_k/Z);
#     (b) 1 + eps = F/F_0 = 8 F / sum_k (Z_k/Z) F^(k)   (eps = flux part of the filtered reading over its e=0 part)
import itertools
E3 = list(itertools.product((0, 1), repeat=3))
for _ in range(200):
    Ze = {e: rng.random()*(1.0 if e == (0, 0, 0) else rng.random()) for e in E3}
    Fe = {e: rng.random() for e in E3}
    Z = sum(Ze.values()); Fu = sum(Fe.values())/Z
    sgn = lambda e, k: (-1)**(e[0]*k[0] + e[1]*k[1] + e[2]*k[2])
    Zk = {k: sum(sgn(e, k)*Ze[e] for e in E3)/Z for k in E3}
    ZkFk = {k: sum(sgn(e, k)*Fe[e] for e in E3)/Z for k in E3}
    W = sum(Ze[e] for e in E3 if e != (0, 0, 0))/Ze[(0, 0, 0)]
    eb = sum(1 - Zk[k] for k in E3 if k != (0, 0, 0))/8
    assert abs(W - eb/(1 - eb)) < 1e-10*(1 + W)
    F0 = Fe[(0, 0, 0)]/Z
    assert abs(Fu/F0 - 8*Fu/sum(ZkFk.values())) < 1e-10*(Fu/F0); ok += 2
print('11. C4 duality: W = eb/(1-eb) and 1+eps = 8F/sum_k (Z_k/Z)F^(k) (200 random toys): PASS')

# 12. C4 spectral bounds on a random finite ring (two sectors, positive transfer, hermitian source block-diagonal by sector):
#     F_e(u) = Z^-1 sum_{n,m} e^{-(P-u)E_n - u E_m}(2cosh w - 2)|O_nm|^2 >= 0; exact q = q0(1+eps(u+b))/(1+eps(u));
#     for 1 <= u1 <= u <= P/2:  F_e(u) Z e^{P E_e0} <= S_e(u1) e^{-(u-u1) DE_e},  S_e(u1) = sum_{n!=m} e^{-u1(a_n+a_m)}(2cosh w-2)|O_nm|^2;
#     F_0(u) Z e^{P E_00} >= w0 e^{-u D0}.  Also: the first draft's Z_0-normalized lower bound f_0 >= w0 e^{-u D0} FAILS (review toy).
for _ in range(100):
    P = int(rng.integers(8, 24)); n0, n1 = 6, 6
    E0 = np.sort(np.concatenate([[0.0], rng.random(n0 - 1)*3 + 0.2])); E1 = np.sort(rng.random(n1)*3 + 0.3)
    O0 = rng.normal(size=(n0, n0)); O0 = O0 + O0.T; O1 = rng.normal(size=(n1, n1)); O1 = O1 + O1.T
    def corr(Es, O, u): return sum(np.exp(-(P - u)*Es[i] - u*Es[j])*O[i, j]**2 for i in range(len(Es)) for j in range(len(Es)))
    Z = np.exp(-P*E0).sum() + np.exp(-P*E1).sum()
    C0 = lambda u: corr(E0, O0, u)/Z; C1 = lambda u: corr(E1, O1, u)/Z
    Fz = lambda u: C0(u - 1) + C0(u + 1) - 2*C0(u); F1 = lambda u: C1(u - 1) + C1(u + 1) - 2*C1(u)
    F = lambda u: Fz(u) + F1(u)
    a1 = E1 - E1[0]
    w0 = (2*np.cosh(E0[1] - E0[0]) - 2)*O0[0, 1]**2
    for u1 in (1, 2):
        S1 = sum(np.exp(-u1*(a1[i] + a1[j]))*(2*np.cosh(E1[i] - E1[j]) - 2)*O1[i, j]**2 for i in range(n1) for j in range(n1) if i != j)
        for u in range(u1, P//2 + 1):
            assert F1(u)*Z*np.exp(P*E1[0]) <= S1*np.exp(-(u - u1)*(E1[1] - E1[0]))*(1 + 1e-9); ok += 1
    for u in range(1, P//2 + 1):
        assert F1(u) >= 0 and Fz(u) > 0
        assert Fz(u)*Z*np.exp(P*E0[0]) >= w0*np.exp(-u*(E0[1] - E0[0]))*(1 - 1e-9)
        if u + 1 <= P - 1:
            q = F(u + 1)/F(u); q0 = Fz(u + 1)/Fz(u)
            assert abs(q - q0*(1 + F1(u + 1)/Fz(u + 1))/(1 + F1(u)/Fz(u))) < 1e-9*abs(q)
        ok += 1
# review counterexample to the first draft's f_0 >= w0 e^{-u D0} with f_0 = F_0 Z/Z_0: P = 8, E = {0, 0.2 x5}, O couples only 0<->1
P = 8; Ec = np.array([0.0] + [0.2]*5); Oc = np.zeros((6, 6)); Oc[0, 1] = Oc[1, 0] = 1.0
Zc = np.exp(-P*Ec).sum(); corrc = lambda u: sum(np.exp(-(P - u)*Ec[i] - u*Ec[j])*Oc[i, j]**2 for i in range(6) for j in range(6))
w0c = 2*np.cosh(0.2) - 2
fails = [u for u in range(1, 5) if (corrc(u - 1) + corrc(u + 1) - 2*corrc(u))/Zc < w0c*np.exp(-0.2*u)]
assert fails == [1, 2, 3, 4]; ok += 1
print('12. C4 spectral: F_e >= 0, exact q formula, corrected bounds with S_e(u1) and the e^{P E_00} normalization (100 rings); first-draft f_0 bound fails on the review toy: PASS')
# 13. Dot's remark on C4.3 (dot-ct-bo-audit branch): the thermal filtered pair exponent is a_n + a_m, so the bound needs
#     DE* = min(DE_vac, 2 g_e) (g_e = first excitation of the sector, any coupling), not DE_vac (first level coupled to the vacuum).
#     Toy: sector levels {0, 1, 2, 10}; A couples 0<->10 and 1<->2 only. The DE_vac = 10 bound fails; the DE* = min(10, 2) bound holds.
Et = np.array([0.0, 1.0, 2.0, 10.0]); Ot = np.zeros((4, 4)); Ot[0, 3] = Ot[3, 0] = 1.0; Ot[1, 2] = Ot[2, 1] = 1.0
for P in (12, 20, 30):
    ct = lambda u: sum(np.exp(-(P - u)*Et[i] - u*Et[j])*Ot[i, j]**2 for i in range(4) for j in range(4))
    Ft = lambda u: ct(u - 1) + ct(u + 1) - 2*ct(u)
    u1 = 1
    S1 = sum(np.exp(-u1*(Et[i] + Et[j]))*(2*np.cosh(Et[i] - Et[j]) - 2)*Ot[i, j]**2 for i in range(4) for j in range(4) if i != j)
    bad = [u for u in range(u1 + 1, P//2 + 1) if Ft(u) > S1*np.exp(-(u - u1)*10.0)*(1 + 1e-9)]
    good = all(Ft(u) <= S1*np.exp(-(u - u1)*min(10.0, 2*1.0))*(1 + 1e-9) for u in range(u1, P//2 + 1))
    assert bad and good; ok += 1
print("13. Dot's C4.3 remark: the vacuum-coupled DE bound fails on the toy, the corrected DE* = min(DE_vac, 2 g_e) bound holds: PASS")
print(f'ALL {ok} checks PASS')

#!/usr/bin/env python3
"""Checker for Fiber-Qn-Uniform-Decay-2026-12-16.md (tree-level Q_n, uniform decay reduction).

numpy + scipy only, self-contained, about 1 to a few minutes (16 tests). Prints PASS/FAIL per test.
Conventions: comb block spin with 1/16 path weights (#80, #158); Q_n(x) = min{W(u): C_n u = x} (#172);
symbols at coarse Bloch momentum k, fine aliases q_l = (k + 2 pi l)/L, L = 2^n.
"""
import itertools, time, sys
import numpy as np, scipy.linalg as scl

# ---------- comb block spin symbol beta(q) (4x4), analytic in q ----------
PL = list(itertools.combinations(range(4), 2)); E4 = np.eye(4, dtype=int)
def comb(Y, r):
    out = []; x = np.array(Y)
    for i in range(4):
        if r[i]: out.append((tuple(x), i)); x = x + E4[i]
    return out
BS = {m: {} for m in range(4)}
for m in range(4):
    Y = np.zeros(4, int)
    for r in itertools.product(range(2), repeat=4):
        x = Y + np.array(r); Y2 = Y + 2*E4[m]
        path = [(l, 1) for l in comb(Y, r)] + [((tuple(x), m), 1), ((tuple(x + E4[m]), m), 1)] + [(l, -1) for l in reversed(comb(Y2, r))]
        for (d, i), sg in path: BS[m][(d, i)] = BS[m].get((d, i), 0) + sg/16
TERMS = [(m, i, np.array(d), c) for m in range(4) for (d, i), c in BS[m].items()]
TD = np.array([t[2] for t in TERMS]); TC = np.array([t[3] for t in TERMS])
TM = np.array([t[0] for t in TERMS]); TI = np.array([t[1] for t in TERMS])
def beta(q):
    ph = np.exp(1j*q@TD.T)*TC; B = np.zeros(q.shape[:-1] + (4, 4), complex)
    for t in range(len(TERMS)): B[..., TM[t], TI[t]] += ph[..., t]
    return B
def Cop(q):   # curl symbol, 6x4
    g = np.exp(1j*q) - 1; C = np.zeros(q.shape[:-1] + (6, 4), complex)
    for r, (m, n) in enumerate(PL): C[..., r, m] = -g[..., n]; C[..., r, n] = g[..., m]
    return C
def Wc(z):    # Wilson symbol continued: conj(C(conj z))^T C(z)
    return np.einsum('...ri,...rj->...ij', np.conj(Cop(np.conj(z))), Cop(z))

# ---------- one-step exact recursion (Lemma GF with n = 1 + Lemma SH), any complex momenta ----------
LS = np.array(list(itertools.product(range(2), repeat=4)))
def Qrec(Z, n, a=1.0, b=1.0, CH=1024):
    if n == 0: return Wc(Z)
    sh0 = Z.shape[:-1]; Zf = Z.reshape(-1, 4)
    if len(Zf) > CH:
        return np.concatenate([Qrec(Zf[i:i+CH], n, a, b, CH) for i in range(0, len(Zf), CH)]).reshape(sh0 + (4, 4))
    Z = Zf; sh = Z.shape[:-1]; q = (Z[..., None, :] + 2*np.pi*LS)/2
    Qf = Qrec(q, n - 1, a, b)
    H = np.zeros(sh + (16, 4, 16, 4), complex)
    for l in range(16): H[..., l, :, l, :] = Qf[..., l, :, :]
    g = np.exp(1j*q) - 1; gb = np.exp(-1j*q) - 1
    H += b*np.einsum('...li,lm,...mj->...limj', g, np.eye(16) - 1/16, gb)
    Bz = beta(q); Bs = np.conj(beta(np.conj(q)))
    H += (a/16)*np.einsum('...lki,...mkj->...limj', Bs, Bz)
    Hm = H.reshape(sh + (64, 64))
    Cz = np.moveaxis(Bz, -3, -2).reshape(sh + (4, 64))
    Cs = np.conj(np.moveaxis(np.conj(Bs), -3, -2).reshape(sh + (4, 64)))
    Y = Cz@np.linalg.solve(Hm, np.swapaxes(Cs, -1, -2))
    return (16*(np.linalg.inv(Y) - (a/16)*np.eye(4))).reshape(sh0 + (4, 4))

# ---------- full hierarchical fiber operator H_n(z) = W + G_n + a' C_n^# C_n (Lemma GF, all levels) ----------
class Side:
    def __init__(s, k, n):
        L = 2**n; s.ls = np.array(list(itertools.product(range(L), repeat=4))); s.q = (k + 2*np.pi*s.ls)/L
        s.C = Cop(s.q); s.T = []; Cj = np.broadcast_to(np.eye(4, dtype=complex), (len(s.q), 4, 4)).copy()
        for j in range(n + 1):
            P = 2**(n - j); mid = np.ravel_multi_index((s.ls % P).T, (P,)*4)
            if j < n:
                p = (k + 2*np.pi*np.array(list(itertools.product(range(P), repeat=4))))/P
                s.T.append(np.einsum('li,lij->lj', (np.exp(-1j*p) - 1)[mid], Cj)/16**j)
            else: s.Cn = Cj.copy()
            Cj = beta((2**j)*s.q)@Cj
def levels(R, n):
    out = []
    for j in range(n):
        P = 2**(n - j); mid = np.ravel_multi_index((R.ls % P).T, (P,)*4)
        P2 = max(P//2, 1); m2 = np.array(list(itertools.product(range(P), repeat=4))) % P2
        out.append((j, mid, P**4, np.ravel_multi_index(m2.T, (P2,)*4), P2**4))
    return out
class Hz:
    """e^w H_n e^-w at Bloch momentum k + i nu e (nu in coarse units); level weight b theta^(n-1-j)"""
    def __init__(s, k, n, nu=0.0, a=1.0, b=1.0, theta=0.5, e=(1, 0, 0, 0)):
        z = k + 1j*nu*np.array(e, float); R = Side(z, n); Lf = Side(np.conj(z), n)
        s.n, s.a, s.L, s.NA = n, a, 2**n, len(R.q)
        s.W = np.einsum('lri,lrj->lij', np.conj(Lf.C), R.C); s.lev = levels(R, n)
        s.TR = R.T; s.TL = [np.conj(t) for t in Lf.T]; s.w = [b*theta**(n - 1 - j) for j in range(n)]
        s.CnR = R.Cn; s.CnL = np.conj(Lf.Cn)
    def mv(s, v):
        U = v.reshape(s.NA, 4); out = np.einsum('lij,lj->li', s.W, U)
        for (j, mid, NM, cid, NC) in s.lev:
            zz = np.zeros(NM, complex); np.add.at(zz, mid, np.einsum('li,li->l', s.TR[j], U))
            zc = np.zeros(NC, complex); np.add.at(zc, cid, zz)
            out += s.w[j]*s.TL[j]*(16**j*zz - 16**(j - 1)*zc[cid])[mid][:, None]
        y = np.einsum('lij,lj->i', s.CnR, U); out += s.a/s.L**4*np.einsum('lji,j->li', s.CnL, y)
        return out.reshape(-1)
    def dense(s):
        I = np.eye(4*s.NA, dtype=complex); return np.array([s.mv(c) for c in I]).T
    def Crow(s): return s.CnR.transpose(1, 0, 2).reshape(4, -1)
    def Csharp(s): return s.CnL.transpose(0, 2, 1).reshape(-1, 4)
def Q_full(k, n, a=1.0, b=1.0, theta=0.5, nu=0.0):
    H = Hz(k, n, nu, a, b, theta); M = H.dense(); Y = H.Crow()@np.linalg.solve(M, H.Csharp())
    return a*(np.linalg.inv((a/H.L**4)*Y) - np.eye(4))
class Delta:
    """stacked square-root pieces: Delta^* Delta = sum_p (D_p(z) - D_p(k))^* (D_p(z) - D_p(k))"""
    def __init__(s, k, n, nu, a=1.0, b=1.0, theta=0.5, e=(1, 0, 0, 0)):
        z = k + 1j*nu*np.array(e, float); R = Side(z, n); K0 = Side(k.astype(complex), n)
        s.L = 2**n; s.NA = len(R.q); s.dC = R.C - K0.C; s.dCn = (R.Cn - K0.Cn)*np.sqrt(a/s.L**4)
        s.lev = levels(R, n); s.dT = [(R.T[j] - K0.T[j])*np.sqrt(b*theta**(n - 1 - j)*16**j) for j in range(n)]
    def mv(s, v):
        U = v.reshape(s.NA, 4); x = np.einsum('lri,li->lr', s.dC, U); out = np.einsum('lri,lr->li', np.conj(s.dC), x)
        for (j, mid, NM, cid, NC) in s.lev:
            zz = np.zeros(NM, complex); np.add.at(zz, mid, np.einsum('li,li->l', s.dT[j], U))
            zc = np.zeros(NC, complex); np.add.at(zc, cid, zz)
            out += np.conj(s.dT[j])*(zz - zc[cid]/16)[mid][:, None]
        y = np.einsum('lij,lj->i', s.dCn, U); out += np.einsum('lji,j->li', np.conj(s.dCn), y)
        return out.reshape(-1)
    def dense(s):
        I = np.eye(4*s.NA, dtype=complex); return np.array([s.mv(c) for c in I]).T

ok_all = True
def report(name, ok, info=''):
    global ok_all; ok_all &= bool(ok); print(('PASS' if ok else 'FAIL'), name, info, flush=True)
t0 = time.time(); rng = np.random.default_rng(7)
KS = [t*np.array(d, float) + 1e-4*np.array([1, 2, 3, 4]) for d in ([1, 0, 0, 0], [1, 1, 1, 1]) for t in (0.05, 1.5, 3.0)]

# 1. pure gauge: block spin of d(phi) is d of the restriction (beta(q) g(q) = g(2q)), also at complex q
q = rng.normal(size=(20, 4)) + 1j*rng.normal(size=(20, 4))*0.3
err = np.abs(np.einsum('...ij,...j->...i', beta(q), np.exp(1j*q) - 1) - (np.exp(2j*q) - 1)).max()
report('1 pure gauge commutes with block spin (complex q)', err < 1e-13, f'err {err:.1e}')

# 2. Lemma GF + SH: Q_n from the full hierarchical Schur is independent of a, b, theta and equals the one-step recursion
k = np.array([0.7, 0.3, -0.2, 0.1]); worst = 0
for n in (1, 2):
    ref = Qrec(k, n)
    for (a, b, th) in ((1, 1, 0.5), (4, 0.3, 1.0), (0.25, 5, 0.25)):
        worst = max(worst, np.abs(Q_full(k, n, a, b, th) - ref).max()/np.abs(ref).max())
report('2 Q_n independent of a, b, theta; full Schur = recursion (n=1,2)', worst < 1e-10, f'rel err {worst:.1e}')

# 3. corner value Q_1 = 4 W (#172) and W top = 16
kc = np.array([np.pi - 1e-3]*4); r = np.linalg.eigvalsh(Qrec(kc, 1))[-1]/np.linalg.eigvalsh(Wc(kc))[-1]
report('3 Q_1/W at the corner = 4 (#172)', abs(r - 4) < 1e-5, f'{r:.8f}')

# 4. continuation consistency: full operator at k + i nu reproduces the recursion's Q_n(k + i nu)
z = k + 1j*0.4*np.array([1, 0, 0, 0]); worst = 0
for n in (1, 2):
    worst = max(worst, np.abs(Q_full(k, n, nu=0.4) - Qrec(z, n)).max()/np.abs(Qrec(z, n)).max())
report('4 complex-momentum continuation: full = recursion (n=1,2, nu=0.4)', worst < 1e-9, f'rel err {worst:.1e}')

# 5. floor (P) at real momenta, L^2 lambda_min(H_n), a = b = 1, theta = 0.5
fl = {}
for n in (1, 2):
    fl[n] = min(4**n*np.linalg.eigvalsh(Hz(kk, n, a=1.0, b=1.0).dense())[0] for kk in KS + [0.35*np.array([1., 0, 0, 0]) + 1e-4*np.array([1, 2, 3, 4])])
report('5 floor L^2 lambda_min(H_n) at n=1,2 (sample; full table in note)', fl[1] > 0.9 and fl[2] > 0.85, f'{fl[1]:.4f} {fl[2]:.4f}')

# 6. Lemma P on samples: ||K|| <= 2 rho + rho^2 and ||a'(Y(z)-Y(k))|| <= eta, a = 16, nu = 0.05; rho/nu table
a = 16.0; nu = 0.05; ok6 = True; rr = {}
for n in (1, 2):
    rmax = 0
    for kk in KS:
        H0 = Hz(kk, n, 0.0, a); Hzz = Hz(kk, n, nu, a); M = H0.dense(); Mz = Hzz.dense()
        w, V = np.linalg.eigh(M); Si = V@np.diag(w**-0.5)@V.conj().T
        Dl = Delta(kk, n, nu, a); Dm = Delta(kk, n, -nu, a)
        rho = np.sqrt(max(scl.eigh(Dl.dense(), M, eigvals_only=True)[-1], scl.eigh(Dm.dense(), M, eigvals_only=True)[-1]))
        K = Si@(Mz - M)@Si; dK = np.linalg.norm(K, 2)
        ap = a/H0.L**4; Y0 = H0.Crow()@np.linalg.solve(M, H0.Csharp()); Yz = Hzz.Crow()@np.linalg.solve(Mz, Hzz.Csharp())
        dY = np.linalg.norm(ap*(Yz - Y0), 2); eta = (4*rho + 2*rho**2)/(1 - 2*rho - rho**2)
        ok6 &= dK <= 2*rho + rho**2 + 1e-12 and dY <= eta + 1e-12; rmax = max(rmax, rho/nu)
    rr[n] = rmax
report('6 Lemma P bounds hold on samples (n=1,2, a=16, nu=0.05)', ok6, f'rho/nu = {rr[1]:.3f}, {rr[2]:.3f}')

# 7. strip: sup over samples of ||Q_n(k + i nu e1)||, n = 1..3
ks = np.array([v for v in ([0.05, 0, 0, 0], [0.7, 0.3, -0.2, 0.1], [1.5, 0, 0, 0], [3.0, 0, 0, 0], [1.5, 1.5, 1.5, 1.5],
               [3.1, 3.1, 3.1, 3.1], [2, -1, 0.5, 0.3], [3.1, 3.1, 0, 0])], float) + 1e-4*np.array([1, 2, 3, 4])
rows = []
for n in (1, 2, 3):
    Zs = np.concatenate([ks + 1j*v*np.array([1., 0, 0, 0]) for v in (0.0, 0.5, 1.0)])
    rows.append(np.linalg.norm(Qrec(Zs, n), 2, axis=(-2, -1)).reshape(3, -1).max(1))
rows = np.array(rows); rat = rows[:, 2]/rows[:, 0]
report('7 strip norms bounded, ratio at nu=1 settling (n=1..3)', np.all(np.diff(rat) > 0) and rat[-1] < 2.5 and np.diff(rat)[-1] < np.diff(rat)[0],
       'nu=0/0.5/1: ' + '; '.join(f'n{n+1} {r[0]:.1f}/{r[1]:.1f}/{r[2]:.1f}' for n, r in enumerate(rows)))

# 8. Theorem U arithmetic: rate nu0 from Lemma P with rho <= B nu, margin a/(a+T)
def nu0(a, B, T):
    m = a/(a + T); lo, hi = 0.0, 1.0
    for _ in range(200):
        v = (lo + hi)/2; r = B*v; d = 2*r + r*r
        good = d < 1 and (4*r + 2*r*r)/(1 - d) <= m/2
        lo, hi = (v, hi) if good else (lo, v)
    return lo, a*(2/m + 1)
v1, M1 = nu0(16.0, 2.7, 3600.0); v2, M2 = nu0(16.0, 2.7, 200.0)
report('8 Theorem U numbers (B = 2.7, a = 16)', 1e-4 < v1 < 1e-3 and v2 > 1e-3,
       f'T=3600 (proved, #173): nu0 {v1:.2e}, sup|Q(z)| <= {M1:.0f};  T=200 (checked): nu0 {v2:.2e}, <= {M2:.0f}')

# 9. tuning (Section 5b): rho/nu at a = 256, b = 32 (dense, n = 1, 2; worst points), and the Theorem U rate it would give
t9 = []
for n, kk in ((1, [0.01, 0, 0, 0]), (1, [3., 3, 3, 3]), (2, [3., 3, 3, 3])):
    k = np.array(kk); M = Hz(k, n, 0.0, 256.0, 32.0).dense(); M = (M + M.conj().T)/2; r = 0
    for sg in (1, -1):
        D = Delta(k, n, sg*0.05, 256.0, 32.0).dense(); D = (D + D.conj().T)/2
        r = max(r, np.sqrt(scl.eigh(D, M, eigvals_only=True)[-1])/0.05)
    t9.append(r)
v9, M9 = nu0(256.0, 5.6, 3600.0)
report('9 tuned a = 256, b = 32: rho/nu matches Section 5b; rate if B <= 5.6', abs(t9[0] - 3.899) < 0.01 and abs(t9[1] - 3.419) < 0.01 and abs(t9[2] - 4.013) < 0.01 and v9 > 1.4e-3,
       f'rho/nu {t9[0]:.3f} (n1, small k), {t9[1]:.3f} (n1 corner), {t9[2]:.3f} (n2 corner); nu0 {v9:.2e}, sup|Q(z)| <= {M9:.0f}')

# 10. Lemma S: orthogonal split u = d chi (chi = 0 on the coarsest lattice) + v (all level residuals zero); n = 1, 2, k = (0.01,0,0,0)
def levres(Hh, U):
    out = []
    for (j, mid, NM, cid, NC) in Hh.lev:
        zz = np.zeros(NM, complex); np.add.at(zz, mid, np.einsum('li,li->l', Hh.TR[j], U))
        zc = np.zeros(NC, complex); np.add.at(zc, cid, zz); out.append(zz - zc[cid]/16)
    return np.concatenate(out)
def sec_ratio(D, M, B):
    Mg = B.conj().T@M@B; Dg = B.conj().T@D@B
    return np.sqrt(max(scl.eigh((Dg + Dg.conj().T)/2, (Mg + Mg.conj().T)/2, eigvals_only=True)[-1], 0))
ok10 = True; info10 = []
for n in (1, 2):
    k = np.array([0.01, 0, 0, 0]); Hh = Hz(k, n, 0.0, 16.0, 1.0); M = Hh.dense(); M = (M + M.conj().T)/2; NA = Hh.NA
    g = np.exp(1j*Side(k.astype(complex), n).q) - 1; P = np.zeros((4*NA, NA), complex)
    for l in range(NA): P[4*l:4*l + 4, l] = g[l]
    Bg = P@scl.null_space(np.ones((1, NA)))
    Bt = scl.null_space(np.array([levres(Hh, e.reshape(NA, 4)) for e in np.eye(4*NA)]).T)
    ok10 &= Bg.shape[1] + Bt.shape[1] == 4*NA and np.linalg.norm(Bg.conj().T@M@Bt) < 1e-9*np.linalg.norm(M)
    r = np.zeros(3)
    for sg in (1, -1):
        D = Delta(k, n, sg*0.05, 16.0, 1.0).dense(); D = (D + D.conj().T)/2
        r = np.maximum(r, [sec_ratio(D, M, np.eye(4*NA)), sec_ratio(D, M, Bg), sec_ratio(D, M, Bt)])
    r /= 0.05; ok10 &= r[0] <= np.hypot(r[1], r[2]) + 1e-9; info10.append(f'n{n}: rho {r[0]:.3f}, g {r[1]:.3f}, t {r[2]:.3f}')
report('10 Lemma S: sectors span, H-orthogonal, rho <= sqrt(g^2 + t^2)', ok10, '; '.join(info10))

# 11. Section 5d: gauge-sector coarse piece is a rank-4 scalar comb sum (Lemma A); hierarchical Poincare (Lemma PH)
LS2 = np.array(list(itertools.product(range(2), repeat=4)))
def lap2(p):   # unit-step Laplacian on Z^4 in the 2-periodic Bloch basis (16 sublattice types, type 0 = even)
    M = np.zeros((16, 16), complex)
    for a_, ra in enumerate(LS2):
        M[a_, a_] += 8
        for mu in range(4):
            for s in (1, -1):
                rb = ra.copy(); rb[mu] += s; ph = np.exp(1j*p[mu]*(1 if (ra[mu] == 1 and s == 1) else (-1 if (ra[mu] == 0 and s == -1) else 0))); rb[mu] %= 2
                M[a_, int(np.ravel_multi_index(rb, (2,)*4))] -= ph
    return M
od = np.arange(1, 16); c0 = np.linalg.eigvalsh(lap2(np.zeros(4))[np.ix_(od, od)])[0]
ok11 = True; ext = 0; cmin = 9.0
for p in np.vstack([np.zeros((1, 4)), rng.uniform(-np.pi, np.pi, (200, 4))]):
    Mp = lap2(p); D = Mp[np.ix_(od, od)]; cmin = min(cmin, np.linalg.eigvalsh(D)[0])
    o = -np.linalg.solve(D, Mp[od, 0]); ext = max(ext, 1 + np.vdot(o, o).real)   # harmonic extension of one even value
ok11 &= cmin >= c0 - 1e-12 and ext <= 16 + 1e-9
def Pstar(n, b, th): return 16**(n - 1)/(b*c0**2)*16*th/(16*th - 1)
worstP = 0; idmax = 0; rkmax = 0
for n in (1, 2):
    for k in (np.array([0.01, 0, 0, 0]), np.array([3.0, 3, 3, 3]), rng.uniform(-np.pi, np.pi, 4)):
        for th in (0.5, 1.0):
            Hh = Hz(k, n, 0.0, 16.0, 1.0, th); NA = Hh.NA; K0 = Side(k.astype(complex), n); g = np.exp(1j*K0.q) - 1
            P = np.zeros((4*NA, NA), complex)
            for l in range(NA): P[4*l:4*l + 4, l] = g[l]
            Z = scl.null_space(np.ones((1, NA))); B = P@Z
            Mg = B.conj().T@np.array([Hh.mv(B[:, c]) for c in range(B.shape[1])]).T; Mg = (Mg + Mg.conj().T)/2
            worstP = max(worstP, (1/np.linalg.eigvalsh(Mg)[0])/Pstar(n, 1.0, th))
            if th == 1.0:
                for sg in (1, -1):
                    z = k + 1j*sg*0.05*np.array([1, 0, 0, 0.]); R = Side(z, n); gz = np.exp(1j*R.q) - 1
                    Dd = Delta(k, n, sg*0.05, 16.0, 1.0, th); Dd.dC = 0*Dd.dC; Dd.dT = [0*t for t in Dd.dT]   # coarse piece only
                    DB = np.array([Dd.mv(B[:, c]) for c in range(B.shape[1])]).T; Dg = B.conj().T@DB; Dg = (Dg + Dg.conj().T)/2
                    dense = scl.eigh(Dg, Mg, eigvals_only=True)[-1]
                    A = np.sqrt(16.0/2**(4*n))*np.array([np.einsum('lj,lj->l', R.Cn[:, i, :], g - gz) for i in range(4)])@Z
                    rank4 = np.linalg.eigvalsh(A@np.linalg.solve(Mg, A.conj().T))[-1]
                    rkmax = max(rkmax, abs(rank4 - dense)/dense)
                    chi = Z@rng.normal(size=Z.shape[1])
                    lhs = np.einsum('lij,lj->i', R.Cn - K0.Cn, g*chi[:, None]); rhs = np.einsum('lij,lj->i', R.Cn, (g - gz)*chi[:, None])
                    idmax = max(idmax, np.abs(lhs - rhs).max()/np.abs(lhs).max())
ok11 &= worstP <= 1 and idmax < 1e-10 and rkmax < 1e-8
report('11 Lemma A (rank-4 gauge coarse piece) and Lemma PH (hierarchical Poincare)', ok11,
       f'c0 {c0:.4f} (min over p {cmin:.4f}), extension <= {ext:.3f}; P_n/P* <= {worstP:.3f}; identity err {idmax:.1e}, rank-4 vs dense {rkmax:.1e}')

# 12. Section 5e (Lemma T): depth-1 term of the n = 2 gauge coarse piece equals the one-step transfer of n = 1 depth-0 blocks; c_1 on a grid
def gauge_basis(Hh, k, n, keep=None):
    NA = Hh.NA; g = np.exp(1j*Side(k.astype(complex), n).q) - 1; P = np.zeros((4*NA, NA), complex)
    for l in range(NA): P[4*l:4*l + 4, l] = g[l]
    rows = [np.ones((1, NA))]
    if keep is not None:   # chi has nonzero level data only at level keep
        for i, (j, mid, NM, cid, NC) in enumerate(Hh.lev):
            if i == keep: continue
            Rr = []
            for c in range(NA):
                U = P[:, c].reshape(NA, 4); zz = np.zeros(NM, complex); np.add.at(zz, mid, np.einsum('li,li->l', Hh.TR[j], U))
                zc = np.zeros(NC, complex); np.add.at(zc, cid, zz); Rr.append(zz - zc[cid]/16)
            rows.append(np.array(Rr).T)
    Z = scl.null_space(np.vstack(rows)); B = P@Z
    Mg = B.conj().T@np.array([Hh.mv(B[:, c]) for c in range(B.shape[1])]).T; return g, Z, (Mg + Mg.conj().T)/2
def coarse_var(k, n, nu_, sg, g, Z, Mg):
    z = k + 1j*sg*nu_*np.array([1, 0, 0, 0.]); R = Side(z, n); gz = np.exp(1j*R.q) - 1
    A = np.sqrt(16.0/2**(4*n))*np.array([np.einsum('lj,lj->l', R.Cn[:, i, :], g - gz) for i in range(4)])@Z
    return A@np.linalg.solve(Mg, A.conj().T)
nu12 = 0.05; err12 = 0; info12 = []
for k in (np.array([0.01, 0, 0, 0]), np.array([3.0, 3, 3, 3])):
    Hh = Hz(k, 2, 0.0, 16.0, 1.0, 1.0); g, Z, Mg = gauge_basis(Hh, k, 2, keep=0)   # level 0 = depth 1
    for sg in (1, -1):
        dense = np.linalg.eigvalsh(coarse_var(k, 2, nu12, sg, g, Z, Mg))[-1]/nu12**2
        S = np.zeros((4, 4), complex)
        for m in LS2:
            p = (k + 2*np.pi*m)/2; H1 = Hz(p, 1, 0.0, 16.0, 1.0, 1.0); g1, Z1, M1 = gauge_basis(H1, p, 1)
            Bp = beta((p + 1j*sg*nu12/2*np.array([1, 0, 0, 0.]))[None, :])[0]
            S += Bp@coarse_var(p, 1, nu12/2, sg, g1, Z1, M1)@Bp.conj().T
        tr = np.linalg.eigvalsh(S)[-1]/16/nu12**2; err12 = max(err12, abs(tr - dense)/dense); info12.append(f'{dense:.4f}')
c1 = 0; MM = LS2
for kk in itertools.product(np.linspace(0, np.pi, 5), repeat=4):
    for sg in (1, -1):
        q = (np.array(kk)[None, :] + 1j*sg*nu12*np.array([1, 0, 0, 0.]) + 2*np.pi*MM)/2
        c1 = max(c1, (np.linalg.norm(beta(q), ord=2, axis=(1, 2))**2).sum()/64)
s0 = (np.linalg.norm(beta((2*np.pi*MM)/2 + 0.0j), ord=2, axis=(1, 2))**2).sum()/64
report('12 Lemma T: depth-1 term = one-step transfer of depth-0 blocks; c_1 grid sup, k = 0 value 1/16', err12 < 1e-8 and abs(s0 - 1/16) < 1e-12 and 1.9 < c1 < 2.0,
       f'n2 depth-1 terms {", ".join(info12)}, transfer rel err {err12:.1e}; c_1 (5^4 grid) {c1:.3f}, k = 0 sum {s0:.4f}')


# 13. Section 5f: depth-0 term R0 by a comb-symbol formula; two-level contraction of the symbol recursion (R0 bounded for every size)
ent13 = []
for a_, ra in enumerate(LS2):
    for mu in range(4):
        for s_ in (1, -1):
            rb = ra.copy(); rb[mu] += s_; e_ = (1 if (ra[mu] == 1 and s_ == 1) else (-1 if (ra[mu] == 0 and s_ == -1) else 0)); rb[mu] %= 2
            ent13.append((a_, int(np.ravel_multi_index(rb, (2,)*4)), mu, e_))
def hext(qp):   # harmonic-extension symbol: fine Fourier amplitude per unit coarse amplitude, qp (N,4) fine momenta
    P = np.mod(2*qp + np.pi, 2*np.pi) - np.pi; N = len(P); M = np.zeros((N, 16, 16), complex); M[:, np.arange(16), np.arange(16)] = 8
    for (a_, b_, mu, e_) in ent13: M[:, a_, b_] -= np.exp(1j*P[:, mu]*e_)
    ph = np.concatenate([np.ones((N, 1)), -np.linalg.solve(M[:, 1:, 1:], M[:, 1:, 0][..., None])[..., 0]], axis=1)
    return (ph*np.exp(-1j*qp@LS2.T)).sum(1)/16
def prodbeta(q, d):
    B = np.broadcast_to(np.eye(4, dtype=complex), (len(q), 4, 4)).copy()
    for i in range(d): B = beta((2**i)*q)@B
    return B
def r0_symbol(k, m, sg, Mg1, s_=0.05):
    Lg = np.array(list(itertools.product(range(2**m), repeat=4))); q = (k[None, :] + 2*np.pi*Lg)/2**m
    qz = (k[None, :] + 1j*sg*s_*np.array([1, 0, 0, 0.]) + 2*np.pi*Lg)/2**m; amp = np.ones(len(q), complex)
    for i in range(m - 1): amp *= hext((2**i)*q)
    v = np.einsum('lij,lj->li', prodbeta(qz, m), np.exp(1j*q) - np.exp(1j*qz))*amp[:, None]; tix = np.ravel_multi_index((Lg % 2).T, (2,)*4)
    A = np.array([v[tix == t].sum(0) for t in range(16)]).T@scl.null_space(np.ones((1, 16)))*np.sqrt(16.0/2**(4*m))
    return np.linalg.eigvalsh(A@np.linalg.solve(Mg1/16**(m - 1), A.conj().T))[-1]/s_**2
def sP(P): return np.sqrt((np.sin(P/2)**2).sum(-1))
k13 = np.array([0.01, 0, 0, 0]); ok13 = True
def mg_top(k, m):   # exact energy matrix of top-level-only gauge fields (15 x 15) from the full operator
    Lg = np.array(list(itertools.product(range(2**m), repeat=4))); q = (k[None, :] + 2*np.pi*Lg)/2**m; amp = np.ones(len(q), complex)
    for i in range(m - 1): amp *= hext((2**i)*q)
    Hh = Hz(k, m, 0.0, 16.0, 1.0, 1.0); NA = Hh.NA; K0 = Side(k.astype(complex), m)
    assert np.allclose(K0.q.real, q)
    E = np.zeros((NA, 16), complex); E[np.arange(NA), np.ravel_multi_index((Lg % 2).T, (2,)*4)] = amp
    g = np.exp(1j*K0.q) - 1; P = np.zeros((4*NA, NA), complex)
    for l in range(NA): P[4*l:4*l + 4, l] = g[l]
    B = P@E@scl.null_space(np.ones((1, 16))); M = B.conj().T@np.array([Hh.mv(B[:, c]) for c in range(15)]).T; return (M + M.conj().T)/2
Mg1 = mg_top(k13, 1); Mg2 = mg_top(k13, 2); sc13 = np.abs(Mg2 - Mg1/16).max()/np.abs(Mg2).max()
Hh = Hz(k13, 2, 0.0, 16.0, 1.0, 1.0); g, Z, Mg = gauge_basis(Hh, k13, 2, keep=1)   # dense depth-0 term, n = 2
dense13 = max(np.linalg.eigvalsh(coarse_var(k13, 2, 0.05, sg, g, Z, Mg))[-1] for sg in (1, -1))/0.05**2
sym13 = [max(r0_symbol(k13, m, sg, Mg1) for sg in (1, -1)) for m in (1, 2, 3, 4)]
ok13 &= sc13 < 1e-12 and abs(sym13[1] - dense13) < 1e-9*dense13 and max(sym13) - min(sym13) < 0.01
# two-level contraction in the norm max(|a|, kappa sup|f_perp|/s(P)), kappa = 0.8
Lg2 = np.array(list(itertools.product(range(4), repeat=4))); kap = 0.8
Ps13 = np.vstack([np.array(list(itertools.product(np.linspace(-np.pi, np.pi, 5), repeat=4))), rng.uniform(-np.pi, np.pi, (200, 4)),
                  0.02*rng.normal(size=(20, 4)), 0.3*rng.normal(size=(20, 4))]); Ps13 = Ps13[sP(Ps13) > 1e-9]
T1 = T2 = A11 = S1 = 0
for P in Ps13:
    for d in (1, 2):
        Lg = LS2 if d == 1 else Lg2; q = (P[None, :] + 2*np.pi*Lg)/2**d; amp = np.ones(len(q), complex)
        for i in range(d): amp *= hext((2**i)*q)
        C = prodbeta(q.astype(complex), d); w = np.abs(amp)/2**d
        b11 = np.abs(C[:, 0, 0]); b1p = np.linalg.norm(C[:, 0, 1:], axis=1); bp1 = np.linalg.norm(C[:, 1:, 0], axis=1); bpp = np.linalg.norm(C[:, 1:, 1:], ord=2, axis=(1, 2))
        if d == 1: A11 = max(A11, (w*b11).sum()); S1 = max(S1, (w*bp1).sum()/sP(P))
        else: T1 = max(T1, (w*(b11 + b1p*sP(q)/kap)).sum()); T2 = max(T2, (w*(bp1*kap + bpp*sP(q))).sum()/sP(P))
ok13 &= A11 <= 1 + 1e-12 and kap*S1 <= 1 and T1 <= 1 + 1e-12 and T2 < 1
report('13 R0 symbol formula = dense, flat in size; two-level symbol recursion contracts (kappa = 0.8)', ok13,
       f'Mg scaling err {sc13:.1e}; R0 sizes 1..4: {", ".join(f"{x:.4f}" for x in sym13)} (dense size 2 {dense13:.4f}); one level a11 {A11:.4f}, source {S1:.3f}; two levels T1 {T1:.6f}, T2 {T2:.4f}')

# ---------- 14: divergence-free coarse piece: level split (Lemma DF) and transverse-slice log growth (Sec 5g) ----------
a14, nu14, b14 = 16.0, 0.05, 1.0
def pb14(q, lo, hi):
    B = np.broadcast_to(np.eye(4, dtype=complex), (len(q), 4, 4)).copy()
    for i in range(lo, hi): B = beta((2**i)*q)@B
    return B
def tel14(k, n, sg):
    K0 = Side(k.astype(complex), n); R = Side(k + 1j*sg*nu14*np.array([1, 0, 0, 0.]), n); s = np.sqrt(a14/2**(4*n))
    Ts = [pb14(R.q, i + 1, n)@(beta((2**i)*R.q) - beta((2**i)*K0.q))@pb14(K0.q, 0, i)*s for i in range(n)]
    return Ts, (R.Cn - K0.Cn)*s
def DT14(k, n, sg):   # Woodbury alias sum on plain transverse fields, energy W + a'|C t|^2
    H = Hz(k, n, 0.0, a14, b14, 1.0); K0 = Side(k.astype(complex), n); Ts, dC = tel14(k, n, sg); Cs = K0.Cn*np.sqrt(a14/2**(4*n))
    g = np.exp(1j*K0.q.real) - 1; gn = g/np.linalg.norm(g, axis=1)[:, None]; P = np.eye(4)[None] - np.einsum('li,lj->lij', gn, np.conj(gn))
    W = (H.W + np.conj(H.W.transpose(0, 2, 1)))/2; Wp = np.linalg.pinv(P@W@P, hermitian=True, rcond=1e-12)
    S = lambda X, Y: np.einsum('lij,ljk,lmk->im', X, Wp, np.conj(Y))
    G = S(dC, dC) - S(dC, Cs)@np.linalg.solve(np.eye(4) + S(Cs, Cs), S(Cs, dC)); return np.linalg.eigvalsh((G + G.conj().T)/2)[-1]/nu14**2
k14c = np.array([3., 3, 3, 3]); k14z = np.array([0.01, 0, 0, 0])
Ts, dC = tel14(k14c, 3, -1); e14a = np.abs(sum(Ts) - dC).max()/np.abs(dC).max()
# (b) Lemma DF at n = 2, dense, both test momenta
ok14 = e14a < 1e-12; info14 = [f'telescope err {e14a:.0e}']
for k in (k14z, k14c):
    Hh = Hz(k, 2, 0.0, a14, b14, 1.0); NA = Hh.NA; M = Hh.dense(); M = (M + M.conj().T)/2
    Bt = scl.null_space(np.array([levres(Hh, e.reshape(NA, 4)) for e in np.eye(4*NA)]).T); Mt = Bt.conj().T@M@Bt; Mt = (Mt + Mt.conj().T)/2
    Ts, dC = tel14(k, 2, -1)
    gram = lambda X: (lambda A: np.linalg.eigvalsh(A@np.linalg.solve(Mt, A.conj().T))[-1]/nu14**2)(X.transpose(1, 0, 2).reshape(4, -1)@Bt)
    D = gram(dC); tau = [gram(T) for T in Ts]; bnd = sum(np.sqrt(tau))**2; ok14 &= D <= bnd*(1 + 1e-12)
    info14.append(f'k={k[0]:.2f}: D {D:.4f} <= (sum sqrt tau)^2 {bnd:.4f}, tau {tau[0]:.4f} {tau[1]:.4f}')
# (c) Woodbury alias formula = dense on transverse fields (n = 1, 2), (d) log growth of the transverse slice
werr = 0
for n in (1, 2):
    Hh = Hz(k14c, n, 0.0, a14, b14, 1.0); NA = Hh.NA; Hh.w = [0.0]*n; M0 = Hh.dense(); M0 = (M0 + M0.conj().T)/2
    g = np.exp(1j*Side(k14c.astype(complex), n).q.real) - 1; Tb = []
    for l in range(NA):
        for c in scl.null_space(np.conj(g[l])[None, :]).T:
            v = np.zeros((NA, 4), complex); v[l] = c; Tb.append(v.reshape(-1))
    Tb = np.array(Tb).T; Mt = Tb.conj().T@M0@Tb; Mt = (Mt + Mt.conj().T)/2; A = tel14(k14c, n, -1)[1].transpose(1, 0, 2).reshape(4, -1)@Tb
    dense = np.linalg.eigvalsh(A@np.linalg.solve(Mt, A.conj().T))[-1]/nu14**2; werr = max(werr, abs(dense - DT14(k14c, n, -1))/dense)
dts = [DT14(k14c, n, -1) for n in (1, 2, 3, 4)]; inc = np.diff(dts)
ok14 &= werr < 1e-9 and np.all((inc > 0.2) & (inc < 0.3))
info14 += [f'Woodbury vs dense {werr:.0e}', 'transverse slice at the corner, sizes 1..4: ' + ', '.join(f'{x:.3f}' for x in dts)]
report('14 Lemma DF (level split) holds; plain-transverse slice grows ~0.27 per level (log L)', ok14, '; '.join(info14))

# ---------- 15: Q_m >= W (Stokes factorization + Schur bound), Lemma M: per-level terms shrink with size (Sec 5h) ----------
def stokesS(p):
    q = (p[None, :] + 2*np.pi*LS)/2; Cp = Cop(p); S = np.zeros((Cp.shape[0],)*2, complex); kerr = 0
    for l in range(16):
        Cf = Cop(q[l]); B = beta(q[l][None, :])[0]; K = Cp@B@np.linalg.pinv(Cf, rcond=1e-10)
        kerr = max(kerr, np.abs(K@Cf - Cp@B).max()); S += K@K.conj().T
    return S, kerr
P15 = np.vstack([np.array(list(itertools.product(np.linspace(0.02, np.pi, 6), repeat=4))), rng.uniform(-np.pi, np.pi, (200, 4))])
smax = 0; kerr15 = 0
for p in P15:
    S, ke = stokesS(p); smax = max(smax, np.linalg.eigvalsh(S)[-1]); kerr15 = max(kerr15, ke)
s0 = np.linalg.eigvalsh(stokesS(np.array([1e-4, 2e-4, -1e-4, 3e-4]))[0])[-1]
qmin = {}
P15b = np.vstack([np.array(list(itertools.product(np.linspace(0.1, np.pi - 0.01, 4), repeat=4))), rng.uniform(-np.pi, np.pi, (40, 4)), 0.02*rng.normal(size=(10, 4))])
for m in (1, 2):
    lo = 1e9
    for p in P15b:
        Q = Qrec(p, m); W = Wc(p); Q = (Q + Q.conj().T)/2; W = (W + W.conj().T)/2
        ew, U = np.linalg.eigh(W); kp = ew > 1e-9*ew.max(); R = U[:, kp]/np.sqrt(ew[kp]); lo = min(lo, np.linalg.eigvalsh(R.conj().T@Q@R)[0])
    qmin[m] = lo
mono = []; fin15 = []   # fin15: finest-level (depth-1) term of the size-2 system = tau*_1
for k in (k14z, k14c):
    tl = []
    for n in (1, 2):
        Hh = Hz(k, n, 0.0, a14, b14, 1.0); NA = Hh.NA; M = Hh.dense(); M = (M + M.conj().T)/2
        Bt = scl.null_space(np.array([levres(Hh, e.reshape(NA, 4)) for e in np.eye(4*NA)]).T); Mt = Bt.conj().T@M@Bt; Mt = (Mt + Mt.conj().T)/2
        A = tel14(k, n, -1)[0][-1].transpose(1, 0, 2).reshape(4, -1)@Bt; tl.append(np.linalg.eigvalsh(A@np.linalg.solve(Mt, A.conj().T))[-1]/nu14**2)
        if n == 2: A = tel14(k, n, -1)[0][0].transpose(1, 0, 2).reshape(4, -1)@Bt; fin15.append(np.linalg.eigvalsh(A@np.linalg.solve(Mt, A.conj().T))[-1]/nu14**2)
    mono.append(tl)
ok15 = kerr15 < 1e-12 and abs(s0 - 16) < 1e-6 and smax <= 16*(1 + 1e-9) and min(qmin.values()) >= 1 - 1e-6 and all(t[1] <= t[0] for t in mono)
report('15 Q_m >= W (Stokes kernel, lambda_max sum K K* <= 16); Lemma M: depth-0 term shrinks from size 1 to 2', ok15,
       f'Stokes err {kerr15:.0e}, sup lambda_max S {smax:.6f} (16 at p = 0); min Q_1/W {qmin[1]:.6f}, Q_2/W {qmin[2]:.6f}; depth-0 term sizes 1, 2: ' + ', '.join(f'{t[0]:.4f} -> {t[1]:.4f}' for t in mono))

# ---------- 16: exact 8x8 recursion for the per-level div-free terms; Schur/regression split (Sec 5i) ----------
def base16(P, s, a=a14):
    N = len(P); q = (P[:, None, :] + 2*np.pi*LS)/2; qz = (P[:, None, :] + 1j*s*np.array([1, 0, 0, 0.]) + 2*np.pi*LS)/2
    Bq = beta(q); Bz = beta(qz); W = Wc(q.astype(complex)); gq = np.exp(-1j*q) - 1
    Crow = np.zeros((N, 4, 64), complex); Trow = np.zeros((N, 4, 64), complex); M = np.zeros((N, 64, 64), complex); rr = np.zeros((N, 16, 64), complex)
    for l in range(16):
        Crow[:, :, 4*l:4*l + 4] = Bq[:, l]; Trow[:, :, 4*l:4*l + 4] = (Bz[:, l] - Bq[:, l])*np.sqrt(a/16)
        M[:, 4*l:4*l + 4, 4*l:4*l + 4] = W[:, l]; rr[:, l, 4*l:4*l + 4] = gq[:, l]
    M += a/16*np.conj(np.swapaxes(Crow, 1, 2))@Crow; rr -= rr.mean(1, keepdims=True)
    return solve16(np.concatenate([Trow, Crow], 1), M, rr)
def solve16(R, M, rr):   # Gamma = R N (N* M N)^-1 N* R*, N = basis of the residual-free (div-free) fields
    Nb = np.conj(np.swapaxes(np.linalg.svd(rr, full_matrices=True)[2][:, 15:, :], 1, 2))
    Mt = np.conj(np.swapaxes(Nb, 1, 2))@M@Nb; Mt = (Mt + np.conj(np.swapaxes(Mt, 1, 2)))/2; R = R@Nb
    G = R@np.linalg.solve(Mt, np.conj(np.swapaxes(R, 1, 2))); return (G + np.conj(np.swapaxes(G, 1, 2)))/2
def up16(P, s, Gc, d, a=a14):   # Gc: (N,16,8,8) depth-(d-1) matrices at the children p_m = (P + 2 pi m)/2, shift s/2
    N = len(P); ps = (P[:, None, :] + 2*np.pi*LS)/2; pz = (P[:, None, :] + 1j*s*np.array([1, 0, 0, 0.]) + 2*np.pi*LS)/2
    J = np.linalg.inv(Gc); J[:, :, 4:, 4:] -= a/16**d*np.eye(4); Bz = beta(pz); Br = beta(ps); g = np.exp(-1j*ps) - 1
    F = np.zeros((N, 128, 128), complex); Yr = np.zeros((N, 4, 128), complex); Tr = np.zeros((N, 4, 128), complex); rr = np.zeros((N, 16, 128), complex)
    for m in range(16):
        F[:, 8*m:8*m + 8, 8*m:8*m + 8] = J[:, m]; Yr[:, :, 8*m + 4:8*m + 8] = Br[:, m]; Tr[:, :, 8*m:8*m + 4] = Bz[:, m]/4; rr[:, m, 8*m + 4:8*m + 8] = g[:, m]
    F += a/16**(d + 1)*np.conj(np.swapaxes(Yr, 1, 2))@Yr; rr -= rr.mean(1, keepdims=True)
    return solve16(np.concatenate([Tr, Yr], 1), F, rr)
def Gam16(P, d, s):
    if d == 0: return base16(P, s)
    ch = ((P[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
    return up16(P, s, Gam16(ch, d - 1, s/2).reshape(len(P), 16, 8, 8), d)
def split16(G):
    A = G[:, :4, 4:]@np.linalg.inv(G[:, 4:, 4:]); return G[:, :4, :4] - A@np.conj(np.swapaxes(G[:, :4, 4:], 1, 2)), A, G[:, 4:, 4:]
lmax16 = lambda X: np.linalg.eigvalsh((X + np.conj(X.T))/2)[-1]
rec_err = max(abs(lmax16(Gam16(k[None], d, -nu14)[0][:4, :4])/nu14**2 - x)/x for i, k in enumerate((k14z, k14c)) for d, x in ((0, mono[i][0]), (1, fin15[i])))
info16 = [f'recursion vs dense (sizes 1, 2) rel err {rec_err:.0e}']
tau16 = {}; yyerr = 0; rmin = 1e9; qhw = 1e9; ad = []
for name, k in (('k0', k14z), ('corner', k14c)):
    tau16[name] = []
    for d in (0, 1, 2):
        s = -nu14; G = Gam16(k[None], d, s); Xi, A, Gyy = split16(G)
        tau16[name].append(lmax16(G[0, :4, :4])/s**2)
        yyerr = max(yyerr, abs(lmax16(Gyy[0])*a14/16**(d + 1) - 1))
        ad.append(np.linalg.norm(A[0], 2)*2**d/(abs(s)*np.sqrt(a14/16**(d + 1))))
        if d >= 1:   # Schur recursion: Xi_d(k) - (1/16) sum beta^z Xi_{d-1}(p_m) beta^z* >= 0
            ps = (k[None] + 2*np.pi*LS)/2; pz = (k[None] + 1j*s*np.array([1, 0, 0, 0.]) + 2*np.pi*LS)/2
            Gc = Gam16(ps, d - 1, s/2); Xc, _, Yc = split16(Gc); Bz = beta(pz)
            Rm = Xi[0] - sum(Bz[m]@Xc[m]@np.conj(Bz[m].T) for m in range(16))/16
            rmin = min(rmin, np.linalg.eigvalsh((Rm + np.conj(Rm.T))/2)[0]/lmax16(Xi[0]))
            for m in range(16):   # Q-hat_m = 16^d Gyy^-1 - a >= W(p_m)  (Corollary Q)
                Qh = 16**d*np.linalg.inv(Yc[m]) - a14*np.eye(4) - Wc(ps[m].astype(complex)); qhw = min(qhw, np.linalg.eigvalsh((Qh + np.conj(Qh.T))/2)[0])
ok16 = rec_err < 1e-8 and yyerr < 1e-8 and rmin > -1e-9 and qhw > -1e-6 and max(ad) < 1 and all(np.all(np.diff(t) < 0) for t in tau16.values())
info16 += [f'lambda_max(Gamma_yy) = 16^(d+1)/a to {yyerr:.0e}', f'Schur remainder R >= 0 (min eig/lambda_max Xi {rmin:.1e})', f'min eig(Qhat - W) {qhw:.0e}',
           'tau*_d d=0..2: ' + '; '.join(f'{n} ' + ', '.join(f'{x:.4f}' for x in t) for n, t in tau16.items()), 'normalized a_d ' + ', '.join(f'{x:.3f}' for x in ad)]
report('16 exact 8x8 recursion for tau*_d; Gamma_ww = Xi + A Gamma_yy A*, Xi recursion with R >= 0, lambda_max Gamma_yy = 16^(d+1)/a', ok16, '; '.join(info16))

print(f'{"ALL PASS" if ok_all else "SOME FAIL"}  ({time.time() - t0:.0f} s)')

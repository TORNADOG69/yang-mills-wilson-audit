#!/usr/bin/env python3
"""Certificate for Prop C of Fiber-Qn-Uniform-Decay-2026-12-16.md (Section 5k): Lemma HX, Lemma TC, Lemma CZ.

Proves, in double precision with explicit remainders (no interval arithmetic):
  Lemma HX  h(q) = [1/(8 - 2 sum cos q)] / sum_{sigma in {+-1}^4} 1/(8 - 2 sum sigma cos q)  (checked against the
            Dirichlet solve), so h is real, even, in (0, 1], and sum_{l in {0,1}^4} h((P + 2 pi l)/2) = 1,
            hence sum over the 256 two-level paths of h(q_l) h(2 q_l) = 1 (W1 = 1/2, W2 = 1/4 exactly).
  Lemma TC  T1 <= 1, T2 <= 1, A11 <= 1, kappa S1 <= 1 for every real P (kappa = 0.8):
            near P = 0 by explicit Taylor/moment bounds (radial intervals), elsewhere by a box search over P_0 >= 0
            (T(-P) = T(P)); each box bound is first order in the box with a second-order moment remainder.
  Lemma CZ  with complex momenta the induction closes in the weighted norm
            N_j = sup max(|a_j|, kappa |f_perp,j| / (s(P) + lambda |eta_j|)), lambda = 4.02, and
            N_(m-1) <= exp(nu/4 + K nu/6 + Kb nu/4); with Lemma CR this gives R0 <= 97.8, gauge coarse <= 444.
numpy only. Uses 4 processes for the box search (about 45 minutes wall on 4 cores). Prints PASS/FAIL.
"""
import itertools, time, sys
import numpy as np
from multiprocessing import Pool
T00 = time.time()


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
LS2 = np.array(list(itertools.product(range(2), repeat=4)))
ent13 = []
for a_, ra in enumerate(LS2):
    for mu in range(4):
        for s_ in (1, -1):
            rb = ra.copy(); rb[mu] += s_; e_ = (1 if (ra[mu] == 1 and s_ == 1) else (-1 if (ra[mu] == 0 and s_ == -1) else 0)); rb[mu] %= 2
            ent13.append((a_, int(np.ravel_multi_index(rb, (2,)*4)), mu, e_))
def hext(qp):
    P = 2*qp; N = len(P); M = np.zeros((N, 16, 16), complex); M[:, np.arange(16), np.arange(16)] = 8
    for (a_, b_, mu, e_) in ent13: M[:, a_, b_] -= np.exp(1j*P[:, mu]*e_)
    ph = np.concatenate([np.ones((N, 1)), -np.linalg.solve(M[:, 1:, 1:], M[:, 1:, 0][..., None])[..., 0]], axis=1)
    return (ph*np.exp(-1j*qp@LS2.T)).sum(1)/16
def prodbeta(q, d):
    B = np.broadcast_to(np.eye(4, dtype=complex), (len(q), 4, 4)).copy()
    for i in range(d): B = beta((2**i)*q)@B
    return B
def sP(P): return np.sqrt((np.sin(P/2)**2).sum(-1))
Lg2 = np.array(list(itertools.product(range(4), repeat=4)))
SIG = np.array(list(itertools.product((1,-1),repeat=4)),float)
def hcf(q):
    c = np.cos(q); N = 8 - 2*c.sum(-1)
    D = 8 - 2*c@SIG.T
    return 1/(N[...,None]/D).sum(-1)
# fast: beta Fourier table b[x0,x1,x2,x3, i, j]
BX = np.zeros((4,4,4,4,4,4))
for t in range(len(TERMS)): BX[tuple(TD[t])+(TM[t],TI[t])] += TC[t]
Lidx = Lg2  # l in {0..3}^4, same order as Lg2
xs = np.arange(4)
def betas_fast(Ps):
    # returns beta(q_l), beta(2 q_l) for q_l = (P + 2 pi l)/4, shapes (N,256,4,4)
    N = len(Ps)
    def gen(Pv, scale):
        ph = [np.exp(1j*Pv[:,mu,None]*xs[None,:]*scale/4) for mu in range(4)]  # (N,4)
        A = BX[None]*ph[0][:,:,None,None,None,None,None]*ph[1][:,None,:,None,None,None,None]*ph[2][:,None,None,:,None,None,None]*ph[3][:,None,None,None,:,None,None]
        F = np.fft.ifftn(A, axes=(1,2,3,4))*256   # F[l] = sum_x A[x] e^{2 pi i l x/4}
        return F
    F1 = gen(Ps,1.0); F2 = gen(Ps,2.0)
    L = Lidx; L2 = (2*Lidx)%4
    b1 = F1[:, L[:,0],L[:,1],L[:,2],L[:,3]]; b2 = F2[:, L2[:,0],L2[:,1],L2[:,2],L2[:,3]]
    return b1, b2
def T12g(Ps, kap=0.8, frob=False):
    N = len(Ps); q = ((Ps[:, None, :] + 2*np.pi*Lg2[None])/4)
    w = hcf(q)*hcf(2*q)/4
    b1,b2 = betas_fast(Ps); C = b2@b1
    b11 = np.abs(C[..., 0, 0]); b1p = np.linalg.norm(C[..., 0, 1:], axis=-1); bp1 = np.linalg.norm(C[..., 1:, 0], axis=-1)
    Cp = C[...,1:,1:]
    bpp = np.sqrt((np.abs(Cp)**2).sum((-1,-2))) if frob else np.sqrt(np.linalg.eigvalsh(np.conj(np.swapaxes(Cp,-1,-2))@Cp)[...,-1].clip(0))
    sq = sP(q)
    t1 = (w*(b11 + b1p*sq/kap)).sum(1); t2 = (w*(bp1*kap + bpp*sq)).sum(1)/sP(Ps)
    return t1, t2

# ---------- two-level coefficients: C(q) = beta(2q) beta(q) = sum_y CY[y] e^{i q.y}, y = 2x + x' in [0,9]^4 ----------
CY = np.zeros((10, 10, 10, 10, 4, 4), complex)
for x in itertools.product(range(4), repeat=4):
    if not BX[x].any(): continue
    for xp in itertools.product(range(4), repeat=4):
        if not BX[xp].any(): continue
        CY[tuple(2*np.array(x) + np.array(xp))] += BX[x] @ BX[xp]
CY = CY.real
from math import comb as mcomb
kap = 0.8
# coefficient tables
Y2 = np.array(list(itertools.product(range(10), repeat=4))); C2 = CY.reshape(-1,4,4)
Y1 = np.array(list(itertools.product(range(4), repeat=4))); C1 = BX.reshape(-1,4,4)
def tables(d):
    return (Y1, C1, 2) if d == 1 else (Y2, C2, 4)
def S0(x2): return sum(mcomb(4,k)/(4*k + x2) for k in range(1,5))
def hub_int(xa, xb):   # upper bound of h(x) for |x| in [xa, xb] near 0
    return 1/(1 + xa**2*(1 - xb**2/12)*S0(xb**2))
def cosint(lo, hi):    # exact range of cos on [lo, hi] (arrays)
    a = np.minimum(np.cos(lo), np.cos(hi)); b = np.maximum(np.cos(lo), np.cos(hi))
    kmax = np.floor(hi/(2*np.pi)); has_max = 2*np.pi*kmax >= lo
    kmin = np.floor((hi - np.pi)/(2*np.pi)); has_min = 2*np.pi*kmin + np.pi >= lo
    return np.where(has_min, -1.0, a), np.where(has_max, 1.0, b)
def h_up_box(xc, r):   # upper bound of h over the box xc +- r (sup norm), xc (...,4)
    r = np.asarray(r, float)
    if r.ndim == xc.ndim - 1 and r.ndim > 0: r = r[..., None]
    cl, ch = cosint(xc - r, xc + r)
    Nl = 8 - 2*ch.sum(-1)
    # D_sigma high = 8 - 2 sum sigma c  maximized: sigma=+ use cl, sigma=- use ch
    Dh = 8 - 2*(np.where(SIG[None] > 0, cl[..., None, :], -ch[..., None, :])).sum(-1) if cl.ndim == 2 else 8 - 2*(np.where(SIG > 0, cl[None, :], -ch[None, :])).sum(-1)
    plus = (SIG > 0).all(1)
    if cl.ndim == 2:
        Q = 1 + (Nl[:, None]/Dh)[:, ~plus].sum(-1)
    else:
        Q = 1 + (Nl/Dh)[~plus].sum(-1)
    return 1/Q
def sq_up_box(xc, r):   # upper bound of s(x) over the box
    r = np.asarray(r, float)
    if r.ndim == xc.ndim - 1 and r.ndim > 0: r = r[..., None]
    lo = (xc - r)/2; hi = (xc + r)/2
    sl, sh = np.sin(lo)**2, np.sin(hi)**2; m = np.maximum(sl, sh)
    k = np.floor((hi - np.pi/2)/np.pi); has = np.pi*k + np.pi/2 >= lo
    return np.sqrt(np.where(has, 1.0, m).sum(-1))
def path_coefs(d, l):
    Y, C, m = tables(d)
    ph = (1j)**((Y@l) % 4) if d == 2 else (-1.0)**((Y@l) % 2)
    return Y, C*ph[:, None, None], m
def moments(d):
    Y, C, m = tables(d); A = np.abs(C); n2 = np.linalg.norm(Y, axis=1)/m
    return {k: (A*(n2**k)[:, None, None]).sum(0) for k in (1, 2, 3, 4)}
def main_bound(d, perp=True):
    """returns c0, b_min(rho) function pieces: G0 <= c0 - rho^2 b_min + rem(rho)"""
    Y, C, m = tables(d); c0 = 2**d
    assert np.allclose(C.sum(0), c0*np.eye(4))
    L = (C[:, 0, 0, None]*Y).sum(0)/m                      # real 4-vector
    Qm = np.einsum('y,ya,yb->ab', C[:, 0, 0], Y, Y)/(2*m*m)
    Lp = np.einsum('yj,ya->ja', C[:, 0, 1:], Y)/m          # 3x4 real
    M = moments(d)
    def bmin(Rlow):
        base = Qm - np.outer(L, L)/(2*Rlow)
        if not perp: return np.linalg.eigvalsh(base)[0]
        best = -1e9
        for t in np.geomspace(1e-3, 10, 400):
            v = np.linalg.eigvalsh(base - Lp.T@Lp/(4*m*kap*t))[0] - t/(4*m*kap)
            best = max(best, v)
        return best
    def rem(rho):
        e3 = M[3][0, 0]*rho**3/6; e4 = M[4][0, 0]*rho**4/24; Rl = c0 - M[2][0, 0]*rho**2/2
        e2 = np.sqrt((M[2][0, 1:]**2).sum())*rho**2/2
        r = e4 + (2*np.linalg.norm(L)*rho*e3 + e3**2)/(2*Rl)
        if perp: r += e2*rho/(2*m*kap)
        return r, Rl
    return c0, L, Qm, Lp, bmin, rem
def true_bmin(d, perp=True, n=200000):
    c0, L, Qm, Lp, bmin, rem = main_bound(d, perp)
    U = np.random.default_rng(0).normal(size=(n, 4)); U /= np.linalg.norm(U, axis=1)[:, None]
    m = 2**d
    v = np.einsum('na,ab,nb->n', U, Qm - np.outer(L, L)/(2*c0), U) - (np.linalg.norm(U@Lp.T, axis=1)/(2*m*kap) if perp else 0)
    return v.min(), bmin(c0)
def offpath_data(d, which='T1'):
    """per off path l: (small-factor coefficient sigma_l, Nstar, other factor descriptor), gradient norms of C^l entries at 0"""
    Y, C, m = tables(d); M = moments(d)
    Ls = list(itertools.product(range(2**d), repeat=4))[1:]
    out = []
    for l in Ls:
        l = np.array(l); Yy, Cl, _ = path_coefs(d, l)
        C0 = Cl.sum(0); assert np.abs(C0).max() < 1e-12, (l, np.abs(C0).max())
        G = np.sqrt((np.abs(np.einsum('yij,ya->ija', Cl, Y)/m)**2).sum(-1))   # |grad C^l_ij|, 4x4
        facs = []
        for lev in range(d):   # factor h(2^lev q_l), x* = 2 pi 2^lev l / 2^d, delta = 2^lev P/2^d
            xs = 2*np.pi*(2**lev)*l/2**d; cs = np.round(np.cos(xs), 12); dl = 2**lev/2**d
            if np.all(np.abs(cs) == 1):
                if np.all(cs == 1): facs.append(('one', None, dl))
                else: facs.append(('small', 8 - 2*cs.sum(), dl))
            else: facs.append(('box', xs, dl))
        out.append((l, G, facs))
    return out, M
def off_bound(d, rho, data, which='T1'):
    out, M = data; m = 2**d; tot = 0.0
    for (l, G, facs) in out:
        w = 1.0/2**d; nsmall = 0
        for (kind, x, dl) in facs:
            dd = rho*dl
            if kind == 'one': pass
            elif kind == 'small': w *= dd**2/(x - dd**2); nsmall += 1
            else: w *= h_up_box(x, dd)
        assert nsmall >= 1
        xq = 2*np.pi*l/m
        sq = sq_up_box(xq, rho/m)
        Cub = G*rho + M[2]*rho**2/2       # bound on |C^l_ij(P)|, |P| <= rho
        if which == 'T1':  g = Cub[0, 0] + np.sqrt((Cub[0, 1:]**2).sum())*sq/kap
        elif which == 'A11': g = Cub[0, 0]
        elif which == 'T2':  g = kap*np.sqrt((Cub[1:, 0]**2).sum()) + np.sqrt((Cub[1:, 1:]**2).sum())*sq   # numerator (divide by s(P) later)
        elif which == 'S1':  g = np.sqrt((Cub[1:, 0]**2).sum())
        tot += w*g
    return tot
def radial_check(d, which, r0, rmin=1e-3, ratio=1.002):
    """certify bound <= 1 for rho in (0, r0]; returns (ok, worst value of (bound-1)/rho^2 on intervals)"""
    perp = (which == 'T1')
    c0, L, Qm, Lp, bmin, rem = main_bound(d, perp)
    data = offpath_data(d, which)
    hargs = [1/4, 1/2] if d == 2 else [1/2]
    worst = -1e9; ok = True
    # intervals from rmin to r0
    edges = [rmin]
    while edges[-1] < r0: edges.append(min(edges[-1]*ratio, r0))
    edges = np.array(edges)
    for a, b in zip(edges[:-1], edges[1:]):
        r_b, Rl = rem(b); bm = bmin(Rl)
        H = np.prod([hub_int(a*f, b*f) for f in hargs])
        G = c0 - (a*a if bm > 0 else b*b)*bm + r_b
        val = H*G/c0 + off_bound(d, b, data, which)
        worst = max(worst, (val - 1)/a**2)
        if val >= 1: ok = False; return False, worst, a
    # [0, rmin]: T1 - 1 <= rho^2 [ -(gam' + beta) + (R + K + |gam' beta| rmin) rho ]
    r_b, Rl = rem(rmin); bm = bmin(Rl)
    gam = min(sum(f*f*(1 - (rmin*f)**2/12)*S0((rmin*f)**2) for f in hargs), 9)   # N*S >= gam rho^2 (sum over factors, product >= 1 + sum)
    gamp = gam/(1 + gam*rmin**2); beta_ = bm/c0
    R = r_b/(c0*rmin**3); K = off_bound(d, rmin, data, which)/rmin**3
    lead = gamp + beta_; slope = R + K + abs(gamp*beta_)*rmin
    ok0 = lead - slope*rmin > 0
    return ok0, worst, (lead, slope)
def inner_T2S1(d, which, r0, ratio=1.01, rmin=1e-4):
    Y, C, m = tables(d); M = moments(d)
    Lfull = np.einsum('yij,ya->ija', C, Y)/m        # real gradients, main path
    Lp1 = Lfull[1:, 0, :]                            # 3x4
    op = np.linalg.norm(Lp1, 2)
    gpp = np.sqrt((Lfull[1:, 1:, :]**2).sum(-1))    # 3x3 grad norms
    data = offpath_data(d, which); worst = 0
    edges = [rmin]
    while edges[-1] < r0: edges.append(min(edges[-1]*ratio, r0))
    for a, b in zip(edges[:-1], edges[1:]):
        e2 = np.sqrt((M[2][1:, 0]**2).sum())*b**2/2
        sPl = a/2*np.sqrt(1 - b**2/12)
        if which == 'T2':
            dC = np.sqrt(((gpp*b + M[2][1:, 1:]*b**2/2)**2).sum())
            num = (kap*(op*b + e2) + (4 + dC)*b/8)/4
        else:
            num = (op*b + e2)/2
        val = (num + off_bound(d, b, data, which))/sPl
        worst = max(worst, val)
    return worst
# derivative tables of beta: BXd[mu] = BX * i x_mu
xg = np.array(list(itertools.product(range(4), repeat=4))).reshape(4,4,4,4,4)
BXd = [BX*(1j*xg[..., mu])[..., None, None] for mu in range(4)]
Y2v = Y2; A2 = np.abs(C2); E2C = (A2*(np.abs(Y2v).sum(1)**2)[:, None, None]).sum(0)/32      # two-level C remainder (sup-norm r)
Y1v = Y1; A1 = np.abs(C1); E2B = (A1*(np.abs(Y1v).sum(1)**2)[:, None, None]).sum(0)/8        # one-level beta(q_l), q=(P+2pi l)/2
def entry_up(a, b, r, e2):
    # |a + b.delta| + e2 r^2 over |delta|_inf <= r; a (...), b (...,4)
    re = np.abs((np.conj(a)[..., None]*b).real).sum(-1); bb = np.abs(b).sum(-1)
    return np.sqrt(np.abs(a)**2 + 2*re*r + (bb*r)**2) + e2*r*r
def sP_low(P, r):
    r = np.asarray(r, float)
    if r.ndim == P.ndim - 1 and r.ndim > 0: r = r[..., None]
    lo = (P - r)/2; hi = (P + r)/2
    m = np.minimum(np.sin(lo)**2, np.sin(hi)**2)
    k = np.floor(hi/np.pi); has = np.pi*k >= lo
    return np.sqrt(np.where(has, 0.0, m).sum(-1))
def box_two(Pc, r):
    """upper bounds of T1, T2 over boxes centred Pc (N,4), half-width r (N,)"""
    N = len(Pc); q = (Pc[:, None, :] + 2*np.pi*Lg2[None])/4; rr = r[:, None]
    w = h_up_box(q.reshape(-1,4), np.repeat(r/4, 256)).reshape(N,256)*h_up_box((2*q).reshape(-1,4), np.repeat(r/2, 256)).reshape(N,256)/4
    b1, b2 = betas_tab(Pc, BX); C = b2@b1
    dC = []
    for mu in range(4):
        d1, d2 = betas_tab(Pc, BXd[mu])
        dC.append(b2@(d1/4) + (d2/2)@b1)       # d/dP_mu of beta(2q) beta(q), q = (P+2 pi l)/4
    dC = np.stack(dC, -1)                       # (N,256,4,4,4)
    up = entry_up(C, dC, rr[..., None, None], E2C)            # (N,256,4,4) entry bounds
    sq = sq_up_box(q.reshape(-1,4), np.repeat(r/4, 256)).reshape(N,256)
    t1 = (w*(up[..., 0, 0] + np.sqrt((up[..., 0, 1:]**2).sum(-1))*sq/kap)).sum(1)
    A = C[..., 1:, 1:]; nA = np.sqrt(np.linalg.eigvalsh(np.conj(np.swapaxes(A,-1,-2))@A)[..., -1].clip(0))
    pert = (np.sqrt((np.abs(dC[..., 1:, 1:, :])**2).sum((-2,-3)))).sum(-1)*rr + np.sqrt((E2C[1:,1:]**2).sum())*rr**2
    t2 = (w*(kap*np.sqrt((up[..., 1:, 0]**2).sum(-1)) + (nA + pert)*sq)).sum(1)/sP_low(Pc, r)
    return t1, t2
def box_one(Pc, r):
    N = len(Pc); q = ((Pc[:, None, :] + 2*np.pi*LS2[None])/2); rr = r[:, None]
    w = h_up_box(q.reshape(-1,4), np.repeat(r/2, 16)).reshape(N,16)/2
    B = beta(q.astype(complex)); dB = np.stack([beta_d(q, mu)/2 for mu in range(4)], -1)
    up = entry_up(B, dB, rr[..., None, None], E2B)
    a11 = (w*up[..., 0, 0]).sum(1); s1 = (w*np.sqrt((up[..., 1:, 0]**2).sum(-1))).sum(1)/sP_low(Pc, r)
    return a11, s1
def beta_d(q, mu):
    ph = np.exp(1j*q@TD.T)*TC*(1j*TD[:, mu]); B = np.zeros(q.shape[:-1] + (4, 4), complex)
    for t in range(len(TERMS)): B[..., TM[t], TI[t]] += ph[..., t]
    return B
W4 = (1j)**np.outer(np.arange(4), np.arange(4))           # W4[l, x] = i^{l x}
W2 = (-1.0)**np.outer(np.arange(2), np.arange(4))         # l mod 2
def _dft(A, W):
    # A (N,4,4,4,4,K): apply W along each of the 4 axes
    for ax in range(1, 5):
        A = np.moveaxis(np.tensordot(W, np.moveaxis(A, ax, 0), axes=(1, 0)), 0, ax)
    return A
L2m = Lidx % 2
def betas_tab(Ps, tab):
    N = len(Ps); K = 16; T = tab.reshape(4,4,4,4,K)
    def ph(scale):
        p = [np.exp(1j*Ps[:,mu,None]*xs[None,:]*scale/4) for mu in range(4)]
        return T[None]*(p[0][:,:,None,None,None,None]*p[1][:,None,:,None,None,None]*p[2][:,None,None,:,None,None]*p[3][:,None,None,None,:,None])
    F1 = _dft(ph(1.0), W4); F2 = _dft(ph(2.0), W2)
    b1 = F1[:, Lidx[:,0],Lidx[:,1],Lidx[:,2],Lidx[:,3]].reshape(N,256,4,4)
    b2 = F2[:, L2m[:,0],L2m[:,1],L2m[:,2],L2m[:,3]].reshape(N,256,4,4)
    return b1, b2

def part_hx():
    rng = np.random.default_rng(0); ok = True
    q = rng.uniform(-np.pi, np.pi, size=(400, 4))
    e1 = np.abs(hext(q) - hcf(q)).max()
    print(f'Lemma HX: closed form vs Dirichlet solve, max |diff| = {e1:.2e} (400 random q)'); ok &= e1 < 1e-12
    P = rng.uniform(-np.pi, np.pi, size=(200, 4))
    s1 = sum(hcf((P + 2*np.pi*l)/2) for l in LS2)
    q2 = (P[:, None, :] + 2*np.pi*Lg2[None])/4; s2 = (hcf(q2)*hcf(2*q2)).sum(1)
    e2 = max(np.abs(s1 - 1).max(), np.abs(s2 - 1).max())
    print(f'          alias sums sum_l h = 1 and sum_paths h h = 1: max |diff| = {e2:.2e}'); ok &= e2 < 1e-12
    hv = hcf(q); ok &= (hv > 0).all() and (hv <= 1 + 1e-15).all() and np.abs(hcf(-q) - hv).max() < 1e-14
    # C table and symmetry
    Pq = rng.normal(size=(5, 4)); C = (beta(2*Pq.astype(complex))@beta(Pq.astype(complex)))
    Ct = np.einsum('yij,ny->nij', CY.reshape(-1, 4, 4), np.exp(1j*Pq@Y2.T))
    e3 = np.abs(C - Ct).max(); print(f'          two-level table CY reproduces beta(2q) beta(q): {e3:.2e}'); ok &= e3 < 1e-12
    t1a, t2a = T12g(P); t1b, t2b = T12g(-P)
    e4 = max(np.abs(t1a - t1b).max(), np.abs(t2a - t2b).max())
    print(f'          symmetry T(-P) = T(P) (real coefficients, path l <-> -l, h even): {e4:.2e}'); ok &= e4 < 1e-12
    return ok
def part_inner():
    ok = True
    r1 = radial_check(2, 'T1', 0.3, ratio=1.003)
    print(f'Lemma TC near 0: T1 <= 1 on 0 < |P| <= 0.3: {r1[0]} (worst (bound-1)/rho^2 = {r1[1]:.3f}; [0,1e-3]: lead, slope = {np.round(r1[2], 3)})')
    ok &= bool(r1[0])
    r2 = radial_check(1, 'A11', 0.7, ratio=1.003)
    print(f'                 A11 <= 1 on 0 < |P| <= 0.7: {r2[0]} (worst {r2[1]:.3f})'); ok &= bool(r2[0])
    t2 = inner_T2S1(2, 'T2', 0.1); s1 = inner_T2S1(1, 'S1', 0.3)
    print(f'                 T2 <= {t2:.4f} on |P| <= 0.1, kappa S1 <= {kap*s1:.4f} on |P| <= 0.3'); ok &= t2 < 1 and kap*s1 < 1
    return ok
R_IN = {'T1': 0.3, 'T2': 0.1, 'A11': 0.7, 'S1': 0.3}
TGT = {'T1': 1.0, 'T2': 1.0, 'A11': 1.0, 'S1': 1.0/kap}
NAMES = ['T1', 'T2', 'A11', 'S1']
def search(quarter):
    """box search over P_0 > 0 and the quarter given by the signs of P_1, P_2. Returns (ok, boxes, worst, levels)"""
    n0 = 8; g = -np.pi + 2*np.pi*(np.arange(n0) + 0.5)/n0
    P = np.array(list(itertools.product(g, repeat=4)))
    P = P[(P[:, 0] > 0) & ((P[:, 1] > 0) == (quarter // 2 == 1)) & ((P[:, 2] > 0) == (quarter % 2 == 1))]
    r = np.full(len(P), np.pi/n0); need = np.ones((len(P), 4), bool)
    worst = {k: 0.0 for k in NAMES}; total = 0; log = []
    while len(P):
        rad = np.linalg.norm(np.abs(P) + r[:, None], axis=1)      # box inside the inner ball: done there
        for j, k in enumerate(NAMES): need[:, j] &= ~(rad <= R_IN[k])
        vals = np.zeros((len(P), 4))
        for i in range(0, len(P), 400):
            sl = slice(i, i + 400); idx = np.where(need[sl].any(1))[0] + i
            if len(idx) == 0: continue
            if need[idx][:, :2].any():
                t1, t2 = box_two(P[idx], r[idx]); vals[idx, 0] = t1; vals[idx, 1] = t2
            if need[idx][:, 2:].any():
                a, s = box_one(P[idx], r[idx]); vals[idx, 2] = a; vals[idx, 3] = s
        for j, k in enumerate(NAMES):
            okj = vals[:, j] <= TGT[k] - 1e-9
            worst[k] = max(worst[k], vals[need[:, j] & okj, j].max(initial=0)); need[:, j] &= ~okj
        total += len(P); fail = need.any(1); log.append((r.max(), len(P), int(fail.sum())))
        if not fail.any(): return True, total, worst, log
        if r.max() < 2e-4: return False, total, worst, log
        P, r, need = P[fail], r[fail], need[fail]
        P = (P[:, None, :] + OFFH[None]*r[:, None, None]).reshape(-1, 4); r = np.repeat(r/2, 16); need = np.repeat(need, 16, axis=0)
    return True, total, worst, log
OFFH = np.array(list(itertools.product((-0.5, 0.5), repeat=4)))
def cover_VU():
    n0 = 16; g = -np.pi + 2*np.pi*(np.arange(n0) + 0.5)/n0
    P = np.array(list(itertools.product(g, repeat=4))); P = P[P[:, 0] > 0]; r = np.full(len(P), np.pi/n0)
    Vm = Um = 0
    for i in range(0, len(P), 400):
        Pc = P[i:i+400]; rr = r[i:i+400]; N = len(Pc); q = (Pc[:, None, :] + 2*np.pi*Lg2[None])/4
        w = h_up_box(q.reshape(-1, 4), np.repeat(rr/4, 256)).reshape(N, 256)*h_up_box((2*q).reshape(-1, 4), np.repeat(rr/2, 256)).reshape(N, 256)/4
        b1, b2 = betas_tab(Pc, BX); C = b2@b1
        dC = []
        for mu in range(4):
            d1, d2 = betas_tab(Pc, BXd[mu]); dC.append(b2@(d1/4) + (d2/2)@b1)
        dC = np.stack(dC, -1)
        up = entry_up(C, dC, rr[:, None, None, None], E2C)
        A = C[..., 1:, 1:]; nA = np.sqrt(np.linalg.eigvalsh(np.conj(np.swapaxes(A, -1, -2))@A)[..., -1].clip(0))
        pert = (np.sqrt((np.abs(dC[..., 1:, 1:, :])**2).sum((-2, -3)))).sum(-1)*rr[:, None] + np.sqrt((E2C[1:, 1:]**2).sum())*rr[:, None]**2
        Vm = max(Vm, (w*(nA + pert)).sum(1).max()); Um = max(Um, (w*np.sqrt((up[..., 0, 1:]**2).sum(-1))).sum(1).max())
    return Vm, Um
def shift_constants(V, U, nu=0.05):
    def Dtab(coef, Y, eta):  # Delta(eta)/eta entrywise, increasing in eta
        return (np.abs(coef)*(np.exp(eta*Y[:, 0]) - 1)[:, None, None]).sum(0)/eta
    e2, e1 = nu/8, nu/4
    D2 = Dtab(C2, Y2, e2); D1 = Dtab(C1, Y1, e1); W2, W1 = 0.25, 0.5
    n1p = np.linalg.norm(D2[0, 1:]); np1 = np.linalg.norm(D2[1:, 0]); npp = np.linalg.norm(D2[1:, 1:], 2)
    lam = W2*(kap*np1 + 2*npp)/(4 - V - W2*npp*e2)
    A1 = W2*(D2[0, 0] + 2*n1p/kap) + lam*(U + W2*n1p*e2)/kap
    K = 1.5 + A1; Kb = 0.5 + W1*D1[0, 0]
    base_ok = kap*np.linalg.norm(D1[1:, 0])*W1 <= 2*lam and 4 - V - W2*npp*e2 > 0
    Nfac = np.exp(nu/4 + K*nu/6 + Kb*nu/4)
    c = lam*nu/(2*kap)
    R0 = 0.25634*200*Nfac**2*(1 + c)**2
    print(f'Lemma CZ: D11 {D2[0,0]:.3f}, |D_1perp| {n1p:.3f}, |D_perp1| {np1:.3f}, ||D_perpperp|| {npp:.3f}; one level D11 {D1[0,0]:.3f}, |D_perp1| {np.linalg.norm(D1[1:,0]):.3f}')
    print(f'          lambda = {lam:.4f}, A1 = {A1:.3f}, K = {K:.3f}, Kb = {Kb:.3f}, base ok {base_ok}; N_(m-1) <= exp(nu/4 + K nu/6 + Kb nu/4) = {Nfac:.4f}')
    print(f'          R0 <= (a/16) 0.25634 * 200 * N^2 (1 + lambda nu/(2 kappa))^2 = {R0:.2f} (a = 16);  gauge coarse <= 4.540 R0 = {4.540*R0:.1f}')
    return bool(base_ok), R0
if __name__ == '__main__':
    ok = part_hx()
    ok &= part_inner()
    t0 = time.time()
    with Pool(4) as pool: res = pool.map(search, range(4))
    worst = {k: max(rq[2][k] for rq in res) for k in NAMES}
    for qd, rq in enumerate(res):
        print(f'box search quarter {qd}: {"pass" if rq[0] else "FAIL"}, {rq[1]} boxes, levels (r, boxes, unresolved) {[(round(a, 4), b, c) for a, b, c in rq[3]]}')
    print(f'Lemma TC away from 0: worst passing box bounds {({k: round(v, 4) for k, v in worst.items()})} ({time.time()-t0:.0f}s)')
    ok &= all(rq[0] for rq in res)
    V, U = cover_VU(); print(f'covering: V = sup sum w ||C_perpperp||_2 <= {V:.4f}, U = sup sum w ||C_1perp|| <= {U:.4f}')
    bok, R0 = shift_constants(V, U); ok &= bok
    print(f'total {time.time()-T00:.0f}s')
    print('PASS' if ok else 'FAIL')

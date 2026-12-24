"""Section 5m (Q1): exact Gaussian-marginalization recursion for the top-level ratio r_top(n) = T1 + T2 split.\nT1 is the one-level problem with Qhat_{n-1} (proved <= r_top(1, k)); T2 carries the growth. Checked numbers only."""
import os, sys, time, numpy as np, scipy.sparse.linalg as spl, scipy.linalg as scl
REPO=os.path.dirname(os.path.abspath(__file__))
_s = open(os.path.join(REPO,'check_fiber_qn_uniform_decay_20261216.py')).read()
NS = {}; exec(_s[:_s.index('ok_all = True')], NS)
Hz, Side, levels, Delta, beta, Cop = NS['Hz'], NS['Side'], NS['levels'], NS['Delta'], NS['beta'], NS['Cop']

def bsum(idx, vals, N):
    return np.bincount(idx, vals.real, N) + 1j*np.bincount(idx, vals.imag, N)

class Op:
    """fast matvec of Hz pieces. pieces: 'W', ('L',j), 'C' ; None = all"""
    def __init__(s, H):
        s.H = H; s.NA = H.NA; s.n = H.n; s.N = 4*H.NA
        s.CR = H.CnR.transpose(1, 0, 2).reshape(4, -1).copy(); s.CL = H.CnL.transpose(1, 0, 2).reshape(4, -1).copy()
    def mv(s, v, pieces=None):
        H = s.H; v = np.asarray(v).ravel(); U = v.reshape(s.NA, 4); out = np.zeros_like(U)
        if pieces is None or 'W' in pieces: out += np.matmul(H.W, U[:, :, None])[:, :, 0]
        for (j, mid, NM, cid, NC) in H.lev:
            if pieces is not None and ('L', j) not in pieces: continue
            zz = bsum(mid, (H.TR[j]*U).sum(1), NM)
            zc = bsum(cid, zz, NC)
            out += H.w[j]*H.TL[j]*(16**j*zz - 16**(j - 1)*zc[cid])[mid][:, None]
        out = out.reshape(-1)
        if (pieces is None or 'C' in pieces) and H.a != 0:
            out = out + H.a/H.L**4*(s.CL.T@(s.CR@v))
        return out
    def lo(s, pieces=None):
        return spl.LinearOperator((s.N, s.N), matvec=lambda v: s.mv(v, pieces), dtype=complex)

def allpieces(n): return ['W'] + [('L', j) for j in range(n)]

class Deriv:
    """B_p = (H_p(+nu) - H_p(-nu))/(2 i nu), Hermitian; d/dnu H_p = i B_p (O(nu^2) error)"""
    def __init__(s, k, n, th, nu=1e-4, b=1.0):
        s.P = Op(Hz(k, n, nu, 0.0, b, th)); s.M = Op(Hz(k, n, -nu, 0.0, b, th)); s.nu = nu; s.N = s.P.N
    def mv(s, v, pieces=None):
        return (s.P.mv(v, pieces) - s.M.mv(v, pieces))/(2j*s.nu)

def make_solver(Hop, tol=1e-10, cnt=None):
    M = Hop.lo()
    def solve(x):
        if cnt is not None: cnt[0] += 1
        return spl.cg(M, np.asarray(x).ravel(), rtol=tol, maxiter=50000)[0]
    return solve

def gen_norm(Bmv, Hmv, Hinv, N, which='LM', tol=1e-6):
    """max |lambda| of B v = lambda H v (B Hermitian, H > 0)"""
    w = spl.eigsh(spl.LinearOperator((N, N), matvec=Bmv, dtype=complex), k=2 if which=='BE' else 1,
                  M=spl.LinearOperator((N, N), matvec=Hmv, dtype=complex),
                  Minv=spl.LinearOperator((N, N), matvec=Hinv, dtype=complex), which=('LM' if which=='BE' else which), tol=tol, return_eigenvectors=False)
    return w

class Gauge:
    """gauge sector: u = g chi, sum chi = 0. chi-space ops with constants given fake mass"""
    def __init__(s, k, n, Hop):
        s.g = np.exp(1j*Side(k.astype(complex), n).q.real) - 1; s.NA = Hop.NA; s.Hop = Hop
        s.mass = 1.0
    def Z(s, c): c = np.asarray(c).ravel(); return c - c.mean()
    def G(s, c): return (s.g*s.Z(c)[:, None]).reshape(-1)
    def Gs(s, v): return s.Z((np.conj(s.g)*np.asarray(v).reshape(s.NA, 4)).sum(1))
    def M(s, c):  # Z G* H G Z + mass * constants
        c = np.asarray(c).ravel(); return s.Gs(s.Hop.mv(s.G(c))) + s.mass*c.mean()*np.ones(s.NA)

def block_diag(Hh):
    Bd = Hh.W.copy()
    for (j, mid, NM, cid, NC) in Hh.lev:
        Bd += Hh.w[j]*(16**j - 16**(j - 1))*np.einsum('li,lj->lij', Hh.TL[j], Hh.TR[j])
    if Hh.a != 0: Bd += Hh.a/Hh.L**4*np.einsum('lji,ljk->lik', Hh.CnL, Hh.CnR)
    return (Bd + np.conj(np.swapaxes(Bd, 1, 2)))/2
def make_solver(Hop, tol=1e-10, cnt=None):
    M = Hop.lo(); NA = Hop.NA; Bi = np.linalg.inv(block_diag(Hop.H))
    P = spl.LinearOperator((4*NA, 4*NA), matvec=lambda v: np.matmul(Bi, np.asarray(v).reshape(NA, 4)[:, :, None])[:, :, 0].ravel(), dtype=complex)
    def solve(x):
        if cnt is not None: cnt[0] += 1
        return spl.cg(M, np.asarray(x).ravel(), rtol=tol, maxiter=50000, M=P)[0]
    return solve
def gauge_solver(Gg, tol=1e-10):
    NA = Gg.NA; Bd = block_diag(Gg.Hop.H); dg = np.einsum('li,lij,lj->l', np.conj(Gg.g), Bd, Gg.g).real
    Mx = spl.LinearOperator((NA, NA), matvec=Gg.M, dtype=complex)
    P = spl.LinearOperator((NA, NA), matvec=lambda c: np.asarray(c).ravel()/dg, dtype=complex)
    return lambda c: spl.cg(Mx, np.asarray(c).ravel(), rtol=tol, maxiter=50000, M=P)[0]

def Dlev(Hh, j, v):
    """D_j(z) u = sqrt(w_j 16^j) Pi T_j(z) u  (vector on level-j classes)"""
    U = np.asarray(v).reshape(Hh.NA, 4); (jj, mid, NM, cid, NC) = Hh.lev[j]
    zz = bsum(mid, (Hh.TR[j]*U).sum(1), NM); zc = bsum(cid, zz, NC)
    return np.sqrt(Hh.w[j]*16**j)*(zz - zc[cid]/16)
def Dlev_adj(Hh, j, y):
    """adjoint of Dlev at real momentum (uses TL = conj T for real k)"""
    (jj, mid, NM, cid, NC) = Hh.lev[j]; y = np.asarray(y); yp = y - bsum(cid, y, NC)[cid]/16
    return (np.sqrt(Hh.w[j]*16**j)*np.conj(Hh.TR[j])*yp[mid][:, None]).reshape(-1)
class Lam:
    """Lambda_j = d/dnu D_j(k + i nu e1) at nu = 0 (symmetric difference), and its adjoint"""
    def __init__(s, k, n, th, nu=1e-4, b=1.0):
        s.Hp = Hz(k, n, nu, 0.0, b, th); s.Hm = Hz(k, n, -nu, 0.0, b, th); s.nu = nu; s.n = n
        s.T = [(s.Hp.TR[j] - s.Hm.TR[j])/(2*nu) for j in range(n)]
    def mv(s, j, v):
        H = s.Hp; U = np.asarray(v).reshape(H.NA, 4); (jj, mid, NM, cid, NC) = H.lev[j]
        zz = bsum(mid, (s.T[j]*U).sum(1), NM); zc = bsum(cid, zz, NC); return np.sqrt(H.w[j]*16**j)*(zz - zc[cid]/16)
    def rmv(s, j, y):
        H = s.Hp; (jj, mid, NM, cid, NC) = H.lev[j]; y = np.asarray(y); yp = y - bsum(cid, y, NC)[cid]/16
        return (np.sqrt(H.w[j]*16**j)*np.conj(s.T[j])*yp[mid][:, None]).reshape(-1)
    def gram(s, v, js=None):
        js = range(s.n) if js is None else js
        return sum(s.rmv(j, s.mv(j, v)) for j in js)

# ---- recursion ----
"""exact Gaussian-marginalization recursion (Lemma RC style) for the top-level ratios.
Per subtree ((d+1)-system at top momentum P, residual-free, energy W + a/16^(d+1)|Y|^2) track Gamma = Cov(U, Y), 8x8,
Y = C_{d+1} v (top block field), U = d/dsigma C_{d+1}(q + i sigma e1/2^(d+1)) v (shift sigma of P).
mode 'full': all insertion levels; 'fin': finest-level insertion only (sigma_m sequence)."""
import itertools
LS = np.array(list(itertools.product(range(2), repeat=4))); A0 = 16.0
TD, TC, TM, TI = NS['TD'], NS['TC'], NS['TM'], NS['TI']; Wc = NS['Wc']
def dbeta(q):
    """d/dsigma beta(q + i sigma e1) at sigma = 0 (exact): term e^{i x.q} -> -x_1 e^{i x.q}"""
    ph = np.exp(1j*q@TD.T)*TC*(-TD[:, 0]); B = np.zeros(q.shape[:-1] + (4, 4), complex)
    for t in range(len(TD)): B[..., TM[t], TI[t]] += ph[..., t]
    return B
H_ = lambda X: np.conj(np.swapaxes(X, -1, -2))
def nullb(rr):
    return H_(np.linalg.svd(rr, full_matrices=True)[2][:, 15:, :])
def solveG(R, M, rr):
    Nb = nullb(rr); Mt = H_(Nb)@M@Nb; Mt = (Mt + H_(Mt))/2; R = R@Nb
    G = R@np.linalg.solve(Mt, H_(R)); return (G + H_(G))/2
def base(P, a=A0):
    N = len(P); q = (P[:, None, :] + 2*np.pi*LS)/2
    Bq = beta(q); dB = dbeta(q); W = Wc(q.astype(complex)); gq = np.exp(-1j*q) - 1
    Crow = np.zeros((N, 4, 64), complex); Urow = np.zeros((N, 4, 64), complex); M = np.zeros((N, 64, 64), complex); rr = np.zeros((N, 16, 64), complex)
    for l in range(16):
        Crow[:, :, 4*l:4*l + 4] = Bq[:, l]; Urow[:, :, 4*l:4*l + 4] = dB[:, l]/2
        M[:, 4*l:4*l + 4, 4*l:4*l + 4] = W[:, l]; rr[:, l, 4*l:4*l + 4] = gq[:, l]
    M += a/16*H_(Crow)@Crow; rr -= rr.mean(1, keepdims=True)
    return solveG(np.concatenate([Urow, Crow], 1), M, rr)
def assemble(P, Gc, d, a=A0):
    """children Gc (N,16,8,8) are depth d-1 (d-systems, own a-term a/16^d) at p_m = (P + 2 pi m)/2; returns precision F (N,128,128), rows, rr"""
    N = len(P); ps = (P[:, None, :] + 2*np.pi*LS)/2
    J = np.linalg.inv(Gc); J[:, :, 4:, 4:] -= a/16**d*np.eye(4); Br = beta(ps); dB = dbeta(ps); g = np.exp(-1j*ps) - 1
    F = np.zeros((N, 128, 128), complex); Yr = np.zeros((N, 4, 128), complex); rr = np.zeros((N, 16, 128), complex)
    Ur_full = np.zeros((N, 4, 128), complex); Ur_fin = np.zeros((N, 4, 128), complex)
    for m in range(16):
        F[:, 8*m:8*m + 8, 8*m:8*m + 8] = J[:, m]; Yr[:, :, 8*m + 4:8*m + 8] = Br[:, m]; rr[:, m, 8*m + 4:8*m + 8] = g[:, m]
        Ur_fin[:, :, 8*m:8*m + 4] = Br[:, m]/2; Ur_full[:, :, 8*m:8*m + 4] = Br[:, m]/2; Ur_full[:, :, 8*m + 4:8*m + 8] = dB[:, m]/2
    F += a/16**(d + 1)*H_(Yr)@Yr; rr -= rr.mean(1, keepdims=True)
    return F, Yr, Ur_full, Ur_fin, rr, ps
def Gam(P, d, mode, CHB=1024, CHU=128):
    if d == 0:
        return np.concatenate([base(P[i:i + CHB]) for i in range(0, len(P), CHB)])
    out = []
    for i in range(0, len(P), CHU):
        Pc = P[i:i + CHU]; ch = ((Pc[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
        Gc = Gam(ch, d - 1, mode, CHB, CHU).reshape(len(Pc), 16, 8, 8)
        F, Yr, Uf, Un, rr, _ = assemble(Pc, Gc, d)
        out.append(solveG(np.concatenate([Uf if mode == 'full' else Un, Yr], 1), F, rr))
    return np.concatenate(out)
def top(k, n, w=1.0, a=A0, modes=('full', 'fin')):
    """n >= 2. returns dict T1, T2, rtop (+ parts at the rtop maximizer) from 'full', sig (finest insertion) from 'fin'"""
    k = np.asarray(k, float); p = (k + 2*np.pi*LS)/2; f = np.exp(-1j*p) - 1; df = 0.5*np.exp(-1j*p)*np.array([1., 0, 0, 0])
    c = np.sqrt(w/16**(n - 1)); Pi = np.eye(16) - 1/16; res = {}
    for mode in modes:
        Gc = Gam(p, n - 2, mode).reshape(1, 16, 8, 8)
        F, Yr, Uf, Un, rr, _ = assemble(k[None], Gc, n - 1)
        L1 = np.zeros((16, 128), complex); L2 = np.zeros((16, 128), complex)
        for m in range(16): L1[m, 8*m + 4:8*m + 8] = df[m]; L2[m, 8*m:8*m + 4] = f[m]/2
        L1 = c*Pi@L1; L2 = c*Pi@L2
        Nb = nullb(rr)[0]; Mt = H_(Nb)@F[0]@Nb; Mt = (Mt + H_(Mt))/2
        def lm(Lr, vec=False):
            X = Lr@Nb; ev, V = scl.eigh(H_(X)@X, Mt); return (ev[-1], Nb@V[:, -1]) if vec else ev[-1]
        if mode == 'full':
            res['T1'] = float(lm(L1)); res['T2'] = float(lm(L2)); r, x = lm(L1 + L2, True); res['rtop'] = float(r)
            E = np.vdot(x, F[0]@x).real; a1 = L1@x; a2 = L2@x
            res['parts'] = dict(E1=float(np.vdot(a1, a1).real/E), E2=float(np.vdot(a2, a2).real/E), cross=float(2*np.vdot(a1, a2).real/E))
        else:
            res['sig'] = float(lm(L2))
    return res
if __name__ == '__main__':
    """Usage: python3 check_fiber_rtop_20261219.py [nmax] (default 4, about 10 s; 5 takes about 2 min). Checks r_top values of Section 5m."""
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    ref = {(1, 0): 0.06250, (2, 0): 0.16614, (3, 0): 0.22656, (4, 0): 0.27792, (5, 0): 0.31354,
           (1, 1): 0.07923, (2, 1): 0.13981, (3, 1): 0.19115, (4, 1): 0.23508, (5, 1): 0.26555}
    ok = True; t0 = time.time()
    for kid, k in enumerate([np.array([0.01, 0, 0, 0]), np.array([1.1, 0.4, 2.0, 0.7])]):
        for n in range(2, nmax + 1):   # n >= 2 (n = 1: r_top = T1, from the one-level problem)
            r = top(k, n); ok &= abs(r['rtop'] - ref[(n, kid)]) < 2e-4 and r['T1'] <= ref[(1, kid)] + 1e-9
            print('k%d n%d: T1 %.5f, T2 %.5f, r_top %.5f' % (kid, n, r['T1'], r.get('T2', 0.0), r['rtop']), flush=True)
    print('PASS' if ok else 'FAIL', '(%.0f s)' % (time.time() - t0))

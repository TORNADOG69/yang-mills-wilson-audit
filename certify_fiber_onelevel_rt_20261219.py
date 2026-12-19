"""Certified upper bounds for the two one-level sups of Lemma RT (Fiber-Qn-Uniform-Decay, Section 5m).

  T1^W(k) = sup_{y in S(k)} |Pi(df.y)|^2 / E(y),   mu(k) = sup_{y in S(k)} |y|^2 / E(y),
  E(y) = sum_m y_m^* W(p_m) y_m + (a/16)|sum_m beta(p_m) y_m|^2,  a = 16, w = 1,
  S(k) = ker(Pi F(k)) (top-residual-free), p_m = (k + 2 pi m)/2.

Step 1 (Finsler/penalty). With G = Pi F and any rho > 0, if
     X(k) = Den(k) + rho G^*G - c I  > 0  then mu(k) < 1/c,     (form 'mu')
     X(k) = Den(k) + rho G^*G - Num/t > 0  then T1^W(k) < t.    (form 'T1')
  (on ker G the penalty vanishes). This holds at every k, k = 0 included: no small ball is needed.
Step 2 (Gram structure). X = sum_j L_j^* L_j + X_c with L_1 = blockdiag C(p_m) (96x64), L_2 = sqrt(a/16) B (4x64),
  L_3 = sqrt(rho) Pi F (16x64), X_c = -cI or -Num/t (Num is constant in k). Each L_j is a trig polynomial in s = k/2
  of degree <= 3 per coordinate with real coefficients, so X(-k) = conj X(k): k_1 in [0, pi] suffices
  (and X(k + 2 pi e_mu) is a block permutation of X(k), so [-pi, pi]^4 is the whole torus).
Step 3 (relative box bound). On a box k0 + Delta, |Delta_mu| <= h_mu, put T = X(k0)^{-1/2} (so T^*X(k0)T = I).
  For each factor, L_j(k) T = P_j + E1_j + E2_j with P_j = L_j(k0) T, E1_j = sum_mu Delta_mu d_mu L_j(k0) T.
  Small factors (j = 1, 3; degree 1, one coordinate per term): ||E2_j|| <= e_j = ||T|| sum_n ||c_jn|| (sum_mu |n_mu| h_mu)^2/8 and
    (P+E1+E2)^*(P+E1+E2) >= P^*P + P^*E1 + E1^*P - 2(||P|| + ||E1||) e_j,  ||P_j||^2 <= 1 + ||T^* X_c T||, ||E1_j|| <= ||T|| sum h_mu ||d_mu L_j||.
  Comb factor (j = 2): ||E2|| <= e_B = (1/2) sum_{mu,nu} h_mu h_nu ||d_mu d_nu L_2(k0) T|| + sum_n ||c_n T|| (sum_mu |n_mu| h_mu)^3/48
    (exact norms of 4x64 matrices), and for eps in (0, 1/2]:
    (P+E1+E2)^*(P+E1+E2) >= (1 - eps)(P^*P + P^*E1 + E1^*P) - (1/eps - 1) e_B^2,  eps = e_B/||P||.
  Hence T^*X(k)T >= Z(Delta) - rem with Z affine in Delta. lambda_min(Z(Delta)) is concave in Delta, so its box minimum
  is at one of the 16 corners. min_corners lambda_min(Z) - rem - EPS > 0 gives X(k) > 0 on the whole box.
Double precision with slack EPS (no interval arithmetic), the repo standard of Lemma V1.

Usage: python3 certify_fiber_onelevel_rt_20261219.py FORM TARGET [RHO=4] [N0=16] [PROCS=4] [MAXDEPTH=4]
"""
# ---- one-level matrices (core) ----

import itertools, os, numpy as np, scipy.linalg as scl
REPO = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(REPO, 'check_fiber_qn_uniform_decay_20261216.py')).read()
_ns = {}; exec(_src.split('# ---------- one-step')[0], _ns)
beta, Wc = _ns['beta'], _ns['Wc']
LS = np.array(list(itertools.product(range(2), repeat=4)))
Pi = np.eye(16) - 1/16
Hc = lambda X: np.conj(np.swapaxes(X, -1, -2))
def pieces(K, a=16.0, w=1.0):
    """K (N,4). returns Den, Num, GG = (Pi F)^*(Pi F), each (N,64,64)"""
    K = np.atleast_2d(np.asarray(K, float)); N = len(K); p = (K[:, None, :] + 2*np.pi*LS)/2
    W = Wc(p.astype(complex)); Den = np.zeros((N, 64, 64), complex)
    for m in range(16): Den[:, 4*m:4*m+4, 4*m:4*m+4] = W[:, m]
    Bq = beta(p); B = np.zeros((N, 4, 64), complex)
    for m in range(16): B[:, :, 4*m:4*m+4] = Bq[:, m]
    Den += (a/16)*Hc(B) @ B
    F = np.zeros((N, 16, 64), complex); DF = np.zeros((N, 16, 64), complex)
    for m in range(16):
        F[:, m, 4*m:4*m+4] = np.exp(-1j*p[:, m]) - 1
        DF[:, m, 4*m] = 0.5*np.exp(-1j*p[:, m, 0])
    PF = Pi @ F; PD = Pi @ DF
    Num = w*Hc(PD) @ PD; GG = Hc(PF) @ PF
    h = lambda X: (X + Hc(X))/2
    return h(Den), h(Num), h(GG), F
def restricted(K):
    """exact T1^W(k), mu(k) via null-space restriction"""
    Den, Num, GG, F = pieces(K); out = []
    for i in range(len(Den)):
        Z = scl.null_space(Pi @ F[i]); D = Hc(Z) @ Den[i] @ Z; Nn = Hc(Z) @ Num[i] @ Z
        D = (D + Hc(D))/2; Nn = (Nn + Hc(Nn))/2
        t1 = scl.eigh(Nn, D, eigvals_only=True)[-1]; mu = 1/np.linalg.eigvalsh(D)[0]
        out.append((t1, mu))
    return np.array(out)

# ---- trig-polynomial factors (lfac) ----

import numpy as np, itertools
Cop = _ns['Cop']
def factors(K, a=16.0):
    K = np.atleast_2d(np.asarray(K, float)); N = len(K); p = (K[:, None, :] + 2*np.pi*LS)/2
    C = Cop(p.astype(complex)); Cb = np.zeros((N, 96, 64), complex)
    for m in range(16): Cb[:, 6*m:6*m+6, 4*m:4*m+4] = C[:, m]
    Bq = beta(p); B = np.zeros((N, 4, 64), complex)
    for m in range(16): B[:, :, 4*m:4*m+4] = np.sqrt(a/16)*Bq[:, m]
    F = np.zeros((N, 16, 64), complex)
    for m in range(16): F[:, m, 4*m:4*m+4] = np.exp(-1j*p[:, m]) - 1
    return Cb, B, Pi @ F
def fcoef(NS=8):
    js = np.array(list(itertools.product(range(NS), repeat=4))); S = 2*np.pi*js/NS
    parts = [factors(2*S[i:i+512]) for i in range(0, len(S), 512)]
    fr = np.array([x if x <= NS//2 else x - NS for x in range(NS)]); n = fr[js]; out = []
    for j in range(3):
        Ms = np.concatenate([P[j] for P in parts]); sh = Ms.shape[1:]
        c = np.fft.fftn(Ms.reshape((NS,)*4 + sh), axes=(0, 1, 2, 3)).reshape((-1,) + sh)/NS**4
        cr = np.round(c.real*16)/16; assert np.abs(c - cr).max() < 1e-9   # coefficients are exact multiples of 1/16
        c = cr; nr = np.linalg.norm(c, 2, axis=(1, 2)); keep = nr > 0
        out.append((n[keep].astype(float), c[keep], nr[keep]))
    return out
# ---- certificate ----

import itertools, os, sys, time
import numpy as np
from multiprocessing import Pool
SG = np.array(list(itertools.product([-1, 1], repeat=4)), float)
EPS = 1e-8
G = {}
def setup(form, target, rho):
    (nC, cC, nrC), (nB, cB, nrB), (nP, cP, nrP) = fcoef()
    for c in (cC, cB, cP): assert np.abs(c.imag).max() < 1e-13
    cP = cP*np.sqrt(rho); nrP = nrP*np.sqrt(rho)
    _, Num, _, _ = pieces(np.zeros((1, 4)))
    Xc = -target*np.eye(64) if form == 'mu' else -Num[0]/target
    G.update(form=form, target=target, rho=rho, Xc=Xc, nXc=np.linalg.norm(Xc, 2),
             F=[(nC, cC.real, nrC), (nB, cB.real, nrB), (nP, cP.real, nrP)])
def evalL(K, j):
    """L_j(K) and dL_j/dk_mu (K) from Fourier coefficients. returns (N,r,64), (4,N,r,64)"""
    n, c, _ = G['F'][j]; ph = np.exp(0.5j*K @ n.T)          # (N, nterms)
    L = np.einsum('bt,tij->bij', ph, c)
    dL = np.stack([np.einsum('bt,tij->bij', ph*(0.5j*n[:, m]), c) for m in range(4)])
    return L, dL
def Xmat(K):
    X = G['Xc'].astype(complex)[None].repeat(len(K), 0)
    for j in range(3):
        L, _ = evalL(K, j); X = X + Hc(L) @ L
    return (X + Hc(X))/2
def nrm(A):   # spectral norms of a batch of short-wide matrices (..., r, 64), r <= 16
    return np.sqrt(np.maximum(np.linalg.eigvalsh(A @ Hc(A))[..., -1], 0))
def evalL2(K, j):
    """second derivatives d_mu d_nu L_j(K), (4,4,N,r,64)"""
    n, c, _ = G['F'][j]; ph = np.exp(0.5j*K @ n.T)
    return np.array([[np.einsum('bt,tij->bij', ph*(-0.25*n[:, m]*n[:, v]), c) for v in range(4)] for m in range(4)])
def lower(args):
    K, H = args; N = len(K)
    Ls, dLs = zip(*[evalL(K, j) for j in range(3)])
    X0 = G['Xc'][None] + sum(Hc(L) @ L for L in Ls); X0 = (X0 + Hc(X0))/2
    ev, V = np.linalg.eigh(X0); lam0 = ev[:, 0]
    out = np.full(N, -np.inf)
    ok = lam0 > 1e-6
    if not ok.any(): return out, lam0
    idx = np.where(ok)[0]; ev, V, H2 = ev[idx], V[idx], H[idx]; Ni = len(idx)
    T = V @ (ev[:, :, None]**-0.5 * Hc(V)); nT = ev[:, 0]**-0.5      # T = X0^{-1/2}, ||T||
    Y0 = Hc(T) @ X0[idx] @ T
    Ym = []
    for m in range(4):
        D = sum(Hc(Ls[j][idx]) @ dLs[j][m, idx] for j in range(3)); D = D + Hc(D)
        Ym.append(Hc(T) @ D @ T)
    pbound = np.sqrt(1 + G['nXc']*nT**2)          # ||L_j(k0) T|| <= sqrt(||T^*(X0 - Xc)T||)
    rem = np.zeros(Ni)
    for j in (0, 2):                               # small Gram factors: (P+E1+E2)^*(..) >= lin - 2(||P|| + ||E1||) e
        n, c, nr = G['F'][j]; w = (np.abs(n) @ H2.T).T**2/8
        d = np.stack([nrm(dLs[j][m, idx]) for m in range(4)], 1)*nT[:, None]
        e = (w*nr[None]).sum(1)*nT
        rem += 2*(pbound + (H2*d).sum(1))*e
    # comb factor L_2: E2 = quadratic (centre 2nd derivatives) + cubic remainder; eps-split
    n, c, nr = G['F'][1]
    P = Ls[1][idx] @ T; Q = [dLs[1][m, idx] @ T for m in range(4)]
    D2 = evalL2(K[idx], 1)
    q2 = 0.5*sum(H2[:, m]*H2[:, v]*nrm(D2[m, v] @ T) for m in range(4) for v in range(4))
    cT = (c.reshape(-1, 64)[None] @ T).reshape(Ni, len(n), c.shape[1], 64)
    e3 = (nrm(cT)*((np.abs(n) @ H2.T).T**3/48)).sum(1)
    eB = q2 + e3; p = nrm(P)
    eps = np.clip(eB/np.maximum(p, 1e-3), 1e-12, 0.5)
    rem += (1/eps - 1)*eB**2
    PP = Hc(P) @ P; PQ = [Hc(P) @ Q[m] for m in range(4)]; PQ = [x + Hc(x) for x in PQ]
    best = np.full(Ni, np.inf)
    for s in SG:
        Y = Y0 - eps[:, None, None]*PP + sum((s[m]*H2[:, m])[:, None, None]*(Ym[m] - eps[:, None, None]*PQ[m]) for m in range(4))
        best = np.minimum(best, np.linalg.eigvalsh((Y + Hc(Y))/2)[:, 0])
    out[idx] = best - rem - EPS
    G['dbg'] = (best, rem)
    return out, lam0
def _init(form, target, rho): setup(form, target, rho)
def certify(form, target, rho, N0, procs=4, maxdepth=4, verbose=True, chunk=128):
    lo = np.array([0, -np.pi, -np.pi, -np.pi]); hi = np.array([np.pi]*4)
    div = np.array([N0//2, N0, N0, N0]); w = (hi - lo)/div
    idx = np.array(list(itertools.product(*[range(d) for d in div])))
    K = lo + (idx + 0.5)*w; H = np.tile(w/2, (len(K), 1))
    tot = 0; lammin = np.inf; depth = 0; t0 = time.time(); worst = np.inf
    with Pool(procs, initializer=_init, initargs=(form, target, rho)) as pool:
        while len(K):
            ch = [(K[i:i+chunk], H[i:i+chunk]) for i in range(0, len(K), chunk)]
            res = pool.map(lower, ch, chunksize=2)
            lb = np.concatenate([r[0] for r in res]); lam = np.concatenate([r[1] for r in res])
            tot += len(K); lammin = min(lammin, lam.min()); bad = lb <= 0
            if (~bad).any(): worst = min(worst, lb[~bad].min())
            if verbose: print('  depth %d: %d boxes (h = %.4f), %d split, min centre lambda %.5f, min passed lb %.4f, %.0fs'
                              % (depth, len(K), H[0].max(), bad.sum(), lam.min(), worst, time.time()-t0), flush=True)
            if not bad.any(): return True, tot, lammin, time.time() - t0
            if depth >= maxdepth:
                print('  failing centres (first 5):', np.round(K[bad][:5], 4), 'lb', lb[bad][:5]); return False, tot, lammin, time.time() - t0
            Kb = K[bad]; Hb = H[bad]/2
            K = (Kb[:, None, :] + SG[None]*Hb[:, None, :]).reshape(-1, 4); H = np.repeat(Hb, 16, axis=0); depth += 1
if __name__ == '__main__':
    form = sys.argv[1]; target = float(sys.argv[2])
    rho = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0
    N0 = int(sys.argv[4]) if len(sys.argv) > 4 else 16
    procs = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    md = int(sys.argv[6]) if len(sys.argv) > 6 else 4
    c = 1/target if form == 'mu' else target      # 'mu': X = Den + rho GG - (1/target) I ; 'T1': X = Den + rho GG - Num/target
    setup(form, c, rho)
    rng = np.random.default_rng(7); Kr = rng.uniform(-np.pi, np.pi, (40, 4))
    Den, Num, GG, _ = pieces(Kr); Xref = Den + rho*GG - (c*np.eye(64) if form == 'mu' else Num/c)
    err = np.abs(Xmat(Kr) - Xref).max()
    print('form %s target %g rho %g: factor reconstruction err %.1e; Fourier terms C %d B %d PF %d; max |freq| B %s'
          % (form, target, rho, err, len(G['F'][0][0]), len(G['F'][1][0]), len(G['F'][2][0]), np.abs(G['F'][1][0]).max(0).astype(int)), flush=True)
    assert err < 1e-10
    ok, tot, lammin, dt = certify(form, c, rho, N0, procs=procs, maxdepth=md)
    print(('PASS' if ok else 'FAIL') + ': X(k) > 0 for all k (%d boxes, min centre lambda_min %.5f, %.0f s), so sup_k %s <= %g'
          % (tot, lammin, dt, 'mu' if form == 'mu' else 'T1^W', target))

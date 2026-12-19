"""Certify the one-step variance bound used by Lemma FG / Lemma LV (PR #185, Section 5l).

Claim (b = 1): for every coarse momentum k in [-pi, pi]^4,
    lambda_min( A(k) restricted to ker C(k) ) >= TGT,   so   sup_k v_1(k) <= 1/TGT.
Here A(k) = W(q_l) block diagonal + b D^* Pm D (the one-step fiber form with the gauge term)
and C(k) is the block-spin map, exactly as in check_fiber_extension_gram_20261217.py (Fmat).

Steps.
1. Penalty: on ker C, A = A + t C^*C, so lambda_min(A | ker C) >= lambda_min(A + t C^*C) for any t > 0.
   We use t = 1/8 (the grid minimum is 0.4304 = f(0), the restricted value, already at t = 1/8).
2. M(k) = A + t C^*C is a trig polynomial in s = k/2 of degree <= 3 per coordinate
   (W and the gauge term have degree 1, the block-spin phases have displacements 0..3).
   Sampling on an 8^4 grid in s therefore gives its Fourier coefficients exactly up to rounding.
   All coefficients are real, so M(-k) = conj M(k) and the spectrum is even in k: k_0 in [0, pi] suffices.
3. Boxes: M(k0 + D) = M0 + sum_mu D_mu dM_mu(k0) + R with ||R|| <= (1/2) sum h_mu h_nu B_mu_nu,
   B_mu_nu = sum_n |n_mu n_nu| / 4 ||c_n||. lambda_min(M0 + sum D_mu dM_mu) is concave in D,
   so its minimum over a box is at one of 16 corners. Failing boxes are split in 16.
Double precision throughout (no interval arithmetic); a slack 1e-8 covers eigensolver and
coefficient rounding (both about 1e-12 here).

Usage: python3 certify_fiber_one_step_variance_20261217.py [TGT=0.2] [N0=32]   (about an hour on 4 cores)
"""
import itertools, os, sys, time
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'check_fiber_qn_uniform_decay_20261216.py')).read()
exec(src.split('# ---------- one-step')[0])
LSB = np.array(list(itertools.product(range(2), repeat=4)))
Hc = lambda X: np.conj(np.swapaxes(X, -1, -2))
T_PEN = 0.125

def Mmat(K, b=1.0, t=T_PEN):
    K = np.atleast_2d(K); N = len(K); q = (K[:, None, :] + 2*np.pi*LSB)/2
    W = Wc(q.astype(complex)); A = np.zeros((N, 64, 64), complex)
    for l in range(16): A[:, 4*l:4*l+4, 4*l:4*l+4] = W[:, l]
    D = np.zeros((N, 16, 64), complex)
    for l in range(16): D[:, l, 4*l:4*l+4] = np.exp(-1j*q[:, l]) - 1
    A += b*Hc(D) @ (np.eye(16) - 1/16) @ D
    Bq = beta(q); C = np.zeros((N, 4, 64), complex)
    for l in range(16): C[:, :, 4*l:4*l+4] = Bq[:, l]
    M = A + t*Hc(C) @ C
    return (M + Hc(M))/2, A, C

def restricted_min(K, b=1.0):
    _, A, C = Mmat(K, b)
    P = np.eye(64) - Hc(C) @ np.linalg.solve(C @ Hc(C), C)
    F = P @ A @ P + 10*(np.eye(64) - P); F = (F + Hc(F))/2
    return np.linalg.eigvalsh(F)[:, 0]

def coefficients(NS=8):
    js = np.array(list(itertools.product(range(NS), repeat=4)))
    S = 2*np.pi*js/NS
    Ms = np.concatenate([Mmat(2*S[i:i+512])[0] for i in range(0, len(S), 512)]).reshape((NS,)*4 + (64, 64))
    c = np.fft.fftn(Ms, axes=(0, 1, 2, 3))/NS**4
    fr = np.array([x if x <= NS//2 else x - NS for x in range(NS)])
    n = fr[js]; cc = c.reshape(-1, 64, 64)
    keep = np.linalg.norm(cc, axis=(1, 2)) > 1e-13
    return n[keep].astype(float), cc[keep]

SG = np.array(list(itertools.product([-1, 1], repeat=4)), float)
EPS = 1e-8
G = {}
def setup():
    n, cc = coefficients()
    G['n'] = n; G['cc'] = cc.real.reshape(len(n), -1)
    sp = np.linalg.norm(cc, 2, axis=(1, 2))
    G['B'] = np.array([[(np.abs(n[:, m]*n[:, v])/4*sp).sum() for v in range(4)] for m in range(4)])
    return n, cc

def _ev(X):
    X = X.reshape(-1, 64, 64); X = (X + Hc(X))/2; return np.linalg.eigvalsh(X)[:, 0]

def lower(args):
    K, H = args; n, cc, B = G['n'], G['cc'], G['B']
    ph = 0.5*K @ n.T; Ec, Es = np.cos(ph), np.sin(ph)
    M0 = Ec @ cc + 1j*(Es @ cc)
    Dm = [-(Es*(0.5*n[:, m])) @ cc + 1j*((Ec*(0.5*n[:, m])) @ cc) for m in range(4)]
    lam0 = _ev(M0); best = np.full(len(K), np.inf)
    for s in SG:
        X = M0.copy()
        for m in range(4): X += (s[m]*H[:, m])[:, None]*Dm[m]
        best = np.minimum(best, _ev(X))
    return best - 0.5*np.einsum('bm,mv,bv->b', H, B, H) - EPS, lam0

def certify(TGT, N0, lo=(0, -np.pi, -np.pi, -np.pi), hi=(np.pi,)*4, maxdepth=5, procs=4, verbose=True):
    lo = np.array(lo, float); hi = np.array(hi, float)
    div = np.array([max(1, N0//2) if lo[0] == 0 and hi[0] == np.pi else N0] + [N0]*3)
    w = (hi - lo)/div
    idx = np.array(list(itertools.product(*[range(d) for d in div])))
    K = lo + (idx + 0.5)*w; H = np.tile(w/2, (len(K), 1))
    tot = 0; lammin = np.inf; depth = 0; t0 = time.time()
    with Pool(procs, initializer=setup) as pool:
        while len(K):
            ch = [(K[i:i+512], H[i:i+512]) for i in range(0, len(K), 512)]
            res = pool.map(lower, ch, chunksize=4)
            lb = np.concatenate([r[0] for r in res]); lam = np.concatenate([r[1] for r in res])
            tot += len(K); lammin = min(lammin, lam.min()); bad = lb < TGT
            if verbose: print('  depth %d: %d boxes, %d split, min centre %.5f, %.0fs' % (depth, len(K), bad.sum(), lam.min(), time.time()-t0), flush=True)
            if not bad.any(): return True, tot, lammin
            if depth >= maxdepth: return False, tot, lammin
            Kb = K[bad]; Hb = H[bad]/2
            K = (Kb[:, None, :] + SG[None]*Hb[:, None, :]).reshape(-1, 4); H = np.repeat(Hb, 16, axis=0); depth += 1

if __name__ == '__main__':
    os.environ.setdefault('OMP_NUM_THREADS', '1')
    TGT = float(sys.argv[1]) if len(sys.argv) > 1 else 0.2
    N0 = int(sys.argv[2]) if len(sys.argv) > 2 else 32
    n, cc = setup()
    rng = np.random.default_rng(7); Kr = rng.uniform(-np.pi, np.pi, (40, 4))
    rec = np.einsum('bn,nij->bij', np.exp(0.5j*Kr @ n.T), cc)
    print('Fourier terms %d, max |freq| %s, imag part %.1e, reconstruction err %.1e'
          % (len(n), np.abs(n).max(0).astype(int), np.abs(cc.imag).max(), np.abs(rec - Mmat(Kr)[0]).max()))
    assert np.abs(n).max() <= 3 and np.abs(cc.imag).max() < 1e-12 and np.abs(rec - Mmat(Kr)[0]).max() < 1e-10
    lp = np.linalg.eigvalsh(Mmat(Kr)[0])[:, 0]; lr = restricted_min(Kr)
    print('penalty <= restricted on samples: %s (min gap %.2e)' % ((lp <= lr + 1e-12).all(), (lr - lp).min()))
    ok, tot, lammin = certify(TGT, N0)
    print(('PASS' if ok else 'FAIL') + ': lambda_min(A + C^*C/8) >= %.3f for all k (%d boxes, min centre %.5f), so sup v_1 <= %.3f at b = 1'
          % (TGT, tot, lammin, 1/TGT))

"""Section 5m, Lemma P' (checked numbers). ||K||/nu and ||K_loc||/nu with K = H^-1/2 (H(z) - H) H^-1/2, a = 16, b = 1,
nu = 0.05, k = (0.01, 0, 0, 0), theta in {1, 0.7}, n = 1..3 (n = 3 iterative: Lanczos with CG inner solves).
K_loc drops the coarse term (a = 0 in the difference). Usage: python3 check_fiber_lemma_pprime_20261218.py [nmax]. About 2 minutes."""
import os, sys, time, numpy as np, scipy.sparse.linalg as spl
_s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_fiber_qn_uniform_decay_20261216.py')).read()
NS = {}; exec(_s[:_s.index('ok_all = True')], NS); Hz = NS['Hz']
def knorm(k, n, th, nu=0.05, loc=False):
    H = Hz(k, n, 0.0, 16.0, 1.0, th); aa = 0.0 if loc else 16.0
    Hp, Hm, H0 = Hz(k, n, nu, aa, 1.0, th), Hz(k, n, -nu, aa, 1.0, th), Hz(k, n, 0.0, aa, 1.0, th); N = 4*H.NA
    M = spl.LinearOperator((N, N), matvec=H.mv, dtype=complex)
    Hinv = lambda x: spl.cg(M, np.asarray(x).ravel(), rtol=1e-10, maxiter=20000)[0]
    def A(v):
        v = np.asarray(v).ravel(); y = Hinv(Hp.mv(v) - H0.mv(v)); return Hm.mv(y) - H0.mv(y)
    w = spl.eigsh(spl.LinearOperator((N, N), matvec=A, dtype=complex), k=1, M=M,
                  Minv=spl.LinearOperator((N, N), matvec=Hinv, dtype=complex), which='LA', tol=1e-6, return_eigenvectors=False)
    return float(np.sqrt(w[0]))/nu
nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 3; k = np.array([0.01, 0, 0, 0]); t0 = time.time(); ok = True
for th in (1.0, 0.7):
    K = [knorm(k, n, th) for n in range(1, nmax + 1)]; Kl = [knorm(k, n, th, loc=True) for n in range(1, nmax + 1)]
    print('theta %.1f: ||K||/nu %s, ||K_loc||/nu %s' % (th, np.round(K, 4), np.round(Kl, 4)))
    ok &= max(K) < 2.5 and K[-1] <= K[0] + 1e-6 and max(Kl) < 0.75
print('PASS' if ok else 'FAIL', '(%.0f s)' % (time.time() - t0))

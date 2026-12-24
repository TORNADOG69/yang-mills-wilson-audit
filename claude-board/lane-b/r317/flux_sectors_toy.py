"""Lane B: electric-flux sectors in the two-loop SU(2) toy (1x1 spatial torus, 2+1D).
Center twist x_i -> -x_i acts on phi_{j1 j2 J} by (-1)^(2 j_i), so flux sector e = (2j1 mod 2, 2j2 mod 2).
Prints per-sector top eigenvalue: a*E_e - a*E_0 (flux energy) against the e=0 mass gap a*Delta_0.
Usage: python3 -I flux_sectors_toy.py TJ"""
import sys, numpy as np
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else '6']
exec(open(__file__.replace('flux_sectors_toy.py', '_toy_lib.py')).read())
nrm = np.diag(Gram); Phi = vals/np.sqrt(nrm)
th1 = TH[G[:, 0]]; th2 = TH[G[:, 1]]; uu = u[G[:, 2]]
t3 = np.cos(th1)*np.cos(th2)-np.sin(th1)*np.sin(th2)*uu
plaq = 2*(np.cos(th1)**2+np.cos(th2)**2+t3**2)-4*np.cos(th1)*np.cos(th2)*t3-1
sec = np.array([(tj1 % 2, tj2 % 2) for tj1, tj2, J, P in basis])
for beta, alpha in [(0.5, .25), (1.0, .5), (2.3, 1.15), (3.0, 1.5)]:
    cvec = np.array([cj(tj1, beta)*cj(tj2, beta) for tj1, tj2, J, P in basis])
    Mon = Phi.T @ (W[:, None]*np.exp(alpha*plaq)[:, None]*Phi)
    T = Mon @ np.diag(cvec) @ Mon
    leak = max(np.abs(T[np.ix_((sec != s).any(1), (sec == s).all(1))]).max() for s in [(0, 0), (1, 0), (0, 1), (1, 1)])
    out = {}
    for s in [(0, 0), (1, 0), (0, 1), (1, 1)]:
        idx = np.where((sec == s).all(1))[0]; ev = np.linalg.eigvalsh(T[np.ix_(idx, idx)])
        out[s] = ev[::-1][:2]
    l0 = out[(0, 0)][0]
    print(f"beta={beta} alpha={alpha}: mass gap a*D0={-np.log(out[(0,0)][1]/l0):.4f} | flux energies a*(E_e-E_0): "
          + ", ".join(f"e={s}: {-np.log(out[s][0]/l0):.4f}" for s in [(1, 0), (0, 1), (1, 1)])
          + f" | sector leak {leak:.1e}")

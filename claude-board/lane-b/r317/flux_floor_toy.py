"""Lane B: thermal electric-flux floor in the two-loop SU(2) toy (2+1D, 1x1 spatial torus).
Connected plaquette correlator on a ring of period P, full gauge-invariant space vs e=0 sector only.
C(u) = Tr(T^(P-u) F T^u F)/Z - (Tr(T^P F)/Z)^2. Usage: python3 -I flux_floor_toy.py TJ"""
import sys, numpy as np
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else '6']
exec(open(__file__.replace('flux_floor_toy.py', '_toy_lib.py')).read())
nrm = np.diag(Gram); Phi = vals/np.sqrt(nrm)
th1 = TH[G[:, 0]]; th2 = TH[G[:, 1]]; uu = u[G[:, 2]]
t3 = np.cos(th1)*np.cos(th2)-np.sin(th1)*np.sin(th2)*uu
plaq = 2*(np.cos(th1)**2+np.cos(th2)**2+t3**2)-4*np.cos(th1)*np.cos(th2)*t3-1
sec0 = np.array([tj1 % 2 == 0 and tj2 % 2 == 0 for tj1, tj2, J, P in basis])
Fm = Phi.T @ (W[:, None]*plaq[:, None]*Phi)
def corr(T, F, P):
    lam, V = np.linalg.eigh(T); lam = np.clip(lam, 1e-300, None); Fv = V.T @ F @ V
    w = lam/lam.max(); Z = (w**P).sum(); m = (w**P*np.diag(Fv)).sum()/Z
    return np.array([((w[:, None]**(P-uu_))*(w[None, :]**uu_)*Fv**2).sum()/Z - m*m for uu_ in range(P//2+1)])
for beta, alpha in [(1.0, .5), (2.3, 1.15)]:
    cvec = np.array([cj(tj1, beta)*cj(tj2, beta) for tj1, tj2, J, P in basis])
    Mon = Phi.T @ (W[:, None]*np.exp(alpha*plaq)[:, None]*Phi); T = Mon @ np.diag(cvec) @ Mon
    for P in [8, 12, 16]:
        Cf = corr(T, Fm, P); i0 = np.where(sec0)[0]; C0 = corr(T[np.ix_(i0, i0)], Fm[np.ix_(i0, i0)], P)
        rf = Cf[1:]/Cf[:-1]; r0 = C0[1:]/C0[:-1]
        print(f"beta={beta} P={P}: ratio C(u+1)/C(u), full: " + " ".join(f"{x:.3f}" for x in rf)
              + " | e=0 only: " + " ".join(f"{x:.3f}" for x in r0))

print("--- #210 filtered second difference F(t)=C(t-1)+C(t+1)-2C(t), ratios F(u+1)/F(u), u=1..P/2-1")
for beta, alpha in [(1.0, .5), (2.3, 1.15)]:
    cvec = np.array([cj(tj1, beta)*cj(tj2, beta) for tj1, tj2, J, P in basis])
    Mon = Phi.T @ (W[:, None]*np.exp(alpha*plaq)[:, None]*Phi); T = Mon @ np.diag(cvec) @ Mon
    for P in [12, 16, 24]:
        out = []
        for name, TT, FF in [("full", T, Fm), ("e=0", T[np.ix_(np.where(sec0)[0], np.where(sec0)[0])], Fm[np.ix_(np.where(sec0)[0], np.where(sec0)[0])])]:
            C = corr(TT, FF, P); C = np.r_[C, C[-2::-1]]   # extend by symmetry to 0..P
            F = np.array([C[t-1]+C[t+1]-2*C[t] for t in range(1, P//2+1)])
            out.append(name+": "+" ".join(f"{x:.3f}" for x in F[1:]/F[:-1]))
        print(f"beta={beta} P={P}: "+" | ".join(out))

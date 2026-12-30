# H -> infinity at fixed family and fixed state space: E_N vs near book term.
import sys; sys.path.insert(0,"<home>")
import numpy as np
import ident94 as I
np.set_printoptions(precision=3)
T,Om=I.chain(5,sym=True); I.Om=Om
J=np.eye(5)[::-1]; o=I.rng.normal(size=5); o=o-J@o   # odd source
s,t0,N=1,2,2
def rq(X,D):  # extreme generalized eigenvalues of X relative to D
    w,U=np.linalg.eigh(D); Dm=U@np.diag(w**-.5)@U.T; e=np.linalg.eigvalsh(Dm@X@Dm); return e.min(),e.max()
print(' H  delta     E_A/D_A(max)  Bnear/D_A(min,max)   Lfar/D_A(max)  Bfar/D_A(min,max)  E_E/D_E(max)  |E_A-Bnear|/D_A')
for H in [6,8,10,14,20,28,40]:
    r=I.run(T,o,s,H,t0,N); D=r['D_A']
    print(f"{H:3d} {r['delta']:.2e}  {rq(r['E_A'],D)[1]:.3e}   {rq(r['Bnear'],D)[0]:+.2e},{rq(r['Bnear'],D)[1]:+.2e}   {rq(r['Lfar'],D)[1]:.3e}   {rq(r['Bfar'],D)[0]:+.2e},{rq(r['Bfar'],D)[1]:+.2e}   {rq(r['E_E'],r['D_E'])[1]:.3e}   {np.abs(np.linalg.eigvalsh(np.linalg.inv(np.linalg.cholesky(D))@(r['E_A']-r['Bnear'])@np.linalg.inv(np.linalg.cholesky(D)).T)).max():.2e}")
ev=np.sort(np.linalg.eigvalsh(T))[::-1]; print('spectrum',ev)

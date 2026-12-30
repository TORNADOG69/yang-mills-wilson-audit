# Lemma (V): |E_xi| = |E[(1-a/b) v_xi^2]| <= ||r_xi||_inf * sqrt(delta_book) * sqrt(E v_xi^2),
# delta_book = E(a-b)^2 = Z_{P-2d}/Z_P + Z_{P+2d}/Z_P - 2 >= 0.  Also the 2-state bad direction vs 1-R.
import numpy as np
mp=np.linalg.matrix_power; rng=np.random.default_rng(11); worst=-1; wd=0
for t in range(400):
    n=rng.integers(3,9); H=int(rng.integers(2,7)); d=int(rng.integers(1,H)); P=2*H
    A=rng.random((n,n))**3+.01; T=A@A.T; T/=np.linalg.eigvalsh(T)[-1]; ev,U=np.linalg.eigh(T); Om=U[:,-1]*np.sign(U[:,-1].sum())
    Z=np.trace(mp(T,P)); sq=np.sqrt(Z); O2=np.outer(Om,Om); pp=np.outer(Om**2,Om**2)
    a=mp(T,H-d)/(sq*O2); b=mp(T,H+d)/(sq*O2)
    dl=np.trace(mp(T,P-2*d))/Z+np.trace(mp(T,P+2*d))/Z-2; dl2=(pp*(a-b)**2).sum(); wd=max(wd,abs(dl-dl2))
    for s in range(5):
        M=sum(rng.normal()*mp(T,k)@np.diag(rng.normal(size=n))@mp(T,H-k) for k in range(H+1))
        v=mp(T,d)@M/(sq*O2); r=v/b; E=(pp*(1-a/b)*v*v).sum()
        den=np.abs(r).max()*np.sqrt(max(dl,0))*np.sqrt((pp*v*v).sum())
        if den>1e-13: worst=max(worst,abs(E)/den)
        elif abs(E)>1e-12: print("VIOLATION at zero delta",E)
print('delta_book identity err',wd,'; max |E|/(||r||inf sqrt(delta) sqrt(Ev^2)) =',worst,'(<=1 required)')
lam=0.9; d=1
for H in [2,4,8,16,32]:
    R=(1+lam**(2*H+2*d))/(1+lam**(2*H)); Rm=(1+lam**(2*H-2*d))/(1+lam**(2*H))
    DF=lam**(2*H)*(1-lam**(2*d))/(1-lam**(2*H+2*d)); print(f'2-state lam={lam} H={H}: bad-direction D/F={DF:.4e}  1-R={1-R:.4e}  delta_book={Rm+R-2:.4e}  L=0')

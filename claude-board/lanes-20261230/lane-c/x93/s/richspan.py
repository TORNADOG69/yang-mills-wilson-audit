# Full source-span test on a literal finite-state transfer (oscillator on a grid): sources = bounded local bin
# indicators of phi inserted at any depth k=0..H. kappa*(eta) = min L/D over directions with D >= eta*F.
import numpy as np, sys
sys.path.insert(0,'.')
from gridcheck import gridT
mp=np.linalg.matrix_power
def mats(T,Om,H,d,srcs):
    n=len(Om); P=2*H; Z=np.trace(mp(T,P)); sq=np.sqrt(Z); O2=np.outer(Om,Om); pp=np.outer(Om**2,Om**2)
    ab=mp(T,H-d)/mp(T,H+d); Kd=mp(T,d)
    Ms=np.array([mp(T,k)@np.diag(o)@mp(T,H-k) for (k,o) in srcs])
    U=(Ms/(sq*O2)).reshape(len(srcs),-1); V=(np.einsum('ab,sbc->sac',Kd,Ms)/(sq*O2)).reshape(len(srcs),-1)
    p=pp.ravel(); F=(U*p)@U.T; D=F-(V*(p*ab.ravel()))@V.T; L=F-(V*p)@V.T
    return F,D,L,(pp*np.abs(ab-1)).sum()
def kap_thr(L,D,F,eta):
    wF,UF=np.linalg.eigh(F); keep=wF>1e-12*wF.max(); B=UF[:,keep]/np.sqrt(wF[keep])
    Dw=B.T@D@B; Lw=B.T@L@B; wd,Ud=np.linalg.eigh((Dw+Dw.T)/2); s=wd>=eta
    if s.sum()==0: return np.nan
    C=Ud[:,s]/np.sqrt(wd[s]); return np.linalg.eigvalsh(C.T@Lw@C).min()
if __name__=='__main__':
  for mu2,H,d,nb in [(4.0,4,1,10),(0.5,4,1,10),(0.5,8,2,10),(0.05,4,1,12),(0.05,8,2,12),(0.005,4,1,12),(0.005,8,2,12),(0.0005,6,2,12)]:
    om=np.arccosh(1+mu2/2); G=160 if mu2>0.01 else 240
    width=np.sqrt((1/(2*np.sinh(om)))*(1+2/(np.exp(om*2*H)-1))); h=12*width/G
    x,T,Om,ev=gridT(mu2,G,h)
    e=np.linspace(-2.5*width,2.5*width,nb+1); bins=[((x>=e[i])&(x<e[i+1])).astype(float) for i in range(nb)]
    srcs=[(k,o) for k in range(H+1) for o in bins]
    F,D,L,abdev=mats(T,Om,H,d,srcs)
    out=[f'{kap_thr(L,D,F,eta):.3f}' for eta in [1e-1,1e-2,1e-3,1e-4]]
    print(f'lam1={np.exp(-om):.4f} omega*P={om*2*H:.3f} H={H} d={d} dim={len(srcs)}: kappa* at D/F>=1e-1,1e-2,1e-3,1e-4: {out}  E|a/b-1|={abdev:.3f}',flush=True)

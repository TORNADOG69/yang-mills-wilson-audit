import numpy as np, sys; sys.path.insert(0,'.')
import importlib, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gridcheck import gridT
from richspan import mats, kap_thr
for mu2 in [0.05,0.005]:
  for H,d in [(4,1),(8,2),(16,2),(24,2),(32,2)]:
    om=np.arccosh(1+mu2/2); G=160 if mu2>0.01 else 200; P=2*H; l=np.exp(-om)
    width=np.sqrt((1/(2*np.sinh(om)))*(1+2/(np.exp(om*P)-1))); h=12*width/G
    x,T,Om,ev=gridT(mu2,G,h); nb=12
    e=np.linspace(-2.5*width,2.5*width,nb+1); bins=[((x>=e[i])&(x<e[i+1])).astype(float) for i in range(nb)]
    srcs=[(k,o) for k in range(0,H+1,max(1,H//8)) for o in bins]
    F,D,L,abdev=mats(T,Om,H,d,srcs)
    delta=(1-l**P)/(1-l**(P-2*d))+(1-l**P)/(1-l**(P+2*d))-2
    wF,UF=np.linalg.eigh(F); B=UF[:,wF>1e-12*wF.max()]/np.sqrt(wF[wF>1e-12*wF.max()])
    Erel=np.abs(np.linalg.eigvalsh(B.T@(D-L)@B)).max()
    print(f'lam={l:.4f} omega*P={om*P:.2f} H={H} d={d}: delta_book={delta:.2e} max|D-L|/F={Erel:.2e} kappa*(D/F>=1e-2)={kap_thr(L,D,F,1e-2):.3f} (>=1e-4)={kap_thr(L,D,F,1e-4):.3f} max D/F={np.linalg.eigvalsh(B.T@D@B).max():.3f}',flush=True)

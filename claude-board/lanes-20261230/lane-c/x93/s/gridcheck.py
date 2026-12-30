# Finite-state (position grid) oscillator transfer matrix: literal check of quad.py / gauss.py Wick formulas,
# plus the factor a/b and the marked TV term E[u^2|a/w-1|]/(2F) of Dot's auxiliary comparison.
import numpy as np, sys
sys.path.insert(0,'.')
from gauss import blocks, modes, kap
import quad
mp=np.linalg.matrix_power
def gridT(mu2,G,h):
    x=(np.arange(G)-(G-1)/2)*h
    T=h*np.exp(-(x[:,None]-x[None,:])**2/2-mu2*(x[:,None]**2+x[None,:]**2)/4)
    ev,U=np.linalg.eigh(T); T/=ev[-1]; Om=U[:,-1]*np.sign(U[:,-1].sum()); return x,T,Om,ev[::-1]/ev[-1]
def dot_quantities(T,Om,H,d,Olist):
    n=len(Om); P=2*H; Z=np.trace(mp(T,P)); sq=np.sqrt(Z); O2=np.outer(Om,Om); pp=np.outer(Om**2,Om**2)
    KH=mp(T,H); a=mp(T,H-d)/(sq*O2); b=mp(T,H+d)/(sq*O2); w=KH/(sq*O2); Kd=mp(T,d)
    Ms=[mp(T,k)@np.diag(o)@mp(T,H-k) for (k,o) in Olist]
    u=[M/(sq*O2) for M in Ms]; v=[Kd@M/(sq*O2) for M in Ms]
    E=lambda f:(pp*f).sum(); ns=len(Ms)
    F=np.array([[E(u[i]*u[j]) for j in range(ns)] for i in range(ns)])
    D=np.array([[E(u[i]*u[j])-E(a/b*v[i]*v[j]) for j in range(ns)] for i in range(ns)])
    L=np.array([[np.trace(Ms[i].T@(np.eye(n)-mp(T,2*d))@Ms[j])/Z for j in range(ns)] for i in range(ns)])
    # marked TV per source (triple sum via Doob)
    doob=Kd*Om[None,:]/Om[:,None]; base=(Om**2)[:,None,None]*doob[:,:,None]*(Om**2)[None,None,:]
    TV=[0.5*(base*(u[i]**2)[:,None,:]*np.abs(a[None,:,:]/w[:,None,:]-1)).sum()/F[i,i] for i in range(ns)]
    ab=a/b; return F,D,L,TV,(pp*np.abs(ab-1)).sum(),Z
for mu2,H,d in [(4.0,4,1),(4.0,6,2),(0.5,4,1),(0.5,8,2),(0.05,4,1)]:
    om=np.arccosh(1+mu2/2); G=150 if mu2>0.3 else 260; width=np.sqrt(1/(2*np.sinh(om))*(1+2/(np.exp(om*2*H)-1)))
    h=12*width/G
    x,T,Om,ev=gridT(mu2,G,h)
    lam_num=ev[1]; 
    ks=list(range(H))
    c=np.sum(x**2*Om**2)  # vacuum <phi^2>; centering constant irrelevant for D, relevant for L
    # centre quadratic at the PERIODIC mean <phi^2>_P
    Z=np.trace(mp(T,2*H)); cP=np.trace(np.diag(x**2)@mp(T,2*H))/Z
    Fq,Dq,Lq,TVq,abdev,_=dot_quantities(T,Om,H,d,[(k,x**2-cP) for k in ks])
    Fl,Dl,Ll,TVl,_,_=dot_quantities(T,Om,H,d,[(k,x) for k in ks])
    # Wick formulas with a single mode of frequency om (N=1)
    import types
    om_arr=np.array([om])
    Dg,Lg,Fg,_,_=blocks(om,H,d,np.exp(np.log((1-np.exp(-om*2*H))/(1-np.exp(-om*(2*H+2*d))))))
    qm=quad.modes; quad.modes=lambda N,m,anti: om_arr
    R,Dw,Lw,Fw,_,_=quad.run(1,0,False,H,d); quad.modes=qm
    print(f'mu2={mu2} omega={om:.3f} (grid lam1 {lam_num:.5f} vs e^-om {np.exp(-om):.5f}) H={H} d={d}')
    print(f'   linear: |D_grid-D_wick|={np.abs(Dl-Dg).max():.1e} |L|={np.abs(Ll-Lg).max():.1e} |F|={np.abs(Fl-Fg).max():.1e} (scale {Fl.max():.2e})')
    print(f'   quad  : |D_grid-D_wick|={np.abs(Dq-Dw).max():.1e} |L|={np.abs(Lq-Lw).max():.1e} |F|={np.abs(Fq-Fw).max():.1e} (scale {Fq.max():.2e})')
    print(f'   kappa* lin={kap(Ll,Dl):.4f} quad={kap(Lq,Dq):.4f};  E_base|a/b-1|={abdev:.3e};  marked TV (lin, k=0..): {np.round(TVl,4)}; (quad): {np.round(TVq,4)}')

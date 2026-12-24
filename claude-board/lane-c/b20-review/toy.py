import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh
def run(g,eta=0.25,om=1.0,lam=0.3,mu=0.1,n=4000,Gamp=0.3):
    r=g**(1-eta); x=np.linspace(-r,r,n+2); h=x[1]-x[0]; xi=x[1:-1]
    xm=(x[:-1]+x[1:])/2; G=1+Gamp*np.sin(3*xm/r)**2      # metric at midpoints, 1<=G<=1.3
    Vp=(om**2/(2*g*g))*xi**2+(lam/g**2)*xi**3+(mu/g**2)*xi**4
    th=2*lam*r/om**2   # cubic: |lam x^3|<= lam r x^2 = th*(om^2 x^2/2)
    assert np.all(Vp>=(1-th)*om**2*xi**2/(2*g*g)-1e-12)
    # T = -(g^2/2) d/dx G d/dx with Dirichlet: stiffness
    main=(g*g/2)*(G[:-1]+G[1:])/h**2; off=-(g*g/2)*G[1:-1]/h**2
    T=diags([off,main,off],[-1,0,1]).tocsr()
    F=T+diags(Vp)
    E,v=eigsh(F,k=1,sigma=0,which='LM'); E=E[0]; phi=v[:,0]/np.sqrt(h); 
    nrm=lambda f: np.sqrt(h*np.sum(f*f))
    Tphi=T@phi; lhs=nrm(F@phi)**2
    cross=2*h*np.sum(Tphi*Vp*phi)
    # IBP version: g^2 sum V' G dphi^2 + g^2 sum phi dV' G dphi on midpoints (discrete)
    ph=np.concatenate([[0],phi,[0]]); dph=np.diff(ph)/h; Vfull=np.concatenate([[Vp[0]*0+(om**2/(2*g*g))*r**2],Vp,[0]])
    Vfull=(om**2/(2*g*g))*x**2+(lam/g**2)*x**3+(mu/g**2)*x**4
    ibp=(g*g/2)*h*np.sum(G*dph*np.diff(Vfull*ph)/h)*2
    Cgrad=np.max(np.abs(np.gradient(Vp,xi))/np.maximum(np.abs(xi),1e-12))*g*g
    B=np.sqrt(E*E+2*Cgrad*E*np.sqrt(np.max(1/G))/np.sqrt((1-th)*om**2))
    x2=nrm(xi**2*phi); bound=2*g*g*B/((1-th)*om**2)
    return dict(g=g,E=E,identity_err=lhs-(nrm(Tphi)**2+nrm(Vp*phi)**2+cross),cross=cross,ibp=ibp,
                VpNorm=nrm(Vp*phi),B=B,x2=x2,bound=bound,x2_over_g2=x2/g**2)
for g in [0.2,0.1,0.05,0.02]:
    d=run(g); print({k:(round(v,6) if isinstance(v,float) else v) for k,v in d.items()})

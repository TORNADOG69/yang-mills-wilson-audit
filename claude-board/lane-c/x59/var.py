import numpy as np
from scipy.optimize import brentq
def nu(Ls, mG=3.7, glue=((5.5,5),), trans=False, extra=(), kmax=8, ngexc=False):
    l=2*Ls; n=Ls
    ks=np.arange(-kmax,kmax+1); K=np.array(np.meshgrid(ks,ks,ks)).reshape(3,-1).T
    p2=(2*np.pi/l)**2*(K**2).sum(1)
    nu0=np.exp(-n*np.sqrt(mG**2+p2)).sum()
    for m,g in tuple(glue)+tuple(extra): nu0+=g*np.exp(-n*np.sqrt(m**2+p2)).sum()
    k2=np.array(np.meshgrid(ks,ks)).reshape(2,-1).T
    fl=0
    for e,mult in [((1,0,0),1)]*3+[((1,1,0),2)]*3+[((1,1,1),4)]:
        R=l*np.sqrt(sum(e)); E0sq=R**2-np.pi/3
        if trans:
            # transverse momenta: lattice of momenta orthogonal-ish; approximate with 2D grid spacing 2pi/l (axis case); for diagonal use same (crude)
            pt2=(2*np.pi/l)**2*(k2**2).sum(1)
            Es=np.sqrt(E0sq+pt2)
            fl+=mult*np.exp(-n*Es).sum()
        else:
            fl+=mult*np.exp(-n*np.sqrt(E0sq))
        if ngexc:
            # first NG excited level N=Ntilde=1 (zero long. momentum): E=sqrt(R^2+4pi(2-1/6)... ) with sigma=1, D=4: E^2=R^2+4pi(N+Nt-(D-2)/12)
            for (N,Nt,deg) in [(1,1,4),(1,0,2),(0,1,2)]:
                p=2*np.pi*(N-Nt)/R
                E2=R**2+4*np.pi*(N+Nt-1/6)+p**2
                fl+=mult*deg*np.exp(-n*np.sqrt(E2))
    return nu0, fl
def report(tag, **kw):
    f=lambda L: 2*np.log1p(sum(nu(L,**kw)))-0.022
    Lc=brentq(f,1.2,3.5); a,b=nu(Lc,**kw); a2,b2=nu(2.0,**kw)
    print(f"{tag:42s} L*={Lc:.3f} flux share at L* {b/(a+b):.0%} ; at L=2: nu0={a2:.2e} nuf={b2:.2e} share {b2/(a2+b2):.0%}")
report("as X59")
report("+torelon transverse momenta",trans=True)
report("+transverse +NG excited",trans=True,ngexc=True)
ext=((6.0,1),(6.3,5),(6.0,1),(7.0,3))  # 0-+,2-+,0++*,1+- rough
report("+extra glueballs",extra=ext)
report("all of the above",trans=True,ngexc=True,extra=ext)
report("mG=3.4, all",mG=3.4,trans=True,ngexc=True,extra=ext)
report("mG=4.0, all",mG=4.0,trans=True,ngexc=True,extra=ext)
report("no Luscher term (E=R), trans",trans=True)  # placeholder same

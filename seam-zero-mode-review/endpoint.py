# endpoint angle of the seam path (alpha=0 -> beta): cos = Z_cyl(2k)/(Z_cyl(k) sqrt(Z_per(2k))), k slices per copy.
# (1) identity on a random positive model; (2) free transverse Maxwell, all modes, k x S^3; (3) one-plaquette SU(2)-like chain with exact characters
import numpy as np
rng=np.random.default_rng(1); N=12
A=rng.random((N,N)); R=A@A.T; Q,_=np.linalg.qr(rng.normal(size=(N,N)-np.array([0,0]))) ; w,V=np.linalg.eigh(R); Rh=V*np.sqrt(w)@V.T
B=rng.random((N,N)); K=B@B.T; X=Rh@K@Rh; one=np.ones(N); u0=np.outer(Rh@one,Rh@one); ang=(u0*X).sum()/np.linalg.norm(u0)/np.linalg.norm(X)
ev=np.linalg.eigvalsh(X)[::-1]; nu=(ev[1:]**2).sum()/ev[0]**2
print('identity',ang,(one@R@K@R@one)/(one@R@one)/np.sqrt(np.trace(R@K@R@K)),' bound 1/sqrt(1+nu)=',1/np.sqrt(1+nu))
def maxwell(k,S,beta=1.,alphas=None):
    q=2*np.pi*np.arange(S)/S; l=2-2*np.cos(q); L=(l[:,None,None]+l[None,:,None]+l[None,None,:]).ravel(); u,c=np.unique(np.round(L[L>1e-12],10),return_counts=True)
    lc=0; nu=0; low=None
    for lam,m in zip(u,c):
        kap=np.arccosh(1+lam/2); r=k-1
        if r: a=beta*(np.sinh(kap)/np.tanh(r*kap)+lam/2); b=beta*np.sinh(kap)/np.sinh(r*kap)
        else: a=None
        def M(cop,per,al):
            n=2*cop; X=np.zeros((n,n))
            for i in range(cop):
                x,y=2*i,2*i+1; X[x,x]+=a; X[y,y]+=a; X[x,y]-=b; X[y,x]-=b
            for i in range(cop if per else cop-1):
                p,s=2*i+1,(2*i+2)%n; X[p,p]+=al; X[s,s]+=al; X[p,s]-=al; X[s,p]-=al
            return X
        d=lambda X:np.linalg.slogdet(X)[1]
        v=-.5*d(M(2,0,beta))+.5*d(M(1,0,beta))+.25*d(M(2,1,beta)); lc+=2*m*v; nu+=-2*m*np.log1p(-np.exp(-2*k*kap))
        if low is None: low=np.degrees(np.arccos(np.exp(v)))
    return lc,nu,low
for S,k in ((8,4),(16,8),(32,16),(64,32),(32,8),(32,32),(32,48)):
    lc,nu,low=maxwell(k,S); c=np.exp(lc); print(f'S={S} k={k}: endpoint cos {c:.4f} angle {np.degrees(np.arccos(c)):.2f} deg (allowed 6.00), lowest mode alone {low:.2f}; log(1+nu(2k)) {nu:.4f}, bound cos<= {np.exp(-nu/2):.4f}')

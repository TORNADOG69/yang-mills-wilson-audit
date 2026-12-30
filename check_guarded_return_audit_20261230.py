"""E25: independent checks of Astra's guarded return (floating point, own code) and of the two statements added here."""
import numpy as np
from itertools import product
from scipy.optimize import minimize, minimize_scalar
rng=np.random.default_rng(25)
st=np.array(list(product((0,1),repeat=8)))            # X,Y,D+,D-,E+,E-,f+,f-
C,J,D,H,L=(0,1),(0,2,3),(2,3),(0,4,5),(0,1,4,5,6,7)
def proj(I,p):
    k=(st[:,I]@(2**np.arange(len(I)))); n=len(p); M=np.zeros((n,n))
    for v in np.unique(k):
        ix=np.where(k==v)[0]; M[np.ix_(ix,ix)]=p[ix]/p[ix].sum()
    return M
def model(blind=None):
    if blind is None:
        w=[rng.uniform(.05,1,(2,2)) for _ in range(6)]
        p=np.ones(256)   # no X-Y weight: such a plaquette would put Y into the collar E
        for j in (0,1): p*=w[1][st[:,0],st[:,2+j]]*w[2][st[:,2+j],st[:,4+j]]*w[3][st[:,4+j],st[:,1]]*w[4][st[:,4+j],st[:,6+j]]*w[5][st[:,1],st[:,6+j]]
    else:
        s=2*st-1.; p=np.ones(256)
        for j in (0,1):
            x,y,d,e,f=s[:,0],s[:,1],s[:,2+j],s[:,4+j],s[:,6+j]
            p=p*(2+x*d)*(3+2*d*e)*(((2+e*y)*(3+y*f)) if blind else (3+e*f))
    return p/p.sum()
def study(p,centre=True):
    ip=lambda a,b:(p*a*b).sum(); P={I:proj(I,p) for I in (C,J,D,H,L,(0,),(4,5))}
    f=2.*st[:,6]-1; f=f-ip(f,1) if centre else f
    h0=P[C]@f; F=ip(h0,h0); h=h0/np.sqrt(F); Q=P[J]-P[D]; U=P[L]@Q
    e1=np.abs(P[L]@Q-P[H]@Q).max(); e2=np.abs(Q@P[L]-Q@P[H]).max(); e3=np.abs(P[H]@f-P[(4,5)]@f).max(); e4=np.abs(Q@f).max()
    y0=P[H]@f/np.sqrt(F); rho=ip(y0,y0); gain=ip(Q@h,Q@h); worst=0; slack=1e9; sup=0
    for _ in range(6):
        g=rng.normal(size=2); z=g[st[:,0]]; tau=np.exp(rng.uniform(-3,2)); n=rng.integers(1,6)
        a=lambda v:(v-U@v)/(1+tau); seq=[z]
        for _ in range(2*n): seq.append(a(seq[-1]))
        w=sum(seq[:n])/(1+tau); r=seq[n]; B=sum(seq[:2*n])/(1+tau)+seq[2*n]/tau
        b=2*ip(f,z)/np.sqrt(F)-tau-ip(z,B); W=Q@w; res=h-w-r/tau
        worst=max(worst,abs(2*ip(h,W)-ip(W,W)-b-tau*ip(res,res))/(1+abs(b))); slack=min(slack,min(1,tau)*max(rho-1,0)-b,gain-b)
        assert np.abs(W).max()<=2*np.abs(z).max()*sum(3.**j/(1+tau)**(j+1) for j in range(n))+1e-9
    # exact best margin over all z(X), tau, n : dual and primal
    ind=[(st[:,0]==v)*1. for v in (0,1)]; al=np.array([ip(h,q) for q in ind])
    def dual(lt):
        t=np.exp(lt); S=np.array([[ip(q1,np.linalg.solve(U+t*np.eye(256),q2)) for q2 in ind] for q1 in ind]); return al@np.linalg.solve(S,al)-t
    lts=np.linspace(-15,5,61); vals=[dual(l) for l in lts]; i=int(np.argmax(vals)); m=minimize_scalar(lambda l:-dual(l),bounds=(lts[max(i-1,0)],lts[min(i+1,60)]),method='bounded'); best=-m.fun
    atoms=[(np.all(st[:,H]==v,axis=1))*1. for v in product((0,1),repeat=3)]
    G=np.array([[ip(Q@x,Q@y) for y in atoms] for x in atoms]); N=np.diag([ip(x,x) for x in atoms]); A=np.array([[ip(q,x) for x in atoms] for q in ind])
    c0=np.array([ip(x,P[H]@h)/ip(x,x) for x in atoms]); ns=np.linalg.svd(A)[2][2:]
    pr=minimize(lambda t:(c0+t@ns)@G@(c0+t@ns),np.zeros(6),constraints=[dict(type='ineq',fun=lambda t:1-(c0+t@ns)@N@(c0+t@ns))],method='SLSQP',options=dict(maxiter=400,ftol=1e-13))
    # nu: smallest norm^2 of a kernel impostor
    ev,V=np.linalg.eigh(np.linalg.inv(np.sqrt(N))@G@np.linalg.inv(np.sqrt(N))); K=V[:,ev<1e-10]; AK=A@np.linalg.inv(np.sqrt(N))@K; k,*_=np.linalg.lstsq(AK,al,rcond=None); nu=k@k
    return dict(ident=max(e1,e2,e3,e4),expand=worst,slack=slack,gain=gain,rho=rho,dual=best,primal=pr.fun,nu=nu)
for nm,b in (("visible",False),("blind",True)):
    print(nm,{k:round(float(v),6) for k,v in study(model(b),False).items()})
R=[study(model()) for _ in range(150)]
print("150 random models: projection identities %.1e, expansion %.1e, smallest slack in b<=min(gain,min(1,tau)(rho-1)_+) %.2e"%(max(r['ident'] for r in R),max(r['expand'] for r in R),min(r['slack'] for r in R)))
print("best margin: max |primal-dual| %.1e; sign agrees with nu>1 in %d of 150; positive in %d; positive gain but no certificate in %d"%(max(abs(max(r['primal'],0)-max(r['dual'],0)) for r in R),sum((r['primal']>1e-7)==(r['nu']>1) for r in R),sum(r['nu']>1 for r in R),sum(r['nu']<=1 and r['gain']>1e-6 for r in R)))
# time-shift bound: torus of 8 slices, 2 sites per slice, E inside slices -1..1, f on slice 3; cuts {0,4}, shifted cuts {1,5}
bad=9
for _ in range(20):
    s=np.array(list(product((-1,1),repeat=2))); k1,k2,ks=rng.uniform(.1,1,3); T=np.exp(k1*np.outer(s[:,0],s[:,0])+k2*np.outer(s[:,1],s[:,1])+ks*(s[:,0]*s[:,1])[:,None]/2+ks*(s[:,0]*s[:,1])[None]/2)
    W=np.einsum('ab,bc,cd,de,ef,fg,gh,ha->abcdefgh',*[T]*8); W/=W.sum(); fv=rng.normal(size=4); fv-=(W.sum((0,1,2,4,5,6,7))*fv).sum()
    def fc(keys):                                          # keys: list of (slice, site or None)
        ix=np.indices((4,)*8).reshape(8,-1); c=np.zeros(ix.shape[1],int)
        for t,si in keys: c=c*4+(ix[t] if si is None else (ix[t]//2 if si==0 else ix[t]%2))
        p=W.reshape(-1); m=np.bincount(c,p*fv[ix[3]]); q=np.bincount(c,p); return (m[q>0]**2/q[q>0]).sum()
    bad=min(bad,fc([(1,None),(5,None)])-fc([(1,0),(7,0),(0,1)]))
print("time-shift bound |P_E f|^2 <= |P_(C+w) f|^2: smallest slack %.2e"%bad)
print("Maxwell, filtered shear T^-10: margin/tau at w=sqrt(T)/2:",[round((1-1/T**.5)**-10-1,4) for T in (1e2,1e4,1e6)])
print('primal values where nu<=1: max %.1e; where nu>1: min %.1e'%(max(r['primal'] for r in R if r['nu']<=1),min(r['primal'] for r in R if r['nu']>1)))
print('Proposition 1b: smallest (rho-1)_+ - M* = %.2e'%min(max(r['rho']-1,0)-max(r['primal'],0) for r in R))

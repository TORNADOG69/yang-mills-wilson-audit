# Brute-force check of M176's mode counting: abelian Gaussian Maxwell on W^3 x P torus.
# Gauge-invariant content of a cut = its spatial plaquettes (curl). Cov(F) = projector onto im(d) in 2-forms.
import numpy as np, itertools
def build(W,P):
    dims=[P,W,W,W]; N=P*W**3
    idx=lambda x: np.ravel_multi_index(tuple(c%n for c,n in zip(x,dims)),dims)
    pl=[(m,n) for m in range(4) for n in range(m+1,4)]
    D=np.zeros((6*N,4*N))
    for x in itertools.product(*[range(n) for n in dims]):
        i=idx(x)
        for pi,(m,n) in enumerate(pl):
            r=pi*N+i
            xm=list(x); xm[m]+=1; xn=list(x); xn[n]+=1
            D[r,m*N+i]+=1; D[r,n*N+idx(xm)]+=1; D[r,n*N+i]-=1; D[r,m*N+idx(xn)]-=1
    return D,pl,N,idx,dims
def pdet_logs(M,tol=1e-9):
    e=np.linalg.eigvalsh(M); e=e[e>tol*e.max()]; return np.log(e).sum(), len(e)
def mi(W,P,j):
    D,pl,N,idx,dims=build(W,P)
    U,S,Vt=np.linalg.svd(D,full_matrices=False); Ur=U[:,S>1e-9]; Pr=Ur@Ur.T
    spat=[pi for pi,(m,n) in enumerate(pl) if m>0]
    def rows(t): return [pi*N+idx((t,a,b,c)) for pi in spat for a in range(W) for b in range(W) for c in range(W)]
    A=rows(0); B=rows(j); AB=A+B
    la,ra=pdet_logs(Pr[np.ix_(A,A)]); lb,rb=pdet_logs(Pr[np.ix_(B,B)]); lab,rab=pdet_logs(Pr[np.ix_(AB,AB)])
    return 0.5*(la+lb-lab), ra, rab
def formula(W,P,j,pol=2):
    k=2*np.pi*np.arange(W)/W; s1=2-2*np.cos(k)
    s=(s1[:,None,None]+s1[None,:,None]+s1[None,None,:]).ravel()[1:]
    E=np.arccosh(1+s/2); c=(np.exp(-E*j)+np.exp(-E*(P-j)))/(1+np.exp(-E*P))
    return pol*(-0.5*np.log1p(-c**2)).sum()
for W,P,j in [(3,4,2),(4,4,2),(4,6,2),(4,6,3)]:
    m,ra,rab=mi(W,P,j); print(W,P,j,"brute",round(m,6),"ranks",ra,rab,"formula(2 pol)",round(formula(W,P,j),6))

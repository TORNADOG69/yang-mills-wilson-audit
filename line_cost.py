"""E51: cost of ONE rotated link (it makes 2(d-1) bad plaquettes) in the effective action after k block steps, abelian form.
line: coarse link = product of the b fine links on one line. avg: mean over the block of the b^d parallel line sums.
Noise variance 1/alpha per coarse link in each step. Form after k steps, in units of beta theta^2, on a torus of nc coarse sites per side.
Method: covariance in Feynman gauge by aliasing sums, then projection to gauge invariant form."""
import itertools,numpy as np
def sym(p,n,kind):  # p: (...,d) fine momenta; returns q_m(p) for composite block n
    g=lambda x:np.exp(1j*np.multiply.outer(x,np.arange(n))).sum(-1)
    q=g(p)
    if kind=='avg': q=q*(np.prod(g(p)/n,axis=-1))[...,None]
    return q
def cost(d,b,nc,k,kind,al=1.):
    tot=0.;cnt=0
    for P in itertools.product(range(nc),repeat=d):
        if not any(P): continue
        P=2*np.pi*np.array(P)/nc; n=b**k
        def al_sum(n,G):
            sh=np.array(list(itertools.product(range(n),repeat=d))); p=(P+2*np.pi*sh)/n; q=sym(p,n,kind)
            w=1/(4*np.sin(p/2)**2).sum(-1) if G else np.ones(len(p))
            # links: q_m sampled at corners
            return np.diag((w[:,None]*abs(q)**2).sum(0))/n**d  # fine components independent in Feynman gauge
        C=al_sum(n,True)
        for i in range(k): C=C+al_sum(b**i,False)/al
        v=np.exp(1j*P)-1; Ci=np.linalg.inv(C); H=Ci-np.outer(Ci@v,v.conj()@Ci)/(v.conj()@Ci@v)
        tot+=np.trace(H).real/d
    return tot/nc**d/2
if __name__=="__main__":
    for d,nc,K in((3,4,4),(4,4,3)):
        for kind in('line','avg'): print(d,2,kind,[round(cost(d,2,nc,k,kind),4) for k in range(K+1)],flush=True)

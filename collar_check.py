"""E28 Theorem A on an Ising ring of n=12 spins (exact, 4096 states), and the 2D Z2 gauge example."""
import numpy as np
n=12; N=1<<n; s=1-2*((np.arange(N)[:,None]>>np.arange(n))&1)
for J in (.3,.6,1.0):
    mu=np.exp(J*(s*np.roll(s,-1,1)).sum(1)); mu/=mu.sum(); r=np.sqrt(mu)
    def cond(keep):   # conditional expectation given spins in keep, symmetrised on L2(mu)
        key=(((np.arange(N)[:,None]>>np.array(keep))&1)<<np.arange(len(keep))).sum(1); w=np.bincount(key,mu)
        return key,w
    def ap(keep,f):
        k,w=cond(keep); return (np.bincount(k,mu*f)/w)[k]
    ev=list(range(0,n,2)); od=list(range(1,n,2)); A=lambda f:(ap(od,f)+ap(ev,f))/2
    # gap of A on centred functions by power iteration
    f=np.random.default_rng(0).normal(size=N)+s.sum(1); 
    for _ in range(600): f-=mu@f; f=A(f); f/=np.sqrt(mu@f**2)
    g=1-mu@(f*A(f)); z=s[:,0]*1.
    for d in (1,2,3,4,5):
        l=np.sqrt(mu@ap([d,n-d],z)**2); b=2*np.exp(-2*np.sqrt(g)*d); assert l<=b; print("J=%.1f gamma=%.4f d=%d |P_D z|=%.4f bound=%.4f"%(J,g,d,l,b))
for t in (.5,.99):   # plaquettes iid +-1, mean t; collar = loop around m plaquettes
    for m in (1,3,8):
        import itertools
        U=np.array(list(itertools.product([1,-1],repeat=m))); p=np.prod((1+t*U)/2,1); W=U.prod(1); z=(U[:,0]-t)/np.sqrt(1-t*t)
        l=sum((p[W==q]@z[W==q])**2/p[W==q].sum() for q in (1,-1) if (W==q).any()); print("t=%.2f m=%d loss=%.4f formula=%.4f"%(t,m,l,t**(2*m-2)*(1-t*t)/(1-t**(2*m))))

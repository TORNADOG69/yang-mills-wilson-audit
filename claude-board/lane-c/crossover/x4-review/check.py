import numpy as np, itertools
from scipy.special import iv
from functools import lru_cache
# tails incl. relative-to-min-weight and per-block accumulation
for beta in [2.0,2.5]:
    c0=(2/beta)*iv(1,beta); wmin=np.exp(-beta)/c0
    for jm in [3,4,5,6]:
        t=sum((2*j+1)**2*iv(2*j+1,beta)/iv(1,beta) for j in np.arange(jm+.5,40,.5))
        print(f"beta {beta} jmax {jm}: tail {t:.1e}, rel to min weight {t/wmin:.1e}, x96 plaq {96*t/wmin:.1e}")
# cross-check expansion numerically
beta=2.0; th=np.linspace(0.01,np.pi-0.01,7)
chi=lambda j,t: np.sin((2*j+1)*t)/np.sin(t) if t>1e-12 else 2*j+1
for t in th:
    s=sum((2/beta)*(2*j+1)*iv(2*j+1,beta)*chi(j,t) for j in np.arange(0,40,.5)); 
    assert abs(s-np.exp(beta*np.cos(t)))<1e-9
print("character expansion convention verified")
# gauge-invariant dimension of truncated slice space: sum over spin labels of prod_v Inv(6 spins)
def mult_trivial(spins):
    # multiplicity of j=0 in tensor product, via dict of j->mult (2j integer)
    d={0:1}
    for s in spins:
        n={}
        for a,m in d.items():
            for c in range(abs(a-s),a+s+1,2):
                n[c]=n.get(c,0)+m
        d=n
    return d.get(0,0)
def slice_dim(jmax,L,dim):
    js=list(range(0,2*jmax+1))  # 2j
    K=len(js)
    sites=list(itertools.product(range(L),repeat=dim))
    edges=[]
    for x in sites:
        for mu in range(dim):
            y=tuple((x[i]+(i==mu))%L for i in range(dim)); edges.append((x,y))
    # vertex tensor indexed by its incident edges
    inc={x:[e for e,(a,b) in enumerate(edges) if a==x or b==x] for x in sites}
    deg=len(inc[sites[0]])
    T=np.zeros([K]*deg)
    for idx in itertools.product(range(K),repeat=deg):
        T[idx]=mult_trivial([js[i] for i in idx])
    import opt_einsum as oe
    letters=[oe.get_symbol(e) for e in range(len(edges))]
    expr=",".join("".join(letters[e] for e in inc[x]) for x in sites)+"->"
    return oe.contract(expr,*[T]*len(sites)), len(edges), len(sites)
for dim,L in [(2,2),(3,2)]:
    for jm in ([1,2,3] if dim==2 else [1,2]):
        D,E,V=slice_dim(jm,L,dim); bond=sum((k+1)**2 for k in range(2*jm+1))
        print(f"slice {dim}D torus {L}^{dim} (E={E},V={V}) jmax {jm}: gauge-inv dim 10^{np.log10(D):.1f} vs bond^E 10^{E*np.log10(bond):.1f}")

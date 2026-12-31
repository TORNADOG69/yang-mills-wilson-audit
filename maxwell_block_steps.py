"""Free Maxwell (R-valued links), block-spin steps with factor b, exact.
Level N: action (1/2) sum F^2.  Step: kernel exp(-(a/2)|V - Q A|^2) (a/2pi)^(#coarse links/2),
Q = block average of straight line integrals (gauge covariant).  Inside each block the gauge is fixed
on a tree (local rule).  w(S) = log of one step at V = 0 on the torus S, factors 2 pi dropped
(they are exactly proportional to the number of sites).
Prints 2 w(A) - w(B), A = L x (2L)^(d-1), B = (2L)^d, for each step."""
import numpy as np, itertools, sys
def setup(d,b):
    sites=list(itertools.product(range(b),repeat=d)); idx={s:i for i,s in enumerate(sites)}
    links=[(s,m) for s in sites for m in range(d)]
    tree=set()                       # comb tree: link (s,m) inside the block, s_k=0 for k>m
    for s in sites:
        for m in range(d):
            if s[m]<b-1 and all(s[k]==0 for k in range(m+1,d)): tree.add((s,m))
    assert len(tree)==b**d-1
    keep=[i for i,l in enumerate(links) if l not in tree]
    return sites,links,keep
def bare(q):                         # symbol of (1/2)F^2: qhat^2 delta - qhat qhat*,  q (...,d)
    h=np.exp(1j*q)-1; d=q.shape[-1]
    return (np.abs(h)**2).sum(-1)[...,None,None]*np.eye(d)-h[...,:,None]*np.conj(h[...,None,:])
def step(p,delta,d,b,a):
    """p: (P,d) coarse momenta; delta(q) fine symbol; returns w(p), coarse symbol"""
    sites,links,keep=setup(d,b); s=np.array(sites); ks=2*np.pi*s; P=len(p); n=b**d
    q=(p[:,None,:]+ks[None])/b                                   # P,n,d
    D=delta(q.reshape(-1,d)).reshape(P,n,d,d)
    ph=np.exp(1j*np.einsum('pkd,sd->pks',q,s))/np.sqrt(n)        # plane wave k at site s
    M=np.einsum('pks,pkmn,pkt->psmtn',ph,D,np.conj(ph),optimize=True).reshape(P,n*d,n*d)
    j=np.arange(b)
    line=np.exp(1j*q[...,None]*j).sum(-1)                        # P,k,d
    av=np.exp(1j*np.einsum('pkd,sd->pks',q,s)).sum(-1)/n         # block average of wave k
    Qk=(line*av[...,None])/np.sqrt(n)                                       # A = eps e^{iqx} -> V_m = Qk_m eps_m
    Q=np.zeros((P,d,n*d),complex)                                # V_m = sum Q A(s,m)
    t=np.einsum('pkm,pks->psm',Qk,np.conj(ph),optimize=True)
    for m in range(d): Q[:,m,m::d]=t[:,:,m]
    H=(M+a*np.einsum('pmi,pmj->pij',np.conj(Q),Q))[:,keep][:,:,keep]; Qt=Q[:,:,keep]
    # convention: M acts on conj(A)..A with A(s)=sum_k c_k e^{iqs}: use M^* consistent with Q
    sg,ld=np.linalg.slogdet(H); ev=None
    X=np.linalg.solve(H,np.conj(np.swapaxes(Qt,1,2)))
    C=a*np.eye(d)-a*a*np.einsum('pmi,pin->pmn',Qt,X)
    return -0.5*ld+0.5*d*np.log(a), C, H
def grid(S): return 2*np.pi*np.array(list(itertools.product(*[np.arange(x)/x for x in S])))
class Levels:
    def __init__(s,d,b,a,N): s.d,s.b,s.a,s.N=d,b,a,N
    def symbol(s,m,q):               # level m symbol at momenta q
        if m==s.N: return bare(q)
        return s.run(m+1,q)[1]
    def run(s,m,p):                  # step level m -> m-1 at coarse momenta p
        W=[];C=[];ch=max(1,int(4e7//((s.b**s.d*s.d)**2*16/8)))
        for i in range(0,len(p),ch):
            w,c,_=step(p[i:i+ch],lambda q:s.symbol(m,q),s.d,s.b,s.a); W.append(w);C.append(c)
        return np.concatenate(W),np.concatenate(C)
def two(d,b,a,N,Ls,steps=None):
    for L in Ls:
        out=[]
        for m in range(N,0,-1):
            X=Levels(d,b,a,N); k=b**(m-1); W={}
            for nm,S in (('A',(L,)+(2*L,)*(d-1)),('B',(2*L,)*d)):
                G=tuple(k*x for x in S); g=grid(G)
                W[nm]=X.run(m,g)[0].sum()
            out.append((m,W['A'],W['B'],2*W['A']-W['B']))
        print(f'd={d} b={b} a={a} N={N} L={L}:', '  '.join(f'step {m}->{m-1}: {r:.3e} (B {B:.1f})' for m,A,B,r in out),' SUM %.6e'%sum(o[3] for o in out),flush=True)

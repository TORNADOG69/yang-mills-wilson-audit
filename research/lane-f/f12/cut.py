# exact SU(2) weights by cutting links; written by F11's referee pass, mx (best single cut) added
import numpy as np, itertools, random, math
from collections import defaultdict,Counter
eps=np.array([[0,1],[-1,0]]);I2=np.eye(2,dtype=int)
def pairings(L):
    if not L: yield ();return
    a=L[0]
    for i in range(1,len(L)):
        for r in pairings(L[1:i]+L[i+1:]): yield ((a,L[i]),)+r
# frame identities, with types s (0=U,1=U*)
def haar(rng):
    q=rng.normal(size=4);q/=np.linalg.norm(q);a,b,c,d=q
    return np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]])
rng=np.random.default_rng(0)
def vec(pi,s):
    n=len(s);v=np.zeros((2,)*n)
    for ix in itertools.product((0,1),repeat=n):
        x=1
        for a,b in pi: x*=(eps if s[a]==s[b] else I2)[ix[a],ix[b]]
        v[ix]=x
    return v.ravel()
for n,c,dim in((4,6,2),(6,24,5)):
    for s in itertools.product((0,1),repeat=n):
        Ps=[vec(p,s) for p in pairings(list(range(n)))];M=sum(np.outer(v,v) for v in Ps)
        P=M/c;assert np.allclose(P@P,P) and abs(np.trace(P)-dim)<1e-9
        U=haar(rng);T=np.array([[1]])
        for t in s:T=np.kron(T,U if t==0 else U.conj())
        assert np.allclose(T@P,P)
print('frame ok 4 (1/6), 6 (1/24), all orientation patterns')
def cube(x,o):
    d=[e for e in range(4) if e!=o];S=set()
    for i in range(3):
        for j in range(i+1,3):
            r=d[3-i-j];y=list(x);S.add((x,d[i],d[j]));y[r]+=1;S.add((tuple(y),d[i],d[j]))
    return S
def sh(x,e):
    y=list(x);y[e]+=1;return tuple(y)
def links(p):
    x,a,b=p;return [((x,a),0),((sh(x,a),b),0),((sh(x,b),a),1),((x,b),1)]
norm={2:.5,4:1/6,6:1/24}
def nonc(L): # noncrossing for basis check
    return [p for p in pairings(L) if not any(a<c<b<d or c<a<d<b for (a,b),(c,d) in itertools.combinations(p,2))]
def loopsval(adj,sg):
    # adj: dict node(p,v)->list of (nbr, matrix from node to nbr)
    seen=set();val=1;k=0
    for s in adj:
        if s in seen: continue
        M=I2;cur=s;prev=None;k+=1
        while 1:
            seen.add(cur);e=adj[cur][0] if adj[cur][0][2]!=prev else adj[cur][1]
            M=M@e[1];prev=e[2];cur=e[0]
            if cur==s: break
        val*=float(np.trace(M))
    return val,k
def analyse(X,limit=20000):
    inc=defaultdict(list)
    for i,p in enumerate(X):
        for l,s in links(p): inc[l].append((i,s))
    if any(len(v) not in(2,4,6) for v in inc.values()): return None
    L=list(inc);nc=1
    for l in L: nc*={2:1,4:3,6:15}[len(inc[l])]
    if nc>limit: return None
    n4=sum(len(inc[l])==4 for l in L);n6=sum(len(inc[l])==6 for l in L)
    tot=0;absb=0;mx=0;pieces=Counter();bad=0;om={}
    for ch in itertools.product(*[list(pairings(list(range(len(inc[l]))))) for l in L]):
        adj=defaultdict(list);w=1;par=list(range(len(X)))
        def f(x):
            while par[x]!=x:x=par[x]
            return x
        npairs=0;pl=[]
        for li,(l,pi) in enumerate(zip(L,ch)):
            w*=norm[len(inc[l])]
            for q,(a,b) in enumerate(pi):
                (i,s),(j,t)=inc[l][a],inc[l][b];M=eps if s==t else I2
                for v in(l[0],sh(*l)):
                    key=(li,q,v)
                    adj[(i,v)].append(((j,v),M,key));adj[(j,v)].append(((i,v),M.T,key))
                par[f(i)]=f(j);pl.append(i)
        v,k=loopsval(adj,0)
        assert abs(v)==2**k
        val=w*v*2**len(X)  # in units u^n
        comp=defaultdict(set)
        for i in range(len(X)): comp[f(i)].add(i)
        # chi per piece
        E=Counter(f(i) for i in pl);loops=Counter();seen=set()
        for s in adj:
            if s in seen: continue
            st=[s];seen.add(s);loops[f(s[0])]+=1
            while st:
                z=st.pop()
                for e in adj[z]:
                    if e[0] not in seen: seen.add(e[0]);st.append(e[0])
        pr=1
        for c in comp:
            chi=loops[c]-E[c]+len(comp[c]);assert chi<=2;pr*=2.**chi
        lw=(2/3)**n4*(1/3)**n6
        assert abs(abs(val)-pr*lw)<1e-9
        tot+=val;absb+=pr*lw;mx=max(mx,pr);bad+=val<0
        pieces[frozenset(frozenset(c) for c in comp.values())]+=1
    B=0
    for part in pieces:
        b=1
        for c in part:
            m4=m6=0
            for l in L:
                k=sum(i in c for i,_ in inc[l]);m4+=k==4;m6+=k==6
            b*=4*2**m4*5**m6
        B+=b
    return mx,tot,absb,B,n4,n6,len(pieces),bad,nc,[sorted(len(c) for c in p) for p in pieces]

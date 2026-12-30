# Referee check: (a) dX-degree of outside vertices, (b) bridges of the dX graph (a bridge y would make a one-link change
# pure gauge for flat tau), (c) N(y) = # plaquettes through y that contain an E' link (near-field count).
import itertools, sys, collections
sys.setrecursionlimit(100000)
D=4
def inX(u,L): return all(0<=c<L for c in u)
def links_touching(L):
    S=set()
    for v in itertools.product(range(-1,L+1),repeat=D):
        for mu in range(D):
            w=list(v); w[mu]+=1
            if inX(v,L) or inX(tuple(w),L): S.add((v,mu))
    return S
def ev(m): return tuple(1 if i==m else 0 for i in range(D))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def plaqs_of(l):
    v,mu=l; P=[]
    for nu in range(D):
        if nu==mu: continue
        for base in (v, sub(v,ev(nu))):
            P.append([(base,mu),(add(base,ev(mu)),nu),(add(base,ev(nu)),mu),(base,nu)])
    return P
def ends(l): v,mu=l; return v, add(v,ev(mu))
for L in (1,2,3):
    Ep=links_touching(L); B=set()
    for l in Ep:
        for p in plaqs_of(l):
            for q in p:
                if q not in Ep: B.add(q)
    deg=collections.Counter()
    adj=collections.defaultdict(list)
    for i,l in enumerate(B):
        a,b=ends(l); deg[a]+=1; deg[b]+=1; adj[a].append((b,i)); adj[b].append((a,i))
    # bridges (Tarjan, iterative)
    disc={}; low={}; t=[0]; bridges=0
    def dfs(u,pe):
        disc[u]=low[u]=t[0]; t[0]+=1
        for w,i in adj[u]:
            if i==pe: continue
            if w in disc: low[u]=min(low[u],disc[w])
            else:
                dfs(w,i); low[u]=min(low[u],low[w])
                if low[w]>disc[u]: 
                    global_br.append(i)
    global_br=[]
    comps=0
    for u in list(adj):
        if u not in disc: comps+=1; dfs(u,-1)
    N=collections.Counter(); nE=collections.Counter()
    for y in B:
        n=0
        for p in plaqs_of(y):
            k=sum(1 for q in p if q in Ep)
            if k>0: n+=1; nE[k]+=1
        N[n]+=1
    meanN=sum(k*v for k,v in N.items())/len(B)
    print("L=%d |E'|=%d |dX|=%d  min dX-degree of outside vertex=%d  components=%d bridges=%d"%(L,len(Ep),len(B),min(deg.values()),comps,len(global_br)))
    print("   N(y) distribution (plaquettes through y touching E'):",dict(sorted(N.items())),"mean %.3f"%meanN)
    print("   E'-links per such plaquette:",dict(sorted(nE.items())))

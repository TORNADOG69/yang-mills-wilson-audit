# M209: labelled vertex table. Corners carry spin 1/2 (chi=2t) or spin 1 (chi=4t^2-1), t=<x_a,x_b> on S^3.
# E(lab) = int prod corners chi; exact via F9's pairing integrator (copied, credit Lane F, vertex.py).
from fractions import Fraction as F
from functools import lru_cache
import itertools, math, sys
def pairings(l):
    if not l: yield (); return
    a=l[0]
    for i in range(1,len(l)):
        for r in pairings(l[1:i]+l[i+1:]): yield ((a,l[i]),)+r
@lru_cache(None)
def Eraw(edges): # multiset of edges, each edge factor = <x_a,x_b> (no 2's)
    if not edges: return F(1)
    deg={}
    for a,b in edges: deg[a]=deg.get(a,0)+1; deg[b]=deg.get(b,0)+1
    v=min(deg,key=lambda t:(deg[t],t))
    nb=[(b if a==v else a) for a,b in edges if v in(a,b)]; rest=[e for e in edges if v not in e]
    if len(nb)%2: return F(0)
    m=len(nb)//2; D=1
    for i in range(m): D*=4+2*i
    # int over S^3 of prod_{i=1}^{2m} <x,y_i> = sum over pairings prod <y_i,y_j> / (4*6*...*(2m+2)) * (2^{2m}/2^{2m}) ; F9 used 2<.,.> factors; here plain
    s={}
    for P in pairings(nb):
        key=[e for e in rest]; sc=F(1)
        for p in P:
            if p[0]==p[1]: continue  # <y,y>=1
            key.append(tuple(sorted(p)))
        key=tuple(sorted(key)); s[key]=s.get(key,0)+1
    # F9's formula with factors 2<x,y>: int prod 2<x,y_i> = sum pairings prod 4<y_i,y_j> / prod(4+2i). For plain <.,.>: divide by 2^{2m}, times 4^m -> same / 4^m*... keep exact:
    return sum(c*Eraw(relab(k)) for k,c in s.items())*F(4**m, 2**(2*m))/D
@lru_cache(None)
def relab(k):
    m={};out=[]
    for a,b in k:
        for t in(a,b):
            if t not in m:m[t]=len(m)
    return tuple(sorted(tuple(sorted((m[a],m[b]))) for a,b in k))
def Elab(half,one):
    # prod over half edges of 2t, over one edges of (4t^2-1)
    tot=F(0)
    for r in range(len(one)+1):
        for S in itertools.combinations(range(len(one)),r):
            edges=list(half)+[one[i] for i in S]*2
            tot+=F(2**len(half))*F(4**r)*(-1)**(len(one)-r)*Eraw(relab(tuple(sorted(edges)))) if edges else F((-1)**len(one))
    return tot
# sanity: 3-cycle all half -> 2^{2-3}=1/2 ; all one -> 3^{-1}
c3=[(0,1),(1,2),(0,2)]
print("3-cycle half:",Elab(c3,[]),"one:",Elab([],c3),"mixed(1 one):",Elab(c3[:2],c3[2:]))
c4=[(0,1),(1,2),(2,3),(0,3)]
print("4-cycle half:",Elab(c4,[]),"one:",Elab([],c4))

# ---- enumerate even corner graphs at a vertex up to symmetry (as in F9), k <= KMAX, and all even sub-decompositions G = Gs + Gt
KMAX=int(sys.argv[1]) if len(sys.argv)>1 else 8
prs=[(a,b) for a in range(8) for b in range(a+1,8) if a//2!=b//2]
G=[]
for p in itertools.permutations(range(4)):
    for f in range(16): G.append([2*p[a//2]+((a&1)^(f>>(a//2)&1)) for a in range(8)])
def canon(S): return min(tuple(sorted(tuple(sorted((g[a],g[b]))) for a,b in S)) for g in G)
def even(S):
    d=[0]*8
    for a,b in S: d[a]+=1; d[b]+=1
    return all(x%2==0 for x in d)
seen=set(); classes=[]
for k in range(3,KMAX+1):
    for S in itertools.combinations(prs,k):
        if not even(S): continue
        c=canon(S)
        if c in seen: continue
        seen.add(c); classes.append(c)
print("classes with k<=%d:"%KMAX,len(classes))
worst=[]; zero_half=[]
for C in classes:
    k=len(C); Eh=Elab(list(C),[])
    for r in range(1,k+1):
        for T in itertools.combinations(C,r):
            if not even(T): continue
            Sg=[e for e in C if e not in T]
            El=Elab(Sg,list(T))
            if El==0: continue
            if Eh==0: zero_half.append((k,C,T,El)); continue
            R=abs(El)/Eh; g=float(R)**(1/(2*r))
            worst.append((g,k,r,float(R),C,T))
worst.sort(key=lambda t:-t[0])
print("labelings with E(all-half)=0 but E(lab)!=0:",len(zero_half))
for z in zero_half[:5]: print("  ",z[0],z[3])
print("max per-tau-corner factor gamma = (E_lab/E_half)^{1/(2 n_tau)}:")
for w in worst[:8]: print("  gamma=%.4f k=%d n_tau=%d R=%.4g"%w[:4])

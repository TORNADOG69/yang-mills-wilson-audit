# Lane F F9: vertex constants. For an even subgraph G of K_{2,2,2,2} (link directions at a vertex; corners = plaquette corners)
# E(G) = int over SU(2)^8 of prod_{(a,b) in G} tr(g_a g_b^{-1}).  phi = 2^{k/4} sqrt(E).  Test phi <= 2^{k/12}, i.e. E <= 2^{-k/3}.
# Exact: integrate out one vertex at a time. tr g=2x0, g in S^3: prod tr(g_a g_b^-1) = prod 2<x_a,x_b> with x in S^3 uniform.
# int over x of prod_{i=1}^{2m} 2<x,y_i> = sum over pairings prod 4<y_i,y_j> / (4*6*...*(2m+2)).
from fractions import Fraction as F
from functools import lru_cache
import itertools,sys,math
prs=[(a,b) for a in range(8) for b in range(a+1,8) if a//2!=b//2]
assert len(prs)==24
def pairings(l):
    if not l: yield (); return
    a=l[0]
    for i in range(1,len(l)):
        for r in pairings(l[1:i]+l[i+1:]): yield ((a,l[i]),)+r
@lru_cache(None)
def E(edges): # multiset of (a,b), each edge = <x_a,x_b>
    if not edges: return F(1)
    deg={}
    for a,b in edges: deg[a]=deg.get(a,0)+1; deg[b]=deg.get(b,0)+1
    v=min(deg,key=lambda t:(deg[t],t)); 
    nb=[(b if a==v else a) for a,b in edges if v in(a,b)]; rest=[e for e in edges if v not in e]
    if len(nb)%2: return F(0)
    m=len(nb)//2; D=1
    for i in range(m): D*=4+2*i
    s={}
    for P in pairings(nb):
        key=tuple(sorted(rest+[tuple(sorted(p)) for p in P if p[0]!=p[1]])); s[key]=s.get(key,0)+1
    return sum(c*E(relab(k)) for k,c in s.items())/D
@lru_cache(None)
def relab(k):
    m={};out=[]
    for a,b in k:
        for t in(a,b):
            if t not in m:m[t]=len(m)
    return tuple(sorted(tuple(sorted((m[a],m[b]))) for a,b in k))
def canon(S): # S frozenset of pairs; canonical under hyperoctahedral group
    return min(tuple(sorted(tuple(sorted((g[a],g[b]))) for a,b in S)) for g in G)
G=[]
for p in itertools.permutations(range(4)):
    for f in range(16): G.append([2*p[a//2]+((a&1)^(f>>(a//2)&1)) for a in range(8)])
idx={e:i for i,e in enumerate(prs)}
# cycle space
import numpy as np
gm=np.array([[idx[tuple(sorted((g[a],g[b])))] for a,b in prs] for g in G])
par=[1<<a|1<<b for a,b in prs]
basis=[];piv={}
for i in range(24):
    v=par[i];c=1<<i
    for h in sorted(piv,reverse=True):
        if v>>h&1: v^=piv[h][0];c^=piv[h][1]
    if v: piv[v.bit_length()-1]=(v,c)
    else: basis.append(c)
print('cycle space dim',len(basis))
cyc=np.zeros(1,dtype=np.int64)
for b in basis: cyc=np.concatenate([cyc,cyc^b])
best=cyc.copy()
for g in gm:
    t=np.zeros_like(cyc)
    for i in range(24): t|=((cyc>>i)&1)<<int(g[i])
    best=np.minimum(best,t)
reps,ct=np.unique(best,return_counts=True); print('classes',len(reps),'total',ct.sum()); sys.stdout.flush()
rows=[]
for r in sorted(reps,key=lambda r:bin(r).count('1')):
    S=[prs[i] for i in range(24) if r>>i&1];k=len(S)
    if k==0: continue
    e=E(relab(tuple(S)))*2**k; rat=(math.log2(float(e))/k if e>0 else float('-inf')); rows.append((k,float(e),rat,int(r)))
    if k<=8 or len(rows)%50==0: print(k,e,'log2E/k=%.4f'%rat,hex(int(r))); sys.stdout.flush()
print('max log2E/k (need <= -1/3):',sorted(rows,key=lambda t:-t[2])[:12])
for k in range(3,25):
    z=[t[2] for t in rows if t[0]==k]
    if z: print(k,len(z),'max',max(z))

# F9 table: r_v = [phi_v (u/u')^{k/4} (e^a/(1-3q))^{m/2}]^{4/k}, m = number of links used at v. Tame class: r_v <= triangle value.
import json
u=.24019
json.dump([(k,e,bin(sum(set_bits)).count('1') if False else len({x for i in range(24) if r>>i&1 for x in prs[i]}),r) for k,e,_,r in rows for set_bits in [()]],open('/tmp/f9/rows.json','w'))
for up,q,a in((.34,.00787,.02),(.35,.00963,.0225),(.36,.01186,.025),(.37,.01476,.025),(.37,.01476,.03)):
    f=lambda k,e,m:(2**(k/4)*math.sqrt(e/1)*1.0*(u/up)**(k/4)*(math.exp(a)/(1-3*q))**(m/2))**(4/k)
    R=[(f(k,e,len({x for i in range(24) if r>>i&1 for x in prs[i]})),k,hex(r)) for k,e,_,r in rows]
    tri=[x for x in R if x[1]==3][0][0]; bad=[x for x in R if x[0]>max(tri,0)+1e-9]; ge1=[x for x in R if x[0]>1]
    cube=12*4*u**6*math.exp(12*a); rem=q-4*up**6*(1-3*q)**12
    print("u'=%.2f a=%.4f tri r=%.4f worse-than-tri %d (min k %d) r>1: %d (min k %d) S_tame<=cube %.4f + rem %.4f = %.4f"%(up,a,tri,len(bad),min(b[1] for b in bad),len(ge1),min([b[1] for b in ge1]+[99]),cube,3*rem*tri**10,cube+3*rem*tri**10))

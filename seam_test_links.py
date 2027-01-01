# Check conditional independence of the test links in Astra's entropy bound (S=12, n=8), and the repaired constant
import itertools, math
from collections import defaultdict
S,n=12,8; x0,t0=3,2
dims=(n,S,S,S)
def shift(s,m,d=1):
    s=list(s); s[m]=(s[m]+d)%dims[m]; return tuple(s)
def plaqs(link):
    s,m=link; out=[]
    for v in range(4):
        if v==m: continue
        for b in (s,shift(s,v,-1)):
            out.append((b,tuple(sorted((m,v)))))
    return out
H=lambda x,t,y,z:((t%n,x%S,y,z),0)
J=lambda x,t,y,z:((t%n,x%S,y,z),1)
def tests(rep,y,z):
    """list of (group,link,weight)"""
    L=[]
    w={}
    for i in range(S):
        if i==x0: continue
        w=2.80+(1.75 if i==(x0-1)%S else 0)+(6.72 if i==(x0+1)%S else 0)
        a,b=J(i,t0,y,z),J(i,t0+1,y,z)
        L.append(('T',i,a,b,w))
    for t in range(n):
        if t==t0: continue
        w=2.80+(1.75 if t==(t0-1)%n else 0)
        L.append(('X',t,H(x0,t,y,z),H(x0+1,t,y,z),w))
    return L
def conflicts(assign):
    g=defaultdict(list)
    for grp,l,w in assign: g[grp].append(l)
    c=[]
    for k,ls in g.items():
        seen={}
        for l in ls:
            for p in plaqs(l):
                if p in seen and seen[p]!=l: c.append((k,seen[p],l,p))
                seen[p]=l
    return c
beta=2.3
def bound(sumw2): # sum over links, per transverse site
    return (.446*beta)**2*144/(2*4*(3+6*beta)*sumw2)
# stated grouping
A=[];W=0
for y in range(S):
  for z in range(S):
    par=(y+z)%2
    for kind,i,a,b,w in tests(0,y,z):
        A+= [((0 if a[1]==0 else 1,par),a,w/2),((0 if a[1]==0 else 1,par),b,w/2)]
    A.append(((0,par),H(x0+1,t0,y,z),1.))
print('stated: links',len(A),'conflicts',len(conflicts(A)),'per site',len(conflicts(A))/144,'bound',bound(sum(w*w for _,_,w in A)/144), 'target',2*math.atanh(.002674))
# repaired: group by end (first/second link) and parity; optimise the splits at the three corner faces
best=None
import numpy as np
def build(pair,drop,hx,sp):
    A=[]
    for y in range(S):
      for z in range(S):
        par=(y+z)%2
        for kind,i,a,b,w in tests(0,y,z):
            f=sp.get((kind,i),.5)
            ga=0; gb=1
            if kind=='X' and pair: ga,gb=1,0
            if f>0: A.append(((ga,par),a,w*f))
            if f<1: A.append(((gb,par),b,w*(1-f)))
        A.append(((hx,par),H(x0+1,t0,y,z),1.))
    return A
for pair in (0,1):
  for hx in (0,1):
    corner=[('T',(x0-1)%S),('T',(x0+1)%S),('X',(t0-1)%n),('X',(t0+1)%n)]
    for fs in itertools.product((0,.5,1),repeat=4):
        A=build(pair,None,hx,dict(zip(corner,fs)))
        s2=sum(w*w for _,_,w in A)/144
        if best and s2>=best[0]: continue
        if len(conflicts(A))==0: best=(s2,pair,hx,fs)
print('repaired',best,'bound',bound(best[0]))

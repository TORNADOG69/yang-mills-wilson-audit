import numpy as np, itertools as it
rng=np.random.default_rng(1); L=3;h=1;nc=(4,3,3);d=3
D={(1,1,1),(2,1,1)}
def mul(a,b):
    return np.array([a[0]*b[0]-a[1:]@b[1:],*(a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:]))])
inv=lambda a:a*np.array([1,-1,-1,-1])
one=np.array([1.,0,0,0])
def rq(s):
    if s is None: v=rng.normal(size=4)
    else: v=np.r_[1,s*rng.normal(size=3)]
    return v/np.linalg.norm(v)
N=[L*n for n in nc]; sites=list(it.product(*map(range,N)))
cell=lambda s:tuple(x//L for x in s); cen=lambda c:tuple(L*x+h for x in c)
sh=lambda s,m,k=1:tuple(x+k*(i==m) for i,x in enumerate(s))
ok=lambda s:all(0<=x<n for x,n in zip(s,N))
links=[(s,m) for s in sites for m in range(d) if ok(sh(s,m))]
cells=list(it.product(*map(range,nc)))
cl=[(c,m) for c in cells for m in range(d) if c[m]+1<nc[m]]
def step(U,s,m,k): return U[s,m] if k>0 else inv(U[sh(s,m,-1),m])
def tree(U,s): # product centre -> s, directions in order
    p=cen(cell(s));g=one
    for m in range(d):
        while p[m]!=s[m]:
            k=1 if s[m]>p[m] else -1; g=mul(g,step(U,p,m,k)); p=sh(p,m,k)
    return g
def plaq(U,s,m,n): return mul(mul(U[s,m],U[sh(s,m),n]),mul(inv(U[sh(s,n),m]),inv(U[s,n])))
P=[(s,m,n) for s in sites for m in range(d) for n in range(m) if ok(sh(sh(s,m),n))]
def corners(s,m,n): return [s,sh(s,m),sh(s,n),sh(sh(s,m),n)]
def face(e):
    c,m=e; o=[range(L*c[i],L*c[i]+L) if i!=m else [L*c[m]+L-1] for i in range(d)]; return list(it.product(*o))
def Q(U,e,s): return mul(mul(tree(U,s),U[s,e[1]]),inv(tree(U,sh(s,e[1]))))
sc=lambda a:1-a[0]
CP=[(c,m,n) for c in cells for m in range(d) for n in range(m) if c[m]+1<nc[m] and c[n]+1<nc[n]]
def run(su,sv,k,gauge=True,flat=False,asprinted=False):
    U={l:rq(su) for l in links}
    if gauge:
        g={s:rq(None) for s in sites}; U={(s,m):mul(mul(g[s],U[s,m]),inv(g[sh(s,m)])) for s,m in links}
    tag={e:face(e)[rng.integers(9)] for e in cl}
    V={e:mul(Q(U,e,tag[e]),rq(sv)) for e in cl}
    if flat: V={e:one for e in cl}
    Y=sum(sc(plaq(U,*p)) for p in P if all(cell(s) not in D for s in corners(*p)))
    Y+=k*sum(sc(mul(inv(V[e]),Q(U,e,tag[e]))) for e in cl if e[0] not in D and sh(*e) not in D)
    G={s:(one if cell(s) in D else tree(U,s)) for s in sites}
    W=dict(U)
    for s,m in links:
        t=sh(s,m);a,b=cell(s),cell(t)
        if a in D or b in D:
            v=one if a==b else V[a,m]
            W[s,m]=mul(mul(G[s],v),inv(G[t])) if asprinted else mul(mul(inv(G[s]),v),G[t])
    typ={}
    for p in P:
        cs={cell(s) for s in corners(*p)}
        if cs&D:
            key=(len(cs),len(cs&D)); typ[key]=typ.get(key,0)+sc(plaq(W,*p))
    ker=sum(k*max(sc(mul(inv(V[e]),Q(W,e,s))) for s in face(e)) for e in cl if e[0] in D or sh(*e) in D)
    E=sum(2*sc(plaq(V,*p)) for p in CP if any(c in D for c in corners(*p)))
    X=sum(typ.values())+ker
    return X,Y,E,typ,ker,X/(Y/k+L*E)
for a in [(None,None,1.),(None,.1,1.),(.3,.3,1.),(.1,.1,1.),(.03,.03,1.),(.1,.5,.1),(.01,None,1.)]:
    r=[run(*a) for _ in range(2)]
    x=r[0];print(a,'X %.3g Y %.3g E %.3g ker %.1e ratio max %.3f'%(*x[:3],x[4],max(q[5] for q in r)),{k:round(v,4) for k,v in x[3].items()})
for fl in (0,1):
  x=run(.1,.1,1.,flat=bool(fl),gauge=not fl);print('flat V' if fl else 'gen',x[0],x[1],x[5])
x=run(.1,.1,1.,asprinted=True);print('as printed: X',x[0],'Y',x[1],'E',x[2],'ker',x[4],x[3])

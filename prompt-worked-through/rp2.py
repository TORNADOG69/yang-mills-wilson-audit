# search a closed embedded lattice surface in Z^4 (every edge in 0 or 2 faces, every vertex link one cycle) with odd Euler characteristic
import random, itertools, math, sys
D=int(sys.argv[1]); B=int(sys.argv[2]); random.seed(int(sys.argv[3]))
E=[tuple(int(i==m) for i in range(D)) for m in range(D)]
add=lambda x,y:tuple(a+b for a,b in zip(x,y))
def cube_faces(c):  # 3-cube (x; m<n<k) -> faces (x;m,n)
    x,ax=c
    for i in range(3):
        pl=ax[:i]+ax[i+1:]
        yield (x,pl); yield (add(x,E[ax[i]]),pl)
def edges(f):
    x,(m,n)=f
    return [(x,m),(x,n),(add(x,E[n]),m),(add(x,E[m]),n)]
def verts(f):
    x,(m,n)=f
    return [x,add(x,E[m]),add(add(x,E[m]),E[n]),add(x,E[n])]
cubes=[(x,ax) for x in itertools.product(range(B),repeat=D) for ax in itertools.combinations(range(D),3)]
def analyse(F):
    ed={}; 
    for f in F:
        for e in edges(f): ed.setdefault(e,[]).append(f)
    bad=sum(1 for v in ed.values() if len(v)!=2)
    vs={}
    for f in F:
        for v in verts(f): vs.setdefault(v,[]).append(f)
    badv=0
    for v,fs in vs.items():
        # link graph: edges at v are nodes, faces join them
        adj={}
        for f in fs:
            es=[e for e in edges(f) if e[0]==v or add(e[0],E[e[1]])==v]
            adj.setdefault(es[0],[]).append(es[1]); adj.setdefault(es[1],[]).append(es[0])
        seen=set(); comp=0
        for s in adj:
            if s in seen: continue
            comp+=1; st=[s]
            while st:
                a=st.pop()
                if a in seen: continue
                seen.add(a); st+=adj[a]
        badv+=comp-1
    return bad,badv,len(vs)-len(ed)+len(F),len(F)
def comps(F):
    F=set(F); ed={}
    for f in F:
        for e in edges(f): ed.setdefault(e,[]).append(f)
    c=0; seen=set()
    for s in F:
        if s in seen: continue
        c+=1; st=[s]
        while st:
            a=st.pop()
            if a in seen: continue
            seen.add(a)
            for e in edges(a): st+=ed[e]
    return c
best=None
for run in range(400):
    if best and best[0]<=24: break
    F=set()
    cost=lambda F:(lambda a:3*a[0]+4*a[1]+(6 if a[2]%2==0 else 0)+.15*a[3]+(0 if F else 50))(analyse(F))
    for c in random.sample(cubes,min(6,len(cubes))): F^=set(cube_faces(c))
    cur=cost(F); T=3.
    for it in range(2500):
        c=random.choice(cubes); G=F^set(cube_faces(c)); w=cost(G)
        if w<=cur or random.random()<math.exp((cur-w)/T): F,cur=G,w
        T=max(.25,T*.998)
        a=analyse(F) if cur<12 else None
        if a and F and a[0]==0 and a[1]==0 and a[2]%2==1 and comps(F)==1:
            if best is None or a[3]<best[0]: best=(a[3],a[2],sorted(F)); print("run",run,"faces",a[3],"chi",a[2],flush=True)
if best:
    print(best[2])

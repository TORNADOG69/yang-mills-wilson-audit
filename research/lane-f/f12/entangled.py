# F12: a touching link (degree 4 or 6) is 'free at v' if following the corner paths at v from its strands leads back to itself. E = links free at neither end.
import random,sys,time,itertools
from collections import defaultdict,Counter
from cut import *
def entangled(X):
    inc=defaultdict(list)
    for i,p in enumerate(X):
        for l,s in links(p): inc[l].append(i)
    T=[l for l in inc if len(inc[l])>2]; free=Counter()
    for l in T:
        for v in (l[0],sh(*l)):
            ok=True
            for i in inc[l]:
                cur=i; k=l
                while 1:
                    # other link of plaquette cur at v
                    o=[m for m,_ in links(X[cur]) if m!=k and v in(m[0],sh(*m))][0]
                    if len(inc[o])>2: ok&=(o==l); break
                    k=o; cur=[j for j in inc[o] if j!=cur][0]
            free[l]+=ok
    return [l for l in T if free[l]==0],T
seed=int(sys.argv[1]);random.seed(seed);cs=[(x,q) for x in itertools.product(range(2),repeat=4) for q in range(4)]
t0=time.time();st=defaultdict(lambda:[0,0,0.]);mn={}
while time.time()-t0<float(sys.argv[2]):
    S=set()
    for c in random.sample(cs,random.randint(2,8)): S^=cube(*c)
    X=sorted(S)
    if not X: continue
    E,T=entangled(X)
    r=analyse(X,3000)
    if not r: continue
    q=abs(r[1])/r[0]
    a=st[len(E)];a[0]+=1;a[2]=max(a[2],q);a[1]+=abs(q-1)<1e-9
    if len(E) not in mn or len(X)<len(mn[len(E)][0]): mn[len(E)]=(X,q)
for k in sorted(st): print('|E|=%d sets %d, |w|=best cut in %d, max |w|/best cut %.4f, 2^|E|=%d, smallest area seen %d'%(k,*st[k][:2],st[k][2],2**k,len(mn[k][0])))

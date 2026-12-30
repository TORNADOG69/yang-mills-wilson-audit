# F12: peel touching links. If l is free at an end v (its strands at v return to l, through uncut links), cut it there: pairing rho, coefficient exactly 1.
# After peeling nothing free is left: the core. Checks: core empty => |w| = one single cut exactly; else |w| <= 2^{b1} (5 per degree-6 link) x best cut.
import random,sys,time,itertools
from collections import defaultdict
from cut import *
def core(X):
    inc=defaultdict(list)
    for i,p in enumerate(X):
        for l,s in links(p): inc[l].append(i)
    mate={}                                   # (l,i)->j : plaquette j glued to i at l (cut or degree 2)
    for l,v in inc.items():
        if len(v)==2: mate[l,v[0]]=v[1];mate[l,v[1]]=v[0]
    left={l for l in inc if len(inc[l])>2};T=len(left)
    ch=True
    while ch:
        ch=False
        for l in list(left):
            for v in (l[0],sh(*l)):
                rho={};ok=True
                for i in inc[l]:
                    cur=i;k=l
                    while 1:
                        o=[m for m,_ in links(X[cur]) if m!=k and v in(m[0],sh(*m))][0]
                        if o==l: rho[i]=cur;break
                        if o in left: ok=False;break
                        k=o;cur=mate[o,cur]
                    if not ok:break
                if ok:
                    for i in rho: mate[l,i]=rho[i]
                    left.discard(l);ch=True;break
    V={v for l in left for v in(l[0],sh(*l))};par={v:v for v in V}
    def f(x):
        while par[x]!=x:x=par[x]
        return x
    comp=len(V)
    for l in left:
        a,b=f(l[0]),f(sh(*l))
        if a!=b: par[a]=b;comp-=1
    return T,left,len(left)-len(V)+comp,{l:len(inc[l]) for l in left}
random.seed(int(sys.argv[1]));cs=[(x,q) for x in itertools.product(range(2),repeat=4) for q in range(4)]
t0=time.time();st=defaultdict(lambda:[0,0,0.,0,999,99])
while time.time()-t0<float(sys.argv[2]):
    S=set()
    for c in random.sample(cs,random.randint(2,9)): S^=cube(*c)
    X=sorted(S)
    if not X: continue
    T,K,b1,dg=core(X)
    if int(sys.argv[3]) and not K: continue
    r=analyse(X,int(sys.argv[4]))
    if not r: continue
    q=abs(r[1])/r[0];bd=1
    if K: bd=2**b1 if max(dg.values())==4 else 5**b1
    assert q<=bd+1e-9,(X,q,bd)
    if not K: assert abs(q-1)<1e-9
    a=st[b1];a[0]+=1;a[1]+=abs(q-1)<1e-9;a[2]=max(a[2],q);a[3]=max(a[3],T);a[4]=min(a[4],len(X));a[5]=min(a[5],len(K))
for k in sorted(st): print('b1(core)=%d: sets %d, |w|=best cut in %d, max |w|/best cut %.4f, max touching links %d, min area %d, min core links %d'%(k,*st[k]))

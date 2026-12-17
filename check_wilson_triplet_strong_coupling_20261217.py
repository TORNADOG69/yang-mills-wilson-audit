from fractions import Fraction as F
from itertools import product, permutations, combinations
def sign(p):
    return (-1)**sum(p[i]>p[j] for i,j in combinations(range(3),2))
def dim(side):
    sites=list(product(range(side),repeat=3))
    def move(x,i): return tuple((z+(j==i))%side for j,z in enumerate(x))
    def edge(a,b): return tuple(sorted((a,b)))
    loops=set()
    for x in sites:
        for i,j in combinations(range(3),2):
            y,z=move(x,i),move(x,j); w=move(z,i)
            loops.add(frozenset([edge(x,y),edge(x,z),edge(y,w),edge(z,w)]))
        if side==4:
            for i in range(3):
                y=x; steps=[]
                for _ in range(4):
                    z=move(y,i); steps.append(edge(y,z)); y=z
                loops.add(frozenset(steps))
    assert len(loops)==3*side**3+(3*side**2 if side==4 else 0)
    out=[0,0]
    for p,sg in product(permutations(range(3)),product((-1,1),repeat=3)):
        if sign(p)*sg[0]*sg[1]*sg[2]!=1: continue
        def fx(x): return tuple((sg[i]*x[p[i]])%side for i in range(3))
        fix=sum(L==frozenset(edge(fx(x),fx(y)) for x,y in L) for L in loops)
        chi=[sum(sg[i] for i in range(3) if p[i]==i),
             sum(sg[i]*sg[j] for i,j in combinations(range(3),2) if {p[i],p[j]}=={i,j})]
        out=[a+c*fix for a,c in zip(out,chi)]
    assert all(x%8==0 for x in out)
    return tuple(x//8 for x in out)
def B(q): return (1+q)/(1-q)**3-1
def polymer(side,q):
    activity=B(q)
    return 3*side**3*10**6*activity**4/(1-100*activity)
def exp_up(x,k=128):
    assert 0<=x<k
    return (1-x/k)**(-k)
def bound(side,beta,n,m):
    H=lambda n:polymer(side,(beta/4)**n)
    hn,hm=H(n),H(m)
    # exp(x)-1 <= x exp(x), avoiding subtracting two large rationals.
    return hn*exp_up(hn+hm+beta*3*side**3*(n+m))/3
for side in (4,6,8):
    print('Side',side,'triplet dimensions',dim(side))
for side,beta,n,m,certificate in [(4,F(1,100),2,2,F(1,100_000)),
                                   (6,F(1,300),2,2,F(1,100_000)),
                                   (8,F(1,800),2,2,F(1,100_000))]:
    v=bound(side,beta,n,m)
    print('Side',side,'beta',beta,'upper certificate',float(v))
    assert v<certificate

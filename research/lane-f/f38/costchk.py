import itertools
def rep(L,f):
    S=L+2;E=(0,S-1);W=[p for p in itertools.product(range(S),repeat=3) if any(c in E for c in p)];Ws=set(W);neg={p for p in W if f(p,S)}
    def nb(p):
        for a in range(3):
            for d in(-1,1):
                q=list(p);q[a]+=d;yield tuple(q)
    def site(p): 
        return sum((p in neg)!=(q in neg) for q in nb(p) if q in Ws)+2*(p in neg)*sum(min(q)<0 or max(q)>=S for q in nb(p))
    m=0
    for a in range(3):
        for z in E:
            for u,v in itertools.product(range(S-1),repeat=2):
                t=0
                for i,j in itertools.product((0,1),repeat=2):
                    r=[u+i,v+j];r.insert(a,z);t+=site(tuple(r))
                m=max(m,t)
    return len(neg),len(W),m
d=lambda p,S:sum(c in(0,S-1) for c in p)==1 and all(c in(0,S-1) or c%2 for c in p)
c=lambda p,S:sum(p)%2
e=lambda p,S:all(x%2 for x in p)
for L in(3,4,5,6,8,10,12): print(L,"dense",rep(L,d),"checker",rep(L,c),"f=1/8 (old pattern)",rep(L,e))

import itertools, numpy as np
def run(Ls, ax=0):
    D=3; t=[d for d in range(D) if d!=ax]; l=Ls[ax]
    def lk(p,mu): p=list(p); p=[p[i]%Ls[i] for i in range(D)]; return (tuple(p),mu)
    # plaquettes as sets of links
    plaq=[]
    for p in itertools.product(*[range(L) for L in Ls]):
        for mu,nu in itertools.combinations(range(D),2):
            pm=list(p);pm[mu]+=1; pn=list(p);pn[nu]+=1
            plaq.append(frozenset([lk(p,mu),lk(pm,nu),lk(pn,mu),lk(p,nu)]))
    assert all(len(P)==4 for P in plaq)
    lines=[q for q in itertools.product(*[range(Ls[d]) for d in t])]
    paths=set(); raw=0; bad=0
    for q in lines:
        for e in t:
            for s in (1,-1):
                for x0 in range(l):
                    for k in range(1,l):
                        base=[0]*D; base[t[0]]=q[0]; base[t[1]]=q[1]
                        nb=list(base); nb[e]+=s
                        E=[]; ax0=[]
                        for i in range(l):
                            x=(x0+i)%l
                            src = nb if i<k else base
                            p=list(src); p[ax]=x; L=lk(p,ax); E.append(L); ax0.append(L)
                        # rungs: edge between base and nb at x0 and x0+k
                        for xr in (x0,(x0+k)%l):
                            lo = base if s==1 else nb
                            p=list(lo); p[ax]=xr; E.append(lk(p,e))
                        fs=frozenset(E); raw+=1
                        assert len(fs)==l+2
                        paths.add(fs)
                        A=set(ax0)
                        if any(len(P&A)>=2 for P in plaq): bad+=1
    N=len(lines)
    print(Ls,"ax",ax,"raw",raw,"distinct",len(paths),"2Nl(l-1)",2*N*l*(l-1),"plaquette-sharing violations",bad,
          "straight-line overlap", any(len(P)==l for P in paths))
for Ls in [(3,3,3),(4,3,3),(3,4,5),(5,3,3),(3,3,4),(4,4,4),(6,3,5)]:
    for ax in range(3): run(Ls,ax)

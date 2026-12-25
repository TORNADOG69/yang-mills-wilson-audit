from mpmath import mp, besseli, mpf, log, sqrt, findroot, matrix, eig
import itertools
mp.dps=30
def r(n,b): return besseli(n+1,b)/besseli(1,b)
b=mpf('0.5')
r1=r(1,b); print('r1(.5)',r1, 'r1/b',r1/b, 'r1(1)',r(1,1))
w=r1**2*mpf(4)**(mpf(55)/81); print('w',w)
c0=lambda x:2*besseli(1,x)/x
fac=(c0(1)/c0(b)**2)**81; print('c0 factor',fac,'D bound with 1.065142317390^4',fac*mpf('1.065142317390')**4, '^(27/8)',fac*mpf('1.065142317390')**(mpf(27)/8))
# F(w) via Ihara-Bass
eigs=[(6,1),(3,6),(0,12),(-3,8)]
def F(x): 
    d=(1-x**2)**54
    for l,m in eigs: d*=(1-l*x+5*x**2)**m
    return d**(-mpf(1)/2)
# series coefficients via taylor
from mpmath import taylor
co=taylor(F,0,8); print('F coeffs',[mp.nstr(c,8) for c in co])
tail=F(w)-1-27*w**3-81*w**4-324*w**5; print('pin6 tail',tail)
r2_4=r(2,4); print('r2(4)',r2_4)
pin=81*r1**8*(1+3*r2_4)+324*r1**10*(1+3*r2_4)+tail
D=fac*mpf('1.065142317390')**4
Eh=D*pin; print('Ehigh',Eh)
E3=r1**6*(27*(1+3*r(2,2)**3)**2+216*(4*r(1,2)**3)**2); print('E3',E3)
E=(sqrt(E3)+sqrt(Eh))**2; print('E',E)

import itertools
V=list(itertools.product(range(3),repeat=3)); adj={v:set() for v in V}; edges=set()
for v in V:
    for d in range(3):
        u=list(v); u[d]=(u[d]+1)%3; u=tuple(u); adj[v].add(u); adj[u].add(v); edges.add(frozenset((u,v)))
print('V,E',len(V),len(edges))
# count simple cycles by length up to 6
def cycles(L):
    found=set()
    for s in V:
        def dfs(path):
            if len(path)==L:
                if s in adj[path[-1]]:
                    es=frozenset(frozenset((path[i],path[(i+1)%L])) for i in range(L)); found.add(es)
                return
            for u in adj[path[-1]]:
                if u not in path: dfs(path+[u])
        dfs([s])
    return len(found)
print({L:cycles(L) for L in (3,4,5,6)})
# min edge boundary over subsets: check all subsets is 2^27 too many; check boundary>=6 via random+structured
import random
mn=99
for _ in range(200000):
    k=random.randint(1,26); S=set(random.sample(V,k)); b=sum(1 for e in edges if len(e&S)==1); mn=min(mn,b)
print('random min boundary',mn)

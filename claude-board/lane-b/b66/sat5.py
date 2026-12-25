# B66: second, independent check that the co-plaquette graph of the 3^3 torus has no proper 5-colouring (SAT, CaDiCaL),
# and that 6 colours suffice. Symmetry break: the four links of one plaquette get colours 0,1,2,3.
import itertools
from pysat.solvers import Cadical153
n=3
links=[(x,a) for x in itertools.product(range(n),repeat=3) for a in range(3)]; idx={l:i for i,l in enumerate(links)}
def sh(x,a): y=list(x); y[a]=(y[a]+1)%n; return tuple(y)
plaqs=[[idx[(x,a)],idx[(sh(x,a),b)],idx[(sh(x,b),a)],idx[(x,b)]] for x in itertools.product(range(n),repeat=3) for a in range(3) for b in range(a+1,3)]
for K in (5,6):
    v=lambda e,c: e*K+c+1
    s=Cadical153()
    for e in range(81): s.add_clause([v(e,c) for c in range(K)])
    for p in plaqs:
        for e,f in itertools.combinations(p,2):
            for c in range(K): s.add_clause([-v(e,c),-v(f,c)])
    for c,e in enumerate(plaqs[0]): s.add_clause([v(e,c)])
    print(K,"colours:", "SAT" if s.solve() else "UNSAT")

# M196: Z2 2-cycles in Z^4 that contain a given LINK (i.e. one of the 6 plaquettes through it), by area, from connected 3-chains of
# <= 4 elementary 3-cubes; plus the KP sum per link with the sphere weight 4 u^A (SU(2) fundamental, closed orientable) at beta = 1.
import sys, math
from collections import defaultdict
from scipy.special import iv
sys.setrecursionlimit(10000)
exec(open('count_cycles.py').read().split('P0=')[0])   # reuse cube_faces, plaq_cubes, D
L0=((0,0,0,0),0)   # link at origin in direction 0
plaqs=[]
for d in range(1,D):
    plaqs.append(((0,0,0,0),frozenset({0,d})))
    y=[0,0,0,0]; y[d]=-1; plaqs.append((tuple(y),frozenset({0,d})))
def boundary(chain):
    cnt=defaultdict(int)
    for c in chain:
        for f in cube_faces(c): cnt[f]^=1
    return frozenset(f for f,v in cnt.items() if v)
cycles=set(); start=set()
for p in plaqs:
    for c in plaq_cubes(p): start.add(frozenset([c]))
frontier=list(start)
for k in range(1,5):
    nxt=set()
    for ch in frontier:
        b=boundary(ch)
        if any(p in b for p in plaqs) and len(b)<=18: cycles.add(b)
        if k<4:
            for c in ch:
                for f in cube_faces(c):
                    for c2 in plaq_cubes(f):
                        if c2 not in ch: nxt.add(ch|{c2})
    frontier=list(nxt)
byA=defaultdict(int)
for b in cycles: byA[len(b)]+=1
u=iv(2,1.0)/iv(1,1.0)
print("u(1) =",round(u,5)); tot=0
for A in sorted(byA):
    t=byA[A]*4*u**A; tot+=t; print(f"area {A:2d}: {byA[A]:7d} cycles through the link, weight sum 4u^A*N = {t:.3e}")
print("KP sum per link (areas <= 18, a = 0):",f"{tot:.4e}")

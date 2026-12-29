# M196: count Z2 2-cycles (closed plaquette surfaces mod 2) in Z^4 containing a fixed plaquette, by area, as boundaries of
# connected sets of up to KMAX elementary 3-cubes. Exact for area <= AMAX only if every such cycle bounds a 3-chain of <= KMAX cubes
# (true for small areas; we report counts per area and the largest 3-chain size that produced each area).
import itertools, sys
from collections import defaultdict
D=4; KMAX=int(sys.argv[1]) if len(sys.argv)>1 else 4; AMAX=int(sys.argv[2]) if len(sys.argv)>2 else 16
def cube_faces(c):     # 3-cube = (base point, frozenset of 3 directions); faces = plaquettes (point, frozenset of 2 dirs)
    x,dirs=c; fs=[]
    for d in dirs:
        rest=frozenset(dirs-{d})
        fs.append((x,rest)); y=list(x); y[d]+=1; fs.append((tuple(y),rest))
    return fs
def plaq_cubes(p):     # 3-cubes containing plaquette p
    x,dirs=p; out=[]
    for d in range(D):
        if d in dirs: continue
        nd=frozenset(dirs|{d}); out.append((x,nd)); y=list(x); y[d]-=1; out.append((tuple(y),nd))
    return out
P0=((0,0,0,0),frozenset({0,1}))
# grow connected 3-chains (connected via shared plaquettes) that contain a cube through P0
seen=set(); cycles={}   # boundary frozenset -> min cubes
def boundary(chain):
    cnt=defaultdict(int)
    for c in chain:
        for f in cube_faces(c): cnt[f]^=1
    return frozenset(f for f,v in cnt.items() if v)
frontier=[frozenset([c]) for c in plaq_cubes(P0)]
for k in range(1,KMAX+1):
    nxt=set()
    for ch in frontier:
        b=boundary(ch)
        if P0 in b and len(b)<=AMAX:
            if b not in cycles or cycles[b]>k: cycles[b]=k
        if k<KMAX:
            for c in ch:
                for f in cube_faces(c):
                    for c2 in plaq_cubes(f):
                        if c2 not in ch: nxt.add(ch|{c2})
    frontier=list(nxt); print("k",k,"chains",len(frontier),file=sys.stderr)
byA=defaultdict(int)
for b in cycles: byA[len(b)]+=1
for A in sorted(byA): print(A,byA[A])

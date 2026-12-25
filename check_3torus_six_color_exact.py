# Exact finite coloring witness (no solver needed).
import itertools
L=3;V=list(itertools.product(range(L),repeat=3));ix={v:i for i,v in enumerate(V)}
def step(v,a):return tuple((x+(j==a))%L for j,x in enumerate(v))
def edge(v,a):return 3*ix[v]+a
plaq=[(edge(v,a),edge(step(v,a),b),edge(step(v,b),a),edge(v,b)) for v in V for a,b in itertools.combinations(range(3),2)]
col=[0,3,2,1,4,3,5,0,4,2,0,5,0,2,5,1,3,5,5,3,1,3,5,1,4,2,1,0,1,4,3,5,0,5,4,2,5,1,3,2,4,3,0,2,3,3,1,0,1,2,5,4,3,0,0,4,5,1,0,4,5,2,3,2,4,1,3,0,1,4,5,1,5,4,2,4,0,2,0,1,2]
assert len(col)==81 and set(col)==set(range(6))
assert all(len({col[e] for e in p})==4 for p in plaq)
assert all(sum(e in p for p in plaq)==4 for e in range(81))
assert len(plaq)==81 and 81%4!=0
print('6-color witness PASS', [col.count(c) for c in range(6)])
# 4-color impossible: each of 81 plaquettes would use each color once,
# but a color class contributes 4 times its size, since each edge in exactly four plaquettes.

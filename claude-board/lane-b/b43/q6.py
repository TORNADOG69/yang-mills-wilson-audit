import itertools
gray={0:(0,0),1:(0,1),2:(1,1),3:(1,0)}
def bits(v):
    x,y,z=v&3,(v>>2)&3,v>>4; return gray[x]+gray[y]+gray[z]
V=range(64); B={v:bits(v) for v in V}
nb=lambda v:[((v&3)+s)%4+4*((v>>2)&3)+16*(v>>4) for s in (1,3)]+[(v&3)+4*((((v>>2)&3)+s)%4)+16*(v>>4) for s in (1,3)]+[(v&3)+4*((v>>2)&3)+16*(((v>>4)+s)%4) for s in (1,3)]
ok=all(sum(a!=b for a,b in zip(B[v],B[w]))==1 for v in V for w in nb(v)) and len(set(B.values()))==64
print("C4^3 -> Q6 Gray map is a graph isomorphism:",ok)
from functools import lru_cache
@lru_cache(None)
def E(d,n):
    if d==0: return 0
    return max(E(d-1,a)+E(d-1,n-a)+min(a,n-a) for a in range(max(0,n-2**(d-1)),min(n,2**(d-1))+1))
print("E6(L)=sum popcount for L=0..64:",all(E(6,L)==sum(bin(i).count('1') for i in range(L)) for L in range(65)))
# brute check: max induced edges of L-subsets of Q3/Q4 equals the recursion (exhaustive Q4)
def Q(d): return [(a,b) for a in range(2**d) for b in range(a+1,2**d) if bin(a^b).count('1')==1]
for d in (3,4):
    edges=Q(d); ok=True
    for L in range(2**d+1):
        best=max(sum(1 for a,b in edges if a in S and b in S) for S in map(set,itertools.combinations(range(2**d),L)))
        ok&= best==E(d,L)
    print("exhaustive Q%d max induced edges == recursion:"%d,ok)

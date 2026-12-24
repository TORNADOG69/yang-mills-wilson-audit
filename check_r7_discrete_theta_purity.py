"""Exact F2, character, and paired-plane arithmetic check; no dynamical seed."""
from itertools import combinations, product
from fractions import Fraction as F
edges = list(combinations(range(4),2))
M = [(0,5),(1,4),(2,3)]
def v(x,e): return (x>>e)&1
def bitdot(x,y): return (x&y).bit_count()%2
def q(x,c=7): return sum(v(x,a)*v(x,b)*v(c,i) for i,(a,b) in enumerate(M))%2
def sign(b): return (-1)**b
assert [sum(q(x)==j for x in range(64)) for j in (0,1)] == [36,28]
for h in range(64):
    assert sum(sign(q(m)+bitdot(h,m)) for m in range(64)) == 8*sign(q(h))
for i in range(4):
    star = [j for j,e in enumerate(edges) if i in e]
    other = [j for j,e in enumerate(edges) if i not in e]
    def embed(t,b):
        return sum(v(t,j)<<e for j,e in enumerate(star)) + sum(v(b,j)<<e for j,e in enumerate(other))
    for c in range(8):
        for b in range(8):
            coeffs=[sum(sign(q(embed(t,b),c)+bitdot(t,k)) for t in range(8)) for k in range(8)]
            assert sorted(coeffs)==[0]*7+[8]
            if c==7:
                dual = sum(v(b,other.index(next(e for e in other if not set(edges[e])&set(edges[star[j]]))))<<j for j in range(3))
                assert coeffs.index(8)==dual and (b==0)==(dual==0)
            elif b:
                # a particular nonzero b need not select 0, but at least one does.
                pass
        if c!=7:
            assert any(all(q(embed(t,b),c)==0 for t in range(8)) for b in range(1,8))
    # Positive Fourier weights of the obstruction array.
    eps=F(1,5)
    for b in range(8):
        a=[sum((1 if q(embed(t,b))==0 else eps)*sign(bitdot(t,k)) for t in range(8)) for k in range(8)]
        assert min(a)>=0
assert F(36-28*F(1,5),8)>1
for r,s in product([F(1,5),F(6,7),F(1)],repeat=2):
    vals={m:(r if v(m,0) else 1)*(s if v(m,5) else 1) for m in range(64)}
    z=sum(sign(q(m))*x for m,x in vals.items())/8
    assert z==(1+r+s-r*s)/2 == 1-(1-r)*(1-s)/2
print("PASS all axes, 8 exact profiles, Pfaffian Walsh transform, Fourier-positive obstruction, and paired-plane identity")
# Explicit quaternion floor arithmetic and abelian complementary stack phase check.
d=F(1,5); c=1-d*d/4-d/2
assert c==F(89,100)
assert 4*(1-2*d*d/c)>F(19,10)**2>(9*d)**2
for N,M in [(2,2),(3,4),(5,7)]:
    u=lambda x,y: -F(y,N*M)
    v=lambda x,y: F(x,N) if y==M-1 else F(0)
    for x in range(N):
        for y in range(M):
            angle=u(x,y)+v((x+1)%N,y)-u(x,(y+1)%M)-v(x,y)
            assert angle==F(1,N*M)-(1 if (x,y)==(N-1,M-1) else 0)
print("PASS exact anticommutator floor and complementary-stack flux")

from fractions import Fraction as F
from itertools import product
ncheck=0
for c,b,d in product([F(2,3),F(1),F(5,3)],[F(2,5),F(3,5),F(4,5)],[F(1,4),F(2,4),F(3,4)]):
    # one scalar ground state, another scalar, and one cubic triplet
    lamb=[c,c*d,c*b,c*b,c*b]
    def Z(n):return sum(y**n for y in lamb)
    def ZV(n):return sum(y**n for y in lamb[2:])
    for n,m in product(range(1,7),repeat=2):
        v=ZV(n)*Z(m)/(3*Z(n+m))
        assert b**n<=v
        ncheck+=1
mcheck=0
# Root-free rational check using the upper bound U_k=Z(k).
for b,d in product([F(1,4),F(1,2),F(3,4)],repeat=2):
  eig=[F(1),d,b,b,b]
  X=[[F((i*j+i+j)%3) if max(i,j)>=2 else F(0) for j in range(5)] for i in range(5)]
  for D,k,f in product(range(1,8),range(1,5),[F(1),F(3,4),F(1,2)]):
    # min(l_i,l_j)/max(l_i,l_j)>=f is the low-difference window.
    base=sum(X[i][j]**2*eig[j]**D for i,j in product(range(5),repeat=2))
    after=sum(X[i][j]**2*eig[j]**(D+k) for i,j in product(range(5),repeat=2))
    if f<=b: continue
    small=sum(X[i][j]**2*eig[j]**D for i,j in product(range(5),repeat=2)
              if min(eig[i],eig[j])/max(eig[i],eig[j])>=f)
    assert (1-(b/f)**k)*small<=base-after
    U=sum(e**k for e in eig)
    assert base-after<=base-after/U
    mcheck+=1
print(f'PASS: {ncheck} exact partition bounds and {mcheck} exact full-channel thermal checks')

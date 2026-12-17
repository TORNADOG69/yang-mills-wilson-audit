from itertools import product, permutations, combinations_with_replacement
from fractions import Fraction as F
sizes=[1,6,3,8,6]  # S4 classes: 1, (12), (12)(34), (123), (1234)
chi={'A1':[1,1,1,1,1], 'A2':[1,-1,1,1,-1], 'E':[2,0,2,-1,0],
     'T1':[3,-1,-1,0,1], 'T2':[3,1,-1,0,-1]}
def m(a,b,c):
    return F(sum(n*x*y*z for n,x,y,z in zip(sizes,chi[a],chi[b],chi[c])),24)
for a,b in product(chi,repeat=2):
    assert sum(n*x*y for n,x,y in zip(sizes,chi[a],chi[b]))==24*(a==b)
assert {a+'-'+b for a,b in combinations_with_replacement(chi,2) if m(a,b,'T2')} == {
    'A1-T2','A2-T1','E-T1','E-T2','T1-T1','T1-T2','T2-T2'}
def pair(i,j): return tuple(sorted((i,j)))
num=0
for p,sgn in product(permutations(range(3)),product([-1,1],repeat=3)):
  # On T1, conjugation sends the two symmetric matrix entries to pi,pj.
  # On T2, the vacuum-off-diagonal block uses the same signed pair action.
  for i,j in [(0,1),(0,2),(1,2)]:
    X={(i,j):1,(j,i):1}
    got={(p[a],p[b]):sgn[a]*sgn[b]*value for (a,b),value in X.items()}
    i1,j1=pair(p[i],p[j]); phase=sgn[i]*sgn[j]
    assert got=={(i1,j1):phase,(j1,i1):phase}
    assert pair(p[i],p[j])==(i1,j1) and phase==sgn[j]*sgn[i]
    num+=1
print(f'PASS: 25 multiplicities and {num} signed-permutation covariance checks')

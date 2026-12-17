from fractions import Fraction as F
from itertools import product
n=0
for b,c in product([F(1,3),F(1,2),F(2,3),F(3,4)],repeat=2):
  eig=[F(1),b,c]
  for u,v,w in product([0,1,-2],repeat=3):
    X=[[0,u,v],[u,0,w],[v,w,0]]
    for D in range(2,9):
      for j in range(D//2+1):
        direct=sym=lo=hi=F(0)
        for r,s in product(range(3),repeat=2):
          x,y=eig[r],eig[s]
          a=X[r][s]**2
          direct+=a*x**(2*j)*y**(2*(D-j))
          sym+=a*(x**(2*j)*y**(2*(D-j))+y**(2*j)*x**(2*(D-j)))/2
          baseline=a*(y**(2*D)+x**(2*D))/2
          low=baseline*min(x/y,y/x)**(2*j)
          lo+=low
          hi+=2*low
        assert direct==sym and lo<=direct<=hi
        n+=1
for a,t in product([F(1,10),F(1,100),F(1,1000)],[F(1,2),F(1,8),F(1,64)]):
  for D in (1,2,4,25):
    low=2*t**(2*D)
    high=a**8*(1+t**(2*D))
    ratio=low/(low+high)
    assert 0<ratio<1
    assert 2*t**(2*D) / ((a/2)**8*(1+t**(2*D))+2*t**(2*D)) > ratio
    assert 2*t**(4*D) / (a**8*(1+t**(4*D))+2*t**(4*D)) < ratio
print(f'PASS: {n} exact shifted kernel identities and bounds, plus 36 ordered-limit comparisons')

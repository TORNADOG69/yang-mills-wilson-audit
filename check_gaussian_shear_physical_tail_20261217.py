from fractions import Fraction as F
from itertools import product

terms = [(0, 0), (0, 3), (3, 0), (3, 3)]
def wick(x):
    r2 = sum(u*u for u in x)
    I = [[F(i == j) - F(2*x[i]*x[j], r2) for j in range(4)] for i in range(4)]
    def c(i,j,k,l):
        return I[i][k]*I[j][l] - I[i][l]*I[j][k]
    return sum(c(1,a,1,b)*c(2,a,2,b) + c(1,a,2,b)*c(2,a,1,b) for a,b in terms)

n=0
for x in product(range(-2,3),repeat=4):
    r2=sum(u*u for u in x)
    if not r2:
        continue
    want=2*(1-F(2*(x[1]**2+x[2]**2),r2)+F(8*x[1]**2*x[2]**2,r2*r2))
    assert wick(x)==want, (x,wick(x),want)
    n+=1
# Independent central differences on the explicit model, exact rational arithmetic.
def shape(x):
    r2=sum(u*u for u in x)
    return (1-2*(x[1]**2+x[2]**2)/r2+8*x[1]**2*x[2]**2/r2**2)/r2**4
base=[F(4),F(0),F(0),F(0)]
last=None
for k in (4,8,16,32,64,128):
    s=F(1,k)
    lap=0
    for j in range(4):
        hi=base[:]; lo=base[:]
        hi[j]+=s;lo[j]-=s
        lap+=(shape(hi)+shape(lo)-2*shape(base))/s**2
    err=abs(lap*4**10-40)
    assert last is None or err<last
    last=err
assert last<F(1,100)
print(f'{n} exact Wick identities; Laplacian finite-difference diagnostic converges to 40.')

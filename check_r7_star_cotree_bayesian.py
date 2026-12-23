from fractions import Fraction as F
from math import factorial, isqrt
cs={3:F(235,100000),5:F(39,100000),7:F(45,1000000),9:F(3,1000000)}
def I(x,n):
    t=(x/2)**n / factorial(n); s=t
    for k in range(1,25):
        t *= (x/2)**2 / (k*(n+k)); s+=t
    r=(x/2)**2 / (25*(n+25))
    return s, s+t*r/(1-r)
def R(x,n): return I(x,n+1)[1]/I(x,1)[0]
def Z(x,k): return 2*I(x,1)[k]/x
def Tlower(x):
    m=F(14,33); s=F(0)
    for k in range(8):
        s += m*x**(2*k+1)/factorial(2*k+1)
        m *= F(2*(k+1),2*k+5)
    return s/Z(x,1)
for n,c in cs.items():
    h=F(1,20)
    assert h**(2*n-2)/(2**(2*n)*factorial(n+1)**2) <= c
    for j in range(1,250):
        a,b=F(j,20),F(j+1,20)
        assert (R(b,n)/a)**2 <= c
def rootlower(t):
    z=t*100000000
    return F(isqrt(z.numerator//z.denominator),10000)
def upper(b):
    r=R(b,1)
    t=b*b*(5+20*r*r)
    m=min(t/(1+rootlower(t+9))**2,
          t/(F(3,2)+rootlower(t+F(15,4)))**2)
    lead=F(800,471)*r*m
    tail=sum((n+1)*R(b,n)*min(1,c*t) for n,c in cs.items())
    tail+=(b/2)**11/factorial(11)/(1-(b/2)**2/(12*13))
    return lead+F(822,1000)*tail
low=[]
for j in range(100,250):
    a,b=F(j,100),F(j+1,100)
    L=Tlower(a)-upper(b)
    assert L>F(17,100)>F(1,6), (j,L)
    low.append(L)
assert min(range(len(low)),key=lambda j:low[j])==149

print('PASS exact star cotree obstruction on beta [1,2.5]')

from fractions import Fraction as F
from math import factorial
def I(n,t):
 t=F(t); a=t/2; u=a**n/factorial(n); lo=F(0)
 for k in range(31):
  lo+=u;u*=a*a/((k+1)*(n+k+1))
 # t <=4, successive omitted ratios <= 4/32**2 <1/200
 return lo,lo+u*F(200,199)
def r(n,t):
 a,b=I(n+1,t);c,d=I(1,t);return a/d,b/c
def A(n):
 lo=hi=F(0)
 for j in range(3):
  for m in range(abs(n-2*j),n+2*j+1,2):
   a,b=r(m,1);lo+=(m+1)*a;hi+=(m+1)*b
 return lo,hi
V=F(123,100); u=A(0)[1]-V
for n in range(1,13):
 lo,hi=A(n);a,b=r(n,1);_,c=r(n,3)
 diff=max(abs(lo-V*(n+1)*b),abs(hi-V*(n+1)*a))
 u+=(n+1)*c**4*diff
# A_n <= 9(n+5) and V*(n+1)<=2(n+5), bound tail (n+1)*11(n+5)*((3/2)^n/(n+1)!)^4
n=13
tail=(n+1)*11*(n+5)*(F(3,2)**n/factorial(n+1))**4
# successive ratio <1/100 for n>=13
assert F(n+2,n+1)*F(n+6,n+5)*(F(3,2)/(n+2))**4<F(1,100)
u+=tail*F(100,99)
assert u<0
# Denominator bounded strictly positive: original reweighted probability exp(cos)>=e^-1,
# so sign comparison above suffices without numerical lower denominator.
# V_m uniform all n using adjoint actual L22 <=.275 and pointwise upper for j>=2
def var_bound(m):
 s=1+3*F(275,1000)**m
 for j in range(2,10):s+=(2*j+1)*r(2*j,4)[1]**m
 # tail n=20 onward; factorial bound r_n(4)<=2^n/(n+1)!, ratio <=4/((n+2)(n+3))
 n=20;tail=(n+1)*(F(2)**n/factorial(n+1))**m
 assert F(n+3,n+1)*(F(4,(n+2)*(n+3)))**m<F(1,50)
 return s+tail*F(50,49)
W=F(1018,1000); H=F(1241,1000)
assert var_bound(4)<W and var_bound(2)<H
r2=r(2,1)[1];r3=r(3,1)[1]; q=F(1,8)
# n>=3 successive-ratio bound q applies (and also n>=2).
a4=(192*V+48*W)*r2**4+(192*F(232,100)+48*W)*r3**4/(1-q**4)
a6=2560*H*r2**6/(1-q**6)
a8=39840*H*r2**8/(1-q**8)
at=F(384,100)*H*(5*r2)**10/((1-(5*r2)**2)*(1-q**10))
T=a4+a6+a8+at
print('plaquette chi2 squared cap',float(V),'guard slack',float(-u))
print('winding4 variance bound',float(var_bound(4)),'length>=6 bound',float(var_bound(2)))
print('weighted trace components',*[float(x) for x in (a4,a6,a8,at)],'total',float(T),'HS²',float(T*T))
assert T<F(8,10000) and T*T<F(64,100000000)
print('exact rational PASS')
odd=(192*F(232,100)+48*W)*r3**4/(1-q**4)+2560*H*r3**6/(1-q**6)+39840*H*r3**8/(1-q**8)+F(384,100)*H*(5*r3)**10/((1-(5*r3)**2)*(1-q**10))
print('odd high spin trace upper all odd winding sectors',float(odd),'HS²',float(odd*odd))
assert T<F(687281,10**9) and odd<F(3,10**7)

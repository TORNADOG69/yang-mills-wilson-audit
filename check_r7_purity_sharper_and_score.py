"""Exact rational checks: sharper conditional cube seed and score Rayleigh.
No actual total covariance, isotropic seed or continuum gap asserted.
"""
from fractions import Fraction as Q
from math import factorial

def F_upper(u, N=10):
    assert 0 <= u < 1
    v=sum((u**j/factorial(j) for j in range(1,N+1)),Q(0))
    v+=u**(N+1)/factorial(N+1)/(1-u/(N+2))
    w=v*v/2
    assert 0 <= w < 1
    return sum((w**j/j for j in range(1,N+1)),Q(0))+w**(N+1)/((N+1)*(1-w))
e=Q(232,10000)
a=[]
for i, bound in enumerate([2754869,11422088,49226670,231611310]):
    u=2**i*e+sum((2**(i-j-1)*a[j] for j in range(i)),Q(0))
    assert F_upper(u)<Q(bound,10**10),(i,u)
    a.append(Q(bound,10**10))
Cz=Q(4304,100); Ch=Q(74)
q=Cz*e
H=sum(2**(3-i)*a[i] for i in range(4))
assert a[-1]<=Cz*e**2 and H<=Ch*e**2
assert q==Q(62408,62500)<1 and 2*Ch<Cz**2
assert Ch*e**2<1
print("directional seed .0232, q =",float(q),"PASS")

# Positive Bessel series with exact tail. I_3(4)/I_2(4) < .52.
def I(n,x,N=24):
    def term(k):return Q(x,2)**(n+2*k)/(factorial(k)*factorial(n+k))
    s=sum((term(k) for k in range(N+1)),Q(0))
    ratio=Q(x*x,4*(N+2)*(N+2+n))
    assert ratio<1
    return s,s+term(N+1)/(1-ratio)
assert I(3,4)[1]<Q(52,100)*I(2,4)[0]
r=Q("0.24019372")
A4=192*4*r**6
A44=9504*16*r**12
A0=1+A4+A44
G=3*A4+6*A44
V=48*(3+8*Q(".52"))*3*2*Q(".485208")
v=G**2/V
# The earlier independent rectangle/chair/prism minimal increment.
L0=Q("1.155999045632")
assert A0>Q("1.15308")
assert v<L0**2
gain=v/L0
L=L0+gain
assert L>Q("1.156195")
# z<=2log(1+h2), h2<=E/L². e exp lower by positive terms.
Etarget=L**2*sum(((e/2)**j/factorial(j) for j in range(1,7)),Q(0))
assert Etarget>Q(".015597")
# Strongest existing aggregate unchanged, ANY residual block only if total diagonal tail <= target.
known=Q(".013463704"); residual=Q(".0000784"); E=Q(".015597")
assert E-known-residual>0
assert (E-known-residual)**2>4*known*residual
assert E<Etarget
print("A4, A44",float(A4),float(A44))
print("score V", float(V),"var lower",float(v),"gain",float(gain))
print("L >",float(L),"E threshold >",float(Etarget),"residual .0000784 PASS")

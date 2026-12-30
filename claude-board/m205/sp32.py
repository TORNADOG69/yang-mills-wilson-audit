# M205: size of spin-3/2 on a fundamental cycle at a vertex. Corner function psi_odd = sum_{half-int j} sqrt(d_j u_j) chi_j.
# For a k-cycle of corners at one vertex, integrating the inner links gives sum_j c_j^{k/2} d_j^{2-k} (chi_j * chi_j' -> delta/d_j).
from mpmath import besseli, mpf, sqrt
I=lambda n: besseli(n,1)
u={j: I(int(2*j+1))/I(1) for j in (0.5,1,1.5,2,2.5)}
d={j:int(2*j+1) for j in u}
c={j:d[j]*u[j] for j in u}
for k in (3,4,6):
    base=c[0.5]**(k/2)*2**(2-k); extra=c[1.5]**(k/2)*4**(2-k)+c[2.5]**(k/2)*6**(2-k)
    print("k=%d cycle: spin-1/2 %.5g, spin-3/2+5/2 add %.3g relative (sqrt: %.3g)"%(k,base,extra/base,(1+extra/base)**.5-1))
print("corner amplitudes sqrt(c_j):",{j:float(sqrt(c[j])) for j in c})
print("integer/fundamental plaquette coefficient ratio 3u_1/2u =",float(c[1]/c[0.5]))
# effect on F9 eq.3 at u'=.35, q=.0105 if every vertex factor sqrt(E_v) is inflated by the k=3 value (cube corners dominate)
import math
uu=0.24019; up=.35; q=.0105; f=1.00202
def S(x,fv):
    r=2**(1/3)*(uu/up)*(math.exp(x)/(1-3*q))**2*fv**(4/3)
    if r>1: return float('inf')
    return 48*uu**6*math.exp(12*x)*fv**8+3*(q-4*up**6*(1-3*q)**12)*r**10
for fv in (1,f):
    b=max((x*1e-5-S(x*1e-5,fv),x*1e-5) for x in range(1,8000)); print("vertex inflation %.5f: mu_max=%.5f at x=%.5f"%(fv,b[0],b[1]))

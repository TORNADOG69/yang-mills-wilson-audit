# M162: check E[D^1(U)] = (I3(k)/I1(k)) * Id for U ~ exp(k * x0) dHaar on SU(2) (x0 = tr U / 2), i.e. E[chi_1(U V)] = a(k) chi_1(V) for every V,
# and that tr of an SO(3) matrix is >= -1. Monte Carlo + quadrature.
import numpy as np, math
from mpmath import besseli, quad, pi, cos, sin, mpf
k=mpf(4)
# E[chi_1(U)] under density ∝ exp(k cos t) with Haar weight (2/pi) sin^2 t on t in [0,pi]; chi_1 = 1 + 2 cos 2t ; claimed 3*I3/I1
num=quad(lambda t: (1+2*cos(2*t))*mp_exp(k*cos(t))*sin(t)**2,[0,pi]) if False else None
from mpmath import exp as mexp
num=quad(lambda t: (1+2*cos(2*t))*mexp(k*cos(t))*sin(t)**2,[0,pi]); den=quad(lambda t: mexp(k*cos(t))*sin(t)**2,[0,pi])
print("E chi_1 =",num/den,"  3*I3/I1 =",3*besseli(3,k)/besseli(1,k))
rng=np.random.default_rng(0)
def q2so3(q):
    a,b,c,d=q
    return np.array([[a*a+b*b-c*c-d*d,2*(b*c-a*d),2*(b*d+a*c)],[2*(b*c+a*d),a*a-b*b+c*c-d*d,2*(c*d-a*b)],[2*(b*d-a*c),2*(c*d+a*b),a*a-b*b-c*c+d*d]])
mn=min(np.trace(q2so3(q/np.linalg.norm(q))) for q in rng.normal(size=(100000,4)))
print("min tr SO(3) over 1e5 random =",mn)

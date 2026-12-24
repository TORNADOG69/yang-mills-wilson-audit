# X19: adjoint content of M72's blocked-action projections, in Dot's/X7's terms.
# Weight w(theta) = exp(bF cos th + bA (4cos^2 th - 1)/3); character coefficients a_j = <chi_j>_w / d_j, Haar (2/pi) sin^2 th.
# eta_j = a_j(mixed)/a_j(Wilson at beta_W matched on a_1/2) - 1.
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
def a(j,bF,bA):
    w=lambda t: np.exp(bF*np.cos(t)+bA*(4*np.cos(t)**2-1)/3)*np.sin(t)**2
    chi=lambda t: np.sin((2*j+1)*t)/np.sin(t)
    num=quad(lambda t: chi(t)*w(t),0,np.pi,limit=200)[0]; den=quad(w,0,np.pi,limit=200)[0]
    return num/den/(2*j+1)
pts=[("b2.5 k1 l=0.37",2.28,-0.07),("b2.3 k1 l=0.74",1.84,-0.03),("b2.5 k2 l=0.74",1.66,-0.08),("b2.3 k2 l=1.48",0.72,0.02),
     ("interp. at bF=1.10",1.10,0.003),("Dot window, bA=+-0.01",1.10,0.01),("bA=-0.01",1.10,-0.01)]
js=[0.5,1,1.5,2,3]
print("%-24s %6s %7s %7s  "%("point","bF","bA","beta_W")+"  ".join("eta_%g"%j for j in js[1:]))
for name,bF,bA in pts:
    a12=a(0.5,bF,bA)
    bW=brentq(lambda b: a(0.5,b,0)-a12,0.05,8)
    etas=[a(j,bF,bA)/a(j,bW,0)-1 for j in js[1:]]
    print("%-24s %6.2f %7.3f %7.3f  "%(name,bF,bA,bW)+"  ".join("%+.2e"%e for e in etas))
print("Dot neighbourhood (2): |eta_n| <= 1e-4 (X7: needs a label cutoff; RG-certifiable ~1e-2)")

"""E23 numbers. x=g^2/16pi^2=1/(4 pi^2 beta), beta=4/g^2. c(t)=c0(1+c1 x). Two-loop beta function dx/dln t = 2 b0 x^2 + 2 b1 x^3 (g grows with t)."""
from math import *
print("shift per doubling, one loop: %.4f = 11 ln2/(3 pi^2) = %.4f"%(8*22/3*log(2)/(16*pi**2),11*log(2)/(3*pi**2)))
R=(40/9)/(4*pi**2)
print("response d ln c/d beta = %.4f/beta^2"%R)
for b in (10,6,4,2.4): print("beta1=%g: summed margin over ALL doublings from beta=oo to beta1: %.4f; per doubling there %.5f"%(b,R/b,R/b**2*.2575))
def th(n,CA,CF,T,c1):   # T = sum over Dirac flavours
    b0=11/3*CA-4/3*T; b1=34/3*CA**2-(20/3*CA+4*CF)*T
    xs=-b0/b1 if b0*b1<0 else None
    print("%-22s b0 %.3f b1 %.2f c1 %.3f fixed point x*=%s beta*=%s, summed margin to it %s"%(n,b0,b1,c1,xs and round(xs,4),xs and round(1/(4*pi**2*xs),3),xs and round(-c1*xs,4)))
th("pure SU(2)",2,0,0,-4.444); th("2 fundamental",2,.75,1,-1.5); th("10 fundamental",2,.75,5,1.218); th("2 adjoint",2,2,4,1.667)
# QED: x -> 0 at long distance, total margin finite
print("QED: x(t) falls to 0, summed margin = c1 x(start) with c1=1.296: finite, e.g. alpha=1/137: %.5f"%(1.296*4*pi/137/(16*pi**2)))
# gapped example: margin per doubling in a gapped shell model, from E21's kernel
from scipy.integrate import quad
g=lambda x: quad(lambda q:4*pi*q*q/(2*sqrt(q*q+x*x))*exp(-sqrt(q*q+x*x))*(q**4*2/45+x*x*q*q/3+x**4/2),0,120,limit=300)[0]
def S(t): return quad(lambda m:m*g(m*t)/t**6*(1 if m>1 else 0),1,1+60/t,limit=300)[0]
for t in (.05,.2,1,3): print("toy: Maxwell weight cut off below m=1, t=%g: -ln(256 rho)=%.3f"%(t,-log(256*S(2*t)/S(t))))

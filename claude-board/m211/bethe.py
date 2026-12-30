# M211: is the per-link KP ceiling intrinsic? Cube-only hard-core gas: 12 links per cube, 12 cubes per link, activity -w (worst case = negative real; Scott-Sokal).
from mpmath import besseli, findroot, mpf, exp, e
import math
u=lambda b: besseli(2,b)/besseli(1,b)
w=lambda b: 4*u(b)**6
k=d=12
w_kp=max(a*math.exp(-12*a)/12 for a in [i*1e-5 for i in range(1,20000)])          # KP: 12 w e^{12a} <= a
y=1/((d-1)*(k-1)+(d-1)); w_bethe=y*(1-(d-1)*y)**(k-1)                              # branch point of y = w/(1-(d-1)y)^(k-1)
print("cube-only thresholds in w: KP %.5f, Bethe(-) %.5f (ratio %.3f)"%(w_kp,w_bethe,w_bethe/w_kp))
for lab,wc in (("KP",w_kp),("Bethe",w_bethe),("Bethe x1.13 (lattice-cycle shift, as hard squares)",w_bethe*1.13)):
    b=findroot(lambda bb: w(bb)-wc, 1.3); print("  %s: beta* = %.3f (u = %.4f)"%(lab,float(b),float(u(b))))
print("check w(1) = %.5f"%float(w(1)))

# M222: on the horn |Im beta| < .584 with Re beta in [1.3, 10], |u_1(beta)| stays above u_1(1.3), so no absolute-value certificate
# (bounded by M211's ceiling, real beta0 <= ~1.3) can cover it.
from mpmath import besseli, mpc, fabs
u1=lambda b: besseli(2,b)/besseli(1,b)
c=u1(1.3); print("u_1(1.3) = %.4f (M211 ceiling ~1.25-1.31)"%float(c))
for x in (1.3,1.5,2.0,3.0,5.0,10.0):
    m=min(fabs(u1(mpc(x,.584*k/10))) for k in range(0,11))
    print("Re beta %.1f: min over |Im|<=.584 of |u_1| = %.4f  (ratio to u_1(1.3) %.2f)"%(x,float(m),float(m/c)))

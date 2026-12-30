# M220: independent check of Lane E's E9 section 1 table: R(b0) = {beta : |u_n(beta)| <= u_n(b0), n = 1..N}, u_n = I_{n+1}/I_1.
from mpmath import besseli, mpc, mpf, fabs
N=12
def inR(b,b0):
    return all(fabs(besseli(n+1,b)/besseli(1,b)) <= besseli(n+1,b0)/besseli(1,b0)*(1+1e-12) for n in range(1,N+1))
def disc(b0):
    # largest r with the circle |beta| = r inside R (check 48 angles), bisection
    import math
    lo,hi=0.0,float(b0)*1.5
    for _ in range(30):
        r=(lo+hi)/2
        if all(inR(mpc(r*math.cos(t),r*math.sin(t)),b0) for t in [2*math.pi*k/48 for k in range(48)]): lo=r
        else: hi=r
    return lo
def strip_reach(b0,w):
    # largest Re beta with the vertical segment [x - i w, x + i w] inside R (check 13 points)
    lo,hi=0.0,float(b0)*1.5
    for _ in range(30):
        x=(lo+hi)/2
        if all(inR(mpc(x,w*k/6),b0) for k in range(-6,7)): lo=x
        else: hi=x
    return lo
for b0 in (0.62,0.8,1.0,1.2):
    print("b0 %.2f: disc %.3f, width .584 up to Re %.3f, width .292 up to Re %.3f"%(b0,disc(b0),strip_reach(b0,.584),strip_reach(b0,.292)))
print("--- rows for M216's closure with junctions")
for b0 in (0.65,0.70):
    print("b0 %.2f: disc %.3f, width .584 up to Re %.3f, width .292 up to Re %.3f"%(b0,disc(b0),strip_reach(b0,.584),strip_reach(b0,.292)))
import math
x=16; print("E9 Cor. check n=1, Y=.62, x=16: bound = %.3f"%(.62*(2/x)*(1+1*(1.5*math.log(48*x)+2.25))))

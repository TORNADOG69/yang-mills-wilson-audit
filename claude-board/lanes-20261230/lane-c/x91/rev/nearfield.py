# Near-field lower bound on kappa(y). Every boundary link y lies in exactly one plaquette p_y touching E' (gauge_rev.py).
# f(Z) = 1/2 tr(Q W), W = ordered product of p_y's other links (E' links free, dX links fixed), is invariant under
# the block gauge h (path ends at y's two outside endpoints) and 1-Lipschitz in each link; dist(W,hW') <= sum_z dist.
# Hence sum_{z in p_y} k(z,y) >= |d/d eps E f| per radian of tau_y. Leading order in beta: beta/4 (W ~ Haar,
# E_Haar<a,W><b,W> = <a,b>/4). Single-plaquette toy (W law prop. to exp(beta <a,W>)): I2(beta)/I1(beta).
import math
def ratio(beta,n=200000):
    num=den=0.0
    for i in range(n):
        th=(i+.5)*math.pi/n; w=math.exp(beta*math.cos(th))*math.sin(th)**2
        num+=math.cos(th)*w; den+=w
    return num/den
print("beta  beta/4  I2/I1(toy)  L_min from near field alone (L > 6 r)   report literal kappa")
lit={1.0:.195,1.2:.331,1.5:.614,2.0:1.853}
for b in (1.0,1.2,1.5,2.0):
    r=ratio(b); print("%.1f   %.3f   %.3f      %d                                   %.3f"%(b,b/4,r,math.floor(6*r)+1,lit[b]))

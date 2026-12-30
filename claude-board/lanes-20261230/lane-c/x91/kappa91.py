# X91 sizing. Half-space block X={x1<=-1}; E' = links with base x1<=-1; boundary link y=((0,0,0,0),e2), midpoint (0,.5,0,0).
# kappa_inf = sum_{z in E'} k(d(z,y)), d = Euclidean midpoint distance. Since every boundary link of a finite cube sees at most
# the half-space set of resampled links, sum_y kappa(y) <= |dX| kappa_inf, so L > 6 kappa_inf suffices (|E'|/|dX| = L/6, geom91).
import math, itertools, numpy as np
R=7
pts=[]
for v in itertools.product(range(-R,1),range(-R,R+1),range(-R,R+1),range(-R,R+1)):
    if v[0]>-1: continue
    for mu in range(4):
        m=np.array(v,float); m[mu]+=.5; pts.append(m)
P=np.array(pts); y=np.array([0,.5,0,0]); d=np.sqrt(((P-y)**2).sum(1))
# counts by M214's bins (lower edges .5,1.0,1.5,...)
print("resampled links by midpoint distance to y:")
for lo in np.arange(0.5,4.01,.5): print("  [%.1f,%.1f): %d"%(lo,lo+.5,((d>=lo)&(d<lo+.5)).sum()))
print("  d<0.5:",(d<.5).sum(),"  nearest:",np.sort(d)[:6])
M214={1.0:(.0069,.0038,.0007,3.2),1.2:(.0115,.0064,.0012,3.2),1.5:(.0200,.0112,.0022,3.0),2.0:(.0341,.0195,.0044,1.8)}
def kprof(r,mrate,dd,scale=1.0):
    r5,r10,r15=r
    k=np.where(dd<1.0,r5,np.where(dd<1.5,r10,r15*np.exp(-mrate*np.maximum(dd-1.75,0))))
    return scale*k
print("\nModel L: k(z,y)=M214 plaquette response at same distance (per radian), tail e^{-m d} (m from M214). Lower bound on k.")
for b,(r5,r10,r15,mr) in M214.items():
    kap=kprof((r5,r10,r15),mr,d).sum()
    print("  beta=%.1f kappa_inf=%.3f  -> L>6kappa=%.2f, i.e. L=1 already passes this model"%(b,kap,6*kap))
print("\nModel N: near field c on the 3 links of y's plaquette (d<1.2), others c*exp(-m(d-0.71)), m=3.0/3.4 (beta<=1.5), 1.8 (beta=2)")
for mr in (3.4,3.0,1.8):
    for c in (0.1,0.2,0.3,0.5,1.0):
        k=np.where(d<1.05,c,c*np.exp(-mr*(d-0.71)))
        kap=k.sum(); L=math.floor(6*kap)+1
        print("  m=%.1f c=%.1f kappa_inf=%.2f  L_needed=%d"%(mr,c,kap,L))

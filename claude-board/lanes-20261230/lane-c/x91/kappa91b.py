# X91 sizing, part 2: lower bound kappa_lb = (1/6) sum over internal plaquettes p of r(d_p) (W1 duality: F = (1/6) sum_p s_p Re tr U_p/2
# is 1-Lipschitz per link, each link lies in <= 6 plaquettes), r = M214 RMS plaquette response per unit Lie parameter, binned by
# plaquette-centre distance as in D42's anA.profile (bin lower edges .5, 1.0, 1.5; tail beyond 2.0 extrapolated with rate m).
import math, itertools, numpy as np
R=7
E=set()
for v in itertools.product(range(-R,0),range(-R,R+1),range(-R,R+1),range(-R,R+1)):
    for mu in range(4): E.add((v,mu))
y=np.array([0,.5,0,0]); C=[]
for v in itertools.product(range(-R,0),range(-R,R),range(-R,R),range(-R,R)):
    for mu in range(4):
        for nu in range(mu+1,4):
            e=lambda k: tuple(1 if i==k else 0 for i in range(4)); add=lambda a,b: tuple(p+q for p,q in zip(a,b))
            L4=[(v,mu),(add(v,e(mu)),nu),(add(v,e(nu)),mu),(v,nu)]
            if all(l in E for l in L4):
                c=np.array(v,float); c[mu]+=.5; c[nu]+=.5; C.append(c)
C=np.array(C); dp=np.sqrt(((C-y)**2).sum(1))
print("internal plaquettes by centre distance: ",[(lo,int(((dp>=lo)&(dp<lo+.5)).sum())) for lo in (0.5,1.0,1.5,2.0,2.5,3.0)])
P=[]
for (v,mu) in E:
    m=np.array(v,float); m[mu]+=.5; P.append(m)
P=np.array(P); dl=np.sqrt(((P-y)**2).sum(1))
M214={1.0:(.0069,.0038,.0007,3.2),1.2:(.0115,.0064,.0012,3.2),1.5:(.0200,.0112,.0022,3.0),2.0:(.0341,.0195,.0044,1.8)}
def prof(r,mr,dd):
    r5,r10,r15=r
    return np.where(dd<1.0,r5,np.where(dd<1.5,r10,np.where(dd<2.0,r15,r15*np.exp(-mr*(dd-1.75)))))
print("%5s %8s %8s %8s | L needed (smallest L > 6 kappa): lb, literal, 4x literal"%("beta","k_lb","k_lit","4k_lit"))
for b,(r5,r10,r15,mr) in M214.items():
    klb=prof((r5,r10,r15),mr,dp).sum()/6; klit=prof((r5,r10,r15),mr,dl).sum()
    Ln=lambda k: math.floor(6*k)+1
    print("%5.1f %8.3f %8.3f %8.3f | %d, %d, %d"%(b,klb,klit,4*klit,Ln(klb),Ln(klit),Ln(4*klit)))
# sensitivity to the beta=2 tail rate
for mr in (1.8,2.5,3.0):
    klit=prof((.0341,.0195,.0044),mr,dl).sum(); print("beta=2, tail rate %.1f: k_lit=%.3f L=%d"%(mr,klit,math.floor(6*klit)+1))

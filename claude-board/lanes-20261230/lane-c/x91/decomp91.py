# X91 task 1: which factors drive X87's side ~150. Uses X87's X(m) (size87.py) vectorised:
# X(m)=c(3m)^3 * 6 beta pi^2 a1 * sum_{t in Z^3} exp(-gam sqrt(m^2+|t|^2)), condition X(m) < target.
import math, numpy as np
R=60; t=np.arange(-R,R+1); T2=(t[:,None,None]**2+t[None,:,None]**2+t[None,None,:]**2).astype(float)
def X(m,gam,c=4,a1=0.035,beta=1.0,cube=3):
    s=np.exp(-gam*np.sqrt(m*m+T2)).sum()
    return c*(cube*m)**3*6*beta*math.pi**2*a1*s
d=4
f1=(3*(2**(d+1)+1))**-d; f2=2.0**(-2*d); f3=math.exp(-4)
eps=f1*f2*f3
print("eps(4)=%.3e = [3(2^5+1)]^-4 %.2e * 2^-8 %.2e * e^-4 %.2e ; ln(1/eps)=%.1f = %.1f + %.1f + %.1f"%(eps,f1,f2,f3,-math.log(eps),-math.log(f1),-math.log(f2),-math.log(f3)))
def mneed(gam,target,**kw):
    m=1
    while X(m,gam,**kw)>target and m<400: m+=1
    return m
rows=[("X87 baseline: eps(4), rate ln3",math.log(3),eps,{}),
      ("rate 3.0 (M214), eps(4)",3.0,eps,{}),
      ("rate 3.4 (M214), eps(4)",3.4,eps,{}),
      ("rate 3.0, drop e^-4",3.0,eps/f3,{}),
      ("rate 3.0, drop e^-4 and 2^-2d",3.0,eps/f3/f2,{}),
      ("rate 3.0, target 1 (all three OP constants dropped)",3.0,1.0,{}),
      ("rate 3.0, target 1, face count (3m)^3 -> m^3",3.0,1.0,dict(cube=1)),
      ("rate ln3, target 1",math.log(3),1.0,{}),
     ]
print("%-55s %4s %6s"%("scenario","m","side 3m"))
out=[]
for lab,g,tg,kw in rows:
    m=mneed(g,tg,**kw); out.append((lab,m)); print("%-55s %4d %6d"%(lab,m,3*m))
# cost of each OP constant in slab width, at rate gamma: ln(1/f)/gamma
for g in (math.log(3),3.0):
    print("rate %.2f: slab-width cost of [3(2^5+1)]^-4: %.1f, 2^-8: %.1f, e^-4: %.1f (side = 3x)"%(g,-math.log(f1)/g,-math.log(f2)/g,-math.log(f3)/g))

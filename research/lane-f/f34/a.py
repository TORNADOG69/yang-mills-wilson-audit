import numpy as np
from math import pi
print(4/(8*pi**2)*2,4/(8*pi**2)*22/3, 32*pi**2/40, 160/(32*pi**2))
# exact identity check, U(1)-like compact lattice in 2D 3x3 torus? free-form check in 4D lattice per colour
L=16;k=2*pi*np.arange(L)/L;s=4*np.sin(k/2)**2
P=(s[:,None,None,None]+s[None,:,None,None]+s[None,None,:,None]+s[None,None,None,:]).ravel()
def e(t):return 1.5*np.exp(-2*t*P)[1:].sum()/L**4
def D(t):return 3*(P*np.exp(-2*t*P)).sum()/L**4
t=.25;h=1e-5
print(-(e(t+h)-e(t-h))/2/h,D(t))
for l in(1,2,3):
  T=l*l/16;ts=np.linspace(T,4*T,4001);v=np.array([D(x) for x in ts]);J=((v[1:]+v[:-1])/2*np.diff(ts)).sum()
  u=l**4*e(T);u2=16*l**4*e(4*T);print(l,u,u2,16*u-16*l**4*J,16*l**4*J/u)
# smoothed mode RP, coarse unit l, var 4t=l^2/4
from math import erfc,exp,sqrt
def C(x,w,sg=.5):
  y=np.linspace(-8,8,200001);g=np.exp(-y*y/2);g/=g.sum();return (g*np.exp(-w*abs(x+sg*y))).sum()
for w in(.05,.2,.5,1):
  c=[C(i,w) for i in range(5)]
  print(w,np.linalg.eigvalsh([[c[0],c[1]],[c[1],c[2]]])[0],np.linalg.eigvalsh([[c[1],c[2]],[c[2],c[3]]])[0])

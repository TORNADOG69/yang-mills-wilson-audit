import numpy as np
from scipy.special import iv
u=iv(2,1.0)/iv(1,1.0); w=4*u**6
items=[(180,10,20),(240,12,24),(3276,14,28),(6816,16,32),(20292*3,18,36)]
def D(a,x):
    s=sum(c*4*u**A*np.exp(x*L)*(1+a)**(L-1) for c,A,L in items)
    s+=1e-4*np.exp(x*20)*(1+a)**19   # mixed spin-1 face, M196 a=0 value
    return s
def C(a,x): return 12*w*np.exp(12*x)*(1+a)**11
for mu in [0,.01,.02,.03]:
    A=np.linspace(.005,.2,2000); r=[a-C(a,a+mu)-D(a,a+mu) for a in A]; i=int(np.argmax(r))
    a=A[i]; print(mu,"a",round(a,3),"C",round(C(a,a+mu),4),"D_est",round(D(a,a+mu),4),"slack",round(r[i],4))
# M200's own (C) check: D at x=.097 dressed 1.05
print("M200-style D at x=.097, dress 1.05:", sum(c*4*u**A*np.exp(.097*L)*1.05**L for c,A,L in items)+1e-4*np.exp(.097*20)*1.05**20)

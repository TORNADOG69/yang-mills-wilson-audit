import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
# 1. monotonicity
bs=np.linspace(1e-4,1,2001)
for j2 in [1,2,3,4]:
    uj=iv(j2+1,bs)/iv(1,bs); d=np.diff(uj)
    print("2j=",j2,"u_j(1)=",uj[-1],"min diff",d.min(), "monotone", (d>0).all())
u=iv(2,1.0)/iv(1,1.0); u1=iv(3,1.)/iv(1,1.); w=4*u**6
print("u",u,"u1",u1,"w",w, "-4log u",-4*np.log(u))
# complex beta: ratio |u_j(1+i eps)|/u_j(1)
for eps in [0.01,0.05]:
    z=1+1j*eps
    print(eps,[abs(iv(n+1,z)/iv(1,z))/(iv(n+1,1.)/iv(1,1.)) for n in [1,2,3,10]])
# 5. their budget vs corrected recursion
B=np.e*60
def S_tree(x):
    r=B*w*np.exp(12*x); return 12*w*np.exp(12*x)/(1-r) if r<1 else np.inf
def C_rec(a,x):  # cube root dressed by full T<=a at its other 11 links
    return 12*w*np.exp(12*x)*(1+a)**11
print("mu  a_best(theirs) room(theirs) | corrected: a_best room_rec room_mix")
for mu in [0,.01,.02,.03,.04]:
    A=np.linspace(.005,.3,3000)
    r1=[a-S_tree(a+mu) for a in A]; i1=int(np.argmax(r1))
    r2=[a-C_rec(a,a+mu) for a in A]; i2=int(np.argmax(r2))
    # mixed: animal tree for cube skeleton, each cube's 12 links dressed by (1+D) where D=non-cube part: approximate effective cube weight w(1+a)^12 is too crude; use per-cube weight w*e^{12x}*(1+a)^{12} in animal bound
    def S_mix(a,x):
        r=B*w*np.exp(12*x)*(1+a)**12; return 12*w*np.exp(12*x)*(1+a)**12/(1-r) if r<1 else np.inf
    r3=[a-S_mix(a,a+mu) for a in A]; i3=int(np.argmax(r3))
    print(mu, round(A[i1],3), round(r1[i1],4),"|", round(A[i2],3), round(r2[i2],4), "|", round(A[i3],3), round(r3[i3],4))
# non-tree estimate at x=.097, dress (1+a)
x=.097
for name,cnt,area,links in [("A10",180,10,20),("A12",240,12,24),("A14",3276,14,28),("A16",6816,16,32)]:
    v=cnt*4*u**area*np.exp(x*links); print(name, v)
mixed=1e-4*np.exp(x*20); print("mixed spin-1 face (M196 1e-4 at a=0)",mixed)

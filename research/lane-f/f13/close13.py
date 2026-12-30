# F13: (A) forest-type X (no closed loop of touching links), F11/F12 scheme; (B) ALL spin-1/2 X, F9 vertex bound with every one of the 2^17 classes. Certified q.
from math import *
import re,numpy as np
Q={float(a):float(b) for a,b in re.findall(r"u ([\d.]+) M.*?q <= ([\d.]+)",open('cert.out').read())}
def u_(b):
    I=lambda n:sum((b/2)**(2*k+n)/(factorial(k)*factorial(k+n)) for k in range(40)); return I(2)/I(1)
def T(x,u,up,q):
    t=0;e=up*(1-3*q)**2;rem=12*(q-4*up**6*(1-3*q)**12)
    for _ in range(3000):
        r=u*exp(2*x)*(1+t)**2/e
        if r>=1:return None
        n=expm1(48*u**6*exp(12*x)*(1+t)**11+rem*r**10)
        if n>.4:return None
        if abs(n-t)<1e-13:return n
        t=n
def A(b):
    u=u_(b);return max(((x-t,x,t,up) for up,q in Q.items() for x in [i/1000 for i in range(1,400)] for t in [T(x,u,up,q)] if t is not None),default=None)
d=np.load('vertex_table.npz');cyc,E,k=d['cyc'],d['E'],d['k'];prs=[(a,b) for a in range(8) for b in range(a+1,8) if a//2!=b//2]
m=np.zeros(len(cyc),int)
for l in range(8):
    on=np.zeros(len(cyc),bool)
    for i,p in enumerate(prs):
        if l in p: on|=((cyc>>i)&1)==1
    m+=on
nz=k>0;K=k[nz];M=m[nz];lp=(K/4)*log(2)+.5*np.log(E[nz])
def B(b):
    u=u_(b);best=None
    for up,q in Q.items():
        for x in [i/500 for i in range(1,200)]:
            r=np.exp((4/K)*(lp+K/4*log(u/up)+M/2*(x-log(1-3*q)))).max()
            if r>=1: break
            s=48*u**6*exp(12*x)+3*(q-4*up**6*(1-3*q)**12)*r**10
            if best is None or x-s>best[0]: best=(x-s,x,s,up,r)
    return best
print('(A) forest-type'); 
for b in(.6,.7,.75,.8,.82,.84,.85,.86): print(b,A(b))
print('(B) all spin-1/2 sets')
for b in(.3,.4,.45,.5,.52,.54,.56,.6): print(b,B(b))

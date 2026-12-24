import numpy as np
from scipy.special import ive
rng=np.random.default_rng(7)
def G(b,th,V,p=0):
    W=V.sum(0); r=np.linalg.norm(W); rt=np.linalg.norm(W-th*V[p])
    return np.exp(th*b)*(r/rt)*ive(1,b*rt)/ive(1,b*r)*np.exp(b*(rt-r)), r, rt
worst1=0; worst2=0; worst3=0; n=6
for trial in range(200000):
    sc=rng.choice([0.02,0.2,1.0,5.0]); base=rng.normal(size=4); base/=np.linalg.norm(base)
    V=base+sc*rng.normal(size=(n,4)); V/=np.linalg.norm(V,axis=1)[:,None]
    if rng.random()<0.2: V[rng.integers(n)]*=-1
    b=rng.choice([1,5,20,80.]); th=rng.uniform(0.05,0.95)
    g,r,rt=G(b,th,V); m=th-r+rt; sig=n-r
    bound=max(1,(r/rt)**1.5)*np.exp(b*m)
    worst1=max(worst1,g/bound)
    X=rng.normal(size=4); X/=np.linalg.norm(X); worst2=max(worst2, sig-np.sum(1-V@X))  # sigma <= sum d_q(X)
    if r>th+1e-9: worst3=max(worst3, m-th*r*sig/(r-th))
print("max G/bound (<=1 expected):",worst1)
print("max sigma - sum_q d_q(X) (<=0 expected):",worst2)
print("max m - th*rho*sigma/(rho-th) (<=0 expected):",worst3)
# overflow-safe Z2 closed form
def z2(b,th,A):
    u=np.tanh(b); bp=(1-th)*b; tp=np.tanh(bp)
    pre=np.exp(th*b)*np.cosh(bp)/np.cosh(b)
    Q=((1-u**A)**2*pre*(1+u**(A-1)*tp)/(1+u**A)+(1+u**A)**2*pre*(1-u**(A-1)*tp)/(1-u**A))/(2*(1+u**(2*A)))
    return Q
for A in [4,16,64,256]:
    print("Z2 A=",A,[(b,float('%.6g'%z2(b,.5,A)),float('%.6g'%(1+(np.exp(b)-1)/A))) for b in [5,10,15]])

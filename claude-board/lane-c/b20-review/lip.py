import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(0)
def q(v):  # E(v)=exp(i v.sigma/2) as unit quaternion
    t=np.linalg.norm(v); 
    if t<1e-15: return np.array([1,0,0,0.])
    return np.concatenate([[np.cos(t/2)],np.sin(t/2)*v/t])
def d(u,v): # bi-invariant distance normalized so d(1,E(v))=|v|, |v|<=2pi
    c=abs(np.dot(q(u),q(v)))  # careful: SU(2) not SO(3): use signed
    c=np.dot(q(u),q(v)); c=np.clip(c,-1,1); return 2*np.arccos(c)
w=0.1; R=np.pi+w
def proj(x):
    u,v=x[:3],x[3:]
    nu,nv=np.linalg.norm(u),np.linalg.norm(v)
    if nu>R: u=u*R/nu
    if nv>R: v=v*R/nv
    return u,v
def f(x):
    u,v=proj(x); dd=d(u,v)
    if dd<1e-9: return 0
    return -np.linalg.norm(u-v)/dd
best=0
for i in range(250):
    x=rng.normal(size=6); x=x/np.linalg.norm(x)*rng.uniform(0,2*R)
    r=minimize(f,x,method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-12,'maxiter':4000})
    best=max(best,-r.fun)
print("global sup |u-v|/d over ball R=pi+0.1:",best)
print("local formula (R/2)/sin(R/2):",(R/2)/np.sin(R/2))
print("4sin^2(pi/8)=",4*np.sin(np.pi/8)**2, " factor 2.1*sqrt(2/that)=",2.1*np.sqrt(2/(4*np.sin(np.pi/8)**2)))
lam=4*np.sin(np.pi/8)**2; print("r bound lam/12/(3.88+1)=",lam/12/(1+2.1*np.sqrt(2/lam)))

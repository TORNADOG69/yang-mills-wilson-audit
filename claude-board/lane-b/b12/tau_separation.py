import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(0)
def qm(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0])
def unpack(x): return [x[4*i:4*i+4]/np.linalg.norm(x[4*i:4*i+4]) for i in range(3)]
def anti(h): return max(np.linalg.norm(qm(h[i],h[j])+qm(h[j],h[i])) for i in range(3) for j in range(i+1,3))
def tau(h): return qm(qm(h[0],h[1]),h[2])[0]
for d in [0.01,0.03,0.1,0.3]:
    best=1
    for s in range(300):
        x0=np.concatenate([np.eye(4)[k] for k in (1,2,3)])+0.3*rng.standard_normal(12)
        r=minimize(lambda x:abs(tau(unpack(x))),x0,constraints=[{'type':'ineq','fun':lambda x:d-anti(unpack(x))}],method='SLSQP')
        h=unpack(r.x)
        if anti(h)<=d*1.0001: best=min(best,abs(tau(h)))
    print(d,best,(1-best)/d,(1-best)/d**2)

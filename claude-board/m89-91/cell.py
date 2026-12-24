# M89 one-cell check: minimize sum_j (1 - 1/2 tr W_j) over W_1..W_4 in SU(2) (resp. U(1)) subject to W1 W2 W3 W4 = -1.
# Parametrize W_1..W_3 freely, W_4 = (W1W2W3)^{-1}(-1). Report min cost and the spread of minimizers (axes) over random restarts.
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(0)
def su2(v):
    a=np.linalg.norm(v); n=v/a if a>1e-14 else np.array([0,0,1.])
    return np.cos(a)*np.eye(2)+1j*np.sin(a)*(n[0]*np.array([[0,1],[1,0]])+n[1]*np.array([[0,-1j],[1j,0]])+n[2]*np.array([[1,0],[0,-1]]))
def cost(x):
    W=[su2(x[3*j:3*j+3]) for j in range(3)]; P=W[0]@W[1]@W[2]; W4=np.linalg.inv(P)@(-np.eye(2)); W.append(W4)
    return sum(1-0.5*np.trace(w).real for w in W)
res=[]
for r in range(60):
    x0=rng.normal(size=9)*1.5; o=minimize(cost,x0,method='BFGS',options={'gtol':1e-10})
    res.append((o.fun,o.x))
best=min(r[0] for r in res); print("SU(2) min cost %.6f (equal split predicts 4(1-cos(pi/4)) = %.6f)"%(best,4*(1-np.cos(np.pi/4))))
axes=[]
for f,x in res:
    if f<best+1e-6:
        v=x[0:3]; a=np.linalg.norm(v); axes.append(v/a*np.sign(np.cos(a)) if a>1e-9 else v)
axes=np.array(axes); print("SU(2) minimizers found:",len(axes)," spread of W1 axis (min |dot| between pairs): %.3f"%min(abs(axes[i]@axes[j]) for i in range(len(axes)) for j in range(len(axes))))
# U(1): angles theta_1..3 free, theta_4 = pi - sum (mod 2pi)
def cu(t):
    t4=np.pi-t.sum(); return sum(1-np.cos(np.r_[t,t4]))
rs=[minimize(cu,rng.uniform(-3,3,3)) for _ in range(60)]; bu=min(r.fun for r in rs)
sols=sorted(set(tuple(np.round(np.mod(r.x+np.pi,2*np.pi)-np.pi,4)) for r in rs if r.fun<bu+1e-6))
print("U(1) min cost %.6f, distinct minimizers:"%bu, sols)

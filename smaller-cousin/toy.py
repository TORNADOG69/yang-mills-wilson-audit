# Exact check: flux tube with free transporters. F(x) = -log int dU dV exp(b/2 tr(U X V* X*) + b/2 tr(U V*)), X = exp(i s3 x).
import numpy as np
from scipy.special import iv
from scipy.integrate import quad
h=lambda z: 2*iv(1,z)/z
rng=np.random.default_rng(1)
def rs(n):
    q=rng.normal(size=(n,4)); q/=np.linalg.norm(q,axis=1)[:,None]; return q
def mul(x,y):
    a,b,c,d=x.T; e,f,g,k=y.T
    return np.stack([a*e-b*f-c*g-d*k,a*f+b*e+c*k-d*g,a*g-b*k+c*e+d*f,a*k+b*g-c*f+d*e],1)
cj=lambda x: x*np.array([1,-1,-1,-1])
for b in (.5,1,2,4):
    Z=lambda x: quad(lambda u:h(2*b*np.sqrt(1-u*np.sin(x)**2)),0,1)[0]
    e=1e-2; K=-(2*np.log(Z(e))-2*np.log(Z(0)))/e**2
    U,V=rs(400000),rs(400000); x=.7; X=np.tile([np.cos(x),0,0,np.sin(x)],(400000,1))
    w=np.exp(b*mul(mul(U,X),mul(cj(V),cj(X)))[:,0]+b*mul(U,cj(V))[:,0])
    print('b=%.1f K numeric %.5f formula b I2(2b)/I1(2b) %.5f | Z(.7): integral %.5f direct MC %.5f +- %.5f'%(b,K,b*iv(2,2*b)/iv(1,2*b),Z(.7),w.mean(),w.std()/632))

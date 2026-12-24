import numpy as np, sys
sys.argv=[sys.argv[0],'4']
from wq import *
rng=np.random.default_rng(2)
e0=Eq(np.zeros((3,3)))[0]
K=4
# exact alpha from closed form on abelian line: W(c)=sum_{q,k!=0} 2 transverse * (1/2)*K f ... use W formula: sum_q sum_k [w(k+qc/K)-w(k)] with w=K f
ks=np.array([k for k in itertools.product(range(K),repeat=3) if any(k)])*2*np.pi/K
def Wab(c): 
    tot=0
    for q in (1,-1):
        p=ks+q*np.array([c,0,0])/K
        tot+=np.sum(K*np.sqrt(np.sum(4*np.sin(p/2)**2,1))-K*np.sqrt(np.sum(4*np.sin(ks/2)**2,1)))
    return tot
h=1e-3; print("closed-form alpha = -W''/2 at 0:", -(Wab(h)+Wab(-h)-2*Wab(0))/(2*h*h))
dirs=[np.eye(9)[2].reshape(3,3)]+[ (lambda n: n/np.linalg.norm(n))(rng.normal(size=(3,3))) for _ in range(4)]
for n in dirs:
    a=[-(Eq(t*n)[0]-e0)/t**2 for t in (0.1,0.2)]
    print("dir alpha (Richardson):", round((4*a[0]-a[1])/3,5), " raw",np.round(a,5))

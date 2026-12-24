import numpy as np, sys
sys.argv=[sys.argv[0],'4']
from wq import *
rng=np.random.default_rng(3)
e0=Eq(np.zeros((3,3)))[0]
for t in [1.0,2.0,3.0,5.4]:
    out=[]
    for i in range(3):
        n=rng.normal(size=(3,3)); n/=np.linalg.norm(n)
        e,m,V0,gn,nf=Eq(t*n); out.append((round(m,4),round(-(e-e0)/t**2,3),round(V0,3),nf))
    print("|C|",t,"(min fiber Hess eig, -W/|C|^2, V(C), fiberdim):",out)

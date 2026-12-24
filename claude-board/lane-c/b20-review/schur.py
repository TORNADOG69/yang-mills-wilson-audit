import numpy as np, sys
sys.argv=[sys.argv[0],'4']
from wq import *
rng=np.random.default_rng(1)
e0=Eq(np.zeros((3,3)))[0]
for t in [0.02,0.3]:
    vals=[]
    for i in range(6):
        n=rng.normal(size=(3,3)); n/=np.linalg.norm(n)
        vals.append(-(Eq(t*n)[0]-e0)/t**2)
    C=np.zeros((3,3)); C[0,2]=t; vals.append(-(Eq(C)[0]-e0)/t**2)
    print("t",t,"-W/|C|^2 over 6 random dirs + abelian:",np.round(vals,6))

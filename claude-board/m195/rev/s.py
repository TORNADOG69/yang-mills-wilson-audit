import numpy as np, itertools
from scipy.special import iv
u=iv(2,1)/iv(1,1); m=-4*np.log(u); print("u",u,"m",m)
R=8; r=np.arange(-R,R+1)
X=np.array(np.meshgrid(r,r,r,r,indexing='ij')).reshape(4,-1)
for name,d in [("l2",np.sqrt((X**2).sum(0))),("l1",np.abs(X).sum(0)),("linf",np.abs(X).max(0))]:
  for mm in [m/2, m]:
    S=6*np.exp(-mm*d).sum(); print(name,round(mm,3),"S",round(S,2),"r0(K=1)",round(1/(np.e*S),4))

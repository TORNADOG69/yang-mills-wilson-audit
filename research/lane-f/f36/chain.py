# F36 Prop. 1: reversible positive chain with rare slow states, covariance of 1(state>=1) ~ eta/t
import numpy as np
J=40;eta=.01;p=np.array([1-eta]+[eta*2.**-j for j in range(1,J+1)]);p/=p.sum();r=2.**-np.arange(J+1)
R=(p*r).sum();T=np.diag(1-r)+np.outer(r,p*r/R);print("stationary",abs(p@T-p).max(),"reversible",abs(p[:,None]*T-(p[:,None]*T).T).max())
s=np.sqrt(p);S=s[:,None]*T/s[None];w=np.linalg.eigvalsh((S+S.T)/2);print("min eig",w[0])
f=(np.arange(J+1)>=1)*1.;f-=p@f;g=f.copy()
for t in range(1,4097):
    g=T@g
    if t in (1,4,16,64,256,1024,4096): print(t,"t*cov/eta",t*(p*f*g).sum()/eta)

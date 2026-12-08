import numpy as np
rng=np.random.default_rng(631)
count=0
for _ in range(100):
 n=6; a=float(rng.uniform(.01,.2)); s=float(rng.uniform(.1,.9))
 K=rng.uniform(.01,1.,(n,n));K=(K+K.T)/2+np.eye(n)*rng.uniform(3,60)
 K=(K+K.T)/2
 ev,vec=np.linalg.eigh(K); K/=ev[-1]; ev/=ev[-1]
 psi=abs(vec[:,-1])
 B=rng.uniform(0,8,(n,n,n));B=(B+B.transpose(2,1,0))/2
 D=np.expm1(a*s*B)/(a*s)
 path=K[:,:,None]*K[None,:,:]
 S=(path*np.exp(a*s*B)).sum(axis=1)
 C=np.log(np.linalg.eigvalsh(S)[-1])/a
 weights=path*psi[:,None,None]*psi[None,None,:]
 for k in [1,2,4,6]:
  L=-np.log(ev[-k])/a
  delta=2*D.max()*(-np.expm1(-a*L))
  q=(np.exp(a*C)-np.exp(-2*a*L))/(a*s)
  bound=(np.sqrt(delta)+np.sqrt(max(0,q+2*delta)))**2
  for _ in range(7):
   z=rng.normal(size=k)+1j*rng.normal(size=k);z/=np.linalg.norm(z)
   f=(vec[:,-k:]@z)/psi
   direct=np.sum(weights*B*abs(f[None,:,None])**2)
   assert direct<=bound+1e-9,(direct,bound)
   count+=1
print(f'Passed {count} complex cutoff vectors in 100 reversible examples.')

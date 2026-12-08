import numpy as np
rng=np.random.default_rng(20261206)
for trial in range(80):
 n=8
 p=rng.random((n,n));p=p+p.T
 p=(np.diag(p.sum(axis=1))+p)
 pi=p.sum(axis=1); pi/=pi.sum(); p/=p.sum(axis=1)[:,None]
 s=np.sqrt(pi); S=s[:,None]*p/s[None,:]
 vals,vecs=np.linalg.eigh(S); a=.013
 H=-np.log(vals)/a; cutoff=float(H[2]+1e-9)
 F=vecs[:,H<=cutoff]
 B=rng.random((n,n,n)); B=(B+B.transpose(2,1,0))*37
 weight=np.einsum('i,ij,jk,ijk->ijk',pi,p,p,B)
 W=np.diag(weight.sum(axis=(0,2))/pi)
 M=weight.sum(axis=1)/np.outer(s,s)
 U=np.linalg.norm(F.T@W@F,2); J=np.linalg.norm(F.T@M@F,2)
 delta=2*B.max()*(-np.expm1(-a*cutoff))
 assert np.linalg.norm(F.T@(M-W)@F,2)<=2*np.sqrt(delta*U)+delta+1e-10
 assert U<=(np.sqrt(delta)+np.sqrt(J+2*delta))**2+1e-10
 for _ in range(15):
  z=rng.normal(size=F.shape[1])+1j*rng.normal(size=F.shape[1])
  f=F@(z/np.linalg.norm(z)); A=(f.conj()@W@f).real
  assert abs(f.conj()@(M-W)@f)<=2*np.sqrt(delta*A)+delta+1e-10
print('80 chains and 1200 complex cutoff vectors: all checks passed')

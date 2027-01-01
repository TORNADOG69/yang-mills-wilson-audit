# Free Maxwell, transverse momentum modes, cube side S, short period n=S/2, long 2n.
# (1) thermal defect z of the modes, with and without an observation term delta q^2/2 at every time.
# (2) z(alpha) when one temporal step (two in the long chain) has stiffness alpha instead of 1.
import numpy as np
def logdet(N,seams,alpha,w2):
    c=np.ones(N); c[seams]=alpha
    M=np.zeros((N,N))
    for t in range(N):
        u=(t+1)%N; M[t,t]+=c[t]+w2; M[u,u]+=c[t]; M[t,u]-=c[t]; M[u,t]-=c[t]
    return np.linalg.slogdet(M)[1]
def z(n,alpha,w2): # sqrt(alpha) norms cancel (1+1 seams against 2)
    return -logdet(n,[0],alpha,w2)+.5*logdet(2*n,[0,n],alpha,w2)
for S in (16,32,64):
    n=S//2; w2=4*np.sin(np.pi/S)**2
    E=2*np.arcsinh(np.sqrt(w2)/2); x=np.exp(-n*E)
    print('S',S,'one mode k=1: z=%.5f formula %.5f ; pinned delta=.5: %.2e'%(z(n,1.,w2),np.log((1+x)/(1-x)),z(n,1.,w2+.5)))
    for r in (.01,.1,.3,1,3,10,S):
        a=r/S; print('   alpha*S=%6.2f  z(alpha)/z=%.3f'%(r,z(n,a,w2)/z(n,1.,w2)))
# all nonzero transverse photon modes, 2 polarizations, S->large at n/S=1/2
tot=0
import itertools
for k in itertools.product(range(-6,7),repeat=3):
    k2=sum(i*i for i in k)
    if k2: x=np.exp(-np.pi*np.sqrt(k2)); tot+=2*np.log((1+x)/(1-x))
print('all photon modes z=',tot)

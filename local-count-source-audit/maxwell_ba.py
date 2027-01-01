# free Maxwell (Gaussian) : change of the local seam mark between the long and the short period, per transverse mode, n x (2n)^3, seam coupling alpha of order one
import numpy as np
def run(n,beta,alpha=4.):
    S=2*n; k=2*np.pi*np.arange(S)/S; l=(2-2*np.cos(k)); L=(l[:,None,None]+l[None,:,None]+l[None,None,:]).ravel(); u,c=np.unique(np.round(L[L>1e-12],10),return_counts=True)
    tot=0; z=0
    for lam,m in zip(u,c):
        kap=np.arccosh(1+lam/2)
        def chain(per): # per copies of an open chain of n steps (precision beta*...) joined by seams of precision alpha
            r=n-1; a=beta*(np.sinh(kap)/np.tanh(r*kap)+lam/2); b=beta*np.sinh(kap)/np.sinh(r*kap) # endpoints quadratic form a(x^2+y^2)/2-bxy, half layer of spatial action on each end included
            N=2*per; M=np.zeros((N,N))
            for i in range(per):
                x,y=2*i,2*i+1; M[x,x]+=a; M[y,y]+=a; M[x,y]-=b; M[y,x]-=b
                p,q=y,(2*i+2)%N; M[p,p]+=alpha; M[q,q]+=alpha; M[p,q]-=alpha; M[q,p]-=alpha
            return M,b
        M1,b=chain(1); M2,_=chain(2); C1=np.linalg.inv(M1); C2=np.linalg.inv(M2)
        # log Z per mode: (b factor)^(per/2) det^-1/2 ; z=2 log Z1 - log Z2 ; the prefactors cancel
        z+=2*m*(-np.linalg.slogdet(M1)[1]+.5*np.linalg.slogdet(M2)[1])
        tot+=2*m*lam*(C2[1,2]-C1[1,0])   # two polarisations; curl^2 = lam; <f(A) f(B)> across the seam
    return tot,z
for n in (4,8,16,32,64):
    for be in (2+.3715*np.log(n)*1.0,):
        t,z=run(n,be); t2,z2=run(n,1e3*be); print(n,'beta %.2f'%be,' sum of d<f f> = %.3e  times n: %.3f   z=%.4f |  beta x1000: %.3e  z=%.4f'%(t,t*n,z,t2,z2))

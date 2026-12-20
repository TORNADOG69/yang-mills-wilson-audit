# unconditional Gaussian (abelian, beta=1 action (1/2) sum F^2) F_12 two-point at time sep 0,1,2
import numpy as np, sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 48
k=(np.arange(N)+0.5)*2*np.pi/N
s=4*np.sin(k/2)**2
k0=k[:,None,None,None]; s0=s[:,None,None,None]; s1=s[None,:,None,None]; s2=s[None,None,:,None]; s3=s[None,None,None,:]
den=s0+s1+s2+s3
num=(s1+s2)/den
for tau in [0,1,2]:
    print(N,tau,np.mean(num*np.cos(tau*k0)))

import numpy as np
from scipy.special import ive
from scipy.integrate import quad
import itertools, sys

def z_modes(n, mu2=0.0, pols=2, excl0=True):
    N=2*n
    k=2*np.pi*np.arange(N)/N
    s2=np.sin(k/2)**2
    S=s2[:,None,None]+s2[None,:,None]+s2[None,None,:]
    w=2*np.arcsinh(np.sqrt(S+mu2/4))
    q=np.exp(-n*w)
    with np.errstate(divide='ignore'):
        c=np.log1p(q)-np.log1p(-q)
    if excl0: c[0,0,0]=0.0
    kk=np.sqrt(4*S)  # lattice |p_hat|
    return pols*c, kk

def fN_minus1(N,s):
    l=np.arange(1,N)
    return np.exp(-4*s*np.sin(np.pi*l/N)**2).sum()

def wrap(n,s):
    # 2F_n - F_2n = 2n sum_{m odd} e^{-2s} I_{|m|n}(2s)
    tot=0.0
    for m in range(1,400,2):
        v=ive(m*n,2*s)
        tot+=2*v
        if v<1e-300 or (m>3 and v<1e-18*tot): break
    return 2*n*tot

def integrand_u(u,n,mu2,excl0):
    s=np.exp(u)
    f=fN_minus1(2*n,s)
    G=(3*f+3*f*f+f**3) if excl0 else (1+f)**3
    return G*wrap(n,s)*np.exp(-s*mu2)

def z_heat(n,mu2=0.0,pols=2,excl0=True,smin=1e-4,smax=None,bins=None):
    if smax is None:
        pm=4*np.sin(np.pi/(2*n))**2 + mu2
        smax=80.0/pm
    if bins is None: bins=[smin,smax]
    out=[]
    for a,b in zip(bins[:-1],bins[1:]):
        v,err=quad(integrand_u,np.log(a),np.log(b),args=(n,mu2,excl0),limit=400,epsabs=0,epsrel=1e-10)
        out.append(pols/2*v)
    return out

# sup over |a_i|<=r of ||Hess f(a) - Hess f(0)||_op / r, f = Re tr(1 - e^{iA1}e^{iA2}e^{-iA3}e^{-iA4}), A_i = a_i.sigma/2 (SU(2))
import numpy as np
from scipy.linalg import expm
sig=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def E(a):
    t=np.linalg.norm(a)/2
    if t<1e-14: return np.eye(2,dtype=complex)
    n=a/np.linalg.norm(a); return np.cos(t)*np.eye(2)+1j*np.sin(t)*(n[0]*sig[0]+n[1]*sig[1]+n[2]*sig[2])
def f(x):
    a=x.reshape(4,3); U=E(a[0])@E(a[1])@E(-a[2])@E(-a[3]); return np.real(np.trace(np.eye(2)-U))
def hess(x,h=1e-4):
    n=len(x); H=np.zeros((n,n))
    for i in range(n):
        for j in range(i,n):
            e1=np.zeros(n);e2=np.zeros(n);e1[i]=h;e2[j]=h
            H[i,j]=H[j,i]=(f(x+e1+e2)-f(x+e1-e2)-f(x-e1+e2)+f(x-e1-e2))/(4*h*h)
    return H
H0=hess(np.zeros(12)); print("quadratic Hessian eigenvalues:",np.round(np.linalg.eigvalsh(H0),4))
rng=np.random.default_rng(1)
for r in [0.05,0.1,0.2,0.4]:
    worst=0
    for t in range(120):
        a=rng.normal(size=(4,3)); a=r*a/np.linalg.norm(a,axis=1,keepdims=True)*rng.uniform(0.5,1,size=(4,1))**0
        d=np.linalg.norm(hess(a.ravel())-H0,2)/r; worst=max(worst,d)
    print(f"r={r}: max ||H(a)-H(0)||/r = {worst:.4f}")

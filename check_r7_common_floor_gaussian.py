#!/usr/bin/env python3
"""Numerical sanity check ONLY for common-floor endpoint entropy; proof is analytic.
Checks noncommuting Gaussian onsite Hessians and compensated variable mixed blocks.
"""
import numpy as np

rng=np.random.default_rng(20261224)
def block(j,d): return slice(j*d,(j+1)*d)
def spd(d,scale):
    x=rng.normal(size=(d,d))
    return scale*(x@x.T)/d
def test(d,L,a,variable):
    lam=np.geomspace(.2,20,d)
    U,_=np.linalg.qr(rng.normal(size=(d,d)))
    A0=(U*lam)@U.T
    N=2*L
    H=np.zeros((N*d,N*d))
    for j in range(N):
        H[block(j,d),block(j,d)]=2*np.eye(d)/a+a*(A0+spd(d,2))
    for j in range(N):
        k=(j+1)%N
        if variable:
            B=rng.normal(size=(d,d))
            B/=np.linalg.norm(B,2)
            B*=rng.uniform(.5,1)
        else:
            B=np.eye(d)
        H[block(j,d),block(k,d)]=-B/a
        H[block(k,d),block(j,d)]=-B.T/a
    Cov=np.linalg.inv(H)
    ind=np.r_[np.arange(d), np.arange(L*d,(L+1)*d)]
    C=Cov[np.ix_(ind,ind)]
    f=np.linalg.inv(C)
    omega=2*np.arcsinh(a*np.sqrt(lam)/2)
    ratios=np.sinh(omega)/np.sinh(L*omega)
    xz=np.linalg.norm(f[:d,d:],"fro")
    xz_bd=2/a*np.linalg.norm(ratios)
    rho_x=2/a*np.sinh(omega[0])*np.tanh(L*omega[0])
    rho_z=2/a*np.sinh(omega[0])/np.tanh(L*omega[0])
    mi=.5*(np.linalg.slogdet(C[:d,:d])[1]+np.linalg.slogdet(C[d:,d:])[1]-np.linalg.slogdet(C)[1])
    mi_bd=.5*np.sum(ratios**2)/np.sinh(omega[0])**2
    # Independent half-conditional block inverse: Ky Fan partial sums.
    half=np.linalg.inv(H[d:L*d,d:L*d])
    sv=np.linalg.svd(half[:d,-d:],compute_uv=False)
    assert np.all(np.cumsum(sv)<=a*np.cumsum(ratios)+1e-10)
    assert xz<=xz_bd+1e-10
    assert np.linalg.eigvalsh(np.linalg.inv(C[:d,:d]))[0]>=rho_x-1e-9
    assert np.linalg.eigvalsh(f[d:,d:])[0]>=rho_z-1e-9
    assert mi<=mi_bd+1e-9
    return mi/mi_bd, xz/xz_bd

maxima=np.zeros(2)
n=0
for variable in (False,True):
    for d in (2,5,9):
        for L in (2,3,5,10):
            for a in (.03,.2,.8):
                for _ in range(3):
                    maxima=np.maximum(maxima,test(d,L,a,variable))
                    n+=1
print(f"PASS numerical check of {n} Gaussian instances; max I/bound={maxima[0]:.9f}, max HS/bound={maxima[1]:.9f}")


#!/usr/bin/env python3
"""Independent arithmetic and finite-size checks for the midpoint notes."""
import itertools
import json
import math
from fractions import Fraction as F
import numpy as np
from scipy.integrate import quad

def mul(a,b):
    x,i,j,k=a; w,p,q,r=b
    return (x*w-i*p-j*q-k*r,x*p+i*w+j*r-k*q,
            x*q+j*w+k*p-i*r,x*r+k*w+i*q-j*p)
def inv(a): return (a[0],-a[1],-a[2],-a[3])
def exp_from_tanhalf(t,axis):
    v=[F(0)]*3
    v[axis]=2*t/(1+t*t)
    return ((1-t*t)/(1+t*t),*v)
qq=0
for ta,tb in itertools.product([F(i,j) for i in range(-7,8) for j in (1,2,5)],repeat=2):
    u,v=exp_from_tanhalf(ta,0),exp_from_tanhalf(tb,1)
    comm=mul(mul(mul(u,v),inv(u)),inv(v))
    assert 1-comm[0]==2*u[1]**2*v[2]**2
    qq+=1
print(json.dumps(dict(exact_rational_commutator_checks=qq)))

for beta in (16, 256, 4096, 65536, 1048576):
    theta=.4/math.sqrt(beta)
    H=math.ceil(2/theta)
    f=np.sin(np.pi*np.arange(H+1)/H)
    temporal=2*np.sum(np.diff(f)**2)
    spatial=-8*np.sin(theta)**2*np.sum(f[1:-1]**2)
    rho=2*np.sqrt(2)*np.sin(theta)**2
    assert temporal+spatial<0
    assert np.isclose(temporal/(2*np.sum(f[1:-1]**2)),4*np.sin(np.pi/(2*H))**2)
    # Stable central difference for the exact action per unit beta M^3.
    eps=theta/100
    num=(8*np.sum(np.sin(eps*np.diff(f)/2)**2)
         +4*np.sum(np.sin(eps*f)**2*(np.sin(eps*f)**2-2*np.sin(theta)**2)))/eps**2
    assert abs(num-(temporal+spatial)) < 0.001*abs(temporal+spatial)
    print(json.dumps(dict(beta=beta,H=H,sqrt_beta_rho=float(np.sqrt(beta)*rho),
                          hessian_per_spatial_site=float(beta*(temporal+spatial)),
                          relative_secant_error=float(abs(num/(temporal+spatial)-1)))))
rng=np.random.default_rng(2815)
matrix_checks=0
for H,n,free in itertools.product((1,2,3,7),(1,2,6),(False,True)):
    for _ in range(5):
        T=np.diag([2.]*H)
        if free: T[-1,-1]=1
        T+=np.diag([-1.]*(H-1),1)+np.diag([-1.]*(H-1),-1)
        Q=np.kron(T,np.eye(n))
        for j in range(H):
            k=rng.integers(n+1)
            A=rng.standard_normal((k,n))
            Q[j*n:(j+1)*n,j*n:(j+1)*n]+=A.T@A
        R=np.linalg.inv(Q)[:n,:n]
        assert np.linalg.eigvalsh(R).max()<=1+2e-12
        matrix_checks+=1
print(json.dumps(dict(gaussian_matrix_checks=matrix_checks)))

for beta in (16,256,4096,65536):
    R,c=1.,.9
    h=beta*math.sin(c/math.sqrt(beta))
    B=beta*(4+2*math.cos(c/math.sqrt(beta)))
    def w(x):
        r=x/math.sqrt(beta)
        return (beta*math.sin(r)**2)*math.exp(-2*B*math.sin(r/2)**2)
    def moment(x):
        t=2*h*math.sin(x/math.sqrt(beta))
        return w(x)*(math.sinh(t)/t if t else 1)
    M=quad(moment,0,R)[0]/quad(w,0,R)[0]
    assert M>1
    print(json.dumps(dict(beta=beta, moment=M, scaled_gap_upper_at_m256=
                          512*h*h/(beta*math.expm1(256*math.log(M))))))

# Nonorthogonal quaternion commutator, and finite-stencil jet/coboundary.
W=(F(3,5),F(4,5),F(0)); X=(F(1),F(0),F(0))
qq_nonorth=jet_checks=0
for ta,tb in itertools.product([F(i,j) for i in range(-5,6) for j in (1,3,7)],repeat=2):
    u,v=exp_from_tanhalf(ta,0),exp_from_tanhalf(tb,0)
    v=(v[0],*(v[1]*w for w in W))
    term=mul(mul(mul(u,v),inv(u)),inv(v))
    assert 1-term[0]==2*(1-W[0]**2)*u[1]**2*(1-v[0]**2)
    qq_nonorth+=1
A=((F(0),)*3,tuple(-x for x in X),W,(F(0),)*3)
def phi(loc): return tuple(F(loc[0],2)*sum(A[i][k]*loc[i] for i in range(1,4)) for k in range(3))
for loc in itertools.product(range(-2,3),repeat=4):
    for axis in range(4):
        other=tuple(x+(j==axis) for j,x in enumerate(loc))
        dg=tuple(y-x for y,x in zip(phi(other),phi(loc)))
        tg=tuple(x*loc[0] for x in A[axis])
        radial=tuple(x/2 for x in tg) if axis>0 else tuple(-sum(A[i][k]*loc[i] for i in range(1,4))/2 for k in range(3))
        assert tg==tuple(x+y for x,y in zip(radial,dg))
        jet_checks+=1
for L in range(1,21):
    f=np.interp(np.arange(4*L+1),[0,L,2*L,3*L,4*L],[0,L,0,-L,0]).astype(int)
    assert sum(np.diff(f)**2)==4*L
    assert 3*sum(f**2)==4*L**3+2*L
print(json.dumps(dict(exact_nonorthogonal_commutator_checks=qq_nonorth,
                      exact_jet_coboundary_checks=jet_checks,exact_profile_checks=20)))

# Tridiagonal corner formula and bound, including nonzero negative deficit.
corners=0
for H in (2,3,5,10,32,128):
    N=H-1
    for kappa in (.001,.125,.5,1.):
        xi=kappa/H**2
        k=math.acos(1-xi/2)
        T=np.diag([2-xi]*N)+np.diag([-1.]*(N-1),1)+np.diag([-1.]*(N-1),-1)
        Tinv=np.linalg.inv(T)
        assert np.min(Tinv)>=-1e-12
        assert np.isclose(Tinv[0,-1],math.sin(k)/math.sin(H*k))
        assert Tinv[0,-1]<=2/H+1e-12
        corners+=1
# Random noncommuting positive matrix shifts: Gaussian transfer and total covariance.
riccati=0
for H,n in itertools.product((2,3,4,8),(2,3,5)):
    for _ in range(6):
        B=[]
        for t in range(H):
            k=rng.integers(n+1)
            A=rng.standard_normal((k,n))
            B.append(A.T@A)
        T=np.diag([2.]*(H-1)+[1.])+np.diag([-1.]*(H-1),1)+np.diag([-1.]*(H-1),-1)
        Q=np.kron(T,np.eye(n))
        for t in range(H): Q[t*n:(t+1)*n,t*n:(t+1)*n]+=B[t]
        C=np.linalg.inv(Q)
        Ch=C[-n:,-n:]
        regression=C[:n,-n:]@np.linalg.inv(Ch)
        r=np.zeros((n,n)); product=np.eye(n)
        for t in range(H-1):
            r=np.linalg.inv(2*np.eye(n)+B[t]-r)
            assert np.linalg.norm(r,2)<=(t+1)/(t+2)+1e-12
            product=product@r
        assert np.allclose(regression,product)
        assert np.linalg.norm(regression@Ch@regression.T,2)<=1/H+1e-12
        riccati+=1
print(json.dumps(dict(layer_corner_checks=corners,gaussian_interface_checks=riccati)))

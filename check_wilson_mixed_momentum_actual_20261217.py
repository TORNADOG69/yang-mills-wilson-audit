"""Mixed momentum extension of the pinned PR #187 checker.

Regular periodic waves test the implementation against #187 on axial input.
Local signed-coordinate waves let one probe small momenta without increasing
the external box. They are used only for rows with one end pinned at zero
(and a measurement density at zero), never for an averaged action.
"""
import argparse
import itertools
from functools import lru_cache
import numpy as np
import jax
import jax.numpy as jnp
import check_wilson_one_loop_comb_kernel_20261216 as base

@lru_cache
def local_kernels(n):
    lat=base.Lattice((n,)*4)
    at=(0,)*4
    gu=jax.grad(lambda y,u:lat.wilson(y,u),argnums=1)
    def phi(s,v,wy,wu):
        return jax.jvp(lambda u:gu(s*wy,u),(s*wu,),(v,))[1]
    def measure(s,wy,wu):
        return jnp.stack(tuple(x[at] for x in lat.measure_density(s*wy,s*wu)))
    return (jax.jit(jax.jacfwd(phi)),
            jax.jit(jax.jacfwd(jax.jacfwd(phi))),
            jax.jit(jax.jacfwd(jax.jacfwd(measure))))

def extract(q, pol, n=5, local=True):
    N = (n,)*4
    d1,d2,measure=local_kernels(n)
    L=-np.linalg.solve(base.h45(q),base.m45(q)@pol)
    idx=np.indices(N)
    if local: idx=(idx+n//2)%n-n//2
    ph=np.exp(1j*np.einsum('i,i...->...',q,idx))
    idx0=(0,)*4
    R=[]; A=[]; md=[]
    for part in (np.real,np.imag):
        wy=np.zeros(N+(4,3)); wu=np.zeros(N+(45,3))
        wy[...,0]=part(ph[...,None]*pol)
        wu[...,0]=part(ph[...,None]*L)
        wy,wu=map(jnp.asarray,(wy,wu))
        md.append(np.asarray(measure(0.,wy,wu)))
        u0=jnp.zeros(N+(45,3))
        aa,rr=[],[]
        for k,c in itertools.product(range(45),range(3)):
            v=u0.at[idx0+(k,c)].set(1.)
            aa.append(np.asarray(d1(0.,v,wy,wu))); rr.append(np.asarray(d2(0.,v,wy,wu)))
        A.append(np.asarray(aa)); R.append(np.asarray(rr))
    return N,A[0]+1j*A[1],R[0]+R[1],sum(md)

def loop(q, rows, M, chunk=16):
    N,a,r,md=rows
    da,aa=base.kern_off(a.reshape(135,*N,-1),N)
    dr,ar=base.kern_off(r.reshape(135,*N,-1),N)
    grid=np.array(list(itertools.product(range(M),repeat=4)))*(2*np.pi/M)
    x=y=0.
    for offset in range(0,len(grid),chunk):
        p=grid[offset:offset+chunk]
        g=np.linalg.inv(base.sym(base.DH,base.AH,p))
        gm=np.linalg.inv(base.sym(base.DH,base.AH,p-q))
        rhat=base.sym(dr,ar,p)
        first=base.sym(da,aa,p-q)
        second=base.sym(da,aa.conj(),p)
        x+=np.einsum('pij,pji->',g,rhat).real
        y+=np.einsum('pij,pjk,pkl,pli->',g,first,gm,second,optimize=True).real
    return np.array([.5*x/len(grid),-.5*y/len(grid),*md])

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--n',type=int,default=3)
    p.add_argument('--M',type=int,nargs='+',default=[3])
    p.add_argument('--t',type=float,nargs='+',default=[.2])
    p.add_argument('--control',action='store_true')
    a=p.parse_args()
    assert a.n>=3 and a.n%2==1
    base.init_flat(a.n)
    eye=np.eye(4)
    if a.control:
        q=eye[1]*2*np.pi/a.n
        pol=eye[2].astype(complex)
        orig=base.extract(1,a.n,1,pol,Nt=a.n)
        new=extract(q,pol,a.n)
        assert np.max(np.abs(new[1]-orig['a']))<1e-9
        assert np.max(np.abs(new[2]-orig['R']))<1e-9
        assert np.max(np.abs(new[3]-[orig['haar'],orig['jac']]))<1e-9
        got=loop(q,new,a.M[0])
        want=np.r_[base.loop(orig,a.M[0],chunk=16),orig['haar'],orig['jac']]
        assert np.max(np.abs(got-want))<1e-9
        print('PASS: axial commensurate rows, measure, and loop agree',flush=True)
    else:
        for t in a.t:
            q=t*(eye[0]+eye[2])
            plus=(eye[1]+1j*eye[2])*np.exp(.5j*q)
            minus=(eye[1]-1j*eye[2])*np.exp(.5j*q)
            rows=[extract(q,pol,a.n) for pol in (plus,minus)]
            for M in a.M:
                values=[loop(q,entry,M) for entry in rows]
                x=(values[1]-values[0])/4
                print('q',q,'M',M,'n',a.n,'imag contributions',x,
                      'imag/t^3',sum(x)/t**3,flush=True)

if __name__=='__main__':
    main()

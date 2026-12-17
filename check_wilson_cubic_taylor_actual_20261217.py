"""Direct t-series of the loop formula, not a finite difference in t."""
import argparse
from itertools import product
from math import factorial
import numpy as np
import jax.numpy as jnp
import check_wilson_one_loop_comb_kernel_20261216 as base
from check_wilson_mixed_momentum_actual_20261217 import local_kernels

K=4
def series(freq):
    return np.stack([(1j*freq)**j/factorial(j) for j in range(K)])
def multiply(A,B,op=lambda a,b:a@b):
    return np.array([sum(op(A[j],B[i-j]) for j in range(i+1)) for i in range(K)])
def wave_series(v,pol,n):
    nflat=base.NF
    H=base.K7['H'].reshape(45,3,*((nflat,)*4),45,3)[:,0,...,:,0]
    M=base.K7['M'].reshape(4,3,*((nflat,)*4),45,3)[:,0,...,:,0]
    d,h=base.kern_off(H,(nflat,)*4)
    e,m=base.kern_off(M,(nflat,)*4)
    hs=np.einsum('nd,dij->nij',series(d@v),h)
    ms=np.einsum('nd,dji->nij',series(-e@v),m)
    ps=series(v/2)*pol
    rhs=-multiply(ms,ps)
    lift=[]
    for i in range(K):
        lift.append(np.linalg.solve(hs[0],rhs[i]-sum(hs[j]@lift[i-j] for j in range(1,i+1))))
    ind=np.indices((n,)*4); ind=(ind+n//2)%n-n//2
    phase=series(np.einsum('i,i...->...',v,ind))[...,None]
    def fill(coeff):
        x=multiply(phase, coeff, lambda a,b:a*b)
        z=np.zeros(x.shape+(3,),complex)
        z[...,0]=x
        return z
    return fill(ps),fill(lift)

def jets(v,pol,n):
    N=(n,)*4
    y,u=wave_series(v,pol,n)
    d1,d2,measure=local_kernels(n)
    zero=(0,)*4
    u0=jnp.zeros(N+(45,3))
    ws=[[tuple(map(jnp.asarray,(part(y[j]),part(u[j])))) for j in range(K)]
        for part in (np.real,np.imag)]
    def arows(w):
        yy,uu=w
        return np.array([np.asarray(d1(0.,u0.at[zero+(i,c)].set(1.),yy,uu))
                         for i,c in product(range(45),range(3))]).reshape(135,*N,135)
    def rrows(w):
        yy,uu=w
        return (np.array([np.asarray(d2(0.,u0.at[zero+(i,c)].set(1.),yy,uu))
                         for i,c in product(range(45),range(3))]).reshape(135,*N,135),
                np.asarray(measure(0.,yy,uu)))
    A=[arows(ws[0][j])+1j*arows(ws[1][j]) for j in range(K)]
    R={}
    for degree in (1,3):
        entries=[]
        for w in ws:
            for j in range((degree+1)//2):
                a,b=w[j],w[degree-j]
                p,mp=rrows(tuple(x+y for x,y in zip(a,b)))
                q,mq=rrows(tuple(x-y for x,y in zip(a,b)))
                entries.append(((p-q)/2,(mp-mq)/2))
        R[degree]=(sum(r for r,m in entries),sum(m for r,m in entries))
        print('generated odd degree',degree,flush=True)
    return A,R

def colors_A(x,n):
    z=x.reshape(45,3,*((n,)*4),45,3)
    v=z[:,1,...,:,2].copy()
    z=z.copy();z[:,1,...,:,2]-=v;z[:,2,...,:,1]+=v
    assert np.max(np.abs(z))<1e-10
    return v
def colors_R(x,n):
    z=x.reshape(45,3,*((n,)*4),45,3)
    items=[]
    for c in range(3):
        items.append(z[:,c,...,:,c].copy())
    z=z.copy()
    for c,x in enumerate(items):
        z[:,c,...,:,c]-=x
    assert np.max(np.abs(z))<1e-10
    return sum(items)

def loops(v, A, R, n, M):
    N=(n,)*4
    h0=base.AH.reshape(-1,45,3,45,3)[:,:,0,:,0]
    D=base.DH
    A=[base.kern_off(colors_A(x,n),N) for x in A]
    Rs={d:(*base.kern_off(colors_R(x,n),N),m) for d,(x,m) in R.items()}
    grid=np.array(list(product(range(M),repeat=4)))*(2*np.pi/M)
    values=np.zeros((2,2))
    for offset in range(0,len(grid),32):
        p=grid[offset:offset+32]
        hco=np.einsum('nd,bd,dij->nbij',series(-D@v),np.exp(1j*p@D.T),h0,optimize=True)
        g=np.linalg.inv(hco[0])
        gs=[g]
        for j in range(1,K):
            gs.append(-g@sum(hco[k]@gs[j-k] for k in range(1,j+1)))
        ar=np.array([sum(np.einsum('d,bd,dij->bij',series(-Da@v)[j-i],
                                   np.exp(1j*p@Da.T),Aa,optimize=True)
                         for i,(Da,Aa) in enumerate(A[:j+1])) for j in range(K)])
        ac=np.array([base.sym(Da,Aa.conj(),p) for Da,Aa in A])
        L=multiply(gs,ac)
        P=np.array([g@x for x in ar])
        for i,j in enumerate((1,3)):
            rd,ra,_=Rs[j]
            values[i,0]+=0.5*np.einsum('bij,bji->',g,base.sym(rd,ra,p)).real
            # Anti-symmetric color operator has trace of its square -2;
            # combines with the -1/2 in the bubble formula.
            values[i,1]+=sum(np.einsum('bij,bji->',P[k],L[j-k]).real
                             for k in range(j+1))
    return np.array([np.r_[x/len(grid),Rs[j][2]] for x,j in zip(values,(1,3))])

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--n',type=int,default=3)
    p.add_argument('--M',nargs='+',type=int,default=[4,6,8])
    a=p.parse_args()
    base.init_flat(a.n)
    v=np.array([1,0,1,0])
    pol=np.array([0,1,1j,0])
    A,R=jets(v,pol,a.n)
    for M in a.M:
        ans=-loops(v,A,R,a.n,M)/2
        print('M',M,'pieces degree 1 and 3',ans.tolist(),
              'total degree 1 and 3',ans.sum(axis=1).tolist(),flush=True)
if __name__=='__main__':
    main()

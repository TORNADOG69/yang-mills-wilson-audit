"""Compare the two quadratic coefficients required by same-base subtraction."""
import argparse
import numpy as np
import check_wilson_cubic_taylor_actual_20261217 as t
from itertools import product
import jax.numpy as jnp
from check_wilson_mixed_momentum_actual_20261217 import local_kernels
t.K=3
def jets(v,pol,n):
    N=(n,)*4
    y,u=t.wave_series(v,pol,n)
    d1,d2,measure=local_kernels(n)
    zero=(0,)*4
    u0=jnp.zeros(N+(45,3))
    ws=[[tuple(map(jnp.asarray,(part(y[j]),part(u[j])))) for j in range(3)] for part in (np.real,np.imag)]
    def arows(w):
        yy,uu=w
        return np.array([np.asarray(d1(0.,u0.at[zero+(i,c)].set(1.),yy,uu)) for i,c in product(range(45),range(3))]).reshape(135,*N,135)
    def rrows(w):
        yy,uu=w
        return (np.array([np.asarray(d2(0.,u0.at[zero+(i,c)].set(1.),yy,uu)) for i,c in product(range(45),range(3))]).reshape(135,*N,135),np.asarray(measure(0.,yy,uu)))
    A=[arows(ws[0][j])+1j*arows(ws[1][j]) for j in range(3)]
    rs=[]
    for w in ws:
        a,b=w[0],w[2]
        rp,mp=rrows(tuple(x+z for x,z in zip(a,b)))
        rm,mm=rrows(tuple(x-z for x,z in zip(a,b)))
        rr,mr=rrows(w[1])
        rs.append(((rp-rm)/2+rr,(mp-mm)/2+mr))
    return A,(sum(x for x,_ in rs),sum(x for _,x in rs))
def loop(v,A,R,n,M):
    N=(n,)*4
    D=t.base.DH
    h0=t.base.AH.reshape(-1,45,3,45,3)[:,:,0,:,0]
    A=[t.base.kern_off(t.colors_A(x,n),N) for x in A]
    rd,ra=t.base.kern_off(t.colors_R(R[0],n),N)
    grid=np.array(list(product(range(M),repeat=4)))*(2*np.pi/M)
    val=np.zeros(2)
    for offset in range(0,len(grid),32):
        p=grid[offset:offset+32]
        h=np.einsum('nd,bd,dij->nbij',t.series(-D@v),np.exp(1j*p@D.T),h0,optimize=True)
        g=np.linalg.inv(h[0])
        gs=[g,-g@h[1]@g]
        gs.append(-g@(h[2]@g+h[1]@gs[1]))
        l=t.multiply(gs,[t.base.sym(Da,Aa.conj(),p) for Da,Aa in A])
        b=[g@sum(np.einsum('d,bd,dij->bij',t.series(-Da@v)[j-i],np.exp(1j*p@Da.T),Aa,optimize=True) for i,(Da,Aa) in enumerate(A[:j+1])) for j in range(3)]
        val[0]+=0.5*np.einsum('bij,bji->',g,t.base.sym(rd,ra,p)).real
        val[1]+=sum(np.einsum('bij,bji->',b[k],l[2-k]).real for k in range(3))
    return np.r_[val/len(grid),R[1]]
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--axis',type=int,choices=[0,2],required=True)
    p.add_argument('--M',nargs='+',type=int,default=[4,6,8])
    a=p.parse_args(); t.base.init_flat(3)
    v=np.eye(4,dtype=int)[a.axis]; i,j=(1,2) if a.axis==0 else (1,0)
    coeff=[]
    for sign in (1,-1):
        pol=np.eye(4)[i]+sign*np.eye(4)[j]
        A,R=jets(v,pol,3)
        rows=[]
        for M in a.M:
            row=loop(v,A,R,3,M); rows.append(row)
            print('axis, sign, grid, real quadratic pieces',a.axis,sign,M,row.tolist(),flush=True)
        coeff.append(np.array(rows))
    for M,row in zip(a.M,(coeff[0]-coeff[1])/4):
        print('AXIAL COEFFICIENT',a.axis,M,'parts',row.tolist(),'TOTAL',row.sum(),flush=True)

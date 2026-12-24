# lambda_min of the 3D adjoint covariant Laplacian  sum_{x,i} |X(x) - Ad(U_i(x)) X(x+i)|^2  on dumped Wilson slices.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys
def adj(q):  # quaternion (a,b,c,d) -> SO(3) adjoint; note Ad of a unit quaternion = rotation matrix
    a,b,c,d=q[...,0],q[...,1],q[...,2],q[...,3]
    R=np.stack([np.stack([a*a+b*b-c*c-d*d,2*(b*c-a*d),2*(b*d+a*c)],-1),
                np.stack([2*(b*c+a*d),a*a-b*b+c*c-d*d,2*(c*d-a*b)],-1),
                np.stack([2*(b*d-a*c),2*(c*d+a*b),a*a-b*b-c*c+d*d],-1)],-2); return R
def lmin(Q,L):  # Q: (L^3, 3, 4) links in site order x3 fastest (idx = (x1*L+x2)*L+x3), mu = 1..3 -> axes 0..2
    N=L**3; idx=np.arange(N).reshape(L,L,L); R=adj(Q)  # (N,3,3,3)
    rows=[];cols=[];vals=[]
    for m in range(3):
        y=np.roll(idx,-1,axis=m).ravel(); x=np.arange(N); Rm=R[:,m]   # (N,3,3)
        for a in range(3):
            rows+= [3*x+a,3*y+a]; cols+=[3*x+a,3*y+a]; vals+=[np.ones(N),np.ones(N)]
            for b in range(3):
                rows+=[3*x+a,3*y+b]; cols+=[3*y+b,3*x+a]; vals+=[-Rm[:,a,b],-Rm[:,a,b]]
    M=sp.csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(3*N,3*N))
    w=sla.eigsh(M,k=1,sigma=-1e-2,which='LM',return_eigenvectors=False); return w[0]
fn,L=sys.argv[1],int(sys.argv[2]); D=np.loadtxt(fn).reshape(-1,L**3,3,4)
ls=np.array([lmin(D[c],L) for c in range(len(D))])
beta=float(fn.split('_b')[1].split('_')[0])
print(f"beta={beta} L={L} nconf={len(ls)} lambda_min={ls.mean():.5f} +- {ls.std()/np.sqrt(len(ls)):.5f} (spread {ls.std():.5f})  beta*lambda={beta*ls.mean():.4f}  L^2*lambda={L*L*ls.mean():.3f}",flush=True)

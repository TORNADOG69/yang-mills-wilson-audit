# lambda_min of the adjoint covariant Laplacian on an L^3 torus, links U = exp(i A.sigma/2) with A a
# Gaussian transverse field of propagator 1/(beta * khat^2) per color (perturbative SU(2) slice proxy).
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys
def su2(a):  # a: (...,3) -> SO(3) adjoint matrix of exp(i a.sigma/2) = rotation by |a| about a
    th=np.linalg.norm(a,axis=-1,keepdims=True); n=np.where(th>1e-14,a/np.where(th>1e-14,th,1),0)
    K=np.zeros(a.shape[:-1]+(3,3)); K[...,0,1]=-n[...,2]; K[...,0,2]=n[...,1]; K[...,1,0]=n[...,2]; K[...,1,2]=-n[...,0]; K[...,2,0]=-n[...,1]; K[...,2,1]=n[...,0]
    t=th[...,None]; I=np.eye(3)
    return I+np.sin(t)*K+(1-np.cos(t))*(K@K)
def gaussA(L,beta,rng):
    k=2*np.pi*np.fft.fftfreq(L); KX=np.stack(np.meshgrid(k,k,k,indexing='ij'),0)
    kh=2*np.sin(KX/2); k2=(kh**2).sum(0); k2[0,0,0]=np.inf
    A=np.zeros((3,3,L,L,L))  # mu, color
    for c in range(3):
        xi=np.fft.fftn(rng.standard_normal((3,L,L,L)),axes=(1,2,3))
        # transverse projection with lattice momenta
        proj=xi-kh*(kh*xi).sum(0)/np.where(np.isinf(k2),1,k2)
        proj[:,0,0,0]=0
        A[:,c]=np.real(np.fft.ifftn(proj/np.sqrt(beta*k2),axes=(1,2,3)))
    return A
def lmin(L,beta,seed):
    rng=np.random.default_rng(seed); A=gaussA(L,beta,rng)
    N=L**3; idx=np.arange(N).reshape(L,L,L)
    rows=[];cols=[];vals=[]
    for mu in range(3):
        R=su2(np.moveaxis(A[mu],0,-1))           # (L,L,L,3,3)
        nb=np.roll(idx,-1,axis=mu)
        for x in range(N):
            i=np.unravel_index(x,(L,L,L)); y=nb[i]; Rm=R[i]
            # energy |X(x) - R X(y)|^2 : add to quadratic form
            for a in range(3):
                rows+= [3*x+a]; cols+=[3*x+a]; vals+=[1.0]
                rows+= [3*y+a]; cols+=[3*y+a]; vals+=[1.0]
                for b in range(3):
                    rows+=[3*x+a,3*y+b]; cols+=[3*y+b,3*x+a]; vals+=[-Rm[a,b],-Rm[a,b]]
    M=sp.csr_matrix((vals,(rows,cols)),shape=(3*N,3*N))
    w=sla.eigsh(M,k=2,sigma=-1e-3,which='LM',return_eigenvectors=False)
    return np.sort(w)[0]
for beta in [float(b) for b in sys.argv[1].split(',')]:
    for L in [int(l) for l in sys.argv[2].split(',')]:
        vals=[lmin(L,beta,s) for s in range(3)]
        print(f"beta={beta} L={L} lambda_min={np.mean(vals):.5f} +- {np.std(vals):.5f}  beta*lambda={beta*np.mean(vals):.4f}  L^2*lambda={L*L*np.mean(vals):.3f}",flush=True)

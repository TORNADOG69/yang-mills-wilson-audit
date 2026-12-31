# Free Maxwell (non-constant modes) on a product grid: unit spacings plus layers of thickness th.
import numpy as np
from scipy.linalg import eigh
def ring(sp):                       # generalised 1D eigenvalues, stiffness 1/a_j, mass = dual spacing
    N=len(sp); K=np.zeros((N,N)); M=np.zeros(N)
    for j,a in enumerate(sp):
        k=(j+1)%N; K[j,j]+=1/a; K[k,k]+=1/a; K[j,k]-=1/a; K[k,j]-=1/a; M[j]+=a/2; M[k]+=a/2
    l=eigh(K,np.diag(M),eigvals_only=True); l[0]=0; return l
def modes(sp):
    l=ring(sp); s=(l[:,None,None]+l[None,:,None]+l[None,None,:]).ravel(); return s[s>1e-10]
def omega(lam,tsp):                 # log of the largest eigenvalue of the one-period transfer matrix of a mode
    # symmetric splitting: half potential, kinetic step a, half potential ; dual weights add up
    A=np.ones_like(lam);B=np.zeros_like(lam);C=np.zeros_like(lam);D=np.ones_like(lam)
    for a in tsp:
        # (q,p)->: p+=lam*a/2 q ; q+=a p ; p+=lam*a/2 q
        C1=C+lam*a/2*A; D1=D+lam*a/2*B; A1=A+a*C1; B1=B+a*D1; C=C1+lam*a/2*A1; D=D1+lam*a/2*B1; A,B=A1,B1
    return np.arccosh((A+D)/2)
def z(n,th):
    sp=lambda: ([1.]*n+[th])*2 if th>0 else [1.]*(2*n)
    t=[1.]*n+([th] if th>0 else [])
    W=omega(modes(sp()),t); f=lambda m:-2*np.log1p(-np.exp(-m*W)).sum()
    return 2*f(1)-f(2)
def zbox(nt,Ns):
    W=omega(modes([1.]*Ns),[1.]*nt); f=lambda m:-2*np.log1p(-np.exp(-m*W)).sum(); return 2*f(1)-f(2)
if __name__=='__main__':
    for n in (3,4,6,8,12,16):
        z0=z(n,0); print('n',n,'z(n) %.6f'%z0,' n^3 (z_th - z_0):',' '.join('%s:%.2f'%(th,n**3*(z(n,th)-z0)) for th in (.001,.1,.25,.5,.75,1.)),' check z(n+1): %.1e'%(z(n,1.)-z(n+1,0)))
    print('one direction at a time: n * change of z after the time leg alone, then after all four')
    for n in (4,8,12,16): print(n, round(n*(zbox(n+1,2*n)-zbox(n,2*n)),3), round(n**3*(zbox(n+1,2*n+2)-zbox(n,2*n)),2))
    # log T for a free mode: H = c(w)(p^2+Om^2 q^2)/2, c = E/Om, sinh(E/2)=w/2, Om = w sqrt(1+w^2/4): kernel of c in one direction
    N=64;k=2*np.pi*np.arange(N)/N;w=2*np.abs(np.sin(k/2));E=2*np.arcsinh(w/2);Om=w*np.sqrt(1+w*w/4);c=np.ones(N);c[1:]=E[1:]/Om[1:]
    ker=np.abs(np.fft.ifft(c).real); print('kernel of the kinetic part of -log T, decay per step:',[round(float(np.log(ker[j]/ker[j+1])),3) for j in range(2,14,2)],' 2 arcsinh 1 = %.3f'%(2*np.arcsinh(1)))

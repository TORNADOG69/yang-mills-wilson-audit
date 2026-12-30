"""E18: constants for the many-box form of Neon's 7C, and shell moments of 4.3B."""
import numpy as np
from scipy.sparse.linalg import eigsh
M=96; k=2*np.pi*np.fft.fftfreq(M); s=4*np.sin(k/2)**2; w=s[:,None,None]+s[None,:,None]+s[None,None,:]; w[0,0,0]=np.inf
G=np.fft.ifftn(1/w).real; r=np.abs(np.fft.fftfreq(M)*M)
# infinite-volume Green function: correct the torus zero mode by matching G(0)=0.2527310099
G=G+0.2527310098586630-G[0,0,0]
for K in (0,1,2,3,4,6):
    p=np.array([(a,b,c) for a in range(-K,K+1) for b in range(-K,K+1) for c in range(-K,K+1)]); n=len(p)
    d=lambda q:G[tuple(((p-q)%M).T)]
    A=np.array([d(q) for q in p]); lam=np.linalg.eigvalsh(A)[-1] if n<1500 else float(eigsh(A,k=1)[0][0]); print("boxes |n|_inf<=%d (%d boxes): Lambda_K %.3f, 1/(6 Lambda_K) %.4f, gap constant 1/(14 Lambda_K) %.4f"%(K,n,lam,1/(6*lam),1/(14*lam)))
def shell(m,T,spin,b=1.):
    u=np.linspace(1e-6,120,240001); r2=2*m*u/T+u*u/T**2; r=np.sqrt(r2)
    W=(r**5/15 if spin==0 else .5*(m**4*r+2/3*m*m*r**3+4/45*r**5))*(1-np.exp(-b*(m+u/T)))**2*np.exp(-u); return (W*r2).sum()/W.sum()*T
print("T<p^2>: mass 1 spin 2, mass 1 spin 0, massless"); [print("  T=%g"%T,["%.4f"%shell(m,T,q) for m,q in ((1,2),(1,0),(0,2))]) for T in (10,100,1000,10000)]

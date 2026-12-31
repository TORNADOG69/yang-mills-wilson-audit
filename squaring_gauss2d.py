"""E31: rho(L, L/2) = largest correlation between the box of side L and the outside of the concentric box of side 2L, 2D Gaussian lattice field (exact; Markov, so only the inner boundary layer and the ring just outside the outer box enter).
massless: functions of differences only (shift-invariant codes); massive: all codes."""
import numpy as np, sys
N=96; k=2*np.pi*np.fft.fftfreq(N); h=2-2*np.cos(k); D=h[:,None]+h[None,:]
def rho(L,m2,inv):
    d=D+m2; S=np.zeros_like(d); S[d>0]=1/d[d>0]; G=np.fft.ifft2(S).real
    a=[(x,y) for x in range(L) for y in range(L) if x in(0,L-1) or y in(0,L-1)]
    q=L//2; lo,hi=-q-1,L+q; b=[(x,y) for x in range(lo,hi+1) for y in range(lo,hi+1) if x in(lo,hi) or y in(lo,hi)]
    def C(p,r):
        p=np.array(p);r=np.array(r); z=(p[:,None]-r[None])%N; return G[z[...,0],z[...,1]]
    def half(A):
        w,v=np.linalg.eigh(A); ok=w>1e-10*w[-1]; return v[:,ok]/np.sqrt(w[ok])
    A,B,X=C(a,a),C(b,b),C(a,b)
    if inv:
        P=np.linalg.svd(np.ones((1,len(a))))[2][1:].T; R=np.linalg.svd(np.ones((1,len(b))))[2][1:].T; A,B,X=P.T@A@P,R.T@B@R,P.T@X@R
    return np.linalg.svd(half(A).T@X@half(B),compute_uv=False)[0]
Ls=(4,8,16,32) if N>=96 else (4,8,16)
print("massless, invariant codes:",[(L,round(rho(L,0,True),4)) for L in Ls])
for xi in (3,6,12):
    r=[rho(L,xi**-2.,False) for L in Ls]; print("massive, length %d:"%xi,[(L,float("%.3g"%v)) for L,v in zip(Ls,r)]," rho(2L)/rho(L)^2:",[float("%.3g"%(r[i+1]/r[i]**2)) for i in range(len(r)-1)])

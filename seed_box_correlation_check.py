# Free modes with the Maxwell spectrum, one colour, non-constant modes. Space: product grid with two layers th per side; time: real power s of T_th.
import numpy as np
from scipy.linalg import eigh
def mats(n,th):
    sp=([1.]*n+[th])*2;N=len(sp);K=np.zeros((N,N));M=np.zeros(N)
    for j,a in enumerate(sp):
        k=(j+1)%N;K[j,j]+=1/a;K[k,k]+=1/a;K[j,k]-=1/a;K[k,j]-=1/a;M[j]+=a/2;M[k]+=a/2
    return K,M
def lam(n,th): l=eigh(*[x if i==0 else np.diag(x) for i,x in enumerate(mats(n,th))],eigvals_only=True);l[0]=0;return l
def om(l): return 2*np.arcsinh(np.sqrt(l)/2)
def cube(l): return (l[:,None,None]+l[None,:,None]+l[None,None,:]).ravel()
def zz(W,s): f=lambda t:-2*np.log1p(-np.exp(-t*W)).sum();return 2*f(s)-f(2*s)
print('n th | n^3(z_th-z_0) | n^3 dz/dth | n^3 * bound from the diagonal part, 2 s nu^.5 (sum e^{-s w} g^2)^.5 | nu')
for n in (4,8,16):
    l0=np.sort(4*np.sin(np.pi*np.arange(2*n)/(2*n))**2);W0=om(cube(l0)[1:]);z0=zz(W0,n)
    for th in (.1,.5,1.):
        h=1e-4;W=om(cube(lam(n,th))[1:]);Wp=(om(cube(lam(n,th+h))[1:])-om(cube(lam(n,th-h))[1:]))/(2*h);s=n+th;g=Wp+W/s
        x=np.exp(-s*W);Z=np.exp(-2*np.log1p(-x).sum());mean=2*(g*x/(1-x)).sum();var=2*(g*g*x/(1-x)**2).sum();diag=Z*(var+mean**2)
        dz=(zz(om(cube(lam(n,th+h))[1:]),s+h)-zz(om(cube(lam(n,th-h))[1:]),s-h))/(2*h)
        print(n,th,'| %.2f | %.2f | %.0f | %.1f'%(n**3*(zz(W,s)-z0),n**3*dz,n**3*2*s*np.sqrt((Z-1)*diag),Z-1))
# raw one-particle matrix elements of the layer insertion (no X), continuous-time frequencies; scaling only
print('n | n^4 * one-particle Hilbert-Schmidt sums: diagonal part with energy term, off-diagonal hopping part (pair terms left out)')
for n in (4,8,12):
    th=.5;h=1e-4;K,M=mats(n,th);l,v=eigh(K,np.diag(M));l[0]=0;Kp,Mp=mats(n,th+h);Km,Mm=mats(n,th-h);dK=(Kp-Km)/(2*h);dM=np.diag((Mp-Mm)/(2*h))
    a=v.T@dK@v;b=v.T@dM@v;N=len(l);s=n+th;dg=0;of=0
    L2=(l[:,None]+l[None,:]).ravel()
    for q in L2:
        w=np.sqrt(np.maximum(l+q,1e-14));ok=(l+q)>1e-9
        V=(a-.5*(l[:,None]+l[None,:])*b)/(2*np.sqrt(w[:,None]*w[None,:]));V=V*ok[:,None]*ok[None,:];e=np.exp(-s*w/4);H=(V*e[:,None]*e[None,:])**2
        of+=H.sum()-np.trace(H)
    # (one of three layer directions; factor 3 and 2 polarisations left out)
    W=np.sqrt(np.maximum(cube(l),0));W=W[W>1e-6];lp,lm=eigh(Kp,np.diag(Mp),eigvals_only=True),eigh(Km,np.diag(Mm),eigvals_only=True);lp[0]=lm[0]=0
    wp=np.sqrt(np.maximum(cube(lp),0));wm=np.sqrt(np.maximum(cube(lm),0));g=((wp-wm)/(2*h))[1:]+np.sqrt(np.maximum(cube(l),0))[1:]/s
    dg=(np.exp(-s*np.sqrt(cube(l))[1:])*g**2).sum()
    print(n,'%.4f %.4f'%(n**4*dg,n**4*of))

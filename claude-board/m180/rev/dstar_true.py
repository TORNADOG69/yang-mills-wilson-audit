# True d_* = I(X_1; X_L | X_0, X_3L) on period P=4L in the M176 comparator (per-mode 4x4 Gaussian), vs M178's bound.
# Also the rotor (Brownian bridge on the circle, small variance -> Gaussian).
import numpy as np
def modes(W):
    k=2*np.pi*np.arange(W)/W; s1=2-2*np.cos(k)
    s=(s1[:,None,None]+s1[None,:,None]+s1[None,None,:]).ravel()[1:]; return np.arccosh(1+s/2)
def cov(E,P,ts):
    t=np.array(ts); D=np.abs(t[:,None]-t[None,:])
    return (np.exp(-E[:,None,None]*D)+np.exp(-E[:,None,None]*(P-D)))/(1+np.exp(-E*P))[:,None,None]
def cmi(S,a,b,c):  # I(a;b|c) for Gaussian, index lists
    ld=lambda idx: np.linalg.slogdet(S[:,idx][:,:,idx])[1]
    return 0.5*(ld(a+c)+ld(b+c)-ld(a+b+c)-ld(c))
def Ipair(E,P,t):
    c=(np.exp(-E*t)+np.exp(-E*(P-t)))/(1+np.exp(-E*P)); return (-0.5*np.log1p(-c**2))
print("  L   true d*(free)  true d*(rotor,Gauss)  total*L   bound   bound*L")
for L in [4,8,16,32,48]:
    P=4*L; W=4*L; h=L//2; E=modes(W)
    S=cov(E,P,[0,1,L,3*L]); d=6*cmi(S,[1],[2],[0,3]).sum()
    # per-mode check of the inequality d_k <= (I_h-I_L)_k/(L-h)
    dk=cmi(S,[1],[2],[0,3]); bk=(Ipair(E,P,h)-Ipair(E,P,L))/(L-h); ok=np.all(dk<=bk+1e-12)
    # rotor: Brownian bridge 0 -> 3L (other arc of length L also links X0 and X3L, but given both, irrelevant)
    T=3*L; c2=(T-L)**2/T**2/(((T-1)/T)*(L*(T-L)/T)); dr=3*(-0.5*np.log1p(-c2))
    bound=6*bk.sum()+0.8085/(L-h)
    print(f"{L:3d}  {d:12.4f}   {dr:12.4f}     {(d+dr)*L:8.3f}  {bound:8.4f} {bound*L:8.2f}  per-mode ineq ok={ok}")

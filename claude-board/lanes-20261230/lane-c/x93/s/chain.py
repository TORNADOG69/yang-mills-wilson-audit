# Check in the literal periodic chain: g=E[O(s_k)|x,y], D = E[(E[O|x,y]-E[O|z,y])^2]; constant-source defect of L.
import numpy as np
rng=np.random.default_rng(7); mp=np.linalg.matrix_power
mx=0; mxc=0
for t in range(200):
    n=rng.integers(3,7); H=int(rng.integers(2,6)); d=int(rng.integers(1,H)); P=2*H; k=int(rng.integers(1,H))
    A=rng.random((n,n))+.05; T=A@A.T; T/=np.linalg.eigvalsh(T)[-1]
    o=rng.normal(size=n); Z=np.trace(mp(T,P))
    # sites: x=0, source at k, y=H, z at P-d (arm H..P)
    J=mp(T,k)[:,:,None]*mp(T,H-k)[None,:,:]          # [x,s,y]
    tri=J[:,:,:,None]*mp(T,H-d)[None,None,:,:]*mp(T,d).T[:,None,None,:]  # [x,s,y,z]  y->z (H-d), z->x (d)
    tri/=Z
    pxy=tri.sum((1,3)); g=(tri.sum(3)*o[None,:,None]).sum(1)/pxy
    pzy=tri.sum((0,1)); r=(tri.sum(0)*o[:,None,None]).sum(0)/pzy
    Dchain=(pxy*g**2).sum()-(pzy*r**2).sum()
    M=mp(T,k)@np.diag(o)@mp(T,H-k); Om=np.linalg.eigh(T)[1][:,-1]; Om*=np.sign(Om.sum())
    sq=np.sqrt(Z); O2=np.outer(Om,Om)
    u=M/(sq*O2); v=(mp(T,d)@M)/(sq*O2); a=mp(T,H-d)/(sq*O2); b=mp(T,H+d)/(sq*O2); pp=np.outer(Om**2,Om**2)
    D=(pp*u*u).sum()-(pp*a/b*v*v).sum(); mx=max(mx,abs(D-Dchain))
    # constant source O=1: D=0, L=1-Z_{P+2d}/Z_P
    M1=mp(T,H); L1=np.trace(M1.T@(np.eye(n)-mp(T,2*d))@M1)/Z
    mxc=max(mxc,abs(L1-(1-np.trace(mp(T,P+2*d))/Z)))
print('D(formula) vs literal chain loss, max err',mx)
print('constant source: L=1-Z_{P+2d}/Z_P (D=0), err',mxc)

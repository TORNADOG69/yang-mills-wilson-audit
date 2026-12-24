# D3 follow-up: lambda_min of the 3D adjoint covariant Laplacian after 3D stout/Wilson-flow steps of the slice links.
import numpy as np, sys
exec(open('/home/claude/laned/d3/lmin.py').read().split('fn,'+'L=')[0])
def qm(x,y):
    a1,b1,c1,d1=np.moveaxis(x,-1,0); a2,b2,c2,d2=np.moveaxis(y,-1,0)
    return np.stack([a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2, a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2],-1)
def qc(x): return x*np.array([1,-1,-1,-1])
def flowstep(U,L,eps):  # U: (L,L,L,3,4); one Euler step of the 3D Wilson flow (stout form)
    new=U.copy()
    for i in range(3):
        S=np.zeros(U.shape[:3]+(4,))
        for j in range(3):
            if j==i: continue
            Ui=U[...,i,:]; Uj=U[...,j,:]
            Uj_xi=np.roll(Uj,-1,axis=i); Ui_xj=np.roll(Ui,-1,axis=j)
            S+=qm(qm(Uj_xi,qc(Ui_xj)),qc(Uj))                      # forward staple
            Uj_d=np.roll(Uj,1,axis=j); Ui_d=np.roll(Ui,1,axis=j); Uj_xi_d=np.roll(np.roll(Uj,-1,axis=i),1,axis=j)
            S+=qm(qm(qc(Uj_xi_d),qc(Ui_d)),Uj_d)                    # backward staple
        W=qm(U[...,i,:],S); v=-eps*W[...,1:]; n=np.linalg.norm(v,axis=-1,keepdims=True)
        E=np.concatenate([np.cos(n), np.where(n>0,np.sin(n)/np.where(n>0,n,1),1)*v],-1)
        new[...,i,:]=qm(E,U[...,i,:])
    return new/np.linalg.norm(new,axis=-1,keepdims=True)
def plaq(U):
    p=0
    for i in range(3):
        for j in range(i+1,3):
            P=qm(qm(U[...,i,:],np.roll(U[...,j,:],-1,axis=i)),qm(qc(np.roll(U[...,i,:],-1,axis=j)),qc(U[...,j,:]))); p+=P[...,0].mean()
    return p/3
# MAIN
fn,L=sys.argv[1],int(sys.argv[2]); D=np.loadtxt(fn).reshape(-1,L,L,L,3,4)[:int(sys.argv[3]) if len(sys.argv)>3 else None]
beta=float(fn.split('_b')[1].split('_')[0]); eps=0.02; ts=[0,0.25,0.5,1,2,4,8]
res={t:[] for t in ts}; pl={t:[] for t in ts}
for Q in D:
    U=Q.copy(); t=0.0
    for tt in ts:
        while t<tt-1e-9: U=flowstep(U,L,eps); t+=eps
        res[tt].append(lmin(U.reshape(L**3,3,4),L)); pl[tt].append(plaq(U))
for tt in ts:
    v=np.array(res[tt]); print(f"beta={beta} L={L} t={tt}: plaq={np.mean(pl[tt]):.4f} lambda_min={v.mean():.4f}({v.std()/np.sqrt(len(v)):.4f}) L^2*lambda={L*L*v.mean():.3f}",flush=True)

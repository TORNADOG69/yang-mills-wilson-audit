# Leading weak coupling: G for free gluons (one colour, two polarisations, non-constant modes) on the grid with 2m equally
# spaced layers of thickness th per side; continuous-time frequencies; X = 0. G = connected part + (mean)^2, normalised.
import numpy as np
from scipy.linalg import eigh
def one(n,m,th):
    seg=n//m; a=np.array(([1.]*seg+[th])*(2*m)); N=len(a); i=np.arange(N); k=(i+1)%N; b=(a+np.roll(a,1))/2
    d=np.zeros((N,N)); d[i,i]=-1; d[i,k]=1                       # 1-form on link i = u(i+1)-u(i)
    l,u=eigh(d.T@np.diag(1/a)@d,np.diag(b)); l[0]=0; kap=np.sqrt(np.maximum(l,0))
    v=np.zeros((N,N)); v[:,1:]=(d@u[:,1:])/kap[1:]; v[:,0]=a/np.sqrt(a.sum())
    da=np.array(([0.]*seg+[1.])*(2*m)); db=(da+np.roll(da,1))/2
    return kap, u.T@np.diag(db)@u, -v.T@np.diag(da/a**2)@v       # beta', (1/a)'
def run(n,m,th):
    kap,B,A=one(n,m,th); N=len(kap); s=n+m*th; cut=np.where(kap*s<36)[0]; kap=kap[cut];B=B[np.ix_(cut,cut)];A=A[np.ix_(cut,cut)];N=len(kap)
    k=np.stack(np.meshgrid(kap,kap,kap,indexing='ij'),-1); w=np.sqrt((k**2).sum(-1)); ok=w>1e-9; w=np.where(ok,w,1.)
    kh=k/w[...,None]; t=np.where(np.abs(kh[...,:1])<.8,np.array([1.,0,0]),np.array([0,1.,0])); e1=np.cross(kh,t);nn=np.linalg.norm(e1,axis=-1,keepdims=True);e1=np.where(ok[...,None],e1/np.where(nn>0,nn,1),0);e2=np.cross(kh,e1)
    E=np.stack([e1,e2],3)                                        # N,N,N,pol,3
    curl=np.stack([k[...,None,1]*E[...,2]-k[...,None,2]*E[...,1],k[...,None,2]*E[...,0]-k[...,None,0]*E[...,2],k[...,None,0]*E[...,1]-k[...,None,1]*E[...,0]],-1) # B23,B31,B12
    f=np.where(ok&(s*w<60),1/(2*np.sinh(np.minimum(s*w/2,300))),0); nb=np.where(ok&(s*w<60),1/np.expm1(np.minimum(s*w,300)),0)
    diag=np.zeros((N,N,N,2,2)); off=0.;pair=0.
    diagp=np.zeros((N,N,N,2,2))
    for ax in range(3):
        o=[ax,(ax+1)%3,(ax+2)%3]; Ex=np.transpose(E,(*o,3,4))[...,o]; Cx=np.transpose(curl,(*o,3,4))[...,o]; W=np.transpose(w,o); F=np.transpose(f,o)
        for j in range(N):
            for l in range(N):
                Mp=A[j,l]*np.einsum('abp,abq->abpq',Ex[j][...,0],Ex[l][...,0])+B[j,l]*np.einsum('abpc,abqc->abpq',Ex[j][...,1:],Ex[l][...,1:])
                Np=B[j,l]*np.einsum('abp,abq->abpq',Cx[j][...,0],Cx[l][...,0])+A[j,l]*np.einsum('abpc,abqc->abpq',Cx[j][...,1:],Cx[l][...,1:])
                ww=(W[j]*W[l])[...,None,None]; h=(Np-ww*Mp)/(2*np.sqrt(ww)); p=(Np+ww*Mp)/(2*np.sqrt(ww)); ff=(F[j]*F[l])[...,None,None]
                if j!=l: off+=(h**2*ff).sum(); pair+=(p**2*ff).sum()
                else:
                    inv=np.argsort(o)
                    # position (j,a,b) in rotated axes
                    idx=np.zeros((N,N,N,2,2));idxp=np.zeros((N,N,N,2,2));idx[j]=h;idxp[j]=p
                    diag+=np.transpose(idx,(*inv,3,4));diagp+=np.transpose(idxp,(*inv,3,4))
    ka=m/s; I=np.eye(2); diag=(diag+ka*(w*ok)[...,None,None]*I)
    ff=(f*f)[...,None,None]; mean=(np.einsum('abcpp->abc',diag)*nb).sum()
    return n**4*off,n**4*pair,n**4*((diag**2)*ff).sum(),n**4*((diagp**2)*ff).sum(),n**2*mean
print('per colour, th=.7:  n^4 x [hopping k!=l, pairs k!=l, hopping diagonal, pairs diagonal], n^2 x mean')
for n,m in ((6,1),(12,1),(6,2),(12,2),(6,3),(12,3),(12,4),(12,6)):
    print(n,m,' '.join('%.4f'%x for x in run(n,m,.7)),flush=True)

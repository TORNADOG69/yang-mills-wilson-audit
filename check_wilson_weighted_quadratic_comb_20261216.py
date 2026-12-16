import itertools
import numpy as np
I=np.eye(4)
def comp(L,k,eps):
    m=np.array(list(itertools.product(range(-(L//2),L-L//2),repeat=4)))
    i0=np.nonzero(np.all(m==0,axis=1))[0][0]
    p=(k+2*np.pi*m)/L
    dv=np.expm1(1j*p); dw=np.expm1(-1j*p)
    ss=dv*dw; lam=ss.sum(1)
    W=lam[:,None,None]*I-dv[:,:,None]*dw[:,None,:]
    D=np.zeros_like(W)
    for i,j in itertools.combinations(range(4),2):
        w=eps*(ss[:,i]+ss[:,j])
        D[:,i,i]+=w*ss[:,j]; D[:,j,j]+=w*ss[:,i]
        D[:,i,j]-=w*dv[:,i]*dw[:,j]; D[:,j,i]-=w*dv[:,j]*dw[:,i]
    def b(sign):
        g=np.exp(sign*1j*p[:,:,None]*np.arange(L)).mean(2)
        return g.prod(1)[:,None]*g
    bp,bm=b(1),b(-1)
    sel=np.arange(len(m))!=i0
    T=L**2*(lam[:,None,None]*I+D)
    C=np.sum(bp[sel,:,None]*np.linalg.inv(T[sel])*bm[sel,None,:],axis=0)
    P=L**2*(W+D)[i0]/bm[i0,:,None]/bp[i0,None,:]
    Q=P@np.linalg.inv(I+C@P)
    return Q,(bp,bm,T)
rng=np.random.default_rng(182183)
err=0.; ward=0.; change=0.
n=0
for L in (1,2,4,8):
    for k in rng.uniform(-np.pi,np.pi,(9,4)):
        for eps in (-.004,.006):
            Q,(bp,bm,T)=comp(L,k,eps)
            C=np.sum(bp[:,:,None]*np.linalg.inv(T)*bm[:,None,:],axis=0)
            A=np.linalg.inv(C)
            d=np.expm1(1j*k)
            Qref=A-np.outer(A@d,d.conj()@A)/(d.conj()@A@d)
            err=max(err,np.max(abs(Q-Qref)))
            z=k+.014j*rng.uniform(-1,1,4)
            Qz,_=comp(L,z,eps); Q0,_=comp(L,z,0.)
            ward=max(ward,np.max(abs(Qz@np.expm1(1j*z))))
            change=max(change,L**2*np.max(abs(Qz-Q0))/abs(eps))
            n+=1
print(n,'real and complex matched cases; max real identity error',err,
      'max complex Ward residual',ward,'largest scaled complex change',change)
assert err<2e-9 and ward<2e-9 and change<1e6

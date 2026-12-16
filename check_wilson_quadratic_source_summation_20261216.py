import itertools
import numpy as np
I=np.eye(4)
A2=np.array(list(itertools.product((0,1),repeat=4)))
def d(k): return np.expm1(1j*np.asarray(k))
def W(k):
    a=d(k)
    return np.vdot(a,a).real*I-np.outer(a,a.conj())
def block(fun,k,L):
    if L==1: return fun(k)
    m=A2 if L==2 else np.array(list(itertools.product(range(L),repeat=4)))
    C=np.zeros((4,4),complex)
    for p in (k+2*np.pi*m)/L:
        v=d(p); g=np.exp(1j*p[:,None]*np.arange(L)).mean(1)
        b=g.prod()*g/L
        F=fun(p)+np.outer(v,v.conj())
        C+=b[:,None]*np.linalg.inv(F)*b.conj()[None,:]
    Q=np.linalg.inv(C)
    u=Q@d(k)
    return Q-np.outer(u,u.conj())/np.vdot(d(k),u)
def experiment(eps,k):
    seq=[W]; base=[]
    for e in eps:
        prev=seq[-1]
        F=lambda k,prev=prev:block(prev,k,2)
        seq.append(lambda k,F=F,e=e:F(k)+e*(W(k)@W(k)))
        base.append(F)
    final=seq[-1](k)
    ref=block(W,k,2**len(eps))
    telescope=np.zeros((4,4),complex)
    for j in range(1,len(eps)+1):
        L=2**(len(eps)-j)
        telescope+=block(seq[j],k,L)-block(base[j-1],k,L)
    return final-ref,telescope
err=0.; ratio=0.; count=0
for eps in ((.0004,.0002,.0003),(.0003,-.0007,.0001),(-.0001,.0006,-.0005)):
    for x in (.32,.83,1.4,2.1):
        k=np.array([x,0.,0.,0.]); F,R=experiment(eps,k)
        err=max(err,np.max(abs(F-R)))
        denom=np.vdot(d(k),d(k)).real**2*sum(abs(e)*4.**(j-len(eps)+1) for j,e in enumerate(eps))
        ratio=max(ratio,np.max(abs(F))/denom)
        count+=1
print(count,'three-step injected runs; max telescope error',err,'max normalized envelope ratio',ratio)
assert err<2e-9 and ratio<1e10

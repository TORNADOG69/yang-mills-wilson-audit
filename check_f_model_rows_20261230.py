"""F model (six-vertex a=b=1, c=2cosh(lam/2), massive regime): row transfer matrix on N arrows at complex lam.
Claim tested: the two-spinon band edge |Lambda/Lambda_0| -> |k|, k the elliptic modulus of nome exp(-2 lam); -log k ~ 8 exp(-pi^2/(2 lam))."""
import numpy as np, mpmath as mp
from scipy.sparse.linalg import LinearOperator, eigs
def k(lam):
    Q=mp.exp(-2*mp.mpc(lam)); return mp.jtheta(2,0,Q)**2/mp.jtheta(3,0,Q)**2
class T:
    """R acts on horizontal bit h and vertical bit: a: equal arrows, b: passes, c: exchange."""
    def __init__(s,N,c): s.N=N; s.c=c
    def mv(s,v):
        N=s.N; v=v.reshape((2,)*N); out=0
        for h0 in (0,1):                       # trace over the horizontal arrow
            X=np.zeros((2,)+(2,)*N,complex); X[h0]=v
            for i in range(N):
                X=np.moveaxis(X,i+1,1); Y=X.copy()        # a (equal) and b (different, passing) weight 1
                Y[0,1]=X[0,1]+s.c*X[1,0]; Y[1,0]=X[1,0]+s.c*X[0,1]
                X=np.moveaxis(Y,1,i+1)
            out=out+X[h0]
        return out.ravel()
def tops(N,lam,num=6,sz=0):
    c=2*np.cosh(lam/2); t=T(N,c); pop=np.array([bin(i).count("1") for i in range(2**N)]); idx=np.where(pop==N//2+sz)[0]
    def f(v):
        w=np.zeros(2**N,complex); w[idx]=v.ravel(); return t.mv(w)[idx]
    n=len(idx); w=eigs(LinearOperator((n,n),matvec=f,dtype=complex),k=num,which='LM',tol=1e-9,return_eigenvectors=False)
    return w[np.argsort(-abs(w))]
if __name__=="__main__":
    print("check of -log k against 8 exp(-pi^2/2lam):",[mp.nstr(-mp.log(k(l))/(8*mp.exp(-mp.pi**2/2/l)),6) for l in (1.5,1.,.7)])
    for lam in (3.,2.,2+1j,2+2j,1.5+1.5j,1.5+2.2j):
        r=[]
        for N in (6,8,10,12):
            w0=tops(N,lam); w1=tops(N,lam,2,1); a=abs(w0[0]); r.append((abs(w0[1])/a,abs(w0[2])/a,abs(w1[0])/a))
        print("lam",lam,"|k|=%s"%mp.nstr(abs(k(lam)),6)," second vac, next in Sz=0, first in Sz=1 at N=6..12:"," ".join("(%.4f %.4f %.4f)"%x for x in r))

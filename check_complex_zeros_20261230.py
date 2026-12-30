"""Complex-beta zeros of the twist-averaged (zero-flux) and periodic traces from multi-beta runs. usage: zeros.py l t dir [null]
With "null" every sample is replaced by a Gaussian of the same mean and variance: the zeros printed then are pure noise and mark the reach of the data."""
import numpy as np, glob, sys, re
from scipy.special import logsumexp
def load(l,t,d,k,skip=1):
    r=[]
    for f in sorted(glob.glob(f"{d}/l{l}_t{t}_b*_k{k}.bin")):
        b=float(re.search(r"_b([\d.]+)_k",f).group(1)); r.append((b,np.fromfile(f,'f4').astype(float)[::skip]))
    r=sorted(r,key=lambda z:z[0])
    if NULL: # Gaussian density with <S>_b linear in b: no zeros at all
        v=np.mean([x.var() for b,x in r if 1.5<b<2.4]); m0=np.mean([x.mean()-v*b for b,x in r if 1.5<b<2.4]); g=np.random.default_rng(hash(k)%1000+5)
        r=[(b,g.normal(m0+v*b,np.sqrt(v),len(x))) for b,x in r]
    return r
NULL=len(sys.argv)>4 and sys.argv[4]=="null"
class DOS:
    """binned multihistogram: log density g(S), normalised so that Z(0)=1"""
    def __init__(s,runs,w=.25,boot=None):
        s.w=w; lo=min(r[1].min() for r in runs)-w; hi=max(r[1].max() for r in runs)+w; nb=int((hi-lo)/w)+1
        s.E=lo+w*(np.arange(nb)+.5); H=np.zeros(nb); s.b=np.array([r[0] for r in runs]); n=[]
        s.mean0=[]
        shift=np.zeros(nb)
        for b,x in runs:
            if boot is not None:
                B=50; L=len(x)//B; x=x[:B*L].reshape(B,L)[boot.integers(0,B,B)].ravel()
            i=((x-lo)/w).astype(int); H+=np.bincount(i,minlength=nb); shift+=np.bincount(i,weights=x,minlength=nb); n.append(len(x))
        m=H>0; s.E=np.where(m,shift/np.maximum(H,1),s.E)[m]; H=H[m]; n=np.log(np.array(n,float)); f=np.zeros(len(n))
        for it in range(3000):
            den=logsumexp(n+f+np.outer(s.E,s.b),axis=1); lg=np.log(H)-den
            fn=-logsumexp(lg[:,None]+np.outer(s.E,s.b),axis=0); fn-=fn[0]
            if abs(fn-f).max()<1e-8: break
            f=fn
        s.lg=lg-logsumexp(lg)
    def logZ(s,b): return logsumexp(s.lg+b*s.E)
    def R(s,z): # Z(z)*exp(-logZ(Re z)) for array z, plus log Z(Re z)
        z=np.atleast_1d(z); a=s.lg+np.outer(z.real,s.E); m=a.max(1); e=np.exp(a-m[:,None]); c=(e*np.exp(1j*np.outer(z.imag,s.E))).sum(1); return c,m
MULT={"000":1,"100":3,"110":3,"111":1}
def F(D,z):
    """twist-averaged trace / its value at Re z"""
    cs=[];ms=[]
    for k,d in D.items(): c,m=d.R(z); cs.append(c*MULT[k]); ms.append(m)
    M=np.max(ms,0); return sum(c*np.exp(m-M) for c,m in zip(cs,ms)), sum(MULT[k]*np.exp(d.R(np.real(z)+0j)[1]-M)*d.R(np.real(z)+0j)[0].real for k,d in D.items())
def zeros(fun,xs,ys):
    X,Y=np.meshgrid(xs,ys,indexing='ij'); f=fun((X+1j*Y).ravel()).reshape(X.shape); a=np.angle(f); out=[]
    d=lambda p,q:(q-p+np.pi)%(2*np.pi)-np.pi
    W=d(a[:-1,:-1],a[1:,:-1])+d(a[1:,:-1],a[1:,1:])+d(a[1:,1:],a[:-1,1:])+d(a[:-1,1:],a[:-1,:-1])
    for i,j in np.argwhere(abs(W)>3):
        out.append((xs[i]+.5*(xs[1]-xs[0]),ys[j]+.5*(ys[1]-ys[0])))
    return sorted(out,key=lambda q:q[1])
if __name__=="__main__":
    l,t,d=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; rng=np.random.default_rng(0)
    xs=np.arange(.6,3.1,.02); ys=np.arange(.02,.8,.01)
    base=None
    for r in range(int(sys.argv[5]) if len(sys.argv)>5 else 5):
        D={k:DOS(load(l,t,d,k),boot=None if r==0 else rng) for k in MULT}
        fz=lambda z:(lambda a:a[0]/a[1])(F(D,z)); fp=lambda z:(lambda c,m,c0:c/c0)(*D["000"].R(z),D["000"].R(z.real+0j)[0])
        a=zeros(fz,xs,ys)[:7]; b=zeros(fp,xs,ys)[:7]
        print("full " if r==0 else "boot ","zero-flux:"," ".join("%.2f+%.2fi"%(x,y) for x,y in a)," | periodic:"," ".join("%.2f+%.2fi"%q for q in b))
        if r==0:
            for y in (.2,.3,.4,.5,.6): print("   |R| zero-flux at Im=%.1f, Re=1.4,1.8,2.2,2.6:"%y,["%.1e"%abs(v) for v in fz(np.array([1.4,1.8,2.2,2.6])+1j*y)])

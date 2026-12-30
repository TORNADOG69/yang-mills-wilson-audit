# brute-force check of the quadratic forms in oneloop.py (K=0, L=2 or 3, NC=2): second difference of the exact SU(2) action
import sys,numpy as np
src=open('oneloop.py').read();src=src[:src.index("gn=gc=0;v0=")].replace("    c=sl.cholesky","    return D\n    c=sl.cholesky")
sys.argv=["x",sys.argv[1],"3.0","0.4","2","1","1"];exec(src)
def mul(p,q): return np.array([p[0]*q[0]-p[1:]@q[1:],*(p[0]*q[1:]+q[0]*p[1:]+np.cross(p[1:],q[1:]))])
def ex(y): r=np.linalg.norm(y); return np.array([np.cos(r),*(y*np.sinc(r/np.pi))])
cj=lambda q:q*np.array([1,-1,-1,-1.])
def act(Y):
    U=[mul(ex(Y[l]),np.array([np.cos(th[l]),0,0,np.sin(th[l])])) for l in range(n)];S=0
    def pr(P):
        q=np.array([1.,0,0,0])
        for (l,_,sg) in P: q=mul(q,U[l] if sg==1 else cj(U[l]))
        return q
    for p in plq: S+=1-pr(p)[0]
    for k in keys:
        Q=sum(pr(P) for P in paths[k])/len(paths[k]);Q/=np.linalg.norm(Q);S+=kap*(1-mul(Q,np.array([np.cos(v[k]),0,0,-np.sin(v[k])]))[0])
    return S
rng=np.random.default_rng(1);N=len(free);o={0:0,2:0,3:0};print("max plaquette angle",abs(C@th).max(),"links",n)
for ch in (True,False):
    D=logdets(th,v,o,ch)
    for t in range(2):
        psi=rng.normal(size=N)+1j*rng.normal(size=N)*ch;Y=np.zeros((n,3))
        if ch: Y[free,0]=psi.real;Y[free,1]=psi.imag
        else: Y[free,2]=psi.real
        psi/=np.sqrt(N);Y/=np.sqrt(N);d=1e-2;f=(act(d*Y)+act(-d*Y)-2*act(0*Y))/d**2;d=2e-2;g=(act(d*Y)+act(-d*Y)-2*act(0*Y))/d**2
        print("charged" if ch else "neutral","brute",(4*f-g)/3,"form",(psi.conj()@D@psi).real)

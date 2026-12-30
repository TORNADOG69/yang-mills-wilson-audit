"""E26: rho = |P_E f|^2 / |P_C f|^2 in free lattice Maxwell (infinite-time cut, torus N^4), exact Gaussian linear algebra.
f = average over a 2^3 cube of F13^2-F23^2 at time i; cut at time 0; E = surface links of the box |t|<=w, |x|<=s (only its closed loops, i.e. plaquettes, carry information)."""
import numpy as np, sys, itertools, time
N=64
k=2*np.pi*np.fft.fftfreq(N); kh=4*np.sin(k/2)**2
den=kh[:,None,None,None]+kh[None,:,None,None]+kh[None,None,:,None]+kh[None,None,None,:]; den[0,0,0,0]=1; inv=1/den; inv[0,0,0,0]=0
NS=int(sys.argv[1])   # linearised APE steps on the source links (0.5 staple weight): field strength times (1-kh_s^2/6) per step
sf=(1-(kh[None,:,None,None]+kh[None,None,:,None]+kh[None,None,None,:])/6)**NS
D0=np.fft.ifftn(inv).real; D1=np.fft.ifftn(inv*sf).real if NS else D0; D2=np.fft.ifftn(inv*sf**2).real if NS else D0; del inv,den
E4=np.eye(4,dtype=int)
def plinks(P):   # P: list of (x tuple, mu, nu) -> links (n,4,5): x, dir ; signs
    x=np.array([p[0] for p in P]); m=np.array([p[1] for p in P]); n=np.array([p[2] for p in P])
    pos=np.stack([x,x+E4[m],x+E4[n],x],1); d=np.stack([m,n,m,n],1); return pos,d
SG=np.array([1,1,-1,-1])
def cov(P,Q,D,chunk=600):
    p,dp=plinks(P); q,dq=plinks(Q); R=np.zeros((len(P),len(Q)))
    for a in range(0,len(P),chunk):
        for i in range(4):
            for j in range(4):
                z=(p[a:a+chunk,None,i]-q[None,:,j])%N
                R[a:a+chunk]+=SG[i]*SG[j]*np.where(dp[a:a+chunk,None,i]==dq[None,:,j],D[z[...,0],z[...,1],z[...,2],z[...,3]],0)
    return R
FULL=False   # False: Astra's collar (links in exactly one facet); True: all facet links
def links_ok(x,mu,lo,hi):
    return sum((x[a] in (lo[a],hi[a])) for a in range(4) if a!=mu)==1
def surface(w,s):
    lo=np.array([-w,-s,-s,-s]); hi=-lo; out=set()
    for fac in range(4):
        for side in (lo[fac],hi[fac]):
            o=[a for a in range(4) if a!=fac]
            for mu,nu in itertools.combinations(o,2):
                r=[range(lo[a],hi[a]+(0 if a in (mu,nu) else 1)) if a!=fac else (side,) for a in range(4)]
                for x in itertools.product(*r):
                    out.add((x,mu,nu))
    return sorted(out)
def loops(S,w,s):
    # combinations of surface plaquettes that contain no link lying in two or more facets (closed loops of the collar)
    if FULL: return None
    lo=np.array([-w,-s,-s,-s]); hi=-lo; p,d=plinks(S); ex={}; rows=[]
    for a in range(len(S)):
        for b in range(4):
            if not links_ok(p[a,b],d[a,b],lo,hi): rows.append((a,ex.setdefault((tuple(p[a,b]),d[a,b]),len(ex)),SG[b]))
    t=sorted({r[0] for r in rows}); ti={a:k for k,a in enumerate(t)}; M=np.zeros((len(ex),len(t)))
    for a,e,sg in rows: M[e,ti[a]]+=sg
    u,sv,vt=np.linalg.svd(M); N=vt[(sv>1e-9).sum():].T; free=[a for a in range(len(S)) if a not in ti]
    B=np.zeros((len(S),len(free)+N.shape[1])); B[free,range(len(free))]=1; B[np.array(t)[:,None],len(free)+np.arange(N.shape[1])]=N; return B
def src(t):
    P=[((t,a,b,c),m,3) for m in (1,2) for a in (0,-1) for b in (0,-1) for c in (0,-1)]; return P,np.array([1.]*8+[-1.]*8)/8
def F(i):
    P,h=src(i); Q,_=src(-i); G=cov(P,Q,D2); return 2*np.einsum('a,ab,b,ab->',h,G,h,G)
def PE(i,w,s):
    P,h=src(i); S=surface(w,s); G=cov(S,S,D0); X=cov(S,P,D1); B=loops(S,w,s)
    if B is not None: G=B.T@G@B; X=B.T@X
    ev,V=np.linalg.eigh(G); ok=ev>1e-9*ev[-1]; Y=V[:,ok].T@X/np.sqrt(ev[ok])[:,None]; K=Y.T@Y
    return 2*np.einsum('a,ab,b,ab->',h,K,h,K),len(S)
if __name__=="__main__":
    for i,w,s in [tuple(map(int,a.split(','))) for a in sys.argv[2:]]:
        t0=time.time(); f=F(i); f2=F(i-w); p,n=PE(i,w,s); print("i=%d w=%d s=%d: rho=%.4f  shifted-cut bound F(i-w)/F(i)=%.2f  share of the shifted cut=%.4f (%d plaquettes, %.0fs)"%(i,w,s,p/f,f2/f,p/f2,n,time.time()-t0),flush=True)

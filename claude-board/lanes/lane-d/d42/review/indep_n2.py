# Independent check (reviewer): 4D SU(2), beta=1, box {1..2}^4 in {0..3}^4, abelian flux pi/4 boundary.
# 2x2 complex matrices (not quaternions), own geometry, action-derivative by numerical differentiation,
# many independent chains (errors from chain-to-chain spread), plus finite difference with common random numbers.
import numpy as np, itertools, sys, time
beta=1.0; n=2; Lt=n+2; d=4; th=np.pi/4
I2=np.eye(2,dtype=complex); s1=np.array([[0,1],[1,0]],complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.array([[1,0],[0,-1]],complex)
T=[-1j*s1,-1j*s2,-1j*s3]          # quaternion i,j,k  (ij=k)
def expT(a,e): return np.cos(e)*I2+np.sin(e)*T[a]
inter=lambda x: all(1<=c<=n for c in x)
sites=list(itertools.product(range(Lt),repeat=d))
def lid(x,mu): return (tuple(x),mu)
links=[(x,mu) for x in sites for mu in range(d) if x[mu]+1<Lt]
isint={l: inter(l[0]) and inter(tuple(c+(m==l[1]) for m,c in enumerate(l[0]))) for l in links}
plaq=[]
for x in sites:
    for mu in range(d):
        for nu in range(mu+1,d):
            if x[mu]+1>=Lt or x[nu]+1>=Lt: continue
            xm=list(x); xm[mu]+=1; xn=list(x); xn[nu]+=1
            L=[(x,mu),(tuple(xm),nu),(tuple(xn),mu),(x,nu)]
            if any(isint[l] for l in L):
                dc=tuple(2*x[m]+(m==mu)+(m==nu) for m in range(d)); plaq.append((L,[0,0,1,1],dc,all(isint[l] for l in L)))
def dcl(l): return tuple(2*l[0][m]+(m==l[1]) for m in range(d))
# boundary: U_mu(x) = exp(th * sum_{m<mu} x_m * k) for mu>0, identity for mu=0
def bval(l):
    x,mu=l; ph=sum(x[:mu]); return np.cos(th*ph)*I2+np.sin(th*ph)*T[2]
intl=[l for l in links if isint[l]]; idx={l:i for i,l in enumerate(intl)}
face=(3,3,4,4); jl=None
for l in links:
    if not isint[l] and dcl(l)==(3,2,6,4): jl=l
P_face=[p for p in plaq if p[2]==face and p[3]][0]
NC=int(sys.argv[1]) if len(sys.argv)>1 else 3000
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
def haar(N):
    q=rng.normal(size=(N,4)); q/=np.linalg.norm(q,axis=1)[:,None]; return q2m(q)
def q2m(q): return q[:,0,None,None]*I2+q[:,1,None,None]*T[0]+q[:,2,None,None]*T[1]+q[:,3,None,None]*T[2]
dag=lambda A: np.conj(np.swapaxes(A,-1,-2))
def qproj(M):   # project a 2x2 complex matrix onto real-quaternion form [[a,b],[-b*,a*]] (kills U(1) phase roundoff drift)
    a=(M[...,0,0]+np.conj(M[...,1,1]))/2; b=(M[...,0,1]-np.conj(M[...,1,0]))/2
    R=np.empty(M.shape,complex); R[...,0,0]=a; R[...,1,1]=np.conj(a); R[...,0,1]=b; R[...,1,0]=-np.conj(b); return R
def run(rot_eps, nsw, nth):
    # state: internal links (NC,2,2); boundary fixed, with jl rotated by exp(rot_eps*k) (left)
    B={l:bval(l) for l in links if not isint[l]}
    B[jl]=expT(2,rot_eps)@B[jl]
    U=np.stack([haar(NC) for _ in intl],0)
    def get(l): return U[idx[l]] if isint[l] else B[l]
    # plaquettes containing each internal link with position
    cont={l:[] for l in intl}
    for (L,dg,dc,af) in plaq:
        for k,l in enumerate(L):
            if isint[l]: cont[l].append((L,dg,k))
    def staple(l):
        W=0
        for (L,dg,k) in cont[l]:
            M=[get(m) if not dg[i] else dag(get(m)) for i,m in enumerate(L)]
            before=I2; after=I2
            for i in range(k): before=before@M[i]
            for i in range(k+1,4): after=after@M[i]
            A=after@before
            W=W+(A if not dg[k] else dag(A))   # Re tr(U A) (or Re tr(U^dag A') = Re tr(U A'^dag))
        return W
    def ptr(L,dg):
        M=I2
        for i,m in enumerate(L): M=M@(get(m) if not dg[i] else dag(get(m)))
        return 0.5*np.real(np.trace(M,axis1=-2,axis2=-1))
    jplaq=[(L,dg) for (L,dg,dc,af) in plaq if jl in L]
    def Djl():
        out=[]; h=1e-5; B0=B[jl]
        for a in range(3):
            B[jl]=expT(a,h)@B0; sp=sum(ptr(L,dg) for L,dg in jplaq)
            B[jl]=expT(a,-h)@B0; sm=sum(ptr(L,dg) for L,dg in jplaq)
            out.append(beta*(sp-sm)/(2*h))
        B[jl]=B0; return np.stack(out,1)
    def hb_update(l, over):
        W=qproj(beta*staple(l))                           # (NC,2,2) = k V
        k=np.sqrt(np.maximum(np.real(np.linalg.det(W)),1e-300)); V=W/k[:,None,None]
        if over:
            U[idx[l]]=qproj(dag(V)@dag(U[idx[l]])@dag(V)); return
        # sample x0 with density exp(k x0) sqrt(1-x0^2)
        x0=np.empty(NC); todo=np.ones(NC,bool)
        while todo.any():
            m=np.where(todo)[0]; u=rng.random(len(m)); kk=k[m]
            a=1+np.log(u+(1-u)*np.exp(-2*kk))/kk
            acc=rng.random(len(m))<np.sqrt(np.maximum(0,1-a*a)); x0[m[acc]]=a[acc]; todo[m[acc]]=False
        v=rng.normal(size=(NC,3)); v/=np.linalg.norm(v,axis=1)[:,None]; r=np.sqrt(np.maximum(0,1-x0**2))
        X=q2m(np.column_stack([x0,r[:,None]*v]))
        U[idx[l]]=qproj(X@dag(V))                          # tr(U W)=k tr(X)
    sF=np.zeros(NC); sD=np.zeros((NC,3)); sFD=np.zeros((NC,3)); cnt=0
    for it in range(nth+nsw):
        for over in (0,1,1):
            for l in intl: hb_update(l,over)
        if it>=nth:
            F=ptr(P_face[0],P_face[1]); D=Djl() if rot_eps==0 else np.zeros((NC,3))
            sF+=F; sD+=D; sFD+=F[:,None]*D; cnt+=1
    mF=sF/cnt; cov=sFD/cnt-mF[:,None]*(sD/cnt)   # per-chain covariance
    return mF, cov
if __name__=='__main__':
    nsw=int(sys.argv[3]) if len(sys.argv)>3 else 200; t=time.time()
    mode=sys.argv[4] if len(sys.argv)>4 else 'lr'
    if mode=='lr':
        mF,cov=run(0.0,nsw,50)
        print("E[Re U_p] %.5f +- %.5f"%(mF.mean(),mF.std()/np.sqrt(NC)))
        print("LR dE/deps_a:",np.round(cov.mean(0),5),"+-",np.round(cov.std(0)/np.sqrt(NC),5), "time %.0fs"%(time.time()-t))
    else:
        e=float(mode); mp,_=run(e,nsw,50); mm,_=run(-e,nsw,50)
        g=(mp.mean()-mm.mean())/(2*np.sin(e)); er=np.hypot(mp.std(),mm.std())/np.sqrt(NC)/(2*np.sin(e))
        print("FD (a=3, eps=%g): %.5f +- %.5f   E+ %.5f E- %.5f  time %.0fs"%(e,g,er,mp.mean(),mm.mean(),time.time()-t))

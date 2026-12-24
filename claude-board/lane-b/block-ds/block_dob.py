# Stage-2 prototype: block Dobrushin coefficient alpha_B = (1/|B|) sum_{j in dB} c_{B,j} for SU(2) Wilson,
# c_{B,j} estimated by an explicit coupling (upper bound on W1 in the summed chordal metric, up to MC error).
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[5]) if len(sys.argv)>5 else 0)
def qmul(a,b):
    a0,a1,a2,a3=a[...,0],a[...,1],a[...,2],a[...,3]; b0,b1,b2,b3=b[...,0],b[...,1],b[...,2],b[...,3]
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0],-1)
def qc(a): return a*np.array([1,-1,-1,-1])
class Lat:
    def __init__(s,N,d): s.N,s.d=N,d; s.U=np.zeros((N,)*d+(d,4)); s.U[...,0]=1
    def sh(s,x,mu,k=1): y=list(x); y[mu]=(y[mu]+k)%s.N; return tuple(y)
    def V(s,x,mu,U=None):
        U=s.U if U is None else U; tot=np.zeros(4)
        for nu in range(s.d):
            if nu==mu: continue
            xm,xn=s.sh(x,mu),s.sh(x,nu)
            A=qmul(qmul(U[xm+(nu,)],qc(U[xn+(mu,)])),qc(U[x+(nu,)]))
            xb=s.sh(x,nu,-1); xmb=s.sh(xm,nu,-1)
            Bk=qmul(qmul(qc(U[xmb+(nu,)]),qc(U[xb+(mu,)])),U[xb+(nu,)])
            tot+=A+Bk
        return qc(tot)
def vmf_cos(kap,zs,us):
    # Wood's sampler for p=4 with supplied randoms; returns cos(theta)
    if kap<1e-8: kap=1e-8
    b=(-2*kap+np.sqrt(4*kap**2+9))/3; x0=(1-b)/(1+b); c=kap*x0+3*np.log(1-x0**2)
    w=(1-(1+b)*zs)/(1-(1-b)*zs); ok=kap*w+3*np.log(1-x0*w)-c>=np.log(us)
    i=np.argmax(ok) if ok.any() else 0
    return w[i]
TG=np.cos(np.linspace(np.pi,0,801))
def inv_cos(kap,u):
    dens=np.exp(kap*(TG-1))*np.sqrt(np.clip(1-TG**2,0,None))
    cdf=np.concatenate([[0],np.cumsum((dens[1:]+dens[:-1])/2*np.diff(TG))]); cdf/=cdf[-1]
    return np.interp(u,cdf,TG)
def draw(beta,V,R):
    nv=np.linalg.norm(V); Vh=V/nv if nv>1e-12 else np.array([1.,0,0,0])
    t=inv_cos(beta*nv,R[3]); n=R[2]/np.linalg.norm(R[2]); w0=np.array([t,*(np.sqrt(max(0,1-t*t))*n)])
    return qmul(Vh,w0)
def rands():
    P=rng.normal(size=(400,4)); P/=np.linalg.norm(P,axis=1)[:,None]
    return (P,rng.random(400),rng.normal(size=3),rng.random())
KAP0=3.0
def draw_pair(beta,V1,V2,R):
    k1,k2=beta*np.linalg.norm(V1),beta*np.linalg.norm(V2)
    if max(k1,k2)<KAP0:   # common-proposal rejection coupling from Haar (good at small kappa)
        P,u=R[0],R[1]; out=[]
        for V,k in ((V1,k1),(V2,k2)):
            Vh=V/max(np.linalg.norm(V),1e-12); ok=np.log(u)<=k*(P@Vh-1); i=np.argmax(ok) if ok.any() else 0
            out.append(P[i])
        return out
    return [draw(beta,V1,R),draw(beta,V2,R)]
def thermalize(L,beta,sweeps):
    global rands_th
    links=[(x,mu) for x in itertools.product(range(L.N),repeat=L.d) for mu in range(L.d)]
    for _ in range(sweeps):
        for (x,mu) in links: L.U[x+(mu,)]=draw(beta,L.V(x,mu),rands())
def block_links(L,S):
    B=[];inside=lambda x:all(0<=x[k]<S for k in range(L.d))
    for x in itertools.product(range(S),repeat=L.d):
        for mu in range(L.d):
            if inside(L.sh(x,mu)) and L.sh(x,mu)[mu]>x[mu]: B.append((x,mu))
    return B
def boundary_links(L,B):
    Bs=set(B); bd=set()
    for (x,mu) in B:
        for nu in range(L.d):
            if nu==mu: continue
            for sgn in (1,-1):
                y=x if sgn==1 else L.sh(x,nu,-1)
                pl=[(y,mu),(L.sh(y,mu),nu),(L.sh(y,nu),mu),(y,nu)]
                for l in pl:
                    if l not in Bs: bd.add(l)
    return sorted(bd)
def coefficient(L,beta,B,j,eps=0.05,sweeps=400,burn=100):
    U1=L.U.copy(); U2=L.U.copy()
    ax=rng.normal(size=3); ax/=np.linalg.norm(ax); rot=np.array([np.cos(eps/2),*(np.sin(eps/2)*ax)])
    U2[j[0]+(j[1],)]=qmul(rot,U2[j[0]+(j[1],)])
    dj=np.linalg.norm(U1[j[0]+(j[1],)]-U2[j[0]+(j[1],)])
    acc=[]
    for s in range(sweeps):
        for (x,mu) in B:
            R=rands()
            U1[x+(mu,)],U2[x+(mu,)]=draw_pair(beta,L.V(x,mu,U1),L.V(x,mu,U2),R)
        if s>=burn: acc.append(sum(np.linalg.norm(U1[x+(mu,)]-U2[x+(mu,)]) for (x,mu) in B))
    return np.mean(acc)/dj
if __name__=="__main__":
    d=int(sys.argv[1]); S=int(sys.argv[2]); beta=float(sys.argv[3]); bc=sys.argv[4]
    L=Lat(S+2,d)
    if bc=="thermal": thermalize(L,beta,60)
    elif bc=="haar":
        L.U=rng.normal(size=L.U.shape); L.U/=np.linalg.norm(L.U,axis=-1,keepdims=True)
    B=block_links(L,S); bd=boundary_links(L,B)
    js=[bd[i] for i in rng.choice(len(bd),size=min(10,len(bd)),replace=False)]
    cs=[coefficient(L,beta,B,j) for j in js]
    alpha=len(bd)*np.mean(cs)/len(B)
    print(f"d={d} S={S} beta={beta} bc={bc}: |B|={len(B)} |dB|={len(bd)} mean c={np.mean(cs):.3f} (max {max(cs):.3f}) alpha_B~{alpha:.3f}  [single-link Dobrushin {2*(d-1)*3*beta/4:.3f}]")

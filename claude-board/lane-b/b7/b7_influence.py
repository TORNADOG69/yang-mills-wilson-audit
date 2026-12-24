# Lane B, B7: boundary influence on blocks for 4D SU(2) Wilson (and U(1) control).
# 1) periodic L^4 equilibrium (heatbath SU(2) / Metropolis U(1)); 2) cut sub-boxes of (n+2)^4 sites at random positions = boundary data;
# 3) freeze all links except those with both ends in the interior {1..n}^4; resample interior; measure O = mean of plaquettes
#    whose 4 links are all interior and whose base site is in the central 2^4 sites (center-neutral, e = 0);
# 4) also record face loops of the boundary data: for each plane (mu,nu), the (n+1)x(n+1) loop on the box faces at the corner
#    (6 loops) -> block 'ordered' iff max over planes of (1/2)Re tr > tau.
# Usage: python3 -I b7_influence.py GROUP BETA L n NBC NTH NMEAS SEED
import sys, numpy as np, time
G=sys.argv[1]; beta=float(sys.argv[2]); L=int(sys.argv[3]); n=int(sys.argv[4]); NBC=int(sys.argv[5]); NTH=int(sys.argv[6]); NM=int(sys.argv[7]); seed=int(sys.argv[8])
rng=np.random.default_rng(seed); D=4
def qmul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
def qc(a): return np.stack([a[0],-a[1],-a[2],-a[3]])
if G=='u1':   # represent U(1) as quaternion with only (cos, sin) in components 0,1: qmul closes on this subalgebra
    pass
def sh(a,mu,d): return np.roll(a,-d,axis=1+mu)
class Lat:
    def __init__(s,shape,U=None):
        s.shape=shape; s.par=np.indices(shape).sum(0)%2
        if U is None: U=np.zeros((D,4)+shape); U[:,0]=1
        s.U=U; s.free=np.ones((D,)+shape,bool)
    def staple(s,mu):
        U=s.U; A=np.zeros((4,)+s.shape)
        for nu in range(D):
            if nu==mu: continue
            A+=qmul(qmul(np.roll(U[nu],-1,axis=1+mu),qc(np.roll(U[mu],-1,axis=1+nu))),qc(U[nu]))
            Ub=np.roll(U[nu],1,axis=1+nu)
            A+=qmul(qmul(qc(np.roll(Ub,-1,axis=1+mu)),qc(np.roll(U[mu],1,axis=1+nu))),Ub)
        return A
    def sweep(s):
        for mu in range(D):
            for p in (0,1):
                A=s.staple(mu); m=(s.par==p)&s.free[mu]
                if G=='su2':
                    k=np.sqrt((A**2).sum(0)); m&=(k>1e-12); kk=beta*k[m]; nrm=qc(A)[:,m]/k[m]; N=kk.size
                    a0=np.empty(N); todo=np.ones(N,bool)
                    while todo.any():
                        idx=np.where(todo)[0]; u=rng.random(idx.size)
                        x=1+np.log(u+(1-u)*np.exp(-2*kk[idx]))/kk[idx]
                        acc=rng.random(idx.size)<np.sqrt(np.clip(1-x**2,0,1)); a0[idx[acc]]=x[acc]; todo[idx[acc]]=False
                    r=rng.normal(size=(3,N)); r/=np.sqrt((r**2).sum(0)); X=np.concatenate([a0[None],np.sqrt(1-a0**2)*r])
                    new=qmul(X,nrm)
                else:  # U(1): weight exp(beta Re(U A)) ; Metropolis x4 hits with uniform proposals
                    th=np.arctan2(s.U[mu][1],s.U[mu][0]); ath=np.arctan2(A[1],A[0]); ka=np.sqrt(A[0]**2+A[1]**2)
                    for hit in range(4):
                        tn=th+rng.uniform(-2.5,2.5,size=th.shape)
                        dS=beta*ka*(np.cos(tn+ath)-np.cos(th+ath))
                        acc=(np.log(rng.random(th.shape))<dS)&m; th=np.where(acc,tn,th)
                    newall=np.zeros((4,)+s.shape); newall[0]=np.cos(th); newall[1]=np.sin(th)
                    s.U[mu][:,m]=newall[:,m]; continue
                s.U[mu][:,m]=new
    def plaqfield(s,mu,nu):
        U=s.U; return qmul(qmul(U[mu],np.roll(U[nu],-1,axis=1+mu)),qmul(qc(np.roll(U[mu],-1,axis=1+nu)),qc(U[nu])))[0]
    def plaq(s): return np.mean([s.plaqfield(mu,nu).mean() for mu in range(D) for nu in range(mu+1,D)])
# periodic equilibrium
big=Lat((L,)*D)
if G=='u1': big.U[:]=0; big.U[:,0]=1
t0=time.time()
for i in range(200): big.sweep()
print(f"# {G} beta={beta} L={L} n={n}: plaq={big.plaq():.4f} therm {time.time()-t0:.0f}s",flush=True)
S=n+2; sl=lambda o: tuple(slice(o[i],o[i]+S) for i in range(D))
inter=np.zeros((S,)*D,bool); inter[(slice(1,n+1),)*D]=True
def facel(Ub):
    # (n+1)x(n+1) loop in plane (mu,nu) on the corner face (all other coords 0) of the sub-box boundary data
    out=[]
    for mu in range(D):
        for nu in range(mu+1,D):
            q=np.array([1.,0,0,0]); x=[0]*D
            path=[(mu,+1)]*(n+1)+[(nu,+1)]*(n+1)+[(mu,-1)]*(n+1)+[(nu,-1)]*(n+1)
            for d,sg in path:
                if sg>0: q=qmul(q,Ub[d][(slice(None),)+tuple(x)]); x[d]+=1
                else: x[d]-=1; q=qmul(q,qc(Ub[d][(slice(None),)+tuple(x)]))
            out.append(q[0])
    return max(out), out
res=[]
cen=np.zeros((S,)*D,bool); c0=n//2; cen[(slice(c0,c0+2),)*D]=True
for b in range(NBC):
    for i in range(5): big.sweep()
    o=rng.integers(0,L,size=D); Ub=np.roll(big.U,shift=tuple(-o),axis=tuple(range(2,2+D)))[(slice(None),slice(None))+(slice(0,S),)*D].copy()
    fmax,fl=facel(Ub)
    box=Lat((S,)*D,Ub.copy())
    for mu in range(D): box.free[mu]=inter & np.roll(inter,-1,axis=mu)   # link (x,x+mu) both ends interior
    # observable: plaquettes based at central sites with all links interior (central 2^4 sites are >=1 away from boundary for n>=4)
    vals=[]
    for i in range(NTH): box.sweep()
    for i in range(NM):
        box.sweep()
        vals.append(np.mean([box.plaqfield(mu,nu)[cen].mean() for mu in range(D) for nu in range(mu+1,D)]))
    v=np.array(vals); nb=20; bm=v[:len(v)//nb*nb].reshape(nb,-1).mean(1)
    res.append((v.mean(), bm.std(ddof=1)/np.sqrt(nb), fmax, *fl))
    print(f"bc {b}: <O>={v.mean():.5f} +- {bm.std(ddof=1)/np.sqrt(nb):.5f}  facemax={fmax:.3f}",flush=True)
res=np.array(res); np.save(f"infl_{G}_b{beta}_n{n}_s{seed}.npy",res)
m=res[:,0]; e=res[:,1]
V=m.var(ddof=1)-np.mean(e**2)
print(f"# SUMMARY {G} beta={beta} n={n}: NBC={len(m)}  mean O={m.mean():.5f}  sd_bc={m.std(ddof=1):.5f}  noise rms={np.sqrt(np.mean(e**2)):.5f}  influence^2 (excess var)={V:.2e}  influence={np.sqrt(max(V,0)):.5f}",flush=True)

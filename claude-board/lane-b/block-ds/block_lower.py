# Lower bound on block Dobrushin coefficients via gauge-invariant test F = sum_p a_p t_p (|a_p|<=1/(2(d-1))):
# c_{B,j} >= (1/(2(d-1))) sum_{p in block} |Cov(t_p, D_j H)|,  D_j H = d/de [beta sum_{q ∋ j} t_q] (rotation of j).
import numpy as np, itertools, sys
import block_dob as bd
d=int(sys.argv[1]); S=int(sys.argv[2]); beta=float(sys.argv[3]); nsamp=int(sys.argv[4]); bd.rng=np.random.default_rng(int(sys.argv[5]))
L=bd.Lat(S+2,d); bd.thermalize(L,beta,40)
B=bd.block_links(L,S); Bs=set(B); bnd=bd.boundary_links(L,B)
def plaqs_of(l):
    (x,mu)=l; out=[]
    for nu in range(d):
        if nu==mu: continue
        for sgn in (1,-1):
            y=x if sgn==1 else L.sh(x,nu,-1); out.append((y,mu,nu))
    return out
def tp(U,p):
    y,mu,nu=p; q=bd.qmul(bd.qmul(U[y+(mu,)],U[L.sh(y,mu)+(nu,)]),bd.qmul(bd.qc(U[L.sh(y,nu)+(mu,)]),bd.qc(U[y+(nu,)])))
    return q[0]
def links_of(p):
    y,mu,nu=p; return [(y,mu),(L.sh(y,mu),nu),(L.sh(y,nu),mu),(y,nu)]
Pb=sorted({p for l in B for p in plaqs_of(l)},key=str)          # plaquettes touching the block
Pin=[p for p in Pb if all(l in Bs for l in links_of(p))] or Pb
js=[bnd[i] for i in bd.rng.choice(len(bnd),size=min(6,len(bnd)),replace=False)]
axes=np.eye(3); eps=1e-4
T=[];G=[]
for s in range(nsamp):
    for (x,mu) in B: L.U[x+(mu,)]=bd.draw(beta,L.V(x,mu),bd.rands())
    T.append([tp(L.U,p) for p in Pb])
    g=[]
    for j in js:
        qs=[p for p in plaqs_of(j) if any(l in Bs for l in links_of(p))]
        base=sum(tp(L.U,p) for p in qs); row=[]
        for a in axes:
            U2=L.U.copy(); rot=np.array([1,*(eps*a/2)]); rot/=np.linalg.norm(rot)
            U2[j[0]+(j[1],)]=bd.qmul(rot,U2[j[0]+(j[1],)])
            row.append(beta*(sum(tp(U2,p) for p in qs)-base)/eps)
        g.append(row)
    G.append(g)
T=np.array(T); G=np.array(G)   # T: n x P, G: n x J x 3
Tc=T-T.mean(0); Gc=G-G.mean(0)
cov=np.einsum('np,nja->pja',Tc,Gc)/len(T)        # P x J x 3
# for each j, best axis direction: maximize sum_p |cov_p . e| over unit e (approx by axes and random dirs)
cs=[]
dirs=np.vstack([np.eye(3),bd.rng.normal(size=(60,3))]); dirs/=np.linalg.norm(dirs,axis=1)[:,None]
for jj in range(len(js)):
    vals=np.abs(np.einsum('pa,ka->pk',cov[:,jj,:],dirs)).sum(0)
    cs.append(vals.max()/(2*(d-1)))
cs=np.array(cs); se=np.sqrt(np.einsum('np,nja->pja',Tc**2,Gc**2).mean()/len(T))
alpha_low=len(bnd)*cs.mean()/len(B)
print(f"d={d} S={S} beta={beta}: |B|={len(B)} |dB|={len(bnd)} c_low mean={cs.mean():.4f} alpha_B >= {alpha_low:.3f}  (n={nsamp})")

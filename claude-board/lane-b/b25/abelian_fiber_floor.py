#!/usr/bin/env python3
"""B25 Prop U: floor of the abelian fiber quadratic form q(a) = sum_p (da)_p^2 for the pivot block map b = 2 in d = 4,
on {a : B a = 0} modulo the fiber gauge group (gauge transformations vanishing at coarse sites). Bloch reduction: unit cell {0,1}^4,
64 link dof, coarse momentum q. Reports min over a q-grid (double precision; a grid scan, not an interval certificate)."""
import numpy as np, itertools, sys
D=4; cells=list(itertools.product((0,1),repeat=D)); idx={s:i for i,s in enumerate(cells)}
def lk(s,mu): return idx[s]*D+mu
def split(x):  # fine site -> (cell offset X, s)
    return tuple(c//2 for c in x), tuple(c%2 for c in x)
def mats(q):
    q=np.asarray(q); nL=16*D
    rows=[]
    for s in cells:
        for mu in range(D):
            for nu in range(mu+1,D):
                r=np.zeros(nL,complex)
                for (pt,m,sg) in ((s,mu,1),(tuple(np.add(s,np.eye(D,dtype=int)[mu])),nu,1),(tuple(np.add(s,np.eye(D,dtype=int)[nu])),mu,-1),(s,nu,-1)):
                    Xo,ss=split(pt); r[lk(ss,m)]+=sg*np.exp(1j*np.dot(q,Xo))
                rows.append(r)
    d=np.array(rows)
    Bm=np.zeros((D,nL),complex)
    for mu in range(D):
        e=tuple(np.eye(D,dtype=int)[mu]); Bm[mu,lk((0,)*D,mu)]=1; Bm[mu,lk(e,mu)]=1
    G=np.zeros((nL,15),complex)   # gauge generators phi at the 15 non-coarse cell sites
    for j,s in enumerate(cells[1:]):
        for t in cells:
            for mu in range(D):
                # (d phi)(t,mu) = phi(t+mu) - phi(t)
                Xo,ss=split(tuple(np.add(t,np.eye(D,dtype=int)[mu])))
                if ss==s: G[lk(t,mu),j]+=np.exp(1j*np.dot(q,Xo))
                if t==s: G[lk(t,mu),j]-=1
    return d,Bm,G
def floor_at(q):
    d,Bm,G=mats(q)
    # orthonormal basis of ker B
    u,sv,vh=np.linalg.svd(Bm); K=vh[np.sum(sv>1e-12):].conj().T
    Gk=K.conj().T@G            # gauge directions expressed in ker-B coordinates (they lie in ker B)
    assert np.linalg.norm(K@Gk-G)<1e-9
    uq,sq,_=np.linalg.svd(Gk,full_matrices=True); r=np.sum(sq>1e-10); N=uq[:,r:]   # complement of gauge in ker B
    H=N.conj().T@(K.conj().T@(d.conj().T@d)@K)@N
    return np.linalg.eigvalsh(H).min(), N.shape[1]
n=int(sys.argv[1]) if len(sys.argv)>1 else 6
grid=np.linspace(0,np.pi,n)
best=(9,None)
for q in itertools.product(grid,repeat=D):
    f,dim=floor_at(q)
    if f<best[0]: best=(f,q)
print(f"grid {n}^4 on [0,pi]^4 (symmetry): min floor = {best[0]:.5f} at q = {np.round(best[1],3)}; quotient dim {dim}")
for q in [(0,0,0,0),(np.pi,)*4,(0.1,0,0,0),(np.pi,0,0,0)]:
    print('q=',np.round(q,3),'floor',round(floor_at(q)[0],5))
# full-theory comparison: photon quadratic form mod full gauge has floor -> 0 as q -> 0

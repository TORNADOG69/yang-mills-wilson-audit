#!/usr/bin/env python3
"""B29: Gaussian (abelian) k-step fiber floor. Lattice = 4D torus of side N = 2^k * M (fine units). Fine links a_l in R.
Coarse links: for each coarse site X and direction mu, a linear functional B a of fine links:
  pivot: sum of a along the straight path 2^k X -> 2^k X + 2^k mu;
  avg  : average over offsets o in {0..2^k-1}^3 (transverse) of the path: legs from 2^k X to 2^k X + o (straight segments in increasing
         transverse directions), straight segment along mu, legs back from 2^k(X+mu) + o to 2^k(X+mu) (reverse order). Endpoints are coarse sites,
         so both maps are covariant under the fiber gauge group {phi : phi = 0 at coarse sites}.
Fiber quadratic form q(a) = |da|^2 on ker B, modulo the fiber gauge directions. Floor computed as lambda_min of the pencil
  (P^T (d^T d + alpha G G^T) P, P^T P) with P an orthonormal basis of ker B (dense; feasible for small N), alpha large (gauge part pushed up).
Reports floor and floor * 4^k (coarse units)."""
import numpy as np, itertools, sys, scipy.sparse as sp, scipy.linalg as sl
D=4
def build(k,M,mode,alpha=200.0):
    b=2**k; N=b*M; V=N**D
    idx=lambda x: np.ravel_multi_index(tuple(np.mod(x,N)),(N,)*D)
    lk=lambda x,mu: idx(x)*D+mu
    nL=V*D
    # d: plaquettes
    rows=[];cols=[];vals=[]; r=0
    E=np.eye(D,dtype=int)
    for x in itertools.product(range(N),repeat=D):
        x=np.array(x)
        for mu in range(D):
            for nu in range(mu+1,D):
                for (pt,m,s) in ((x,mu,1),(x+E[mu],nu,1),(x+E[nu],mu,-1),(x,nu,-1)):
                    rows.append(r); cols.append(lk(pt,m)); vals.append(s)
                r+=1
    d=sp.csr_matrix((vals,(rows,cols)),shape=(r,nL))
    # gauge generators: phi at non-coarse sites
    coarse=lambda x: all(c%b==0 for c in x)
    gr=[];gc=[];gv=[]; j=0
    for x in itertools.product(range(N),repeat=D):
        if coarse(x): continue
        x=np.array(x)
        for mu in range(D):
            gr.append(lk(x,mu)); gc.append(j); gv.append(-1)          # (d phi)(x,mu) = phi(x+mu) - phi(x)
            gr.append(lk(x-E[mu],mu)); gc.append(j); gv.append(1)
        j+=1
    G=sp.csr_matrix((gv,(gr,gc)),shape=(nL,j))
    # constraints
    def path_seg(start,dirs):   # straight steps from start along list of (direction, +1) ; returns list of (link index, sign) and end
        out=[]; p=np.array(start)
        for (m,sgn) in dirs:
            if sgn>0: out.append((lk(p,m),1)); p=p+E[m]
            else: p=p-E[m]; out.append((lk(p,m),-1))
        return out,p
    br=[];bc=[];bv=[]; c=0
    for X in itertools.product(range(M),repeat=D):
        X0=np.array(X)*b
        for mu in range(D):
            trans=[n for n in range(D) if n!=mu]
            offs=[(0,0,0)] if mode=='pivot' else list(itertools.product(range(b),repeat=D-1))
            w=1.0/len(offs)
            for o in offs:
                steps=[]
                for n,on in zip(trans,o): steps+= [(n,1)]*on
                steps+= [(mu,1)]*b
                for n,on in reversed(list(zip(trans,o))): steps+= [(n,-1)]*on
                seg,end=path_seg(X0,steps)
                assert np.all(np.mod(end-X0-b*E[mu],N)==0)
                for (l,s) in seg: br.append(c); bc.append(l); bv.append(w*s)
            c+=1
    B=sp.csr_matrix((bv,(br,bc)),shape=(c,nL)).toarray()
    # orthonormal basis of ker B
    u,s,vh=np.linalg.svd(B,full_matrices=True); rank=np.sum(s>1e-10); P=vh[rank:].T
    A=(d.T@d).toarray()+alpha*(G@G.T).toarray()
    H=P.T@A@P
    ev=sl.eigh(H,eigvals_only=True,subset_by_index=[0,2])
    # sanity: gauge directions in ker B?
    gk=np.linalg.norm(B@G.toarray())
    return ev, gk, nL, P.shape[1]
import os
CASES=eval(os.environ.get("CASES","[(1,2),(1,3),(2,1),(2,2)]"))
for (k,M) in CASES:
    for mode in os.environ.get("MODES","pivot,avg").split(","):
        ev,gk,nL,dim=build(k,M,mode)
        print(f"k={k} M={M} N={2**k*M} {mode:5s}: lowest eig {np.round(ev,5)}  floor*4^k = {ev[0]*4**k:.4f}   (|B G| = {gk:.1e}, dof {nL}, kerB {dim})",flush=True)

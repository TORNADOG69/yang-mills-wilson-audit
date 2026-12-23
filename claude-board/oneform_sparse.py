# sparse version: L=8, M in {2,4}; compare 1-form constrained floor (twist vs trivial) with scalar phase floors
import numpy as np, itertools, sys, scipy.sparse as sp, scipy.sparse.linalg as sla
L=int(sys.argv[1]); M=int(sys.argv[2]); D=3
sig=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def Ad(U): return np.array([[0.5*np.trace(sig[a]@U@sig[b]@U.conj().T).real for b in range(3)] for a in range(3)])
OM=[Ad(1j*s) for s in sig]
sites=list(itertools.product(range(L),repeat=D)); idx={s:i for i,s in enumerate(sites)}
n=len(sites)*D*3
def lid(x,mu): return (idx[tuple(x)]*D+mu)*3
def sh(x,mu,s=1): y=list(x); y[mu]=(y[mu]+s)%L; return tuple(y)
def link(x,mu,tw): return OM[mu] if (tw and x[mu]==L-1) else np.eye(3)
def build(tw):
    rows=[];cols=[];vals=[];r=0
    def add(blocks):
        nonlocal r
        for (start,mat) in blocks:
            for a in range(3):
                for b in range(3):
                    if mat[a,b]!=0: rows.append(r+a); cols.append(start+b); vals.append(mat[a,b])
        r+=3
    for x in sites:
        for mu in range(D):
            for nu in range(mu+1,D):
                add([(lid(x,mu),np.eye(3)),(lid(sh(x,mu),nu),link(x,mu,tw)),(lid(sh(x,nu),mu),-link(x,nu,tw)),(lid(x,nu),-np.eye(3))])
        bl=[]
        for mu in range(D):
            y=sh(x,mu,-1); bl+= [(lid(x,mu),np.eye(3)),(lid(y,mu),-link(y,mu,tw).T)]
        add(bl)
    B=sp.csr_matrix((vals,(rows,cols)),shape=(r,n)); return (B.T@B).tocsr()
# constrained: penalize block averages with large weight (equivalent to projection as weight->inf)
Crows=[];Ccols=[];Cv=[];k=0
for b in itertools.product(range(L//M),repeat=D):
    for mu in range(D):
        for a in range(3):
            for x in sites:
                if tuple(c//M for c in x)==b: Crows.append(k); Ccols.append(lid(x,mu)+a); Cv.append(1/np.sqrt(M**D))
            k+=1
C=sp.csr_matrix((Cv,(Crows,Ccols)),shape=(k,n)); Pc=(C.T@C).tocsr()
W=1e4
for tw in (0,1):
    Q=build(tw)+W*Pc
    ev=sla.eigsh(Q,k=3,sigma=0,which='LM')[0]
    print(f"L={L} M={M} {'twist' if tw else 'trivial'} 1-form constrained floor*M^2 = {np.sort(ev)[0]*M*M:.4f}")

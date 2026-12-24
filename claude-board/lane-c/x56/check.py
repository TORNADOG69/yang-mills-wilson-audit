import numpy as np, itertools
rng=np.random.default_rng(0)
edges=[(i,j) for i in range(4) for j in range(i+1,4)]   # B_ij, i<j ; B_ji=-B_ij
idx={e:k for k,e in enumerate(edges)}
n=6*3
def rand_so3():
    q,_=np.linalg.qr(rng.normal(size=(3,3)));
    return q*np.sign(np.linalg.det(q))
# space of symmetric 18x18 matrices Q; invariance under color R: (I6 x R)^T Q (I6 x R)=Q
def sym_basis(n):
    B=[]
    for a in range(n):
        for b in range(a,n):
            M=np.zeros((n,n)); M[a,b]=M[b,a]=1; B.append(M)
    return B
SB=sym_basis(n)
def vec(M): return M[np.triu_indices(n)]
rows=[]
for _ in range(3):
    R=np.kron(np.eye(6),rand_so3())
    rows.append(np.array([vec(R.T@M@R-M) for M in SB]).T)
A=np.vstack(rows)
_,s,Vt=np.linalg.svd(A); null=Vt[np.sum(s>1e-9):]
print("SO(3)-invariant quadratics:",len(null))
# geometry action of a 4x4 signed perm / orthogonal g on B: B' = g B g^T
def geo(g):
    T=np.zeros((6,6))
    for (i,j),k in idx.items():
        Bm=np.zeros((4,4)); Bm[i,j]=1; Bm[j,i]=-1
        Bp=g@Bm@g.T
        for (a,b),l in idx.items(): T[l,k]=Bp[a,b]
    return np.kron(T,np.eye(3))
gens=[]
for a in range(4):
    g=np.eye(4); g[a,a]=-1; gens.append((g, -1 if a in (1,2) else 1))
P12=np.eye(4)[[0,2,1,3]]; P03=np.eye(4)[[3,1,2,0]]
gens+= [(P12,1),(P03,1)]
# eta-eigenspace within invariant quadratics: Q -> T^T Q T = eta Q
Qs=[np.zeros((n,n)) for _ in null]
for Q,v in zip(Qs,null):
    Q[np.triu_indices(n)]=v; Q[:]=Q+Q.T-np.diag(np.diag(Q))
rows=[]
for g,eta in gens:
    T=geo(g)
    rows.append(np.array([vec(T.T@Q@T-eta*Q) for Q in Qs]).T)
A=np.vstack(rows); _,s,Vt=np.linalg.svd(A); k=np.sum(s>1e-9)
print("eta-eigenspace dim among quadratics:",len(Qs)-k)
c=Vt[k:][0]; Qe=sum(ci*Q for ci,Q in zip(c,Qs)); Qe/=np.abs(Qe).max()
for a in range(n):
    for b in range(a,n):
        if abs(Qe[a,b])>1e-8: print(edges[a//3],a%3,edges[b//3],b%3,round(Qe[a,b],3))

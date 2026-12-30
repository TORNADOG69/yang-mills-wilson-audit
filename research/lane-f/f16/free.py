# F16 sanity test of the criterion on a theory WITHOUT decay: free Maxwell field (R-valued links, action sum (dA)^2/2, d = 4 and d = 3).
# Response of the block to a unit change of one boundary link b, in the gauge div A = 0 at the block's vertices (smallest l2 norm in the orbit), l1 cost; then l1-reduced by
# iteratively reweighted least squares over the gauge orbit. Gamma_free must not fall below 1, or the theorem would give decay for a massless field.
import numpy as np,itertools,sys
def run(L,D,irls=30):
    S=L+2;verts=list(itertools.product(range(S),repeat=D));inn=lambda x:all(1<=t<=L for t in x)
    link={};V=[];B=[]
    def add(x,d,lst):
        if (x,d) not in link: link[x,d]=len(link);lst.append((x,d))
    up=lambda x,d:tuple(t+(i==d) for i,t in enumerate(x))
    for x in verts:
        for d in range(D):
            if x[d]<S-1 and (inn(x) or inn(up(x,d))): add(x,d,V)
    nV=len(V);pl=[]
    for x in verts:
        for d in range(D):
            for e in range(d+1,D):
                if x[d]<S-1 and x[e]<S-1:
                    c=[x,up(x,d),up(x,e),up(up(x,d),e)]
                    if any(map(inn,c)): pl.append((x,d,e))
    for x,d,e in pl:
        for k in((x,d),(up(x,d),e),(up(x,e),d),(x,e)): add(k[0],k[1],B)
    n=len(link);C=np.zeros((len(pl),n))
    for i,(x,d,e) in enumerate(pl):
        C[i,link[x,d]]+=1;C[i,link[up(x,d),e]]+=1;C[i,link[up(x,e),d]]-=1;C[i,link[x,e]]-=1
    iv={x:i for i,x in enumerate(v for v in verts if inn(v))};G=np.zeros((nV,len(iv)))
    for (x,d) in V:
        l=link[x,d]
        if x in iv:G[l,iv[x]]-=1
        if up(x,d) in iv:G[l,iv[up(x,d)]]+=1
    CV,CB=C[:,:nV],C[:,nV:];A=-np.linalg.solve(CV.T@CV+G@G.T,CV.T@CB)
    c2=np.abs(A).sum(0);idx=np.random.default_rng(0).choice(A.shape[1],min(60,A.shape[1]),replace=False);c1=[]
    for j in idx:
        a=A[:,j].copy();y=a.copy()
        for _ in range(irls):
            w=1/np.sqrt(y*y+1e-8);g=np.linalg.solve(G.T@(w[:,None]*G),G.T@(w*a));y=a-G@g
        c1.append((np.abs(y).sum(),c2[j]))
    c1=np.array(c1);ratio=c1[:,0].sum()/c1[:,1].sum()
    print('d=%d L=%d |V|=%d nb=%d Gamma_free (div gauge) %.3f, l1-reduced %.3f'%(D,L,nV,A.shape[1],c2.sum()/nV,c2.sum()/nV*ratio),flush=True)
for L in(1,2,3,4): run(L,4)
for L in(2,4,6,8): run(L,3)

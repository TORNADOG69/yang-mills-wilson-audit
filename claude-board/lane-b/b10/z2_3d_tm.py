# Exact transfer matrix of 3D Z2 lattice gauge theory (weight exp(beta*sigma_p)), spatial L x L torus, temporal gauge,
# complete tree gauge for spatial links -> 2^(L^2+1) states. e = 0 sector = invariant under the two center (holonomy) flips.
# Returns m = log(lambda0/lambda1) in the e=0 sector (lowest e=0 excitation, any momentum/spin), and optionally the e != 0 gap.
import numpy as np, sys
from scipy.sparse.linalg import LinearOperator, eigsh
def build(L):
    links=[(x,y,d) for x in range(L) for y in range(L) for d in (0,1)]
    lid={l:i for i,l in enumerate(links)}
    def ends(l):
        x,y,d=l; return ((x,y),((x+1)%L,y) if d==0 else (x,(y+1)%L))
    tree=[(x,y,1) for x in range(L) for y in range(L-1)]+[(x,0,0) for x in range(L-1)]
    tset=set(tree); free=[l for l in links if l not in tset]; fid={l:i for i,l in enumerate(free)}
    nf=len(free); assert nf==L*L+1
    masks=[]
    for l in links:
        if l not in tset: masks.append(1<<fid[l]); continue
        # component B of tree minus l, containing the far end of l
        adj={}
        for t in tree:
            if t==l: continue
            a,b=ends(t); adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
        start=ends(l)[1]; B={start}; st=[start]
        while st:
            s=st.pop()
            for nb in adj.get(s,[]):
                if nb not in B: B.add(nb); st.append(nb)
        m=0
        for f in free:
            a,b=ends(f)
            if (a in B)!=(b in B): m|=1<<fid[f]
        masks.append(m)
    N=1<<nf; idx=np.arange(N,dtype=np.int64)
    val={}
    for l in links:
        val[l]=np.ones(N) if l in tset else 1-2*((idx>>fid[l])&1)
    psum=np.zeros(N)
    for x in range(L):
        for y in range(L):
            psum+=val[(x,y,0)]*val[((x+1)%L,y,1)]*val[(x,(y+1)%L,0)]*val[(x,y,1)]
    cx=0; cy=0
    for y in range(L): cx|=1<<fid[(L-1,y,0)]
    for x in range(L): cy|=1<<fid[(x,L-1,1)]
    return N,idx,masks,psum,cx,cy
def mass(beta,L,sector='e0',k=2):
    N,idx,masks,psum,cx,cy=build(L)
    Dh=np.exp(0.5*beta*(psum-psum.max()))
    a,b=1.0,np.exp(-2*beta)
    def P(v):
        if sector=='e0': return 0.25*(v+v[idx^cx]+v[idx^cy]+v[idx^cx^cy])
        if sector=='ex': return 0.25*(v-v[idx^cx]+v[idx^cy]-v[idx^cx^cy])   # odd under x-holonomy flip: electric flux along x
    def T(v):
        v=P(np.asarray(v).ravel())*Dh
        for m in masks: v=a*v+b*v[idx^m]
        return P(v*Dh)
    op=LinearOperator((N,N),matvec=T,dtype=float)
    w=np.sort(eigsh(op,k=k,which='LA',tol=1e-12)[0])[::-1]
    return w
if __name__=="__main__":
    L=int(sys.argv[1])
    for beta in [float(b) for b in sys.argv[2].split(',')]:
        w=mass(beta,L); print(f"L={L} beta={beta}: m_e0 = {np.log(w[0]/w[1]):.5f}",flush=True)

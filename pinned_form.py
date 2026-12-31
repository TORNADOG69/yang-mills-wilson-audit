"""Pinned quadratic form at fixed coarse field (E48). Abelian, d dims, block side b, line kernel, tree gauge in each block.
Q(A) = 1/2 sum_p (dA)_p^2 + alpha/2 sum_lines (line sum)^2, on the block torus n^d by Bloch momenta.
'cut' drops the plaquettes that touch four blocks (the terms not used for coercivity in the proof).
Prints the smallest eigenvalue over momenta, and the decay of the inverse form from block to block (d = 2, 3, 4)."""
import itertools, numpy as np, sys
def build(d,b,alpha,drop):
    sites=list(itertools.product(range(b),repeat=d)); idx={}
    links=[(x,m) for x in sites for m in range(d)]
    tree=set()   # comb tree rooted at the corner 0: link (x,m) is in the tree if x_i=0 for i>m and stays in the block
    for x,m in links:
        if x[m]+1<b and all(x[i]==0 for i in range(m+1,d)): tree.add((x,m))
    assert len(tree)==b**d-1
    free=[l for l in links if l not in tree]; idx={l:i for i,l in enumerate(free)}
    rows=[]  # each row: list of (index, block shift, coef), weight
    def lk(x,m,s):
        sh=tuple(xi//b for xi in x); y=tuple(xi%b for xi in x)
        return [] if (y,m) in tree else [(idx[(y,m)],sh,s)]
    for x in sites:
        for m in range(d):
            for n in range(m+1,d):
                xm=list(x);xm[m]+=1;xn=list(x);xn[n]+=1
                if drop and x[m]==b-1 and x[n]==b-1: continue
                rows.append((lk(x,m,1)+lk(xm,n,1)+lk(xn,m,-1)+lk(x,n,-1),1.))
    for m in range(d):
        r=[]
        for t in range(b):
            y=[0]*d;y[m]=t;r+=lk(y,m,1)
        rows.append((r,alpha))
    return len(free),rows
def form(p,nf,rows):
    H=np.zeros((nf,nf),complex)
    for r,w in rows:
        v=np.zeros(nf,complex)
        for i,sh,c in r: v[i]+=c*np.exp(1j*np.dot(p,sh))
        H+=w*np.outer(v.conj(),v)
    return H
if __name__=="__main__":
    for d,b in((2,2),(3,2),(4,2),(4,3)):
        for drop in(False,True):
            nf,rows=build(d,b,1.,drop); n=8 if d<4 else (6 if b==2 else 4)
            ks=[2*np.pi*k/n for k in range(n)]; mn=9
            C={}
            for p in itertools.product(ks,repeat=d):
                H=form(np.array(p),nf,rows); w=np.linalg.eigvalsh(H); mn=min(mn,w[0])
                if d<4 and not drop:
                    Hi=np.linalg.inv(H)
                    for s in range(n//2+1): C[s]=C.get(s,0)+Hi*np.exp(1j*p[0]*s)/n**d
            dec=[float(np.linalg.norm(C[s],2)) for s in sorted(C)] if C else ''
            print(f"d={d} b={b} drop_corner={drop} free links/block={nf} smallest eigenvalue={mn:.4f}",[f'{x:.2e}' for x in dec])

# X41: frustration density of the ACTUAL coarse field (pivot map, blocking factor 2) in d=4 SU(2) Wilson: fraction of coarse plaquettes with 1/2 tr V_p < 0,
# and the coherent part: fraction of coarse plaquettes in clusters (sharing a coarse link or a cube) of frustrated plaquettes, size distribution.
import numpy as np, sys, time
src=open('/home/claude/lc/x40/x40_holes_d4.py').read(); src=src[:src.index("t0=time.time()")]
exec(src)
Lc=L//2
def coarse(U):
    V=np.zeros((d,)+(Lc,)*d+(4,))
    for mu in range(d):
        A=qmul(U[mu],sh(U[mu],mu,1))
        V[mu]=A[tuple(slice(0,L,2) for _ in range(d))]
    return V
def plaq_c(V):
    out={}
    for mu in range(d):
        for nu in range(mu+1,d):
            out[(mu,nu)]=qmul(qmul(qmul(V[mu],np.roll(V[nu],-1,mu)),np.roll(V[mu],-1,nu)*cj),V[nu]*cj)[...,0]
    return out
for s in range(150): sweep(U)
fr=[]; fr_pl=[]; clus=[]
for n in range(30):
    for s in range(10): sweep(U)
    Pc=plaq_c(coarse(U))
    vals=np.concatenate([v.ravel() for v in Pc.values()]); fr.append(np.mean(vals<0))
    # coarse sites touched by frustrated plaquettes, and cluster of frustrated 'sites' (union-find on the coarse lattice, 1-neighbourhood)
    site=np.zeros((Lc,)*d,bool)
    for (mu,nu),v in Pc.items():
        m=v<0
        for a in (0,1):
            for b in (0,1): site|=np.roll(np.roll(m,a,mu),b,nu)
    fr_pl.append(site.mean())
    # largest cluster fraction among frustrated sites (nearest-neighbour connectivity, periodic)
    lab=-np.ones(site.shape,int); idx=np.argwhere(site); k=0
    for i0 in map(tuple,idx):
        if lab[i0]>=0: continue
        stack=[i0]; lab[i0]=k; sz=0
        while stack:
            x=stack.pop(); sz+=1
            for m in range(d):
                for sgn in (1,-1):
                    y=list(x); y[m]=(y[m]+sgn)%Lc; y=tuple(y)
                    if site[y] and lab[y]<0: lab[y]=k; stack.append(y)
        clus.append(sz); k+=1
print(f"d=4 beta={beta} L={L}: frustrated coarse plaquettes (1/2 tr V_p < 0): {np.mean(fr):.3f} ± {np.std(fr)/np.sqrt(30):.3f}; coarse sites touched: {np.mean(fr_pl):.3f}; "
      f"largest cluster / coarse volume: {max(clus)/Lc**d:.3f}; mean cluster size {np.mean(clus):.1f}")

# X37 (d=3 part): large-field block density at blocking factor 2, beta3 = 3, vs the entropy threshold 1/(2d) = 1/6.
import numpy as np, sys
src=open('/home/claude/lc/x36/x36_fiber_ds.py').read()
src=src[:src.index("t0=time.time()")]
sys.argv=['x',sys.argv[1] if len(sys.argv)>1 else '3.0','7']
exec(src)
Q=np.zeros((NL,4)); Q[:,0]=1
allc=colour(list(range(NL)))
def plaqvals(Q): return np.array([np.sum(Q[P[p,0]]*qconj(plaq_staple(Q,p,P[p,0]))) for p in range(len(P))])
# block of each plaquette: the coarse cube containing its base site (cubes = fine sites with coords //2); a plaquette 'touches' cubes containing any of its 4 corner sites
corners=[]
for x in sites:
    for mu in range(d):
        for nu in range(mu+1,d):
            cs={tuple((c//2)%(L//2) for c in y) for y in [x,step(x,mu),step(x,nu),step(step(x,mu),nu)]}
            corners.append(cs)
nb=(L//2)**3
cubes=list(itertools.product(range(L//2),repeat=3)); cid={c:i for i,c in enumerate(cubes)}
for s in range(250): heatbath(Q,None,allc)
res={c:[] for c in [0.0,0.25,0.5]}; nnc={c:[] for c in res}
for n in range(40):
    for s in range(20): heatbath(Q,None,allc)
    pv=plaqvals(Q)
    for c in res:
        hole=np.zeros(nb,bool)
        for p in np.where(pv<c)[0]:
            for cc in corners[p]: hole[cid[cc]]=True
        res[c].append(hole.mean())
        # neighbour correlation: P(neighbour hole | hole)
        hh=[];
        for i,cc in enumerate(cubes):
            if hole[i]:
                for m in range(3):
                    nbc=list(cc); nbc[m]=(nbc[m]+1)%(L//2); hh.append(hole[cid[tuple(nbc)]])
        nnc[c].append(np.mean(hh) if hh else np.nan)
print(f"beta3={beta}, L={L}, 40 configs: <plaq>={pv.mean():.3f}, fraction of plaquettes with 1/2 tr < 0: {np.mean(pv<0):.4f}, < 0.25: {np.mean(pv<0.25):.4f}, < 0.5: {np.mean(pv<0.5):.4f}")
for c in res:
    print(f"  hole = cube touching a plaquette with 1/2 tr U_p < {c}: p = {np.mean(res[c]):.3f} ± {np.std(res[c])/np.sqrt(40):.3f}; P(neighbour hole | hole) = {np.nanmean(nnc[c]):.3f}; threshold 1/(2d) = {1/6:.3f}")

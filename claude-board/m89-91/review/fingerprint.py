# Are the SU(2) d=3 fully frustrated fiber minima from different restarts the same up to symmetry? Compare gauge-invariant fingerprints.
import numpy as np, su2grad as sg, multicell as mc
qmul,qconj=mc.qmul,mc.qconj
nl,P,pivot,free,ncp,incell=mc.setup(3,2)
fps=[]
for seed in range(5):
    E,Uf=sg.run(3,2,1,4000,100+seed)
    free_=np.array(free); piv=np.array(list(pivot.keys())); fst=np.array([pivot[p][0] for p in piv])
    vq=np.array([[np.cos(pivot[p][1]),0,0,0] for p in piv])
    U=np.zeros((nl,4)); U[free_]=Uf; U[piv]=qmul(qconj(U[fst]),vq)
    W=qmul(qmul(U[P[:,0]],U[P[:,1]]),qmul(qconj(U[P[:,2]]),qconj(U[P[:,3]])))
    # also pairwise relative-axis invariants at each base site
    base=P[:,0]//3; inv=[]
    for s in np.unique(base):
        vs=W[base==s,1:]; inv += list(np.round(np.abs(vs@vs.T)[np.triu_indices(len(vs),1)],4))
    fps.append((round(E,5), np.round(np.sort(W[:,0]),4), np.sort(inv)))
for e,t,i in fps: print(e, "trace spectrum hash", hash(tuple(t)), "pair-invariant hash", hash(tuple(i)), "distinct traces:", np.unique(t)[:8])

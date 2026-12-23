# M19: is the measure conditioned on coarse-line links (decimation block spins, frozen) closer to convex?
# Spectrum of beta*Hess S + Ric on the horizontal FLUCTUATION subspace (links off coarse lines, gauge at sites not touching them)
# vs the full horizontal spectrum. Reuses Lane B's b4_hess.py (heatbath, Hessian, gauge directions).
import sys, numpy as np
src=open('b4_hess.py').read().split("for s in range(150): heatbath()")[0]
exec(src)
idx=np.indices(shape)
onl=np.stack([np.all([(idx[nu]%2==0) for nu in range(D) if nu!=mu],axis=0) for mu in range(D)])  # coarse-line links
fluct_link=~onl.reshape(D,-1)                       # (mu, site)
rows=np.array([3*(mu*V+x)+a for mu in range(D) for x in range(V) for a in range(3) if fluct_link[mu,x]])
neven=(idx%2==0).sum(0).reshape(-1)
okg=np.where(neven<=2)[0]; cols=np.array([3*x+a for x in okg for a in range(3)])
for s in range(150): heatbath()
for c in range(NC):
    for s in range(20): heatbath()
    H=hessian(); G=gauge_dirs()
    def horiz_spec(Hs,Gs):
        u,sv,_=np.linalg.svd(Gs,full_matrices=True); r=(sv>1e-8*sv[0]).sum()
        B=u[:,r:]; return np.linalg.eigvalsh(B.T@Hs@B)+0.5
    full=horiz_spec(H,G)
    Hf=H[np.ix_(rows,rows)]; Gf=G[np.ix_(rows,cols)]
    cond=horiz_spec(Hf,Gf)
    print(f"beta={beta} L={L} conf {c}: FULL lmin={full.min():.3f} fracneg={(full<0).mean():.3f} | CONDITIONED lmin={cond.min():.3f} fracneg={(cond<0).mean():.3f} dim={cond.size}",flush=True)

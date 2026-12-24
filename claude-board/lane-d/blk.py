# Block fine-lattice time series in pairs of slices (2x in time), then correlators per coarse step.
import numpy as np, sys
exec(open('/home/claude/laned/mc/glan.py').read().split('for fn in sys.argv')[0])
for fn in sys.argv[1:]:
    for tag in ('G','R'):
        G=load(fn,tag); N,T=G.shape; Gb=G[:,0::2]+G[:,1::2]
        CG=corr_cfg(Gb); mg,eg=jack(CG,meff); c,ce=jack(CG,lambda c: c/c[0])
        print(f"{fn} {tag} blocked: Gamma(tau)/Gamma(0) "+" ".join(f"{a:.4f}({b:.4f})" for a,b in zip(c[:5],ce[:5])),"| m_eff "+" ".join(f"{a:.3f}({b:.3f})" for a,b in zip(mg[:4],eg[:4])))
    P=load(fn,'P').reshape(N,T,3); Pb=P[:,0::2,:]+P[:,1::2,:]
    CP=np.mean([corr_cfg(Pb[:,:,i]) for i in range(3)],axis=0); mp,ep=jack(CP,meff)
    print(f"{fn} torelon blocked m_eff "+" ".join(f"{a:.3f}({b:.3f})" for a,b in zip(mp[:4],ep[:4])))
for fn in []: pass

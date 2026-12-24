import numpy as np, sys, glob
for f in sorted(glob.glob(sys.argv[1] if len(sys.argv)>1 else "ds_b3.0_s*.npz")):
    D=np.load(f); U=D['U'].astype(float); LW=D['LW'].astype(float); NS,nx,_=U.shape; ny,nr=LW.shape[1:]
    if NS<2000: continue
    nb=20; bl=NS//nb
    base=U.mean(0); Ub=U[:nb*bl].reshape(nb,bl,nx,4); UB=Ub.sum(1)
    K=np.zeros((nx,ny)); KS=np.zeros((nx,ny)); essmin=[]
    for i in range(ny):
        for r in range(nr):
            lw=LW[:,i,r]; w=np.exp(lw-lw.max()); ess=w.sum()**2/(w**2).sum()
            if ess<300: continue
            essmin.append(ess)
            wb=w[:nb*bl].reshape(nb,bl); SW=np.einsum('bs,bsxc->bxc',wb,Ub); Wt=wb.sum(1)
            m=SW.sum(0)/Wt.sum(); dlt=m-base
            jm=(SW.sum(0)[None]-SW)/(Wt.sum()-Wt)[:,None,None]; jb=(UB.sum(0)[None]-UB)/((nb-1)*bl)
            jk=np.linalg.norm(jm-jb,axis=2); sig=np.sqrt((nb-1)/nb*((jk-jk.mean(0))**2).sum(0))
            a=np.linalg.norm(dlt,axis=1)
            lb=np.clip(a-3*sig,0,None)/2      # conservative lower bound on TV of link-x marginal
            better=lb>K[:,i]; K[better,i]=lb[better]; KS[better,i]=(a/2)[better]
    row=K.sum(1)
    print(f"{f}: NS={NS} |Λ|={nx} |∂Λ|={ny}  rotations kept with ESS>=300: min ESS {min(essmin):.0f}")
    print(f"   DS-type quantity  Σ_x Σ_y k_xy / |Λ|  >= {K.sum()/nx:.3f}   (point estimate without the 3σ cut: {KS.sum()/nx:.3f}); threshold 1")
    print(f"   row sums Σ_y k_xy: max {row.max():.3f}, median {np.median(row):.3f}, min {row.min():.3f}; nonzero pairs {np.count_nonzero(K)} of {nx*ny}")
    np.save(f.replace('.npz','_K.npy'),K)

import numpy as np, glob
for f in sorted(glob.glob("ds_b3.0_s*.npz")):
    D=np.load(f); U=D['U'].astype(float); LW=D['LW'].astype(float); NS,nx,_=U.shape; ny,nr=LW.shape[1:]
    h=NS//2; H=[slice(0,h),slice(h,2*h)]
    best=np.zeros((nx,ny)); bestsq=np.zeros((nx,ny))
    for i in range(ny):
        for r in range(nr):
            lw=LW[:,i,r]; w=np.exp(lw-lw.max())
            if w.sum()**2/(w**2).sum()<300: continue
            d=[]
            for s in H:
                ws=w[s]; d.append((ws[:,None,None]*U[s]).sum(0)/ws.sum()-U[s].mean(0))
            dd=(d[0]*d[1]).sum(1)            # unbiased for |Δ|^2 (up to reweighting bias)
            full=np.linalg.norm((w[:,None,None]*U).sum(0)/w.sum()-U.mean(0),axis=1)
            k=np.sqrt(np.clip(dd,0,None))/2
            upd=k>best[:,i]; best[upd,i]=k[upd]
    print(f"{f}: split-half estimate of Σ_xΣ_y k_xy/|Λ| = {best.sum()/nx:.3f}; median row sum {np.median(best.sum(1)):.3f}, max {best.sum(1).max():.3f}")

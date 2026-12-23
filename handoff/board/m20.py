# M20: where do the negative directions of beta*Hess S + Ric (horizontal) sit, in terms of plaquette roughness?
import sys, numpy as np
src=open('b4_hess.py').read().split("for s in range(150): heatbath()")[0]
exec(src)
def link_rough():
    r=np.zeros((D,)+shape)
    for mu in range(D):
        for nu in range(D):
            if nu==mu: continue
            a,b=(mu,nu) if mu<nu else (nu,mu)
            P=1-qmul(qmul(U[a],sh(U[b],a,1)),qmul(qc(sh(U[a],b,1)),qc(U[b])))[0]   # plaquette at x in plane (a,b)
            # link (x,mu) belongs to plaquettes (x,mu,nu) and (x-nu,mu,nu)
            r[mu]=np.maximum(r[mu],np.maximum(P,np.roll(P,1,axis=nu)))
    return r.reshape(-1)
for s in range(150): heatbath()
for c in range(NC):
    for s in range(20): heatbath()
    H=hessian(); G=gauge_dirs()
    u,sv,_=np.linalg.svd(G,full_matrices=True); r=(sv>1e-8*sv[0]).sum(); B=u[:,r:]
    w,Y=np.linalg.eigh(B.T@H@B); w=w+0.5; Vv=B@Y
    rough=link_rough()                                     # per link (mu,site) ordering = mu*V+site
    wl=(Vv.reshape(-1,3,Vv.shape[1])**2).sum(1)            # (links, modes)
    neg=w<0
    mr_neg=(wl[:,neg]*rough[:,None]).sum(0).mean(); mr_all=rough.mean()
    q90=np.quantile(rough,0.9); top=rough>q90
    frac_top_neg=wl[top][:,neg].sum(0).mean(); frac_top_pos=wl[top][:,~neg].sum(0).mean()
    deep=w< -0.5
    frac_top_deep=wl[top][:,deep].sum(0).mean() if deep.any() else np.nan
    print(f"beta={beta} conf {c}: link roughness mean {mr_all:.3f}, 90% quantile {q90:.3f} | neg modes: mean roughness {mr_neg:.3f}, weight on top-10% rough links {frac_top_neg:.3f} (deep<-0.5: {frac_top_deep:.3f}, n={deep.sum()}) | pos modes {frac_top_pos:.3f}",flush=True)

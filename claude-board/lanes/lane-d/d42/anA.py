import numpy as np,sys,glob,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from rd import loadb, depth
R='lane-d/d42-raw'
def summ(fn,n):
    pc,jc,C,E,mF,vF,nb=loadb(fn)
    r=depth(pc,n); M=np.sqrt((C**2).sum(2)); N0=np.sqrt((E**2).sum(2))   # |grad| per (p,j), and its noise scale
    Mc=np.sqrt(np.maximum(0,M**2-N0**2))
    out=[]
    for rr in sorted(set(r)):
        k=r==rr
        col=M[k].sum(1); col0=N0[k].sum(1); colc=Mc[k].sum(1)
        out.append(dict(r=rr,nf=k.sum(),plaq=mF[k].mean(),max1=M[k].max(),noise1=N0[k].mean(),col=col.max(),col0=col0.mean(),colc=colc.max()))
    return out,nb
if __name__=='__main__':
    pat=sys.argv[1] if len(sys.argv)>1 else 'A_'
    for fn in sorted(glob.glob(R+'/'+pat+'*.bin')):
        if not os.path.exists(fn+'.done'): continue
        n=int(os.path.basename(fn).split('_')[1][1:]); bc=os.path.basename(fn).split('_',2)[2][:-4]
        out,nb=summ(fn,n)
        for o in out: print(f"n{n} {bc:14s} r={o['r']:.1f} nf={o['nf']:3d} <P>={o['plaq']:.4f} max1={o['max1']:.4f} (noise {o['noise1']:.4f}) col={o['col']:.4f} col_noise={o['col0']:.4f} col_corr={o['colc']:.4f}")

def profile(fn,n,dbin=0.5):
    """distance-binned RMS influence |grad_j E[Re U_p]| (unbiased: mean of |C|^2 - noise^2 over pairs, sqrt), and an
    estimated column sum for each face from the binned profile"""
    pc,jc,C,E,mF,vF,nbat=loadb(fn)
    from rd import loadb as _l
    M2=(C**2).sum(2); N2=(E**2).sum(2)
    dist=np.sqrt((((pc[:,None,:]-jc[None,:,:])/2.0)**2).sum(2))
    b=np.floor(dist/dbin+1e-9).astype(int)
    prof={}
    for k in sorted(set(b.ravel())):
        m=b==k; v=(M2[m]-N2[m]); prof[k*dbin]=(np.sign(v.mean())*np.sqrt(abs(v.mean())), v.std()/np.sqrt(m.sum()), m.sum())
    return prof,pc,jc,dist

import numpy as np,sys,glob,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from rd import loadb
R='lane-d/d42-raw'
def lines(fn,dbin=1.0):
    pc,jc,C,E,mF,vF,nbat=loadb(fn)
    nl=len(pc)//4; lc=pc[::4]
    C=C.reshape(nl,4,C.shape[1],3); E=E.reshape(nl,4,E.shape[1],3)
    M2re=(C[:,0]**2).sum(-1)-(E[:,0]**2).sum(-1); M2im=(C[:,1:]**2).sum((1,3))-(E[:,1:]**2).sum((1,3))
    ax=(lc==-1)
    dist=np.sqrt(np.where(ax[:,None,:],0,((jc[None,:,:]-lc[:,None,:])/2.0)**2).sum(2))
    b=np.floor(dist/dbin+1e-9).astype(int); out={}
    for k in sorted(set(b.ravel())):
        m=b==k
        f=lambda v: (np.sign(v.mean())*np.sqrt(abs(v.mean())), np.sqrt(abs(v.mean())+v.std()/np.sqrt(m.sum()))-np.sqrt(abs(v.mean())), m.sum())
        out[k*dbin]=(f(M2re[m]),f(M2im[m]))
    return out,mF.reshape(nl,4),lc
if __name__=='__main__':
    for fn in sorted(glob.glob(R+'/B_*.bin')):
        if not os.path.exists(fn+'.done'): continue
        out,m,lc=lines(fn)
        print(os.path.basename(fn), "mean|E line| re %.3f, |im| %.4f"%(np.abs(m[:,0]).mean(), np.abs(m[:,1:]).mean()))
        for d,(re,im) in out.items():
            if re[2]>30: print("   dist %.0f pairs %5d  rms grad Re %.5f (+%.5f)  Im %.5f (+%.5f)"%(d,re[2],re[0],re[1],im[0],im[1]))

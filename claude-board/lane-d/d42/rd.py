import numpy as np
def load(fn):
    f=open(fn,'rb'); h1=f.readline().split(); h2=f.readline().split()
    nf=int(h1[1]); nb=int(h2[1])
    pc=np.array([list(map(int,t.split(b','))) for t in h1[2:]]) if nf else np.zeros((0,1),int)
    jc=np.array([list(map(int,t.split(b','))) for t in h2[2:]])
    dat=np.frombuffer(f.read(),dtype=np.float64)
    k=nf+3*nb; dat=dat[:len(dat)//k*k].reshape(-1,k)
    return pc,jc,dat[:,:nf],dat[:,nf:].reshape(len(dat),nb,3)
def depth(pc,n):  # face depth from the surface layer (0 = surface face), doubled coords
    return ((np.minimum(pc,2*n+2-pc)-2)/2).min(1)
def resp(F,D,nbatch=20):
    # dE[F_p]/d eps_{j,a} = Cov(F_p, D_{j,a}); batch errors
    N=len(F); Fc=F-F.mean(0); Dc=D-D.mean(0)
    C=np.einsum('sp,sja->pja',Fc,Dc)/N
    b=N//nbatch; Cb=np.array([np.einsum('sp,sja->pja',Fc[i*b:(i+1)*b],Dc[i*b:(i+1)*b])/b for i in range(nbatch)])
    E=Cb.std(0)/np.sqrt(nbatch)
    # null: D shifted by half the run (independent), same estimator
    Ds=np.roll(Dc,N//2,axis=0); C0=np.einsum('sp,sja->pja',Fc,Ds)/N
    return C,E,C0

def loadb(fn):
    f=open(fn,'rb'); h1=f.readline().split(); h2=f.readline().split(); h3=f.readline().split()
    ns=int(h1[1]); nb=int(h2[1]); nbat=int(h3[1]); per=int(h3[2]); K=3*nb
    pc=np.array([list(map(int,t.split(b','))) for t in h1[2:]]); jc=np.array([list(map(int,t.split(b','))) for t in h2[2:]])
    raw=np.frombuffer(f.read(),dtype=np.float64); sz=2*ns+K+ns*K; nb_done=len(raw)//sz
    Cb=[];mF=[];vF=[]
    for b in range(nb_done):
        x=raw[b*sz:(b+1)*sz]; sF=x[:ns]; sFF=x[ns:2*ns]; sD=x[2*ns:2*ns+K]; sFD=x[2*ns+K:].reshape(ns,K)
        Cb.append(sFD/per-np.outer(sF/per,sD/per)); mF.append(sF/per); vF.append(sFF/per-(sF/per)**2)
    Cb=np.array(Cb).reshape(nb_done,ns,nb,3)
    C=Cb.mean(0); E=Cb.std(0,ddof=1)/np.sqrt(nb_done)
    return pc,jc,C,E,np.array(mF).mean(0),np.array(vF).mean(0),nb_done

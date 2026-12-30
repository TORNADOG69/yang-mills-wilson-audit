from chk import *
import sys
fn,D,L,t=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); beta=float(sys.argv[5])
G,T,B,e=read(fn,D,L); g4=Lat(D,L); l3=Lat(D-1,L); N3=L**(D-1)
Gs=[np.concatenate([G[(x+s*N3)*D:(x+s*N3)*D+D-1] for x in range(N3)]) for s in range(L)]
gr=grad(g4,G); f=[];sm=[];hm=[];sfull=[];hf=[];hfull=[]
H4=hess(g4,G) if L==4 else None
for s in range(L):
    F=flow(l3,Gs[s],t); H=hess(l3,T[s]); w,v=lowT(H,Dmat(l3,T[s]))
    b=B[s].reshape(-1); H0=hess(l3,Gs[s]); 
    print("slice",s,"flow diff",abs(F-T[s]).max(),"code",e[s],"dense",w[:3],"overlap",abs(v@b),"rayleigh",b@H@b)
    idx=np.concatenate([np.arange(3) + 3*((x+s*N3)*D+m) for x in range(N3) for m in range(D-1)])
    p=(s-1)%L; bh=B[p].reshape(-1,3).copy()
    for x in range(N3):
        V=G[(x+p*N3)*D+D-1]
        for m in range(D-1):
            q=np.concatenate([[0],bh[x*(D-1)+m]]); bh[x*(D-1)+m]=qm(qm(qc(V),q),V)[1:]
    bh=bh.reshape(-1); gg=gr.reshape(-1)[idx]
    sm.append(b@H0@b);hm.append(bh@H0@bh);f.append(beta*(gg@b)**2);hf.append(beta*(gg@bh)**2)
    if H4 is not None: h=H4[np.ix_(idx,idx)]; sfull.append(b@h@b);hfull.append(bh@h@bh)
m=np.mean; print("sel mag",m(sm),"full",m(sfull) if sfull else None,"bf2",m(f),"| held mag",m(hm),"full",m(hfull) if hfull else None,"bf2",m(hf))

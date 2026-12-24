# Independent dense re-check (no block code): explicit matrices, scipy expm, plain traces.
import numpy as np
from scipy.linalg import expm, block_diag
from core import evaluate
b,s,r=1.0,1.0,1.0
def dense(H,X,P):
    Pt=lambda t: expm(-t*H)
    D=Pt(b)@X-X@Pt(b); Ds=D.conj().T
    l=P-s-2*b; lp,sp=l-b,s+b; delta=lp-P/2
    Z=np.trace(Pt(P)).real
    F=np.trace(Pt(l)@D@Pt(s)@Ds).real; Num=np.trace(Pt(lp)@D@Pt(sp)@Ds).real
    A=D@Pt(sp)@Ds; C=np.trace(Pt(2*delta-r)@A@Pt(r)@A).real
    return dict(ratio=Num/F,Freg=F/Z,Creg=C/Z)
sx=np.array([[0,1.0],[1.0,0]])
# S1 with N=300 explicit copies
N=300; H=np.diag(np.concatenate([[0,1.0],np.tile([1.0,1.3],N)])); X=block_diag(sx,*([sx]*N))
for P in [12,24]:
    d=dense(H,X,P); o=evaluate([(1,np.array([0,1.0]),sx),(N,np.array([1.0,1.3]),sx)],b,s,P,r)
    print('S1 N=%d P=%d dense'%(N,P),{k:round(v,6) for k,v in d.items()},' block ratio %.6f'%o['ratio'])
# F2
for P in [24,48]:
    lam=np.exp(P/2); H=np.diag([0,1.0,1.0,1.1]); X=np.zeros((4,4)); X[0,1]=X[1,0]=1; X[2,3]=X[3,2]=lam
    print('F2 P=%d dense'%P,dense(H,X,P))
# G
for P in [24,48]:
    H=np.diag([0,1.0,1.1]); X=np.zeros((3,3)); X[0,1]=X[1,0]=np.exp(-P/4); X[1,2]=X[2,1]=np.exp(P/4)
    print('G P=%d dense'%P,dense(H,X,P))
# S1 analytic limit: K-sector ground-state ratio

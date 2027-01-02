import numpy as np,sys
from scipy.linalg import eigh
f=open(sys.argv[1],'rb'); nb,nl=np.fromfile(f,np.int32,2); K=np.fromfile(f,float,nb*nb).reshape(nb,nb); c=np.fromfile(f,float,nl*nl).reshape(nl,nl)
A,Bm,D=c[:nb,:nb],c[:nb,nb:],c[nb:,nb:]
S=A-Bm@np.linalg.pinv(D,hermitian=True,rcond=1e-10)@Bm.T; S=(S+S.T)/2;K=(K+K.T)/2
w,v=np.linalg.eigh(S); g=w>1e-8*w.max(); P=v[:,g]/np.sqrt(w[g]); r=np.linalg.eigvalsh(P.T@K@P)
print(sys.argv[1],'nb',nb,'rank',g.sum(),'ratio min %.4f max %.5f top5'%(r[0],r[-1]),np.round(r[-5:],4),'K on gauge modes max',abs(v[:,~g].T@K@v[:,~g]).max())

# blocking analysis of the per-batch covariances and plaquette means of a many-batch rerun of bx.c
import numpy as np,sys
fn=sys.argv[1]; f=open(fn,'rb'); h1=f.readline().split(); h2=f.readline().split(); h3=f.readline().split(); off=f.tell()
ns=int(h1[1]); nb=int(h2[1]); nbat=int(h3[1]); per=int(h3[2]); K=3*nb; sz=2*ns+K+ns*K
raw=np.memmap(fn,dtype=np.float64,mode='r',offset=off); B=len(raw)//sz
rng=np.random.default_rng(1); fs=rng.choice(ns,24,replace=False)
mF=np.empty((B,ns)); C=np.empty((B,len(fs),K))
for b in range(B):
    x=np.asarray(raw[b*sz:(b+1)*sz]); sF=x[:ns]/per; sD=x[2*ns:2*ns+K]/per; sFD=x[2*ns+K:].reshape(ns,K)/per
    mF[b]=sF; C[b]=sFD[fs]-np.outer(sF[fs],sD)
print(f'batches {B} x {per} sweeps-of-3, faces {ns}, boundary links {nb}')
def err(X,g):
    m=len(X)//g; Y=X[:m*g].reshape(m,g,*X.shape[1:]).mean(1); return Y.std(0,ddof=1)/np.sqrt(m)
for g in (1,2,5,10,30,60):
    rp=(err(mF,g)/err(mF,1)).mean(); rc=np.median(err(C,g)/err(C,1))
    print(f'block {g*per:6d} sweeps: err ratio vs 200-sweep batches: plaquette means {rp:.3f}  covariances (median) {rc:.3f}')
# tau_int of plaquette means from blocking plateau: tau = (ratio^2) * per/2 roughly in sweeps
r=(err(mF,30)/err(mF,1)).mean(); print('implied 2*tau_int(plaq) ~ %.1f sweeps-of-3 (ratio^2 x 1 batch-of-200 is ~ independent)'%((r**2-1)*per))
# ten-batch error vs 300-batch error on the full-length estimate
e10=err(C,B//10); e300=err(C,1); print('10-batch error / 300-batch error on covariances: median %.3f, 5-95%% %.3f-%.3f'%(np.median(e10/e300),*np.percentile(e10/e300,[5,95])))

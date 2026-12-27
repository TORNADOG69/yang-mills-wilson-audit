# independent recompute from raw (own loader; does not import rd.py)
import numpy as np,sys
R='lane-d/d42-raw'
def load(fn):
    f=open(fn,'rb'); h1=f.readline().split(); h2=f.readline().split(); h3=f.readline().split()
    ns=int(h1[1]); nb=int(h2[1]); per=int(h3[2]); K=3*nb
    pc=np.array([list(map(int,t.split(b','))) for t in h1[2:]]); jc=np.array([list(map(int,t.split(b','))) for t in h2[2:]])
    raw=np.frombuffer(f.read(),dtype=np.float64); sz=2*ns+K+ns*K; B=len(raw)//sz
    Cb=np.empty((B,ns,nb,3)); mF=np.empty((B,ns))
    for b in range(B):
        x=raw[b*sz:(b+1)*sz]; sF=x[:ns]/per; sD=x[2*ns:2*ns+K]/per; sFD=x[2*ns+K:].reshape(ns,K)/per
        Cb[b]=(sFD-np.outer(sF,sD)).reshape(ns,nb,3); mF[b]=sF
    return pc,jc,Cb,mF,per
def stats(Cb):
    B=len(Cb); C=Cb.mean(0); E2=Cb.var(0,ddof=1)/B; return C,E2
mode=sys.argv[1]
if mode=='max':
    n,bc=sys.argv[2],sys.argv[3]; pc,jc,Cb,mF,per=load(f'{R}/A_n{n}_{bc}.bin'); C,E2=stats(Cb)
    M=np.sqrt((C**2).sum(2)); N=np.sqrt(E2.sum(2)); i=np.unravel_index(M.argmax(),M.shape)
    print(f'n{n} {bc}: batches {len(Cb)} per {per}; max|grad| {M.max():.4f} noise {N[i]:.4f} at face {pc[i[0]]} link {jc[i[1]]}; median noise {np.median(N):.5f}')
    # split-half check of the max entry
    h1=Cb[:5].mean(0); h2=Cb[5:].mean(0); print('  halves at argmax:',np.round(h1[i[0],i[1]],4),np.round(h2[i[0],i[1]],4))
if mode=='prof':
    n,bc=sys.argv[2],sys.argv[3]; pc,jc,Cb,mF,per=load(f'{R}/A_n{n}_{bc}.bin'); C,E2=stats(Cb); B=len(Cb)
    M2=(C**2).sum(2); N2=E2.sum(2)
    dist=np.sqrt((((pc[:,None,:]-jc[None,:,:])/2.0)**2).sum(2)); DB=float(sys.argv[4]) if len(sys.argv)>4 else 0.5; b=np.floor(dist/DB+1e-9).astype(int)
    # cross-half estimator: <C_h1 . C_h2> is unbiased for |true|^2 with no subtraction (independent halves)
    h1=Cb[:5].mean(0); h2=Cb[5:].mean(0); X=(h1*h2).sum(2)
    # batch-jackknife error for the bin mean of (M2-N2): accounts for correlations between pairs
    for k in sorted(set(b.ravel())):
        m=b==k; v=(M2-N2)[m].mean()
        jk=[]
        for d in range(B):
            Cd=np.delete(Cb,d,0); Cm=Cd.mean(0); E2d=Cd.var(0,ddof=1)/(B-1); jk.append((((Cm**2).sum(2)-E2d.sum(2))[m]).mean())
        jk=np.array(jk); jerr=np.sqrt((B-1)/B*((jk-jk.mean())**2).sum())
        xv=X[m].mean()
        print(f'  d=[{k*DB:.1f},{k*DB+DB:.1f}) pairs {m.sum():6d} mean(M2-N2) {v:+.3e} +- {jerr:.1e} (naive {(M2-N2)[m].std()/np.sqrt(m.sum()):.1e}) -> rms {np.sign(v)*np.sqrt(abs(v)):.5f} | cross-half {xv:+.3e}  noise rms/pair {np.sqrt(N2[m].mean()):.5f}')
if mode=='row':
    # honest LOWER bound on c_B(y): F = (1/6) sum_p s_p Re U_p is 1-Lipschitz in sum-of-chordal metric (each link in <=6 plaquettes);
    # signs and direction a chosen on batches 0-4, evaluated on batches 5-9 (no selection bias)
    n,bc=sys.argv[2],sys.argv[3]; pc,jc,Cb,mF,per=load(f'{R}/A_n{n}_{bc}.bin')
    h1=Cb[:5].mean(0); h2=Cb[5:].mean(0); e2=Cb[5:].std(0,ddof=1)/np.sqrt(5)
    best=(0,None)
    for j in range(Cb.shape[2]):
        for a in range(3):
            s=np.sign(h1[:,j,a]); val=(s*h2[:,j,a]).sum()/6; err=np.sqrt(((e2[:,j,a])**2).sum())/6  # err ignores pair correlation
            if val>best[0]: best=(val,(j,a,err))
    j,a,err=best[1]; print(f'n{n} {bc}: best held-out row LB (1/6) sum_p s_p dE[P_p] = {best[0]:.4f} (+-~{err:.4f}) at link {jc[j]} a={a}; faces {Cb.shape[1]} (note: max over links of held-out values is itself mildly biased)')

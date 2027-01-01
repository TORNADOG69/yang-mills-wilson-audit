# usage: final.py pre start_zero groups  : merges runs of equal beta; WHAM by Newton-free iteration with acceleration; zeros from all data and from independent halves of the runs
import sys, glob, re, numpy as np
from scipy.special import logsumexp
pre=sys.argv[1]; z0=complex(sys.argv[2]); base='/tmp/h'; lo,hi=map(float,sys.argv[3].split(','))
def load(tw):
    R=[]
    for f in sorted(glob.glob(f'{base}/{pre}_{tw}_*.bin')):
        b=float(re.search(r'_([\d.]+)\.bin',f).group(1)); b=np.floor(b*100+1e-6)/100 if pre!='u1_36' else b
        if lo-1e-9<=b<=hi+1e-9:
            a=np.fromfile(f); NP,bw,nB,nb=a[:4]; R.append((b,a[4:].reshape(int(nb),int(nB))))
    return -NP+bw*(np.arange(int(nB))+.5),R
def wham(E,L):   # L: list of (b,h)
    d={}
    for b,h in L: d[b]=d.get(b,0)+h
    bs=np.array(sorted(d)); H=np.array([d[b] for b in bs]); k=H.sum(0)>0; e=E[k]; n=H.sum(0)[k]; N=H.sum(1)
    # convex problem, Newton in f
    f=np.zeros(len(bs)); 
    m=[(d[b][k]*e).sum()/d[b].sum() for b in bs]; f=np.concatenate([[0],np.cumsum(np.diff(bs)*(np.array(m)[1:]+np.array(m)[:-1])/2)])
    A=bs[:,None]*e[None,:]
    for it in range(200):
        lw=np.log(N)[:,None]-f[:,None]+A; D=logsumexp(lw,axis=0); P=np.exp(lw-D)      # P_i(E)
        g=N-P@n; Hs=-(np.diag(P@n)-(P*n)@P.T)                                     # d(g)/df = P n - P n P^T
        J=np.diag(P@n)-(P*n)@P.T; step=np.zeros(len(f)); step[1:]=np.linalg.solve(J[1:,1:],-g[1:]); s=min(1,1/np.abs(step).max()); f+=s*step
        if np.abs(step).max()<1e-10: break
    return e,np.log(n)-D
def zero(d,z):
    e,lg=d; x0=z.real; w=lg+x0*e; w-=w.max(); m=(np.exp(w)*e).sum()/np.exp(w).sum()
    for _ in range(80):
        p=np.exp(w+(z-x0)*(e-m)); s=p.sum()/(p*(e-m)).sum(); s*=min(1,.01/abs(s)); z-=s
        if abs(s)<1e-11: return z
    return complex('nan')
def val(d,z):
    e,lg=d; w=lg+z.real*e; l=logsumexp(w); p=np.exp(w-l); m=p@e; return (p*np.exp(1j*z.imag*(e-m))).sum(),l,m,p@e**2-m*m
if __name__=='__main__':
    for tw in (0,1):
        E,R=load(tw); nb=R[0][1].shape[0]; full=wham(E,[(b,h.sum(0)) for b,h in R]); N=sum(h.sum() for _,h in R)
        z=zero(full,z0); J=np.array([zero(wham(E,[(b,h.sum(0)-h[k]) for b,h in R]),z) for k in range(nb)]); K=nb
        er=lambda v:np.sqrt((K-1)/K*((v-v.mean())**2).sum())
        v=val(full,complex(z.real,z.imag)); sl=None
        print('Ztw' if tw else 'Z  ','configs %.2g runs %d'%(N,len(R)),' zero %.4f%+.4fi'%(z.real,z.imag),'err %.4f %.4f'%(er(J.real),er(J.imag)),' Var %.0f'%v[3],' noise level %.1e'%(1/np.sqrt(N)))
        # independent halves: runs split alternately within each beta, otherwise blocks split
        for name,sel in (('blocks 0-9',slice(0,10)),('blocks 10-19',slice(10,20))):
            zz=zero(wham(E,[(b,h[sel].sum(0)) for b,h in R]),z0); print('     half',name,'%.4f%+.4fi'%(zz.real,zz.imag))
        for y in (.15,.17,.18,.19,.2,.21,.22):
            c=val(full,complex(z0.real,y)); JJ=np.array([ (lambda q:q[0]*np.exp(1j*y*(q[2]-c[2])))(val(wham(E,[(b,h.sum(0)-h[k]) for b,h in R]),complex(z0.real,y))) for k in range(0,nb,2)]); print('     x=%.3f y=%.2f |Z/Z(x)|=%.2e err %.0e  gauss %.1e'%(z0.real,y,abs(c[0]),1.41*np.sqrt(.9*(np.abs(JJ-JJ.mean())**2).sum()),np.exp(-y*y*c[3]/2)))

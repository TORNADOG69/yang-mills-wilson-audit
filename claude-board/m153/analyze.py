# M153 analysis of box4d.c output. Per file: plaquette profile by depth, linear-response DS lower bound k_T at the face-centre
# shell link, and responses of near-y plaquette sums by depth. Errors = std over bins / sqrt(nbins) (bins are 1e4-2e4 sweeps,
# far longer than autocorrelation at beta=1).
import sys, glob, os, re, numpy as np
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out')
def load(fn):
    h=open(fn).readline().split(); L=int(h[2]); free=int(h[10]); coup=int(h[12]); A=np.loadtxt(fn)
    if A.ndim==1: A=A[None]
    return L,free,coup,A
def ana(fn):
    L,free,coup,A=load(fn); md=L//2; nb=len(A); k=0
    prof=A[:,k:k+md+1]; k+=md+1; pn=A[:,k:k+md+1]; k+=md+1; T=A[:,k:k+4]; k+=4; D=A[:,k:k+3]; k+=3
    TD=A[:,k:k+12].reshape(nb,4,3); k+=12; fD=A[:,k:k+3*(md+1)].reshape(nb,md+1,3); k+=3*(md+1); Tp0=A[:,k]
    cov=TD-T[:,:,None]*D[:,None,:]           # per-bin Cov(T_i, D_a) = dE[T_i]/d eps_a
    resp=np.linalg.norm(cov,axis=1)          # nb x 3 : |dE[T]/d eps_a|
    kT=resp.mean(1)                          # isotropic average over a (per bin)
    kTmax=resp.max(1)
    covf=fD-pn[:,:,None]*D[:,None,:]         # Cov(f_d, D_a)
    rf=np.abs(covf).max(2)
    m=lambda x:(x.mean(0),x.std(0,ddof=1)/np.sqrt(nb))
    return dict(L=L,free=free,coup=coup,nb=nb,prof=m(prof),kT=m(kT),kTmax=m(kTmax),rf=m(rf),Tp0=m(Tp0),Tnorm=m(np.linalg.norm(T,axis=1)))
def tag(fn): return os.path.basename(fn)[:-4]
if __name__=='__main__':
    res={tag(f):ana(f) for f in sorted(glob.glob(O+'/L*.txt')) if os.path.getsize(f)>0}
    for L in (3,5,7):
        keys=[k for k in res if k.startswith('L%d_'%L)]
        if not keys: continue
        r0=res[keys[0]]; print('\n== L=%d (interior %d^4): free links %d, coupled shell links %d, ratio %.3f'%(L,L-1,r0['free'],r0['coup'],r0['coup']/r0['free']))
        print('%-26s %s | %-18s %-18s | DS-lower=(coup/free)*kT | near-y plaquette response by depth'%('bc','profile P_d (d=0..)','kT (avg a)','<1/2tr U_y>'))
        for k in keys:
            r=res[k]; P,Pe=r['prof']; kt,kte=r['kT']; ff,ffe=r['rf']; t,te=r['Tp0']
            print('%-26s %s | %.4f(%2.0f) | %.4f(%2.0f) | %.3f | %s'%(k[3:],' '.join('%.5f(%2.0f)'%(a,1e5*b) for a,b in zip(P,Pe)),kt,1e4*kte,t,1e4*te,r['coup']/r['free']*kt,' '.join('%.4f(%3.0f)'%(a,1e4*b) for a,b in zip(ff,ffe))))
        # profile differences vs cold
        c=[k for k in keys if '_cold_' in k]
        if c:
            P0,E0=res[c[0]]['prof']; print('  profile differences P_d(bc)-P_d(cold), units 1e-4 (error):')
            for k in keys:
                P,E=res[k]['prof']; print('   %-24s %s'%(k[3:],'  '.join('%+8.1f(%4.1f)'%(1e4*(a-b),1e4*np.hypot(e,f)) for a,b,e,f in zip(P,P0,E,E0))))

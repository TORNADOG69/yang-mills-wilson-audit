# Solvable toy for the shift-averaged bound: one particle on a ring, h = sqrt(M^-1/2 K M^-1/2), T = e^-h,
# 2n unit links and 2 layers of thickness th; g = extra factor of the "action density" in the layers (impedance).
import numpy as np
def gen(n,th,g):
    sp=([1.]*n+[th])*2; im=([1.]*n+[1+g])*2; N=len(sp); K=np.zeros((N,N)); M=np.zeros(N)
    for j,(a,c) in enumerate(zip(sp,im)):
        k=(j+1)%N; K[j,j]+=c/a;K[k,k]+=c/a;K[j,k]-=c/a;K[k,j]-=c/a;M[j]+=c*a/2;M[k]+=c*a/2
    A=K/np.sqrt(np.outer(M,M)); l,v=np.linalg.eigh(A); l[0]=0; w=np.sqrt(np.maximum(l,0)); return w,v,M
def P(A):                                   # average over all shifts of the ring (HS projection on circulants)
    N=len(A); i=np.arange(N); c=np.array([A[i,(i+k)%N].mean() for k in range(N)]); return c[(i[None,:]-i[:,None])%N]
def run(n,th,g0):
    g=lambda t:g0*t*(1-t); s=n+th; ka=1/s; d=1e-5
    f=lambda t,x:(lambda w,v,M:(v*np.exp(-t*w))@v.T)(*gen(n,x,g(x)))
    w,v,M=gen(n,th,g(th)); ta=s/2
    # C_tau = d/dth of e^{-tau h} symmetrised exactly at time s/2: T^{(ta-1)/2} T' T^{(ta-1)/2} - kappa h e^{-ta h}
    Tp=(f(1,th+d)-f(1,th-d))/(2*d); H=f((ta-1)/2,th); C=H@Tp@H-ka*(v*(w*np.exp(-ta*w)))@v.T
    R=f(s-ta,th); n2=np.linalg.norm
    tr=2*s*np.trace(R@C); QC=C-P(C); QR=R-P(R)
    return dict(tr=n**2*tr/1, old=n*2*s*n2(R)*n2(C)*1, PC=n**3*n2(P(C)), QC=n**2*n2(QC), QR=n*n2(QR), new=n**2*2*s*(n2(P(R))*n2(P(C))+n2(QR)*n2(QC)))
for g0 in (0.,1.2):
    print('g0',g0,'  n  th | n^2 trace | n x old bound | n^3|PC| n^2|QC| n|QR| | n^2 x new bound')
    for th in (.3,.7,1.):
        for n in (8,16,32,64):
            r=run(n,th,g0); print('%4d %.1f | %8.4f | %7.3f | %7.3f %7.3f %7.3f | %8.3f'%(n,th,r['tr'],r['old'],r['PC'],r['QC'],r['QR'],r['new']))

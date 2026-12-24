import numpy as np, itertools
m=1.0; sig=0.5; b,s,r=1.0,1.0,1.0
def modes(P,Lam):
    nmax=int(np.floor(P*Lam/(2*np.pi)))
    n=np.arange(-nmax,nmax+1)*2*np.pi/P
    kx,ky,kz=np.meshgrid(n,n,n,indexing='ij',sparse=True)
    k2=kx**2+ky**2+kz**2
    w=np.sqrt(m*m+k2).ravel(); k2=k2.ravel()
    keep=k2<=Lam**2
    w=w[keep]; c2=np.exp(-k2[keep]*sig**2)/(2*w*P**3)
    return w,c2
def Gfun(w,c2,P):
    den=-np.expm1(-P*w)
    def G(t):
        t=np.mod(t,P)
        return float(np.sum(c2*(np.exp(-t*w)+np.exp(-(P-t)*w))/den))
    return G
def quantities(P,Lam):
    w,c2=modes(P,Lam); G=Gfun(w,c2,P)
    nu=np.expm1(-np.sum(np.log1p(-np.exp(-P*w))))
    W=G
    Freg=W(s)-2*W(s+b)+W(s+2*b)
    Num=W(s+b)-2*W(s+2*b)+W(s+3*b)
    sp=s+b; l=P-s-2*b; lp=l-b; delta=lp-P/2
    Dterms=[(b,0,1),(0,b,-1)]; Dsterms=[(0,b,1),(b,0,-1)]
    C=0.0
    for (u1,v1,c1),(up1,vp1,cp1),(u2,v2,c2_),(up2,vp2,cp2) in itertools.product(Dterms,Dsterms,Dterms,Dsterms):
        g1=v1+sp+up1; g2=v2+sp+up2
        t=[0,g1,g1+vp1+r+u2]; t.append(t[2]+g2)
        val=W(t[1]-t[0])*W(t[3]-t[2])+W(t[2]-t[0])*W(t[3]-t[1])+W(t[3]-t[0])*W(t[2]-t[1])
        C+=c1*cp1*c2_*cp2*val
    return dict(nu=nu,Freg=Freg,ratio=Num/Freg,Creg=C,bound=np.exp(-b*m)+np.sqrt(C*nu)/Freg, nmodes=len(w))
print('mesh (cutoff Lambda) convergence at fixed P, then P growth; spatial volume P^3')
for P in [10,16,24,32]:
    for Lam in [4,8,11]:
        q=quantities(P,Lam)
        print(' P=%d Lam=%d modes=%d nu=%.3g Freg=%.6g Creg=%.6g ratio=%.6f bound=%.5f'%(P,Lam,q['nmodes'],q['nu'],q['Freg'],q['Creg'],q['ratio'],q['bound']))
print('e^-bm=%.6f'%np.exp(-b*m))
from scipy.integrate import quad
def Ginf(t):
    f=lambda k: k*k*np.exp(-k*k*sig**2)/(2*np.sqrt(m*m+k*k))*np.exp(-t*np.sqrt(m*m+k*k))/(2*np.pi**2)
    return quad(f,0,40,limit=200)[0]
sp=s+b
Dterms=[(b,0,1),(0,b,-1)]; Dsterms=[(0,b,1),(b,0,-1)]
C=0.0
for (u1,v1,c1),(up1,vp1,cp1),(u2,v2,c2_),(up2,vp2,cp2) in itertools.product(Dterms,Dsterms,Dterms,Dsterms):
    g1=v1+sp+up1; g2=v2+sp+up2
    t=[0,g1,g1+vp1+r+u2]; t.append(t[2]+g2)
    W=Ginf
    C+=c1*cp1*c2_*cp2*(W(t[1]-t[0])*W(t[3]-t[2])+W(t[2]-t[0])*W(t[3]-t[1])+W(t[3]-t[0])*W(t[2]-t[1]))
F=Ginf(s)-2*Ginf(s+b)+Ginf(s+2*b)
print('vacuum: Freg_inf=%.6g Creg_inf=<Omega,A P_r A Omega>=%.6g ratio_inf=%.6f'%(F,C,(Ginf(s+b)-2*Ginf(s+2*b)+Ginf(s+3*b))/F))

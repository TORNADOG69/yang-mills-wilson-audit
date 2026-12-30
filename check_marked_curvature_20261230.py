"""E15 checks. (a) Bochner form of <H^2>/<H> for the late forecast on one SU(2) link; (b) the differential inequality; (c) single-scale ratio in smeared free Maxwell; (d) finitely many readings do not see a small massless tail."""
import numpy as np
from scipy.linalg import eigh
from scipy.interpolate import CubicSpline
def link(c,b,n=60,G=4001):
    j=np.arange(1,n+1); H=np.diag(c*(j*j-1.)+b)-b/2*(np.eye(n,k=1)+np.eye(n,k=-1)); e,v=eigh(H)      # basis chi_j(theta)=sin(j th)/sin th, -Delta chi_j=(j^2-1)chi_j
    th=np.linspace(1e-3,np.pi-1e-3,G); chi=np.array([np.sin(k*th)/np.sin(th) for k in j]); w=np.sin(th)**2*2/np.pi
    Om=v[:,0]@chi; Om*=np.sign(Om[G//2]); d=lambda f:CubicSpline(th,f)(th,1); dd=lambda f:CubicSpline(th,f)(th,2); I=lambda f:CubicSpline(th,f*w*Om**2).integrate(th[0],th[-1])
    phi=-2*np.log(Om); f=v[1,:].copy(); f[0]=0; E=e-e[0]
    for t in (0.2,1.,3.):
        co=f*np.exp(-t*E); g=(v@co)@chi/Om; m=(co**2*E).sum()/(co**2).sum(); h2=(co**2*E**2).sum()/(co**2*E).sum()
        g1=d(g); D=I(g1**2); hess=I(dd(g)**2+2*(g1/np.tan(th))**2); ric=I(2*g1**2); hp=I(dd(phi)*g1**2)
        print("  c %.2f b %.1f t %.1f: <H^2>/<H> %.5f  c(Hess+Ric+Hess phi)/D %.5f | kappa_t %.4f of which Ric %.4f, vacuum %.4f | (1+V)m %.4f  gap %.4f"%(c,b,t,h2,c*(hess+ric+hp)/D,c*(ric+hp)/D,c*ric/D,c*hp/D,h2,E[1]))
print("(a)"); link(1.,1.); link(.2,5.); link(.1,8.)
print("(c) smeared Maxwell, S(t)=int k^3 e^{-k^2/2} e^{-kt} dk: t, m(2t)/m(t), t*m(t), V=Var/mean^2")
k=np.linspace(0,40,400001)[1:]
def mom(t): 
    w=k**3*np.exp(-k*k/2-k*t); a=[(w*k**i).sum() for i in range(3)]; m=a[1]/a[0]; return m,a[2]/a[0]/m**2-1
for t in (.1,1,4,16,64): print("  ",t,"%.3f %.3f %.3f"%(mom(2*t)[0]/mom(t)[0],t*mom(t)[0],mom(t)[1]))
print("(d) S=e^{-t} plus 1e-12 t^{-8}: m at t=1,2,4,8,16,32,64")
S=lambda t:np.exp(-t)+1e-12*t**-8.; dS=lambda t:np.exp(-t)+8e-12*t**-9.
print("  ",["%.4f"%(dS(t)/S(t)) for t in (1.,2.,4.,8.,16.,32.,64.)])

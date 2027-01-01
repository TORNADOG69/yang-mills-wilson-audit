# finite box nt x ns, N=infinity: branch points of beta_V(m^2)=mean 1/(m^2+khat^2); X=m*nt in the scaling region
import numpy as np
def ev(nt,ns):
    a=4*np.sin(np.pi*np.arange(nt)/nt)**2; b=4*np.sin(np.pi*np.arange(ns)/ns)**2
    e=(a[:,None]+b[None,:]).ravel(); u,c=np.unique(np.round(e,12),return_counts=True); return u,c/len(e)
for nt,ns in ((32,64),(64,128),(128,256)):
    u,c=ev(nt,ns); out=[]
    for im in np.arange(1.0,26,.25):
        for re in (0.3,1.,2.):
            z=((re+1j*im)/nt)**2
            for _ in range(60):
                d=1/(z+u); f=-(c*d**2).sum(); g=2*(c*d**3).sum(); s=f/g
                if abs(s)>.1*abs(z): s*=.1*abs(z)/abs(s)
                z-=s
            X=np.sqrt(z)*nt
            if abs(f)<1e-6*abs(g*z) and .01<X.real and .5<X.imag<22 and not any(abs(X-o)<1e-4 for o in out): out.append(X)
    out.sort(key=lambda x:x.imag)
    print(nt,ns,' X: ',' '.join(f'{x.real:.2f}+{x.imag:.2f}i' for x in out[:12]))
    print('   ReX-.5log|X|: ',' '.join(f'{x.real-.5*np.log(abs(x)):.2f}' for x in out[:12]),'\n   Im beta: ',' '.join(f'{(c/( (x/nt)**2+u)).sum().imag:.3f}' for x in out[:12]))

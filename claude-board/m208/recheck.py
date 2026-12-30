# M208: independent recheck of X86's S sums and r0 = 1/(e K S) on the infinite lattice (6 plaquettes per site).
import numpy as np, math
R=60; ax=np.arange(-R,R+1)
r2=np.sqrt(ax[:,None,None,None]**2+ax[None,:,None,None]**2+ax[None,None,:,None]**2+ax[None,None,None,:]**2)
a=np.abs(ax); r1=a[:,None,None,None]+a[None,:,None,None]+a[None,None,:,None]+a[None,None,None,:]
S2=lambda m:6*np.exp(-m*r2).sum(); S1=lambda m:6*np.exp(-m*r1).sum()
for b,K,m in ((1,.470,5.7),(1,.470,4.0),(1.5,.433,4.2),(1.5,.433,3.3),(2.4,.284,.94),(2.4,.284,1.05),(2.4,.285,1.26)):
    print("beta %.1f K %.3f m %.2f: S2(m)=%.4g S2(m/2)=%.4g r0=%.4g r0(m/2)=%.3g S1(m/2)=%.4g"%(b,K,m,S2(m),S2(m/2),1/(math.e*K*S2(m)),1/(math.e*K*S2(m/2)),S1(m/2)))
print("K = sqrt(C2(0)):",[round(math.sqrt(v),4) for v in (.2210,.1874,.0809)])
print("m_eff checks:",math.log(.2210/6.77e-4),math.log(2.33e-3/3.37e-5),math.log(1.15e-4/8.3e-6))
u=lambda b: __import__('mpmath').besseli(2,b)/__import__('mpmath').besseli(1,b)
print("LO -4 ln u:",[float(-4*__import__('mpmath').log(u(b))) for b in (1,1.5)])
# strip suppression for a harmonic-measure argument: e^{-pi l / w}
for w in (.13,.05,.005,.001,1e-4): print("corridor width %.0e over length 1.3: e^{-pi l/w} = %.3g"%(w,math.exp(-math.pi*1.3/w)))

"""E20 checks: budget identity, Proposition 1, examples, harmonic measure, constants."""
import numpy as np
from math import *
from scipy.integrate import quad
# 1 budget identity on a random discrete measure
rng=np.random.default_rng(1); worst=0
for _ in range(20):
    E=np.sort(rng.uniform(.3,9,7)); w=rng.uniform(.1,1,7)
    def mom(t):
        q=w*np.exp(-(E-E[0])*t); q/=q.sum(); m=q@E; return m,q@(E-m)**2
    I=quad(lambda t: mom(t)[1]/mom(t)[0],.2,400,limit=2000,points=[1,5,20,80])[0]
    worst=max(worst,abs(mom(.2)[0]*exp(-I)/E[0]-1))
print("budget identity, worst relative error",worst)
# 2 Prop 1 on S=(E+..) gamma law with gap: mu ~ (E-M)^(q-1): m=M+q/t, V=q/t^2, Phi=q, h=q/r
for M,q,t0 in ((1,8,1.),(.2,8,3.),(1,3,.5)):
    r0=t0*M+q; J=quad(lambda r:(q/r)/(1-q/r)/r,r0,inf)[0]; print("Prop 1 bound %.4f, true gap %.4f"%((M+q/t0)*exp(-J),M))
# 3 examples without a gap
for t in (1e2,1e4,1e8):
    L=log(1+t); m=1/L-t/((1+t)*L*L); e=1e-4*t; f=lambda t:1/log(1+t)-t/((1+t)*log(1+t)**2); V=-(f(t+e)-f(t-e))/(2*e); print("exp(-t/ln(1+t)): t=%g m=%.4f h*ln r=%.3f"%(t,m,t*V/m*log(t*m)))
# 4 harmonic measure by random walk (walk on spheres), r=1/4,h=1/2
w=1-2/pi*asin(tanh(pi/4)); n=100000; x=np.zeros(n); y=np.zeros(n); alive=np.ones(n,bool); hit=np.zeros(n,bool)
for _ in range(4000):
    i=np.where(alive)[0]
    if len(i)==0: break
    X=np.abs(x[i]); Y=np.abs(y[i]); dr=np.where(X>=.25,Y,np.hypot(X-.25,Y)); ds=.5-Y; d=np.minimum(dr,ds)
    done=d<1e-6; hit[i[done]]=dr[done]<ds[done]; alive[i[done]]=False
    j=i[~done]; a=rng.uniform(0,2*pi,len(j)); x[j]+=d[~done]*np.cos(a); y[j]+=d[~done]*np.sin(a)
print("harmonic measure formula %.4f, walk %.4f +- %.4f, unfinished %d"%(w,hit.mean(),sqrt(.25/n),alive.sum()))
print("constants: ball %.5f=%.5f a^3; far integral %.3f=%.3f"%(4/3*pi/64,pi/48,16*4*pi*4,256*pi))

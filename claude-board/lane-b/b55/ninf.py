import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
def phat2(n): return 4*np.sin(np.pi*np.arange(n)/n)**2
def Ginf(mu2):  # infinite-volume G(0) = int d^2k/(2pi)^2 1/(p^2+mu2)
    f=lambda k: 1/np.sqrt((4*np.sin(k/2)**2+mu2)*(4*np.sin(k/2)**2+mu2+4))
    return quad(f,0,np.pi,limit=400,epsabs=1e-14,epsrel=1e-13)[0]/np.pi
def saddle(beta,nt,ns):
    P=phat2(nt)[:,None]+phat2(ns)[None,:]; V=nt*ns
    g=lambda lm: np.sum(1/(P+np.exp(lm)))/V-beta
    lm=brentq(g,-60,5,xtol=1e-15); mu2=np.exp(lm)
    F0=-0.5*np.sum(np.log(P+mu2))+0.5*beta*V*mu2
    return mu2,F0
def z0(beta,n):
    _,FA=saddle(beta,n,2*n); _,FB=saddle(beta,2*n,2*n)
    return 2*FA-FB
if __name__=="__main__":
  for Lm in (1,2,3,4,5,6,8):
     row=[]
     for n in (8,16,32,64,128):
         m=Lm/n; mu2=(2*np.sinh(m/2))**2; beta=Ginf(mu2)
         row.append((n,beta,z0(beta,n)))
     print("Lm=%g:"%Lm," ".join("n=%d(b=%.3f) z0=%.6g"%r for r in row))

# F48: SPEED in the lattice O(N) sigma model at N = infinity. log Z/N = max/min over mu2 of beta V mu2/2 - (1/2) sum_k log(khat^2+mu2).
# zeta = z/N = [2 L(n x S) - L(2n x S)], S = 2n; d zeta/d beta = n S (mu_n^2 - mu_2n^2)/1. Infinite volume rate = 1/(2 mu^2 B) for mu, B = int 1/(khat^2+mu2)^2.
import numpy as np
from scipy.optimize import brentq
def modes(*Ls):
    s=0
    for i,L in enumerate(Ls):
        k=2-2*np.cos(2*np.pi*np.arange(L)/L);s=np.add.outer(s,k) if i else k
    return s.ravel()
def sol(e,beta):
    V=len(e);f=lambda x:np.sum(1/(e+np.exp(x)))/V-beta
    x=brentq(f,-60,20,xtol=1e-14,rtol=1e-14);return np.exp(x)
print("infinite volume, d=2: mass, beta, -dlog(m)/dbeta (limit 2 pi = 6.283)")
g=np.arange(4096)*2*np.pi/4096
for m in (3,2,1.5,1,.7,.5,.3,.2,.1,.05,.02):
    mu2=4*np.sinh(m/2)**2;a=2-2*np.cos(g)+2+mu2;b=2.
    # int dk/2pi 1/(a-2cos k)=1/sqrt(a^2-4); derivative: a/(a^2-4)^1.5
    G=np.mean(1/np.sqrt(a*a-4));B=np.mean(a/(a*a-4)**1.5);dmu2dm=4*np.sinh(m/2)*np.cosh(m/2)
    print("  m %.2f beta %.4f rate %.4f"%(m,G,1/(B*dmu2dm*m)))
print("infinite volume, d=3: rate grows (critical point)")
gg=np.arange(256)*2*np.pi/256;e2=np.add.outer(2-2*np.cos(gg),2-2*np.cos(gg)).ravel()
for m in (1,.5,.3,.2):
    mu2=4*np.sinh(m/2)**2;a=e2+2+mu2;B=np.mean(a/(a*a-4)**1.5);print("  m %.2f beta %.4f rate %.3f rate*m %.3f"%(m,np.mean(1/np.sqrt(a*a-4)),1/(B*4*np.sinh(m/2)*np.cosh(m/2)*m),1/(B*4*np.sinh(m/2)*np.cosh(m/2))))
print("torus, d=2, seed quantity: n, beta, zeta, w=log(1/zeta), rate -dw/dbeta / w")
for n in (4,8,16,32,64):
    e1,e2_=modes(n,2*n),modes(2*n,2*n);out=[]
    for beta in np.arange(.2,1.45,.1):
        a,b=sol(e1,beta),sol(e2_,beta)
        L=lambda e,x:.5*beta*len(e)*x-.5*np.sum(np.log(e+x))
        z=2*L(e1,a)-L(e2_,b);dz=n*2*n*(a-b)
        if 1e-9<z<.05: out.append((beta,z,np.log(1/z),dz/z/np.log(1/z)))
    for o in out: print("  n %d beta %.1f zeta %.2e w %.2f rate %.2f"%((n,)+o))

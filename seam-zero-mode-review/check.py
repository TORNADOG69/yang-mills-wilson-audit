import numpy as np
from scipy.special import iv,ive
# A. Dot 09:01 item 8 on an exact one-plaquette SU(2) chain (class functions, character basis j=0..J): positive noise L, exact mB, the bound
J=60; d=np.arange(1,J+2)               # dimension 2j+1
q=lambda a:ive(d,a)/ive(1,a)           # normalized multipliers of the kinetic kernel
th=np.linspace(0,np.pi,2001)[1:-1]; chi=np.sin(np.outer(d,th))/np.sin(th)
for a,b in ((.5,1.5),(2,3),(2,8)):
    L=(d[:,None]*(q(a)/np.where(q(b)>1e-280,q(b),1e-280))[:,None]*chi)[:45].sum(0); print('min of L_ab density',a,b,L.min())
def Mult(beta): # multiplication by exp(beta cos th/2) in the character basis
    x,w=np.polynomial.legendre.leggauss(400); t=(x+1)*np.pi/2; W=w*np.pi/2*2/np.pi*np.sin(t)**2; c=np.sin(np.outer(d,t))/np.sin(t); return (c*W*np.exp(beta*np.cos(t)/2))@c.T
def model(beta,n,al):
    M=Mult(beta); Kb=q(beta); T=M@np.diag(Kb)@M; R=M@np.linalg.matrix_power(T,n-1)@M
    Z=lambda a,g:np.trace(R@np.diag(q(a))@R@np.diag(q(g))); h=1e-3
    mB=(np.log(Z(al+h,al+h))-np.log(Z(al+h,al-h))-np.log(Z(al-h,al+h))+np.log(Z(al-h,al-h)))/(4*h*h)
    H=np.diag(np.sqrt(Kb))@M@M@np.diag(np.sqrt(Kb)); e,V=np.linalg.eigh(H); o=np.argsort(-e); e=e[o];V=V[:,o]; r=(np.abs(e)/e[0])**n
    l=q(al)/Kb; D=(np.log(q(al+h))-np.log(q(al-h)))/(2*h); ell0=(V[:,0]**2*l).sum(); g0=(V[:,0]**2*l*D).sum()/ell0
    a=(V**2*l[:,None]).sum(0)/ell0; b=(V**2*(l*(D-g0)**2)[:,None]).sum(0)/ell0
    return mB,2*(r*a).sum()*(r*b)[1:].sum(),(r[1:]).sum()
for be in (1.,3.,10.,30.): print('beta',be,'n=4 alpha=1: mB %.3e  bound %.3e  sum of excited weights %.3e'%model(be,4,min(1.,be)))
# B. the forms (Z) and (Z') in free transverse Maxwell, S=2n, and on a random positive model
def mx(S,f):
    q_=2*np.pi*np.arange(S)/S; l=2-2*np.cos(q_); L=(l[:,None,None]+l[None,:,None]+l[None,None,:]).ravel(); u,c=np.unique(np.round(L[L>1e-12],10),return_counts=True); return sum(2*m*f(x) for x,m in zip(u,c))
def logcyl(lam,m): # one mode, m steps, <w,T^(m-1) w>, scalar per step removed (ground energy), beta=1
    k=np.arccosh(1+lam/2); s=np.sinh(k); r=m-1; a=s/np.tanh(r*k)+lam/2; b=s/np.sinh(r*k); return -.5*np.log(a*a-b*b)+.5*np.log(s/np.sinh(r*k))+.5*r*k
for n in (8,16,32):
    nu=mx(2*n,lambda x:-np.log1p(-np.exp(-n*np.arccosh(1+x/2)))); Zp=nu+mx(2*n,lambda x:logcyl(x,n)-logcyl(x,2*n)+.5*n*np.arccosh(1+x/2)-.5*n*np.arccosh(1+x/2)) 
    print('Maxwell n',n,' log(1+nu(n)) %.3f  log of (Z\') ratio %.3f  (allowed .011)'%(nu,Zp))
rng=np.random.default_rng(2)
for _ in range(3):
    A=rng.random((9,9)); T=A@A.T+3*np.diag(rng.random(9)); w=rng.random(9); e=np.linalg.eigvalsh(T)[::-1]; k=3
    cyl=lambda m:w@np.linalg.matrix_power(T,m-1)@w; per=lambda m:(e**m).sum(); print('random: 1+nu %.6f <= Z\' %.6f <= 1/cos^2 %.6f'%(per(2*k)/e[0]**(2*k),per(2*k)*cyl(2*k)/cyl(4*k),(cyl(k)*np.sqrt(per(2*k))/cyl(2*k))**2))

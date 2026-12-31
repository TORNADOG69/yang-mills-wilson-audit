# F48 section 5: b(n) = beta at which the seed per component reaches z0; beta-step per doubling in units of log 2/(2 pi). Large-N sigma model, d = 2.
# Also: anisotropic couplings, excesses A_s, A_t of the lightest state (infinite volume).
import numpy as np
from scipy.optimize import brentq
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    src=open(__file__.replace("steps","largeN")).read().split('print("infinite volume, d=2')[0]
exec(src)
def zeta(n,b):
    e1,e2=modes(n,2*n),modes(2*n,2*n);L=lambda e:(lambda x:.5*b*len(e)*x-.5*np.sum(np.log(e+x)))(sol(e,b));return 2*L(e1)-L(e2)
p=None
for n in (4,8,16,32,64,128,256):
    b=brentq(lambda b:zeta(n,b)-.022,.05,1.6,xtol=1e-10)
    print("n %d b(n) %.5f"%(n,b),"" if p is None else "step/(log2/2pi) %.4f"%((b-p)/(np.log(2)/2/np.pi)));p=b
g=np.arange(200000)*2*np.pi/200000
def mass(bs,bt): # sum over k1 of 1/sqrt(...) = 1; action bs(1-cos k1)+bt(1-cos k0), constraint int 1/(2bs(1-cos)+2bt(1-cos)+r)=1
    def f(m): c=2*bs*(1-np.cos(g))+2*bt*(np.cosh(m)-1)+0*g; a=c+2*bt; return np.mean(1/np.sqrt(a*a-4*bt*bt))-1
    return brentq(f,1e-6,5,xtol=1e-14)
for b in (.5,.7,.9):
    h=1e-5;m=mass(b,b);As=-(mass(b+h,b)-mass(b-h,b))/2/h/m;At=-(mass(b,b+h)-mass(b,b-h))/2/h/m
    print("beta %.1f m %.5f A_s/m %.3f A_t/m %.3f sum %.3f beta(A_t-A_s)/m %.3f"%(b,m,As,At,As+At,b*(At-As)))

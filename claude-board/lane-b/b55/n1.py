import numpy as np
from ninf import saddle, Ginf, phat2
def F1(beta,nt,ns):
    mu2,_=saddle(beta,nt,ns)
    P=phat2(nt)[:,None]+phat2(ns)[None,:]; G=1/(P+mu2)
    g=np.fft.ifft2(G).real            # G(x) * (1/V) normalization: g = (1/V) sum_k G(k) e^{ikx}
    Pi=np.fft.fft2(g*g).real          # sum_x g(x)^2 e^{-iqx} = (1/V) sum_k G(k)G(k+q)
    return -0.5*np.sum(np.log(Pi))
def z1(beta,n): return 2*F1(beta,n,2*n)-F1(beta,2*n,2*n)
if __name__=="__main__":
    for Lm in (2,4,6,8):
        out=[]
        for n in (8,16,32,64,128):
            m=Lm/n; beta=Ginf((2*np.sinh(m/2))**2); out.append((n,z1(beta,n)))
        print("Lm=%g:"%Lm,"  ".join("n=%d z1=%.6g"%o for o in out))

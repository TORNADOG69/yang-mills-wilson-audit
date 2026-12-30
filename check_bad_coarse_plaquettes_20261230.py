"""Checks for Wilson-Bad-Coarse-Plaquettes-Chessboard-2026-12-30.md: explicit chessboard factor z_c(beta) for bad side-2 coarse plaquettes, thresholds, thin-loop obstruction."""
import numpy as np, math
from scipy.special import ive
from scipy.optimize import minimize_scalar, brentq
def l1(b): return math.log(2*ive(1,b)/b) if b>1e-9 else 0.          # log int e^{-b(1-tr/2)} dHaar
def flow(b):                                                        # Jensen, axial gauge, product trial of concentration lam
    def g(x):
        lam=math.exp(x); m=ive(2,lam)/ive(1,lam); return b*(3*(1-m**4)+3*(1-m**2))+3*(lam*(m-1)-l1(lam))
    r=minimize_scalar(g,bounds=(-4,math.log(20*b+20)),method='bounded'); return -r.fun
def bad(b,c,k=4,N=6000):                                            # prob. that a product of k independent plaquettes has tr/2<=c (Gauss-Legendre in theta)
    ph=math.acos(c); x,w=np.polynomial.legendre.leggauss(400); th=ph+(math.pi-ph)*(x+1)/2; w=w*(math.pi-ph)/2
    n=np.arange(1,400); cn=(ive(n,b)/ive(1,b))**k                    # c_n/c_1
    return th,w,n,cn
def logP(b,c,k=4):
    # use exponentially tilted evaluation when the character sum loses digits: mpmath
    import mpmath as mp; mp.mp.dps=60+int(b); ph=mp.acos(c); s=mp.mpf(0); i1=mp.besseli(1,b)
    for n in range(1,400):
        r=(mp.besseli(n,b)/i1)**k
        # int_ph^pi n sin(n t) sin(t) (2/pi) dt
        I=(mp.pi-ph+mp.sin(2*ph)/2)/mp.pi if n==1 else n/mp.pi*(mp.sin((n+1)*ph)/(n+1)-mp.sin((n-1)*ph)/(n-1))
        s+=r*I
        if n>5 and r<mp.mpf(10)**(-50-int(b)): break
    return float(mp.log(mp.re(s)))
def logz(b,c): return logP(b,c)+4*(l1(b)+2*l1(2*b)-flow(b))
if __name__=="__main__":
    print("free energy per site: beta, 3 l1(b), upper 3 l1(2b), lower (Jensen)")
    for b in (2,5,10,20,40,80): print(b,round(3*l1(b),3),round(3*l1(2*b)/1,3),round(flow(b),3))
    D=math.log(20*math.e)
    for c in (-.5,-.75,-.9,-.99):
        print("cut",c,"cost %.4f"%(4*(1-math.cos(math.acos(c)/4))),"proved log z:",[(b,round(logz(b,c),2)) for b in (10,20,30,40,60)],
          "beta with z<1: %.1f, z<1/(4e): %.1f, z^(1/6)<1/(20e): %.1f"%tuple(brentq(lambda b:logz(b,c)+x,2,140,xtol=.02) for x in (0,math.log(4*math.e),6*D)))
    print("independent-plaquette probabilities log P4 at beta 4:",[round(logP(4,c),2) for c in (-.5,-.75,-.9)])
    print("minimal cost check:",end=" ")
    rng=np.random.default_rng(1); worst=9
    for ph in (1.5,2.0,2.5,math.pi):
        t=rng.dirichlet([1]*4,200000)*ph; worst=min(worst,((1-np.cos(t)).sum(1)-4*(1-math.cos(ph/4))).min())
    print("min excess %.2e (must be >= 0)"%worst)
    print("thin loop: ell, max over environments of |E chi_2(W)/2| <= (I2/I1(6b))^(4 ell-4), bound on |P(bad)-p0| for cut -.9")
    for b in (4,10,40):
        out=[]
        for l in (2,8,32,128,512,2048):
            n=np.arange(2,3000); r=np.log(ive(n,6*b)+1e-300)-math.log(ive(1,6*b)); q=np.exp((4*l-4)*r)
            ph=math.acos(-.9); I=np.abs(n/math.pi*(np.sin((n+1)*ph)/(n+1)-np.sin((n-1)*ph)/(n-1))); out.append((l,float('%.2g'%q[0]),float('%.2g'%(q*n*I/n).sum())))
        print(b,out)

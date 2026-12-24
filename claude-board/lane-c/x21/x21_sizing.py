# X21: X4's truncation criterion at the target accuracies 1e-2 and 1e-3, beta_eff 1.1-2.5. Normalized Wilson weight w/c0 = sum_j d_j a_j chi_j,
# a_j = I_{2j+1}/I_1, c0 = 2 I_1/beta; sup-norm tail T(jmax) = sum_{j>jmax} d_j^2 a_j; relative to min weight wmin = e^{-beta}/(2I_1/beta)*... 
import numpy as np
from scipy.special import iv
def aj(beta,j): return iv(2*j+1,beta)/iv(1,beta)
def tail(beta,jm): return sum((2*j+1)**2*aj(beta,j) for j in np.arange(jm+.5,40,.5))
def wmin(beta): return np.exp(-beta)/(2*iv(1,beta)/beta)
# calibrate X4's statement: j_max 4 gives 2.4e-2 at beta 2 (block of 96 plaquettes)
for norm in ["tail/wmin","96*tail/wmin","96*tail"]:
    v={"tail/wmin":tail(2,4)/wmin(2),"96*tail/wmin":96*tail(2,4)/wmin(2),"96*tail":96*tail(2,4)}[norm]
    print("calibration",norm,"at beta 2, jmax 4: %.2e"%v)
print("criterion (X4): eps(jmax) = 96*tail/wmin (relative error on a 2^4 block's 96 plaquette weights)")
betas=[1.1,1.5,1.8,2.0,2.5]
print("beta  " + "  ".join("jmax=%g"%jm for jm in [2,3,4,5,6,7]))
need={}
for b in betas:
    row=[96*tail(b,jm)/wmin(b) for jm in [2,3,4,5,6,7]]
    print("%.1f   "%b+"  ".join("%.1e"%r for r in row))
    for eps in [1e-2,1e-3,1e-4]:
        jm=next(jm for jm in np.arange(0.5,20,0.5) if 96*tail(b,jm)/wmin(b)<=eps); need[(b,eps)]=jm
for eps in [1e-2,1e-3,1e-4]:
    print("eps %.0e: jmax needed "%eps+", ".join("beta %.1f: %g"%(b,need[(b,eps)]) for b in betas))
# X4 cost model: exact contraction width >= D^cut, D = sum_{j<=jmax} (2j+1)^2, cut = 24 mid-cut plaquettes per block (X4's printed value)
def D(jm): return int(sum((2*j+1)**2 for j in np.arange(0,jm+.5,.5)))
for eps in [1e-2,1e-3]:
    for b in [1.1,1.8,2.5]:
        jm=need[(b,eps)]; print("eps %.0e beta %.1f: jmax %g, bond %d, d=4 width >= 10^%.0f (cut 24), d=3 width >= 10^%.0f (cut 8)"%(eps,b,jm,D(jm),24*np.log10(D(jm)),8*np.log10(D(jm))))

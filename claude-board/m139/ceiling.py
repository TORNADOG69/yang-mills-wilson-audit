"""M139: beta ceiling of fixed-lattice-box purity seeds from M124's necessary condition T*E1(L) >= log(3/c) (lattice units).
E1(L) <= sigma*L - pi/(3L) (C: effective string, believed for L*sqrt(sigma) >~ 1.5; at strong coupling E1 ~ sigma L), so a seed on spatial n^3
at entry time T needs sigma a^2 >= [log(3/c)/T + pi/(3n)]/n. String tension sigma a^2(beta): strong-coupling LO -log(I2/I1) (C for beta <~ 1.8);
Monte Carlo values for beta >= 2.3 (literature, from memory: a sqrt(sigma) = 0.369, 0.268, 0.1836 at 2.3, 2.4, 2.5; GUESS-level recall)."""
import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
def sig_sc(b): return -np.log(iv(2,b)/iv(1,b))
mc = {2.3: 0.369**2, 2.4: 0.268**2, 2.5: 0.1836**2}
def beta_of_sigma(s):
    if s >= sig_sc(1.9): return brentq(lambda b: sig_sc(b)-s, 0.05, 1.9), "SC LO"
    xs = sorted(mc); 
    for b1, b2 in zip(xs, xs[1:]):
        if mc[b2] <= s <= mc[b1]:
            t = (np.log(s)-np.log(mc[b1]))/(np.log(mc[b2])-np.log(mc[b1])); return b1+t*(b2-b1), "MC interp"
    return float('nan'), "outside table (between SC and MC: GUESS)"
for n, T, c, lab in [(3,2,0.0087,"Dot odd-3^3 h2 cap"),(3,2,0.0094,"Dot conditional h2 = .0094"),(4,3,0.00453,"Dot 4^3 h3 cap"),
                     (6,5,0.008,"hypothetical 6^3"),(8,7,0.008,"hypothetical 8^3"),(12,11,0.008,"hypothetical 12^3"),(16,15,0.008,"hypothetical 16^3")]:
    need = (np.log(3/c)/T + np.pi/(3*n))/n
    b, how = beta_of_sigma(need)
    print(f"{lab:28s}: n={n:2d}, T={T:2d}, c={c}: needs sigma a^2 >= {need:.3f}  ->  seed must fail above beta ~ {b:.2f} ({how})")
print("SC LO sigma a^2 at beta = 0.5, 0.6, 0.625, 1, 1.5, 1.8:", [round(float(sig_sc(b)),3) for b in (0.5,0.6,0.625,1,1.5,1.8)])

"""M149: leading strong-coupling string tension of 4D SU(2) Wilson, sigma a^2 = -log r1(beta), r1 = I2/I1 (S = beta sum(1 - tr/2)),
and the beta whose lattice spacing matches the crossover block l sqrt(sigma) ~ 1.1 (M143). Leading order only (C); higher orders lower sigma a^2."""
import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
r1=lambda b: iv(2,b)/iv(1,b)
for b in (0.5,0.62,0.785,0.82,1.0,1.2):
    s=-np.log(r1(b)); print(f"beta={b}: r1={r1(b):.4f}, sigma a^2 ~ {s:.3f}, a sqrt(sigma) ~ {np.sqrt(s):.3f}")
for t in (1.1,1.0):
    b=brentq(lambda b: np.sqrt(-np.log(r1(b)))-t,0.3,3); print(f"a sqrt(sigma) = {t} at beta ~ {b:.3f} (leading order)")
# Review fix: first strong-coupling correction sigma a^2 = -log u - 4u^4 (u = r1; coefficient from memory, C) lowers sigma a^2,
# so the matched beta is SMALLER. Block-scale range l sqrt(sigma) in [1.05, 1.14] (M121 model, M124 erratum), a GUESS.
s4=lambda b: -np.log(r1(b)) - 4*r1(b)**4
print("beta=1 with u^4 term: a sqrt(sigma) ~", round(float(np.sqrt(s4(1.0))),3))
for t in (1.05,1.1,1.14):
    b0=brentq(lambda b: np.sqrt(-np.log(r1(b)))-t,0.3,3); b1=brentq(lambda b: np.sqrt(s4(b))-t,0.3,2.0)
    print(f"l sqrt(sigma) = {t}: matched beta ~ {b0:.3f} (leading), {b1:.3f} (with -4u^4)")

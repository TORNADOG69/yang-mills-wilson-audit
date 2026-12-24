# M85 check: (K)+(M) do not give 7'. Characters s in [0,1], phase law ds (full support). Spectral measure of v_s in energy:
# mu_s(dE) = 1_{[s, s+1]}(E) dE  (gap exactly s; gapless only at s = 0). Moments m_s(n) = int e^{-nE} dmu_s are continuous in s.
# Selected character s* = 1/2 has gap 1/2, but the averaged G(n) = int ds int e^{-nE}(1-e^{-bE})^2 dmu_s(E) decays only polynomially,
# so no q < 1 holds: G(n+b)/G(n) -> 1.
import numpy as np
from scipy import integrate
b=1.0
def G(n):
    f=lambda E,s: np.exp(-n*E)*(1-np.exp(-b*E))**2
    return integrate.dblquad(f,0,1,lambda s:s,lambda s:s+1,epsabs=1e-14,epsrel=1e-10)[0]
for n in [5,20,80,320]:
    print(n, "G(n+b)/G(n) = %.5f"%(G(n+b)/G(n)))
# continuity of moments in s: |m_s(n)-m_t(n)| <= 2|s-t|
s=np.linspace(0,1,11); print("m_s(3):",np.round([(np.exp(-3*x)-np.exp(-3*(x+1)))/3 for x in s],4))

"""M144: character coefficients of the temporal-plaquette kernel f(g) = exp(beta_F*(1/2)tr g + beta_A*chi_1(g)/3) for SU(2)
(g ~ diag(e^{i phi}, e^{-i phi}), chi_j = sin((2j+1)phi)/sin phi, Haar (2/pi) sin^2 phi dphi). Positive coefficients <=> the one-step
kernel is positive definite (Dot's G = sqrt(mu) K sqrt(mu) structure survives). Normalized r_j = c_j/((2j+1) c_0). Floating point (N)."""
import numpy as np
from scipy.integrate import quad
def coeffs(bF, bA, jmax=6):
    out = []
    for k in range(2*jmax+1):          # k = 2j
        f = lambda p: np.exp(bF*np.cos(p) + bA*(4*np.cos(p)**2-1)/3)*np.sin((k+1)*p)/np.sin(p)*(2/np.pi)*np.sin(p)**2
        out.append(quad(f, 0, np.pi, limit=200)[0])
    c0 = out[0]; return [out[k]/((k+1)*c0) for k in range(len(out))]
for bF, bA in [(1,0),(1,0.25),(1,1),(1,-0.25),(1,-0.5),(0.5,-0.5),(2.5,-0.5)]:
    r = coeffs(bF, bA); neg = [k/2 for k,x in enumerate(r) if x < -1e-14]
    print(f"beta_F={bF}, beta_A={bA}: r_j (j=0..6, steps 1/2) = {[f'{x:.4g}' for x in r[:7]]} ... negative at j = {neg if neg else 'none'}")
print("M72b blocked projections:")
for bF, bA in [(2.28,-0.07),(1.84,-0.03),(1.66,-0.08),(0.72,0.02)]:
    r = coeffs(bF, bA, jmax=10); neg = [k/2 for k,x in enumerate(r) if x < -1e-14]
    print(f"beta_F={bF}, beta_A={bA}: min r_j = {min(r):.3e}; negative at j = {neg if neg else 'none'}")

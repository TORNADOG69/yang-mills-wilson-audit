# Test D: the hole-gluing Dobrushin structure of M74 ("fattened clusters = TV sites, Lambda components = sites with a
# weighted displacement metric") on an exactly solvable toy.
# Lambda = Gaussian chain phi_1..phi_n with energy beta*[1/2 sum (phi_i - phi_{i+1})^2 + m^2/2 sum phi_i^2] (convex, floor beta*m^2),
# two "holes" = Ising spins s_a, s_b (non-convex discrete content) coupled by -beta*h*(s_a phi_1 + s_b phi_n).
# Integrating Lambda out exactly: hole weight ∝ exp(beta h^2 [Gt_1n s_a s_b]) (+ s-independent constants), Gt = Q^{-1}.
import numpy as np
def run(beta, h, m, n):
    Q = np.diag(np.full(n, 2+m*m));
    for i in range(n-1): Q[i,i+1]=Q[i+1,i]=-1
    Gt = np.linalg.inv(Q)
    Jeff = beta*h*h*Gt[0,-1]
    # corrected (holes-only, Lambda integrated) Dobrushin coefficient: TV of s_a law given s_b = +/- 1
    C_hole = abs(np.tanh(Jeff))
    # M74 structure: C_{s,Lambda} = sup TV(s law)/rho_Lambda, rho_Lambda = |W dphi| with ANY weights; C_{Lambda,s} = W_rho shift / 1.
    # TV of s given phi_1 vs phi_1': |tanh(beta h phi_1) - tanh(beta h phi_1')|/2... sup ratio per unit |dphi_1| = beta*h (factor 1/2 from TV,
    # factor 2 from d tanh(2x)?): P(+|phi) = e^{bh phi}/(2cosh(bh phi)) -> dP/dphi = bh/2 sech^2 -> sup = bh/2.
    # Divide by w_1 (metric weight at site 1). Hole flip s -> -s shifts the Lambda mean by 2 beta h G e_1 = 2 h Gt e_1, so
    # W_rho >= w_1 * 2 h Gt_11. Product is independent of the weights:
    prod = (beta*h/2)*(2*h*Gt[0,0])
    # the 2-cycle s_a <-> Lambda gives spectral radius >= sqrt(prod) for the influence matrix
    return Jeff, C_hole, prod
print(" beta     h    m   n | J_eff(holes)  C_hole(corrected) | M74 C_{s,L}*C_{L,s} (any weights)  rho(C)>=")
for beta in [10., 100., 1e4]:
    for n in [5, 20, 60]:
        J, Ch, p = run(beta, 1.0, 0.5, n)
        print("%6.0f %5.1f %4.1f %3d | %11.3e %12.3e | %14.3e %20.3e" % (beta, 1.0, 0.5, n, J, Ch, p, np.sqrt(p)))
# exact covariance of a Lambda observable at the two ends (mixture of Gaussians) vs the HS bound with frozen holes:
beta, h, m, n = 100., 1.0, 0.5, 60
Q = np.diag(np.full(n, 2+m*m))
for i in range(n-1): Q[i,i+1]=Q[i+1,i]=-1
Gt = np.linalg.inv(Q); J = beta*h*h*Gt[0,-1]
# Cov(phi_1, phi_n) = Gt_1n/beta + Cov_holes(E[phi_1|s], E[phi_n|s]);  E[phi|s] = h Gt (s_a e_1 + s_b e_n)
Es = {}
Z = 0; E1 = 0; En = 0; E1n = 0
for sa in (1,-1):
    for sb in (1,-1):
        wgt = np.exp(J*sa*sb); Z += wgt
        mu = h*(Gt[:,0]*sa + Gt[:,-1]*sb)
        E1 += wgt*mu[0]; En += wgt*mu[-1]; E1n += wgt*mu[0]*mu[-1]
E1/=Z; En/=Z; E1n/=Z
cov = Gt[0,-1]/beta + (E1n - E1*En)
print("exact Cov(phi_1, phi_n) at beta=100, n=60: %.3e  (Gaussian part %.3e); it decays like e^{-m' n}, m' = acosh(1+m^2/2) = %.3f" %
      (cov, Gt[0,-1]/beta, np.arccosh(1+m*m/2)))

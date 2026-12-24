# Notes: h3 in Dot's R7 binary-escort seed chain (clone /tmp/dotr7, HEAD 05d951b)

## Chain (newest -> oldest)
- 2026-12-24-r7-binary-escort-first-cross-cancellation.md L4: on transverse 4^3, h_j = sum_excited (lam/lam0)^j;
  z = d_{4/3}(3,4^3) = (4/3)log(1+h3) - log(1+h4); a0 = (k/4)log(1+h4) - log(1+hk);
  u1 <= (k/4)z + a0 = (k/3)log(1+h3) - log(1+hk) <= (k/3)h3. Only h3 needed.
- Checker check_r7_binary_escort_first_cross_log_004585.js: H=.004585, seq [3,4,6,9,13,19,27,39,56,81,117,169,244,340,680],
  first step u=ce(k*log(1+H),n) (n=3,k=6 -> 2log(1+H)), then binary-escort recurrence for the other three axes,
  log2 guard 3n u < 2(m-n); asserts final z < .0232. block-triple file L16: terminal z2=.023083799559.
- binary-escort-direct-first-aspect.md L4 (binary extremizer), L6 (h3 def), L12: "h3<=Tr C^3/L^3, h2<=Tr C^2/L^2, alpha<=||C||/L" for L>1.156195.
- mixed-aspect-three-to-four-purity-bootstrap.md §1-§2: d_r^i(x)=rB(x)-B(D_i^r x); Z(n,S)=Tr T_S^n; cross identity; z(n,m)=max_i d_{m/n}^i(side i=n, others m). §4: G=aa*+C, h3<=h2^{3/2} (old route).
- sharper-purity-threshold-score-rayleigh.md §1: dyadic criterion F(u)=-log(1-(e^u-1)^2/2), z<=e=.0232 => C_z=43.04, q=.998528, gap>=log(1/q)/n0. §2-3: G=aa*+C, A=1+sum lam_s|mu phi_s|^2, L>=A+Var(F)/A, L>1.1561950085.
- 2026-12-23-r7-four-dimensional-purity-doubling-robust-seed-criterion.md §1, §3, §7: purity P=sum p^2=e^{-d}; z(n)=max_i d_i(axis i=n, others 2n); doubling; uniform finite-volume gap.
- purity-normalized-rayleigh-margin.md L14: T=M^{1/2}K_G M^{1/2}, lambda0(T)/Z_s >= E_{mu x mu}K_G = 1+sum lam_i|E phi_i|^2; L16: E<=(sqrtE_H+sqrtE_R)^2, 8 winding parity sectors.
- highlabel-pw-forest-tail.md L3: lambda_n=prod_e r_{n_e}(1), r_j(k)=I_{j+1}(k)/I_1(k), D=sum n_e, G_nm=sqrt(lam_n lam_m)Cov_mu(F_n,F_m).
- beta1-leading-4edge (12-23) §5: degree-4 block = 192 plaquettes + 48 winding 4-lines, weight r1^4; leading HS^2 bound <.0082.

## Definitions
h3 = Tr (T_{4^3}/lam0)^3 - 1 = Z(3x4^3)/lam0^3 - 1, T_{4^3} the 4D beta=1 Wilson transfer matrix with periodic spatial 4^3, all gauge-invariant (all center/electric) states.
Bound: G = K_G^{1/2} mu K_G^{1/2} (same nonzero spectrum as T/Z_s) = a a* + C, a_s = sqrt(lam_s) E_mu phi_s (incl s=0), C_ss' = sqrt(lam_s lam_s') Cov_mu(phi_s,phi_s'), mu = 3D 4^3 beta=1 Wilson law.
Rank-one interlacing: lam_{i+1}(G) <= lam_i(C) => h3 <= Tr C^3 / lam0^3 <= Tr C^3 / L^3.
Families = disjoint (intended) sets of Haar-orthonormal spin-network basis modes; frame operators C_F = sum_{a in F} lam_a |phi~_a><phi~_a| on L^2_0(mu) add up to C. Residual H = frame of all modes not in any named family; Hres = upper bound on Tr H^2 (per sector).
Tr(C+H)^3 <= sum_s m_s T_s + Hres^{3/2} + 3 sqrt(sum_s m_s eta_s T_s) sqrt(Hres) + 3 max_s eta_s Hres; T_s, eta_s, E_s = upper bounds for Tr C_s^3, ||C_s||, Tr C_s^2 of the included part per sector; m=(1,3,3,1) for Z2^3 winding parity classes (neutral,single,double,triple).
rho=.658048 = r1(4)=I2(4)/I1(4): conditional fundamental attenuation for a link with staple concentration kappa<=4; r2(4)<.341953, r4(4)<.052.

## h3 upper history (all majorants)
.002938 (n8) .004011 (+F48) .003433 (13 core) .003795 (13 fam) .004184 (15) .004238 (17 groups/24 orders) .006283 (25 fam) .005216/.008125 (32 groups) .002964 (restricted 13-core, residual budget .00103).
Thresholds: .00433 (with h2<=.07, alpha<=.12), .00453, .00456, .00458, .004585; .00530 z-only; older E<=.015597 (n0=2 route) and E<=.03096 (z(3,4)<.0047 route).

## My quick MC (scratch /tmp/b44dd/mc.py, ana.py): 3D 4^3 SU(2), beta=1, vectorised heatbath, 3x30000 measurements, 2 sweeps apart
<tr U_p>=.4834 ; Var chi_p=.885 ; Var winding=.9995 ; A_4 = 1+r1^4 sum mean^2 = 1.1494
degree-4 block: Tr C^2 = 2.20e-3 ; Tr C^3 = 6.68e-6 (3-batch cross estimator) ; ||C|| = 3.53e-3 ; eig range [2.68e-3, 3.53e-3]
max |offdiag Cov| plaq-plaq .014, plaq-wind .013 (MC noise level ~.006)
=> leading contribution Tr C^3/L^3 = 4.3e-6, ~1000x below .004585. Higher degrees: eigenvalues <= ~r1^6 ~ 2e-4, negligible in cube; cross terms bounded by ||C|| Tr C^2.

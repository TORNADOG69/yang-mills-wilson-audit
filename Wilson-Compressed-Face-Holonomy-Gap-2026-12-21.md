# Exact face-holonomy compression and local dressed transfer at beta=1

Scope: an open 1 x 1 cross-section spatial cube strip at full isotropic Wilson coupling. The result is a volume-uniform gap of the polar COMPRESSED transfer, plus a local dressed longitudinal estimate; it is not a uniform gap of the full strip or the continuum theory. Independent mathematical audit passed.

## 1. Exact spatial marginal

Let U,V be conjugacy-class holonomies of neighboring transverse squares. Normalize Haar and put t=ReTr/2, z=int exp(beta t), k=exp(beta t)/z. Write r_m=I_(m+1)(beta)/I_1(beta), k=sum_m (m+1) r_m chi_m. Fix transverse links and gauge-fix each transverse tree; the four longitudinal variables g0,...,g3 have normalized plaquette factors k(g1 g0^-1), k(g2 g1^-1), k(g3 g2^-1), k(U g0 V^-1 g3^-1). Integrating g1,g2,g3 by central convolution gives k^{*4}(U g0 V^-1 g0^-1). The remaining Haar integration uses Schur's character identity and yields the strictly positive normalized class kernel

    W(U,V)=sum_{m>=0} r_m^4 chi_m(U) chi_m(V^-1).

Each longitudinal edge occurs in exactly one such bond integral. For n bonds the conditional spatial action multiplier is V_eff=z^{4n} prod_x exp(beta t(U_x)) prod_{x<n} W(U_x,U_{x+1}). This is a spatial-slice identity, NOT elimination of the longitudinal histories through time.

## 2. Exact polar compression and uniform relative gap

Let full T=M K M, with M square root of spatial weight and K product of link convolutions. Its polar partner T_hat=K^{1/2} M² K^{1/2} has the same nonzero spectrum. Let P project in Haar L² to the functions of the transverse face conjugacy classes. Product characters of the disjoint transverse squares span this subspace; each face character is a K eigenvector with r_m^4, so P reduces K and its square root. Therefore P T_hat P on this subspace is exactly K_f^{1/2} V_eff K_f^{1/2}, whose nonzero spectrum equals that of V_eff^{1/2} K_f V_eff^{1/2}. K_f is the product of class kernels W. The compressed model has identical nearest-neighbor W bonds in x and time, and onsite exp(beta t).

At beta=1 consecutive Bessel series ratios imply r_m <= (1/2)^m/(m+1)!. Thus |W-1|<=delta=sum_{m>=1}(m+1)^2/(16^m[(m+1)!]^4). Its first two terms are 1/64 and 1/36864; subsequent ratio <=1/2304. This gives delta<.01566 and |log W|<=delta/(1-delta)<.016. Changing one neighbor has log likelihood ratio oscillation <=4*.016. If this oscillation is d, the TV distance is at most tanh(d/4) (maximize the difference between two probabilities given the likelihood ratio range; the extremizer is a two-point law). Hence the four-neighbor Dobrushin row is <4 tanh(.016)<.064 uniformly in strip length and temporal period.

For a fixed whole slice, condition on its values and compare two such conditioned Gibbs measures. The Dobrushin resolvent bounds discrepancy at sites t steps away by the sum of influence paths of length >=t, <=rho^t/(1-rho), rho=.064, before wraparound. Take period to infinity at fixed strip length, yielding the Perron Doob process. Each bounded whole-slice observable has covariance <=C(f,n)rho^t. A nonzero excited transfer eigenfunction divided by the strictly positive Perron vector is bounded continuous at fixed n, so its exact covariance ratio forces lambda/lambda0<=rho. Thus the compression's relative excited ratio is <=.064, uniform n.

## 3. Why this does not prove the full gap

Already on one cube the true polar ground psi is not in P. If it were, injectivity of K^{1/2} reducing P implies M²K^{1/2}psi in P. But K^{1/2}psi is a nonzero face-only function, and M² varies in the longitudinal links for every fixed face pair: fix g0=g2=I and vary g1, changing two face exponents by 2 beta t(g1). The true polar ground derives from the positive ground of T, so this is a genuine nonzero multiplier. Contradiction.

For N independent cubes the bare face projection retains squared ground overlap p^N, p=||P psi||²<1. With Q=I-P^{tensor N}, positivity gives ||Q T_hat^{tensor N} Q||/lambda0^N >= 1-p^N ->1 by the Rayleigh quotient of the projected actual ground. This rules out a uniform raw complement norm bound, not a physical excited gap. A ground-weighted projection would avoid this issue but lose the simple Haar integrated kernel.

## 4. Improved fixed-twist local dressed bound

For one longitudinal bond b, fixed transverse variables U, define L_b(U)=M_b(U)K_b^{1/2}; B_b=L_b L_b*. The local spatial half-action M_b contains four longitudinal plaquettes. Physical gauge invariance on the OPEN chain forces simultaneous sign flip g0,...,g3 -> -g0,...,-g3 to be even separately for every bond: apply -I at every vertex left of this bond. Both B_b and K_b preserve parity, the positive simple local Perron ground is even. The even K_b has trivial rank one, total-label-two subspace P2 with eigenvalues <=r², and remainder <=r^4, with r=r1(1)<49/204 by Bessel series (I1 lower through k=4 is 277787/491520 and I2 upper using geometric tail is 83470091/614891520).

The degree-two polynomial subspace of four independent Haar quaternions consists of harmonic single-site quadratics and two-site bilinears. For real f in P2, lift q_i to independent standard R^4 Gaussians G_i=R_i q_i. Divide single-site terms by 4 and pair terms by (E R)^2, forming centered Gaussian quadratic F with E_radial F=f. Orthogonality and E R²=4, E R⁴=24, E R=3 sqrt(2 pi)/4 yield E F²<=1.5 E f². Diagonalizing a centered Gaussian quadratic gives E F⁴<=15(E F²)^2. Jensen therefore gives ||f||_4² <=1.5 sqrt(15)||f||_2², also for complex f by real/imaginary square triangle.

Let Z_b=int M_b²=z1^4 W1(U,V)>1.5767, since z1>=1.125 and W1>=1-.01566. The same exact formula at beta=2 gives int M_b⁴=z2^4 W2(U,V); z2<1.591 from its factorial series, |W2-1|<.257 by r_m(2)<=1/(m+1)!, so sqrt(int M_b⁴)<2.84. Hölder yields ||P2 M_b² P2||/Z_b <10.47. The trivial rank-one term gives lambda_max(B_b)>=Z_b. Minmax on (M_b 1)^perp gives the twist-uniform even local bound

    lambda_2(B_b)/lambda_max(B_b) <= r² 10.47 + r^4 exp(4)/1.5767 < .720.

Let phi_b(U) be the local left Perron vector, psi_b(U)=L_b(U)*phi_b(U)/sqrt(Lambda_b(U)) the normalized right singular vector. The exact full kernel for transverse slices U,U' factors as positive transverse kinetic and onsite weights times prod_b [L_b(U)L_b(U')*]. The fiberwise projector onto prod phi_b produces a scalar kernel with factors sqrt(Lambda_b(U)Lambda_b(U'))<psi_b(U),psi_b(U')>. These overlaps are strictly positive by positivity of the original mixed kernel. Excited sectors on either endpoint incur local operator norm sqrt(.720) per excited bond, by singular-value decomposition. The bound is uniform in fixed endpoint twists but summing all variable sectors and controlling the induced scalar interactions is open.

## 5. Next target

Control normalized, spatially coupled longitudinal excitation sectors without discarding the full physical ground. The exact compressed q and local dressed q do not imply the full-strip gap. A fortiori they do not prove uniform late-time filtered registered shear decay D(u+b)<=q D(u) in the continuum ordered limits.

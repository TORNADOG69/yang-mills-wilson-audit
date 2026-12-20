# SW: low-energy spectral weight of a local SU(2) source, uniformly in L

20 Dec 2026, SW track. Labels: PROVED, STANDARD, CHECKED (numerics), GUESS, OPEN. No gap claim.
Setting as R1-Two-Slice-Route (R1G): 4D SU(2) Wilson, t_p = ReTr U_p/2, d_p = 1 - t_p; ring P = L (isotropic) or vacuum
(spatial L^3, P -> inf). S local gauge invariant, mean zero (main case S = d_p - <d_p>, exposed link). sigma_S = spectral
measure of H~ = H - E_0 (H = -log T) in S Omega, normalized; g(n) = int e^{-n lam} dsigma_S, rho_n = g(n)/g(0).

## 0. Summary
1. **Target equivalent to (R1) (PROVED).** sigma_S([0,Lambda]) >= (rho_1 - e^{-Lambda})/(1 - e^{-Lambda}) and
   rho_1 >= e^{-Lambda} sigma_S([0,Lambda]). So "weight >= c below Lambda" is (R1) up to constants. Markov on H needs
   eps = int lam dsigma (OPEN, strictly stronger, H unbounded); Markov on 1 - T gives exactly the first inequality (circular).
2. **Proved inputs + one-link law: vacuous (PROVED).** S_0, S_1 have disjoint supports, so conditioning on all but one link
   gives Cov(S_0,S_1|G_l) = 0; one-link laws give no sign for C(1). Any route needs ~2% precision (below); the proved
   inputs are off by factors ~100 (Var lower) and >= 10^4 (Var upper). No nonvacuous rho_1 from them.
3. **New exact reduction (PROVED, any compact group, any L, beta):** for any box B containing supp S_0 u supp S_1,
   rho_1 >= 2 E Var(Y | G_B)/Var S - 1, Y = (S_0 + S_1)/2, G_B = sigma(links outside B).
   The numerator is a LOCAL object (conditional law in a fixed box); only Var S is global.
4. **Gaussian comparison (CHECKED, exact linear algebra):** the box version with all boundary-dependent terms dropped
   still gives 0.0072 / 0.0170 / 0.0184 at box half-width a = 1/2/3 (true Gaussian rho_1 = 0.01897).
5. **The single open estimate (UV):** Var(d_p) <= (1 + eps_U) * 0.375 beta^{-2} uniformly in L, beta >= beta_1, with
   eps_U + eps_L <= ~1.7% (a = 2) or ~1.8% (a = 3). Plus a local semiclassical bound (LV) with error eps_L (finite-
   dimensional, L-independent; GUESS-level provable, not written). (UV) <= sharp 1-loop response of the free energy to a
   plaquette-action deformation (Lemma VU, PROVED reduction; the asymptotics are OPEN, Balaban-type).
6. **Conditional result:** (LV)+(UV) with eps_L + eps_U <= 0.5% give rho_1 >= 0.0132 and sigma_S([0,6]) >= 0.0108,
   uniformly in L and beta >= beta_1. Not proved: (UV) is open.

**Continuum-limit role.** The registered order sends mesh -> 0 first, so beta -> inf at lattice scale with L -> inf. A
bound on sigma_S([0,Lambda]) uniform in L and beta >= beta_1 is a cutoff-uniformity (UV) input for the mark entropy D
(track 1, #284; Cor D3 needs gamma = log 1/rho_1 = o(L)). (UV) is exactly such a UV statement. It also holds for free
U(1) (it carries no gap information); its proof for SU(2) must handle the nonabelian large-field / curvature structure
(Bessel conditional laws, asymptotic freedom of the effective coupling). Gaussian numbers below are comparison only.

## 1. Lemma EQ. PROVED
X = e^{-lam} in (0,1] under sigma_S, E X = rho_1, E X^2 = rho_2, tau = e^{-Lambda}.
(a) rho_1 >= tau sigma(X >= tau) (Lemma TR). (b) rho_1 <= sigma(X >= tau) + tau(1 - sigma(X >= tau)), so
sigma([0,Lambda]) >= (rho_1 - tau)/(1 - tau). (c) X(X - tau) <= (1 - tau) 1{X >= tau}: sigma >= (rho_2 - tau rho_1)/(1 - tau).
(b) is sharp given rho_1 only (two atoms at tau-, 1). Every lower bound on low-energy weight is a lower bound on some rho_n
and conversely; there is no slack. Ring (P = L): g_P is a signed-energy mixture (w_nm >= 0, dE in R); (a) holds with
sigma_P((-inf, Lambda]), and Thm D2 / Cor D3 use ring rho_1 directly, so the reduction below is applied to ring rho_1.

## 2. Why the proved inputs and one-link laws cannot give rho_1. PROVED
(i) Let G_l = all links but one, l. If l not in supp S_0 then S_0 is G_l-measurable and Cov(S_0,S_1|G_l) = 0, so
Cov(S_0,S_1) = Cov(S_0, E[S_1|G_l]); E[S_1|G_l] is an explicit vMF/Bessel function (R1G Lemma VL), but its covariance with
S_0 is again a global two-slice correlation with no sign. Same for any conditioning not containing a box that joins supp
S_0 to supp S_1 (the tube of 4 temporal links at least).
(ii) Every decomposition has the form rho_1 = 2 Var(Y)/Var S - 1 (identity) and Var Y ~ 0.509 Var S at weak coupling, so a
lower bound on Var Y and an upper bound on Var S must be jointly sharp to 1.9% (= rho_G). Proved: Var(d_p) >=
3.71e-3 beta^{-2}(1 - 5.63/(beta - 1.67)) (true 0.38: factor ~100 low); Var(d_p) <= E d_p^2 <= (8(20.5 + 4.5 log beta))^2
beta^{-2} (>= 2.7e4 beta^{-2}). Plugging in: 2(3.7e-3/4)/2.7e4 - 1 < 0. Vacuous at every beta, L. (R1G Prop NG, sharpened.)

## 3. Theorem BR (box reduction). PROVED
For any probability measure, any sigma-algebra G and Y = (S_0 + S_1)/2 with Var S_0 = Var S_1 = Var S:
  Var Y = (1 + rho_1) Var S/2 (identity), Var Y >= E Var(Y|G)  =>  rho_1 >= 2 E Var(Y|G)/Var S - 1.   (BR)
With G = G_B and reflection symmetry about t = 1/2 (B symmetric), (BR) equals rho_B - delta_B(1 + rho_B), where
rho_B = E Cov(S_0,S_1|G)/E Var(S_0|G), delta_B = Var(E[S|G])/Var S (exact algebra; Cov(m_0,m_1) >= -Var m by C-S).
Restriction to good events (PROVED): Var(Y|G) >= P(A|G) Var(Y|A,G) for any event A, so large-field configurations in
B u dB may be discarded at the cost of P(A^c). By Cor FE (ring P = L, isotropic), P(d_q > e^2) <= (5.63/beta +
0.86 log beta/(L beta))/e^2 per plaquette, uniformly in L.

## 4. Gaussian comparison. CHECKED (block.py, fourier.py; exact sparse solves, not MC)
Abelian lattice Maxwell (beta = 1, one color; SU(2) at leading order = 3 copies, ratios unchanged). C(tau) = Cov(F_12(0),
F_12(tau e_0)) infinite volume: C00 = 0.5, C01 = 0.0688747 (midpoint Fourier, N = 32/48/56 agree to 1e-8);
rho_G = (C01/C00)^2 = 0.018975 (matches R1 notes and SU(2) MC 0.019-0.020). Box: t, x, y in [-a, 1+a], z in [-a, a],
G_B = outside links (Dirichlet); C_B = c^T Q_BB^+ c computed as (Q_BB + Grad Grad^T)^{-1} (kernel = interior gauge,
verified by dense eigenvalues at a = 1). For S = :F^2:, Var(S_0+S_1|G) = 4(C_B00^2 + C_B01^2) + 4 m^T C_B m >=
4(C_B00^2 + C_B01^2) for EVERY boundary datum, so b_loc := (C_B00^2 + C_B01^2)/C00^2 - 1 is a worst-case-local bound.
| a | links | C_B00/C00 | delta_B | rho_B | (BR) exact | b_loc (boundary terms dropped) |
| 1 | 560 | 0.99461 | 2.9e-5 | 0.01896 | 0.01893 | 0.00718 |
| 2 | 3564 | 0.99911 | 8.0e-7 | 0.01897 | 0.01897 | 0.01697 |
| 3 | 12480 | 0.99972 | 7.6e-8 | 0.01897 | 0.01897 | 0.01835 |
So the exterior carries < 0.03% of the plaquette field variance once a >= 3: the box captures essentially all of Var S.

## 5. The open estimate, isolated
(LV_B) [GUESS: finite-dimensional semiclassics, L-independent, not written] For beta >= beta_1 and every small-field
boundary datum on dB (all d_q <= e^2 = beta^{-1/2} near B), Var(Y | G_B) >= (1 - eps_L) 3 (C_B00^2 + C_B01^2) k_beta^2,
with k_beta^2 normalized so that the Gaussian Var d_p is 0.375 beta^{-2}. Large-field boundaries cost
P <= n_B (5.63 + o(1)) beta^{-1/2} by §3 (n_B ~ 10^4 plaquettes at a = 3, so beta_1 ~ 3e9/eps_L^2: explicit, huge).
(UV) [OPEN] Var(d_p) <= (1 + eps_U) 0.375 beta^{-2} uniformly in L, beta >= beta_1.
**Cor (CONDITIONAL on LV_B, UV).** rho_1 >= (1 - eps_L)(1 + b_loc)/(1 + eps_U) - 1. At a = 3 with eps_L + eps_U <= 0.005:
rho_1 >= 0.0132, hence by Lemma EQ(b) sigma_S([0,6]) >= 0.0108, uniformly in L, beta >= beta_1. Nonvacuous iff
eps_L + eps_U < 1.67% (a = 2) / 1.80% (a = 3).
**Lemma VU (UV <= free-energy response). PROVED.** Let 𝒫 be a symmetry class of plaquettes containing p (all of them on
the isotropic ring; spatial ones in the vacuum geometry), phi(s) = log Z(beta; s)/|𝒫| for the action beta sum_p t_p +
s sum_{q in 𝒫} (t_q - tau)^2, any real tau. phi is convex, phi'(0) = E(t_p - tau)^2 >= Var(d_p), so for every h > 0
  Var(d_p) <= [phi(h) - phi(0)]/h.
With s = sigma beta, 0 < sigma <= 1/8 (keeps t ~ 1 dominant), tau = 1 - 0.75/beta, the 1-loop value of the right side is
0.375 beta^{-2}(1 + O(sigma) + O(1/beta)). So (UV) follows from: (FD) [OPEN] |phi_L(sigma beta) - phi_L(0) -
Delta_G(beta, sigma)| <= eta sigma/beta uniformly in L, with eta <= ~1e-3 and Delta_G the Gaussian (1-loop) response:
the free-energy response to a fixed small plaquette-action deformation is 1-loop exact to relative 0.3%. Proved so far
(Lemma FE) controls phi itself only to O(1) absolute; (FD) is a UV-stability statement of Balaban type, not in the repo.

## 6. Status
- PROVED: Lemma EQ; one-link vacuity (§2); Theorem BR and its reflection form; good-event restriction; Lemma VU.
- CHECKED: Gaussian box table (§4); rho_G = 0.018975.
- GUESS: (LV_B) with explicit eps_L at explicit beta_1 (standard finite-dim Laplace, not written).
- OPEN: (UV) / (FD) uniformly in L; hence the requested bound. No rho_1 >= c proved here.
Files (sw_20261221): fourier.py (fourier.out), block.py (block123.out; block4.out if finished). Run:
OMP_NUM_THREADS=1 python3 fourier.py 48; OMP_NUM_THREADS=1 python3 block.py a [d]   (d = dense kernel check).

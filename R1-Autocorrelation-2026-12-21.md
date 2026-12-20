# (R1): one-step autocorrelation of the registered source, uniformly in beta and L

20 Dec 2026, R1-track. Labels: PROVED, STANDARD (cited), CHECKED (numerics, not proof), GUESS, OPEN. No gap claim.
Input: Mark-Entropy-Bound-2026-12-21.md §3 (Thm D2, Cor D3), §6; shear digest §1 (#64 source P_q, smear h, P = L).

## 0. Summary
1. **Lemma J (PROVED).** On the ring of any period P, rho_1 >= exp(-eps_P), eps_P = <[S,[H,S]]>_P / (2<S^2>_P),
   H = -log T. In the vacuum, eps = <S Omega,(H-E_0) S Omega>/||S Omega||^2: the vacuum-relative energy, as §6 asks.
   Log-convexity also makes the first step the STEEPEST (gamma >= any effective mass), so (R1) is a UV statement.
2. **Prop FF (PROVED).** Free (linearized) lattice gauge field, and any mixture of such Gaussians over
   time-independent flat backgrounds: a source of Wick degree <= k in the field has
   rho_1 >= e^{-k w_max} (single-slice) and f(1)/f(0) >= e^{-2k w_max} (cell form of Thm D2),
   w_max = arccosh 7 = 2.634, **for every beta, L, P**. For the quadratic plaquette source: e^{-5.27} = 0.0052.
3. **CHECKED.** Exact Gaussian value for the centered plaquette composite: 0.0189-0.0190 at all L = 4..32, P = L or
   infinity; 2x2 composite smear 0.0182. SU(2) heat bath (vf-wt, 6^4, beta 4-32): 0.019-0.020 and 0.020.
   So the SU(2) weak-coupling rho_1 is the Gaussian one to MC accuracy.
4. **(R1) as literally stated (uniform over all beta > 0) is FALSE** (PROVED-level via standard cluster expansion,
   CHECKED): rho_1 = (I_2(beta)/I_1(beta))^4 (1 + o(1)) ~ (beta/4)^4 -> 0 as beta -> 0 for the single plaquette.
   It must be read as uniform over beta >= beta_0 (the regime of Thm EN). At small fixed beta it is L-uniform.
5. **Obstruction (CHECKED exactly, L-independent).** 2+1D Z2: rho_1 ~ e^{-4 beta} at large beta, identical to 4
   digits on 2x3, 2x4, 3x3, 3x4 tori. So RP + locality + bounded source cannot give beta-uniformity; a proof must use
   the continuous group (soft modes keep eps = O(1)). Z2 still has gamma = O(beta) independent of L.
6. **OPEN.** SU(2) at large beta uniformly in L: reduces to an L-uniform Gaussian approximation (GA) of the local
   two-slice law (a Balaban-type UV statement). Fixed-beta L-uniformity reduces to strict OS positivity (SP).

## 1. Definitions (as in Mark §3)
T > 0 the physical transfer (strictly positive kernel, Osterwalder-Seiler), Z = Tr T^P, H = -log T, <X>_P = Tr(X T^P)/Z.
Single-slice source: S real, bounded, gauge invariant function of one slice, S_c = S - <S>_P,
  g(tau) = Tr(S_c T^tau S_c T^{P-tau})/Z = sum_{n,m} w_nm e^{-tau(E_m - E_n)}, w_nm = |S_nm|^2 e^{-P E_n}/Z >= 0,
  rho_1 := g(1)/g(0) = E[S_c(0) S_c(1)]/E[S_c^2]   (connected ring two-point ratio, = B(1)/B(0) type).
Cell source (P_q has temporal plaquettes, h has time extent): A = cell kernel with S inserted, length ell,
  f(t) = Tr(T^{2(H'-ell-t)} A T^{2t} A*)/Z (H' = P/2), rho_cell := f(1)/f(0) (one guard unit = two steps).
  f(0) is the adjacent-cell (zero-guard) correlation, NOT the contact variance E|S|^2 (which has contact terms for
  F_{0i}; those enter only c_0 of Cor D3). (R1) for the registered source means rho_cell >= e^{-o(L)}.

## 2. Lemma J. PROVED
For tau in [0,P], g is a nonnegative combination of exponentials, so by Jensen on the probability weights w_nm/g(0):
  rho_1 = sum w e^{-dE}/sum w >= exp(-sum w dE/sum w) = exp(g'(0+)/g(0)) = e^{-eps_P},
  eps_P = <S_c [H,S_c]>_P/<S_c^2>_P = <[S_c,[H,S_c]]>_P/(2<S_c^2>_P)  (rho_P commutes with H).
Same for f with factor 2. Remarks. (i) eps >= gamma always, so bounding eps is at least as hard as (R1).
(ii) Secant slopes of a convex function increase, so (1/tau) log(g(0)/g(tau)) is nonincreasing: rho_1 is the
smallest step ratio, and no long-distance (midpoint, gap) information can bound it from below.
(iii) eps is not local: -log T is a BCH series in V^{1/2} K V^{1/2}. The naive local substitute (kinetic term
of V^{1/2}) is extensive (Mark §6). The Doob identity 1 - rho_1 = E(S_0 - S_1)^2/(2 E S^2) is exact, but with
rho_1 ~ 0.02 any proof through an upper bound on E(S_0 - S_1)^2 needs 2% relative precision: not a viable route.
CHECKED (z2_rho1.py): e^{-eps} <= rho_1 in every Z2 run; tight in the vacuum (P = 40), looser at P = L = 3.

## 3. Prop FF (Gaussian and Gaussian mixtures). PROVED
Setting: Wilson action expanded to second order, SU(2) -> three copies of lattice Maxwell, temporal gauge,
Gauss projection. Per transverse mode of M = curl^T curl (eigenvalue m in [0, 4 d_s] = [0, 12]) the kernel
exp(-beta/2 (x-x')^2 - beta m/4 (x^2+x'^2)) is an oscillator with cosh w = 1 + m/2 (STANDARD), so w <= w_max.
Longitudinal modes are killed by the Gauss projection; zero modes factor out of every ratio (S depends on F only).
Proof. Each field operator is linear in a, a^dagger, so it changes the energy by at most w_max. A Wick monomial of
degree j (centering adds degree 0), and any cell kernel built from T-powers and <= k field insertions (F_{0i} =
A_i(t+1) - A_i(t) is two linear insertions), has A_nm = 0 unless |E_m - E_n| <= k w_max. Termwise,
  g(1) = sum w_nm e^{-(E_m-E_n)} >= e^{-k w_max} g(0),  f(t+1) = sum |A_nm|^2 l_n^{..} l_m^{2t+2} >= e^{-2k w_max} f(t).
beta scales out of the field, P and L enter only through the weights. QED.
Mixtures (finite L, beta -> infinity: fluctuations around flat connections). Covariant lattice Laplacians in a flat
background still have 0 <= M <= 12, so each component obeys FF. With a time-independent label c and component means
m_c: g(tau) = E_c[g_c(tau)] + Var_c(m_c), hence rho_1 >= min(min_c rho_c, 1). PROVED.
Non-polynomial sources (the true P_q is a trigonometric polynomial in A): Jensen gives
rho >= exp(-w_max <|dN|>_w) with dN the change of quantum number; <|dN|>_w = k + O(1/beta) for a source whose leading
Wick part has degree k. GUESS (not computed). P_q has k = 2 (q is quadratic in field strengths).
CHECKED (gauss_rho1.py, gauss_smear.py): rho_1(:F_12^2:) = (C(1)/C(0))^2 = 0.0191 (L=P=4), 0.0189 (6), 0.0190
(8..32, P = L and P = inf); linear field F: 0.137-0.138 >= e^{-w_max} = 0.072; 2x2 composite smear 0.0182-0.0183.
Lemma J value e^{-eps} = 0.0167 (tight to 12%). MC SU(2) (mc_rho1_b*.out, 6^4): 0.019, 0.020 (smear).

## 4. Strong coupling: (R1) is not uniform down to beta = 0
STANDARD (Osterwalder-Seiler cluster expansion, beta < beta_ce): for one centered spatial plaquette, the leading
connected graph between slices 0 and 1 is the tube of 4 temporal plaquettes, so rho_1 = u^4 (1 + O(u)),
u = I_2(beta)/I_1(beta) ~ beta/4, L-uniformly. Hence gamma(beta) = 4 log(1/u) + O(1) -> infinity as beta -> 0.
For P_q (which also has temporal field strengths) the power is the minimal connecting surface; still O(log 1/beta).
CHECKED: Z2 exact (z2_3x3.out): rho_1 = 6.214e-6, 9.774e-5, 1.467e-3 vs tanh^4 = 6.229e-6, 9.868e-5, 1.518e-3 at
beta = 0.05, 0.1, 0.2. SU(2) MC 4^4, 3000 sweeps: beta = 1: 0.002-0.005 (u^4 = 0.0033); beta = 2: 0.029-0.033
(u^4 = 0.035); error about 0.002.
Consequence for Cor D3: harmless, since Thm EN is used at beta >= ~900; but "uniformly in beta" must mean beta >= beta_0.

## 5. Discrete-group obstruction (Z2). CHECKED (exact transfer matrix)
2+1D Z2, isotropic, centered single plaquette, P = 40: rho_1 = 3.37e-4, 4.54e-5, 6.14e-6 at beta = 2, 2.5, 3, i.e.
rho_1 ~ e^{-4 beta} (vortex pair, two plaquettes at 2 beta each), and the SAME 4 digits on 2x3, 2x4, 3x3, 3x4.
So Z2 satisfies every abstract input used so far (RP, positive kernel, locality, bounded path insertion,
L-independence) and still has gamma = 4 beta -> infinity. Any beta-uniform proof must use that SU(2) is a
continuous group (spectrum of the local excitations stays below 2 w_max because of soft Gaussian modes).
For a Z2-like gamma = O(beta), Cor D3's condition L >> beta(1 + gamma) becomes L >> beta^2.

## 6. What is left, precisely
(GA) [OPEN] For beta >= beta_0 and all L (P = L), the two-slice (two-cell) joint law of the finitely many rescaled
local variables sqrt(beta)(link log-coordinates in supp S) is within delta(beta) -> 0 of a Gaussian mixture of the
§3 class, in a sense controlling the centered second moments of S and their one-step covariances (uniform
integrability after rescaling by beta^{k/2}). Conditional Prop (PROVED given GA): rho_1(SU(2)) >= e^{-2 w_max}
- delta'(beta), so gamma <= 5.27 + o(1) single-slice, gamma_cell <= 10.54 + o(1). With §4 this gives
sup_{beta >= beta_0, L} gamma < infinity, i.e. (R1) with rho_1 >= c > 0. (GA) at fixed L and beta -> infinity is
semiclassical (Laplace method with flat-connection moduli; GUESS-level standard, not written out) and gives
liminf_beta rho_1(beta, L) >= e^{-2 w_max} at each fixed L, which is the wrong order of limits. L-uniform (GA) is
the Balaban-type UV stability input; it is not in the repo.
(SP) [OPEN, soft] Fixed beta. If every translation-invariant RP Gibbs limit mu of the ring laws has
E_mu[S_c(0) S_c(1)] > 0, then sup_L gamma(beta, L) < infinity. Proof of the reduction (PROVED): local weak
compactness (SU(2) compact), DLR and RP pass to limits; Var_mu S >= E Var(S | outside block) >= v_beta > 0 by DLR
with positive conditional densities; so a sequence with rho_1 -> 0 gives a limit state with E_mu[S_0 S_1] = 0.
By OS Cauchy-Schwarz, (SP) fails iff E_mu[S_c(1) | F_{t<=0}] = 0 a.s. Not closed here; gives no beta-uniformity.

## 7. Status
- PROVED: Lemma J; first-step-steepest remark; Prop FF (Gaussian and flat-background mixtures, all beta, L, P);
  mixture lemma; reductions of (R1) to (GA) (beta-uniform) and of fixed-beta L-uniformity to (SP).
- STANDARD: strong-coupling rho_1 = u^4(1 + O(u)) L-uniformly (cluster expansion), so (R1) fails uniformly near 0.
- CHECKED: Gaussian 0.019 = SU(2) MC 0.019-0.020 (beta 4..32); strong-coupling MC; Z2 exact e^{-4 beta}, L-flat.
- GUESS: <|dN|> = k + O(1/beta) for trigonometric P_q; fixed-L semiclassical limit.
- OPEN: (GA) uniformly in L (the real content of (R1)); (SP).

Files (r1_20261221): gauss_rho1.py (gauss.out), gauss_smear.py (gauss_smear.out), z2_rho1.py (z2_3x3.out,
z2_Lscan.out), mc_rho1_copy.py (copy of vf-wt d_20261221/mc_rho1.py; mc_L4_b1.0.out, mc_L4_b2.0.out).
Run: python3 gauss_rho1.py; python3 gauss_smear.py; OMP_NUM_THREADS=1 python3 z2_rho1.py 3 3;
python3 -I mc_rho1_copy.py 4 1.0 3000 7.

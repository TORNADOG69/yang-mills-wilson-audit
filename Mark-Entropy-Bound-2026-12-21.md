# Bounding D(nu_C||mu_C) for the registered forecast h = J/K (input to JT Thm EN)

21 Dec 2026, D-track. Labels: PROVED, STANDARD (cited), CHECKED (numerics, not proof), GUESS, OPEN. No mass-gap claim.
Inputs read: JT note (vf-wt), #283 (marked folded center Ising), #282 (quotient derivative, §2-§3), #281, #250/#246
(antipodal two-cut marginal tails), #239-type one-cut moments.

## 0. Summary

1. **The forecast is a conditional expectation, so it is pointwise bounded (PROVED).** For a path insertion S (bounded
   function of the cell's links, any sign, complex allowed) J = T^s A T^r is the positive-path integral with S inserted,
   so h = J/K = E_mu[S | C] and |h| <= ||S||_inf on EVERY cut pair. The "K small on rare cuts" worry does not arise for
   path insertions; it arises only for kernel insertions that force rare transitions (#282 §3 type), see §4.
2. **Contact / sup reduction (PROVED).** D <= log Lambda_inf, Lambda_inf = ||S||_inf^2/||h||^2_mu, and without any sup,
   D <= t'[log Lambda_2 + (1/t) log kappa_2t] for every t > 1, Lambda_2 = E_mu|S|^2/||h||^2_mu, kappa_2t = E|S|^2t/(E|S|^2)^t.
   So D costs only the LOG of the contact/separated ratio that #282 §2 needed to be O(1).
3. **Log-convex separation bound (PROVED).** ||h||^2_mu = g(tau) is a ring two-point function of the source, log-convex
   in the separation. Hence log Lambda <= (local constant) + tau * gamma, gamma = log(1/rho_1), rho_1 the one-step
   temporal autocorrelation of the source. With tau <= P/2 and the isotropic registered geometry (P = L):
   **D <= c_0 + (L/2) gamma = O(L) = o(N_e/L_min) = o(L^2)**, provided gamma = o(L) and c_0 = o(L^2).
4. **CHECKED:** SU(2) heat bath (6^4, beta = 4, 8, 16, 32): rho_1 = 0.020 +- 0.002 for the spatial plaquette deficit,
   adjoint character, and a 2x2-smeared version, flat in beta, so gamma ~ 3.9. Ising-cylinder toy: D itself is O(1),
   flat in the cut area N (4..10) and saturating in the guard r, while the proved bounds grow linearly in r.
5. **Obstruction (PROVED, abstract):** for kernel-bounded (non-path) insertions D = 2 log(1/(H eps)) + O(1) in the #282 §3
   two-state model; eps = e^{-cN} makes D ~ cut area. So the bound must use that the registered mark is a path insertion
   (or an equivalent kernel-domination constant), plus a local one-step input.
6. **OPEN:** a proof that rho_1 >= e^{-o(L)} (better: rho_1 >= c > 0) uniformly in beta for the registered source; a
   separation-independent D = O(1) (what the toys show). LSI/hypercontractivity routes need SZZ strong coupling only.

## 1. Setting and the conditional-expectation form

T = positive self-adjoint physical transfer with strictly positive kernel (STANDARD, Osterwalder-Seiler 1978), H = P/2,
K = T^H, mu = K^2/Z on the two antipodal cuts C = (C1, C2), Z = Tr T^P. Cell of length ell, A = kernel of the cell with
the registered smeared source S inserted (a fixed signed combination of bounded plaquette polynomials over the cell's
links; "path insertion"). Then J(C1,C2) = int e^{-S_arc(w)} S(w) dw over arcs from C1 to C2, K = same with S = 1.
Under the ring law, given C the two arcs are independent and arc 1 has law e^{-S_arc} dw / K. Hence
  h(C) = J/K = E_mu[S | C],  |h|^2 <= E_mu[|S|^2 | C] =: v(C) <= ||S||_inf^2   (conditional Jensen).     (1.1)
This is #282 §2's pointwise Cauchy-Schwarz |J|^2 <= K J_2 read as a conditional expectation. ||h||^2_mu = ||J||_HS^2/Z.

## 2. Thm D1 (sup and contact bounds). PROVED

Let g = dnu/dmu = |h|^2/||h||^2. (a) D = E_nu log g <= log sup g <= log Lambda_inf.
(b) By (1.1), g <= Lambda_2 g_2 with g_2 = v/E_mu v (a probability density for mu), so
  D <= log Lambda_2 + E_nu log g_2 = log Lambda_2 + (1/t) E_nu log g_2^t <= log Lambda_2 + (1/t)[D + log E_mu g_2^t]
by the Gibbs variational inequality, and E_mu g_2^t <= kappa_2t by conditional Jensen. Rearranging,
  D <= t' log Lambda_2 + (t'/t) log kappa_2t,   1/t + 1/t' = 1.      (t = 2: D <= 2 log Lambda_2 + log kappa_4.)  QED
Remarks. (i) kappa_2t is a single-cell moment ratio of the source under the ring law (Gaussian-like at weak coupling:
kappa_4 ~ 3). (ii) Lambda_2 is exactly #282 §2's contact/separated ratio; Thm D1 needs only its logarithm.

## 3. Thm D2 (log-convex separation). PROVED

Case of a single-slice source (S a bounded function of the links of one slice inside the cell, distances ell_1, ell_2 to
the cell ends): with tau_Y = 2(r + ell_2), tau_X = 2(s + ell_1), tau_X + tau_Y = P,
  ||h||^2_mu = g(tau_Y),  g(tau) := Tr(S T^tau S* T^{P-tau})/Z = sum_{n,m} |S_nm|^2 lambda_n^{P-tau} lambda_m^tau / Z.
g is a nonnegative combination of exponentials in tau, hence log-convex on [0, P] (zero eigenvalues only raise g(0),
which keeps convexity), and g(tau) = g(P - tau). Convexity of log g above its chord on [0, 1] gives, for 1 <= tau <= P,
  g(tau) >= g(0) rho_1^tau,  rho_1 := g(1)/g(0) = E[S(0) S*(1)]/E|S(0)|^2   (one-step autocorrelation; centered S).
With tau = min(tau_X, tau_Y) <= P/2 and Thm D1:
  D <= log(||S||_inf^2/E|S|^2) + tau gamma,   D <= 2 tau gamma + log kappa_4,   gamma := log(1/rho_1).        (3.1)
General cell source (smeared in time inside the cell): f(t) := Tr(T^{2(H-ell-t)} A T^{2t} A*)/Z is log-convex in the guard
t on [0, H - ell], ||h||^2 = f(r), so ||h||^2 >= f(0)(f(1)/f(0))^r, and the same holds from the s-end. Then
D <= log(||S||_inf^2/f(0)) + min(r,s) log(f(0)/f(1)). Both f(0), f(1) are zero-guard ring correlations of the cell. QED

**Cor D3 (input to Thm EN). PROVED given the hypotheses named.** In the registered isotropic geometry (side = period, P = L,
N_e = 3L^3, L_min = L), Thm EN with m = L gives the mark term
  2 C* L D/(N_e log(1/(lambda rho_F))) <= 2 C* [c_0 + (L/2) gamma]/(3 L^2 log(1/(lambda rho_F))) = O(gamma/L + c_0/L^2),
c_0 = log(||S||_inf^2/E|S|^2) (or log kappa_4 with 2gamma). So E_nu U_min/N_e = O(1/L) + Thm EN's beta^{-N} terms, i.e. the
center part of #283 is O(beta^{-1}) once L >> beta(1 + gamma), PROVIDED gamma = o(L) and c_0 = o(L^2) along the sequence.
c_0: for a smear of N_sm plaquettes, ||S||_inf <= ||c||_1 sup|P_q| and Var S ~ ||c||_2^2 beta^{-2} (GUESS: needs a
variance lower bound, i.e. registered nondegeneracy), so c_0 = O(log beta + log N_sm) = O(log L). Uniformity in the cutoff
therefore reduces to a single local statement: **(R1) rho_1 >= e^{-o(L)} for the registered source, uniformly in beta.**

## 4. Obstructions and what they show. PROVED (abstract)

**Prop O3 (kernel insertions).** #282 §3: X = 2x2 swap, T = I + eps X, A = c X with c = (T^ell)_12 (so |A| <= T^ell
entrywise, a "bounded insertion"). Then K_12 ~ H eps, mu(off-diagonal) ~ (H eps)^2, J ~ c X so nu(off-diagonal) -> 1;
data processing gives D >= log(1/(H eps)^2) - O(1), and D <= log M_inf gives the matching upper bound:
D = 2 log(1/(H eps)) + O(1). With eps = e^{-cN} (e.g. a rigid block of N cut spins flipping together) D ~ 2cN, the cut
area. For kernel insertions the analogue of (1.1) is |h| <= c_inf := sup|A|/T^ell and the bound is
D <= log(c_inf^2/f(0)) + r log(f(0)/f(1)); here the whole cost sits in c_inf^2/f(0) = (ell eps)^{-2}, i.e. in a FORCED
rare transition. The registered shear is a path insertion (c_inf = ||S||_inf), so this obstruction does not apply.
**Non-obstruction (CHECKED, abstract_obstruction.py).** A non-local positive T = Pi + e^{-cN}(I - Pi) (Pi = projector on
constants, positive kernel) with S = sigma_0 has rho_1 = e^{-cN}, so (3.1) is weak, yet D = log 2 exactly in the limit
(J is dominated by the one-sided terms delta^r Pi S + delta^s S Pi, h ~ S(C1) + S(C2)). So small rho_1 alone does not make
D large; (3.1) is an upper bound, loose in r.

## 5. Checks. CHECKED (not proofs)

ising_D.py / ising_r.py: 2D Ising cylinder, row of N spins = cut, J = T^s S T^r, S = sigma_0 or centered sigma_0 sigma_1.
- All proved inequalities hold: D <= log M_inf <= log Lambda_inf <= (3.1) and D <= 2 log Lambda_2 + log kappa_4.
- D vs cut area N = 4,6,8,10 at fixed s = r: flat. K = 0.3: 0.51-0.54 (sigma, s = 2); critical K = 0.4407: 0.07-0.12;
  ordered K = 0.6, energy source: 4.2, 5.5, 4.6 (a local defect cost, not area growth; log M_inf grows 4.6 -> 11.3 with N,
  so sup-type bounds overestimate on rare cuts while D does not).
- D vs guard s = r = 1..12 (N = 8): saturates (K = 0.3 energy: 0.71 -> 1.10) while log Lambda_inf grows 4.0 -> 33.9.
mc_rho1.py (SU(2) heat bath, 6^4, 400 sweeps, time axis 3): one-step connected autocorrelation of the centered spatial
plaquette deficit, its adjoint character, and 2x2 smears: rho_1 in [0.019, 0.024] at beta = 4, 8, 16, 32, flat in beta
and in smearing; gamma ~ 3.9. Heuristic (GUESS): weak-coupling modes have lattice energies <= omega_max =
2 asinh(sqrt 3) ~ 2.63, quadratic composites <= 2 omega_max, so rho_1 >~ e^{-5.3} = 0.005, consistent.

## 6. Why the other tools do not close (R1) or give D = O(1)

- Hoelder/Jensen D <= q' log M_q: M_q needs E|h|^{2q} = int |J|^{2q} K^{2-2q}/Z, a negative power of K; Schatten
  (#250/#282 §2) bounds marginals v_X in L^q, not h on the joint law. Via (1.1), M_q <= kappa-type * Lambda_2^q: same as D1.
- LSI/hypercontractivity (D <= (c_LS/2) Fisher(h)): Fisher information is #282 §1's endpoint-gradient budget summed over
  all cut links, and a uniform LSI for mu_C is known only at strong coupling (SZZ-type), not at beta >= ~900 where Thm EN
  applies. Not usable here.
- Naive Jensen for rho_1 (rho_1 >= exp(-mean one-step energy)) with T = V^{1/2} e^{-Kin} V^{1/2} pays the kinetic
  energy of V^{1/2}, which is extensive (area). A proof of (R1) must measure energy relative to the vacuum (Doob
  transform: 1 - rho_1 = E|S(0) - S(1)|^2/(2E|S|^2) exactly, but a LOWER bound on rho_1 needs control of the vacuum-relative
  spectral weight of S near lambda/lambda_0 ~ 0). OPEN.
- Localization of h in the far cut links: not needed for o(L^2); would be needed for D = O(1) at P = L. OPEN.

## 7. Status

- PROVED: (1.1) |h| <= ||S||_inf (path insertions); Thm D1; Thm D2 and (3.1); Cor D3 reduction (D = O(L) = o(N_e/L_min)
  given (R1) and c_0 = o(L^2)); Prop O3 (area-size D for kernel insertions).
- CHECKED: rho_1 ~ 0.02 flat in beta (SU(2), small lattice); Ising toy D = O(1) flat in area, saturating in r; abstract
  non-local example D = log 2.
- GUESS: rho_1 >= c > 0 uniformly in beta for bounded-degree registered sources; c_0 = O(log beta + log N_sm);
  true D = O(1) (separation independent) for the registered forecast.
- OPEN: proof of (R1); separation-independent D bound. Not claimed: other #283 terms, q < 1, or a gap.

Files: d_20261221/{D.md, ising_D.py, ising_r.py, ising_sig.out, ising_r.out, mc_rho1.py, mc_rho1_b*.out,
abstract_obstruction.py, abstract_obstruction.out}. Run: OMP_NUM_THREADS=1 python3 -I ising_D.py sig|en;
python3 -I mc_rho1.py L beta sweeps seed.

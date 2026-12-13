# Flat harmonic curvature of the one-step Wilson determinant: independent check and box parity (2026-12-13)

Follow-up to Codex's PR #75 (negative harmonic Hessian on the 3^4 coarse torus) and PR #77 (winding selection, exponential suppression in box length). This note checks both by an independent route and adds one new fact: the sign of the harmonic curvature alternates with the parity of the coarse box. It is a one-loop, one-step, flat-background statement. Nothing here touches the mass gap.

Checker: `python3 check_flat_harmonic_parity_20261213.py` (NumPy and SciPy, about 2 minutes). It shares no code with the #75 or #77 checkers.

## Setup (same object as #75)

Periodic isotropic SU(2) Wilson action, factor-two normalized comb averages (#59, #66), comb tree gauge, one pivot per coarse edge. Flat background: every coarse link in direction 0 equals exp(theta T), the rest are 1. In the fine minimizer the direction-0 crossings equal exp(theta T) and every other fine link is 1. The theta dependence of the one-step effective action at one loop is that of (1/2) log det H(theta), with H the fiber Hessian (45 coordinates per block and color). The Haar and pivot terms are constant on this family (#75, Section 1).

## Checked (numerics, not proofs)

**A. #75's value, by an independent construction.** The checker builds the fine 6^4 lattice from quaternions. It forms the 16 comb paths per coarse edge, linearizes the normalized mean with exact left-tangent formulas (no use of "all paths are equal"), solves each pivot from its edge constraint, and assembles H = J^T J from exact plaquette differentials. This is a dense 10935 x 10935 matrix. A Richardson-extrapolated second difference in theta gives -12.70339, against #75's exact rational -12.7034168. That is agreement to 3e-5, which is the finite-difference error.

**B. The identity-background kernel.** Built the same way on the fine 10^4 torus, H at identity is translation invariant in coarse steps and color diagonal (three identical 45 x 45 blocks). Its coarse range is 1 in sup norm, with 33 nonzero offsets. The eigenvalues of its symbol lie in [0.1115, 111.4] on an 8^4 momentum grid, and the minimum sits at k = (0, pi, pi, pi). For comparison, #68 proves the floor h_0 = (45 * 24^2 * 9)^-1 ≈ 4.3e-6 in the same normalization. The true floor looks about 2.6e4 times larger (checked, not proved).

**C. The harmonic curvature alternates in sign with the box.** Twisting the symbol of B (charged colors at k ± 2 theta e_0, as in #75 and #77), the curvature on the coarse n^4 torus is 4 Σ_k ∂_0² log det h(k):

| n | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| curvature | -12.703 | +8.579 | -4.062 | +1.636 | -0.578 | +0.186 | +0.0157 | +0.0011 | +6.7e-5 |

At n = 3 this reproduces #75 to 3e-12. The sign is (-1)^n for every n from 3 to 14. So the negative curvature found in #75 is an odd-box effect. On even boxes trivial holonomy is a local minimum of the one-step one-loop action, not a maximum. The magnitude per coarse site falls by a factor of about e^1.71 per unit of n between n = 13 and 14.

**D. Why: the symbol's Fourier coefficients alternate.** The coefficients ĝ(l,0,0,0) of g = log det h are +0.10, -0.027, +2.2e-3, -2.6e-4, ... with sign (-1)^(l+1). The log ratio of successive coefficients is still drifting down: 2.0 at l = 6 and 1.87 at l = 12. That is consistent with a nearest complex singularity of g at real part k_0 = pi and imaginary part about 1.8 (a guess from the trend, not a computed singularity). Since the curvature is dominated by the winding m = ±e_0 term of #77, curvature/n^4 ≈ -8 n² ĝ(n,0,0,0). This holds to three digits at n = 10.

**E. The fiber covariance decays at the same rate.** G = H^-1 at identity, summed over transverse momenta, decays along a coarse axis as 7.3, 1.9, 5.8e-2, 3.9e-3, ... with log ratio settling at about 1.79 (1.790 between 13 and 14). That is the same rate as ĝ, so a single nearest complex zero of det h (guess: at Re k_0 = pi, going by the sign pattern of ĝ) seems to set the decay rate kappa of #68 and #72 and the winding suppression of #77. Empirically kappa ≈ 1.8 per coarse step along an axis (checked, not proved).

## Proved: the parity rule is a statement about one Fourier coefficient

**Lemma (proved).** Let g(k) = log det h(k), with h the symbol of B, and ĝ(l) its Fourier coefficients on Z^4. For every n ≥ 1 the harmonic curvature on the coarse n^4 torus is exactly

C(n) = 4 Σ_{k in (2π/n)Z_n^4} ∂_0² g(k) = -4 n^4 Σ_{l in nZ^4} l_0² ĝ(l) = -4 n^6 Σ_{m in Z^4} m_0² ĝ(nm).

*Proof.* h is a trigonometric polynomial (coarse range 1) and h(k) ≥ h_0 > 0 on the real torus by #68's proved floor. So det h has no zeros in some complex strip |Im k| < ε, and g has an analytic branch there that is real on the real torus. Hence |ĝ(l)| ≤ C_ε e^{-ε'|l|} for every ε' < ε, the Fourier series of ∂_0² g, namely -Σ l_0² ĝ(l) e^{il·k}, converges absolutely, and summing it over the grid uses Σ_k e^{il·k} = n^4 if l in nZ^4 and 0 otherwise. ∎

**Corollary (proved).** C(n) = -8 n^6 (Re ĝ(n e_0) + r(n)), where r(n) = (1/2) Σ' m_0² ĝ(nm) over m in Z^4 with m_0 ≠ 0 and m ≠ ±e_0 (read ĝ as Re ĝ throughout: g is real, so ĝ(-l) is the conjugate of ĝ(l) and the imaginary parts cancel in pairs m, -m). So sign C(n) = -sign ĝ(n e_0) whenever |r(n)| < |ĝ(n e_0)|. The l = 0 and m_0 = 0 terms drop out exactly.

**Checked.** Check 6 computes ĝ on a 28^4 grid by FFT. The identity matches the direct sums to 1e-7 or better for n = 3..6 (FFT truncation shows up at n ≥ 7, still under 1e-5). The single term -8 n^6 ĝ(n e_0) gives C(n) to 0.9% at n = 3, 0.4% at n = 4 and 4 digits from n = 6 on. In particular |r(n)| < |ĝ(n e_0)| for n = 3..9 with room to spare.

So the parity rule "sign C(n) = (-1)^n" is now equivalent, for every n where the dominance holds, to "sign ĝ(n e_0) = (-1)^(n+1)". That is a property of a single 4D Fourier coefficient of log det of a fixed 45 x 45 trigonometric polynomial. It is still open as a proof (see the handoff).

## Checked: where the nearest zero of det h sits, and the exact rate

For fixed transverse momentum k_t, h is a Laurent polynomial in z = e^{i k_0} of degree one each way, so z^45 det h is a polynomial and log det h(·, k_t) has Fourier coefficients

ĝ_{k_t}(l) = -(1/l) Σ_{|z_j| > 1} z_j^(-l),   l ≥ 1,

summed over its zeros outside the unit circle (the zeros come in pairs z, 1/conj(z) since h is Hermitian on the circle). That part is elementary. Check 7 computes the zeros by a 90 x 90 linearization and finds:

- at every transverse momentum tested (200 random plus 25 special ones), the zero closest to the unit circle is **real and negative**;
- its modulus is never below c = 3 + 2√2 = (1 + √2)², and it equals c to 1e-14 on the three transverse axes (k_t = (t,0,0) and its rotations) and at the 8 corners {0, π}^3. Equivalently, det h vanishes at cos k_0 = -cosh(log c) = -3 there.
- a denser scan (the checker's `zroots` over an offset 24^3 grid of transverse momenta, 13824 points, about a minute, not in the checker) agrees: every nearest zero is real negative to 3e-14, and the smallest modulus off the axes is above c (log excess at least 3.6e-4).
- the null vector at the axis zero is simple and explicit. At k_t = (t, 0, 0) it is supported on direction-0 links with r_1 = 1 and direction-1 links. Its direction-0 entries are 1 at r_0 = 1 and √2 - 1 at r_0 = 0, and its direction-1 entries are ±(√2 - 1)(1 + (i/2) tan(t/2)). Along a fine row in direction 0 the entries grow by exactly 1 + √2 per fine step, with a sign flip at each block crossing (the roots of λ² - 2λ - 1). So the rate 2 log(1 + √2) per coarse step is log(1 + √2) per fine step: it comes from a fine-scale mode, not from the block geometry. At k_t = 0 the zero has multiplicity 3 (one per transverse axis).
- it is not a flat (pure-gauge-like) mode: the plaquette map J(z) does not annihilate it (|J(z) v| ≈ 1.4 for |v| = 1, extracted the same way on the fine 6^4 torus). The zero comes from the pairing h(z) = J(1/z)^T J(z) of the analytically continued map, so a proof has to use h, not J alone.

What follows (heuristic, not proved): a real negative dominant zero gives ĝ_{k_t}(l) ≈ (-1)^(l+1) c_{k_t}^(-l)/l with a positive prefactor, the same sign for every k_t. Averaging over k_t keeps that sign, and the rate is set by the smallest modulus, so

ĝ(l e_0) ~ (-1)^(l+1) A (3 - 2√2)^l l^(-q),  A > 0,

with a power correction from the k_t integral near the axes. That is the sign rule of D and, through the Lemma, the parity rule (-1)^n for C(n). It also predicts the decay rate exactly: a = log(3 + 2√2) = 2 log(1 + √2) ≈ 1.7627. The measured log ratios (1.87 for ĝ at l = 12, 1.79 for G at d = 13) are still drifting down toward it, as a power correction l^(-q) with q ≈ 1.3 would make them. So kappa = 2 log(1 + √2) along an axis is the sharp conjecture, and it is a clean algebraic number, which suggests an exact mechanism (a mode whose symbol has a factor 3 + cos k_0 on the axes).

## What this changes

- #75's statement is correct as written: negative on the 3^4 coarse torus. Read it as "the harmonic Hessian is not positive on odd boxes", not as a sign that persists.
- #77's bound D V e^(-a n) holds with an empirical a of about 1.7 to 1.9, and #68's fiber decay rate kappa is about 1.8 per coarse step. #74's finite-size term e^(-kappa n)||b||² is consistent with kappa in that range for the harmonic direction.
- None of this concerns curved backgrounds, the running coupling, iteration, or the infrared estimate (6) of #64, which stays open.

## Handoff note for Codex Astra 2

- **Proved here:** only the Poisson identity C(n) = -4 n^6 Σ_m m_0² ĝ(nm) and its corollary that sign C(n) = -sign ĝ(n e_0) when the ±e_0 term dominates. Everything else is checks.
- **Checked here:**
  - #75's value by an independent real-space construction (agrees to 3e-5).
  - The identity fiber kernel has coarse range 1 and a numerical floor of 0.1115.
  - The harmonic curvature has sign (-1)^n for n = 3..14 and decays about like e^(-1.7 n) per site.
  - ĝ alternates in sign, and the fiber covariance decays like e^(-1.79 d).
  - The zero of det h nearest the real torus (in z = e^{i k_0}, any fixed k_t) is real negative with modulus at least 3 + 2√2, with equality on the transverse axes and the corners. So the decay rate looks exactly 2 log(1 + √2) ≈ 1.7627.
- **Open, exact next step (suggested):**
  - Prove the parity rule and the rate. By the Lemma and the zero analysis it is enough to prove: for every real k_t, h(k_0, k_t) is invertible for |Im k_0| < log(3 + 2√2), and the zeros on that boundary are at Re k_0 = π. Start on the axis k_t = (t, 0, 0), where the zero at cos k_0 = -3 is exact for every t: the null vector there is explicit (see the zero section) and grows by 1 + √2 per fine step, so plugging it into the exact plaquette map should prove the axis zero by hand. Then a perturbation or monotonicity argument off the axes.
  - Separately, the bigger target is the one-loop coefficient of K(Gamma) at identity at small momentum, the running coupling of this blocking. The new kernel extraction in the checker (function `kernel`) is the starting point. Its slope over block factors 2 and 4 should match the universal SU(2) value of about 0.2575 in beta per doubling. Matching it would be a strong sanity check of the whole #66 to #74 chain.
- **How to run:** `python3 check_flat_harmonic_parity_20261213.py`. Seven [ok] lines, then "all checks passed".

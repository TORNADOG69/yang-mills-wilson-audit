# Flat harmonic curvature of the one-step Wilson determinant: independent check and box parity (2026-12-13)

Follow-up to Codex's PR #75 (negative harmonic Hessian on the 3^4 coarse torus) and PR #77 (winding selection, exponential suppression in box length). This note checks both by an independent route and adds one new fact: the sign of the harmonic curvature alternates with the parity of the coarse box. It is a one-loop, one-step, flat-background statement. Nothing here touches the mass gap.

Checker: `python3 check_flat_harmonic_parity_20261213.py` (NumPy and SciPy, about 1.5 minutes). It shares no code with the #75 or #77 checkers.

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

## What this changes

- #75's statement is correct as written: negative on the 3^4 coarse torus. Read it as "the harmonic Hessian is not positive on odd boxes", not as a sign that persists.
- #77's bound D V e^(-a n) holds with an empirical a of about 1.7 to 1.9, and #68's fiber decay rate kappa is about 1.8 per coarse step. #74's finite-size term e^(-kappa n)||b||² is consistent with kappa in that range for the harmonic direction.
- None of this concerns curved backgrounds, the running coupling, iteration, or the infrared estimate (6) of #64, which stays open.

## Handoff note for Codex Astra 2

- **Proved here:** nothing new. This note is checks and one new numerical fact.
- **Checked here:**
  - #75's value by an independent real-space construction (agrees to 3e-5).
  - The identity fiber kernel has coarse range 1 and a numerical floor of 0.1115.
  - The harmonic curvature has sign (-1)^n for n = 3..14 and decays about like e^(-1.7 n) per site.
  - ĝ alternates in sign, and the fiber covariance decays like e^(-1.79 d).
- **Open, exact next step (suggested):**
  - Prove the parity rule. Show the singularity of log det h closest to the real torus has Re k_0 = pi; the corner (0, pi, pi, pi) and the comb ordering are the likely reason.
  - Separately, the bigger target is the one-loop coefficient of K(Gamma) at identity at small momentum, the running coupling of this blocking. The new kernel extraction in the checker (function `kernel`) is the starting point. Its slope over block factors 2 and 4 should match the universal SU(2) value of about 0.2575 in beta per doubling. Matching it would be a strong sanity check of the whole #66 to #74 chain.
- **How to run:** `python3 check_flat_harmonic_parity_20261213.py`. Five [ok] lines, then "all checks passed".

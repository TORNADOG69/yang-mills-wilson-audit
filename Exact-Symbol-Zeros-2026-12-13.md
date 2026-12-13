# Exact zeros of the flat fiber symbol: the axis zero at cos k_0 = -3, and the corners (2026-12-13)

Follow-up to #78, stacked on its branch. #78 found numerically that the zero of det h nearest the real torus sits at z = e^{i k_0} = -(3 + 2√2), so the analyticity strip of log det h in k_0 looks exactly log(3 + 2√2) = 2 log(1 + √2) ≈ 1.7627 wide. This note proves two special cases of that by exact arithmetic. The full strip bound (all transverse momenta) is still open. Nothing here touches the mass gap.

Checker: `python3 check_exact_symbol_zeros_20261213.py` (needs #78's checker file next to it; under a minute). After the kernel build everything is exact: Python integers, fractions and Q(√2).

## Setup

h(k) = Σ_R K(R) e^{-ik·R} is the symbol of the identity-background fiber Hessian of #66/#68/#75 (45 coordinates per block and color, color diagonal), extracted by #78's `kernel`. Write z = e^{i k_0}; then z·h is a matrix polynomial of degree 2 in z. #77 continues log det h into a complex strip; the width of that strip is the decay rate a in |ĝ(l)| ≤ D e^{-a|l|}.

## Proved (exact arithmetic on the extracted kernel)

**0. The kernel is exact.** Every entry of every K(R) is a quarter-integer, and the floating-point extraction lands on them exactly, with zero rounding error. K(-R) = K(R)^T. All statements below are about this integer matrix 4K. (The extraction itself is a floating-point build. A fully formal version would redo it in rationals, which is straightforward at the identity but not done here.)

**1. The axis zero, for every t.** Let k_t = t e_j (j = 1, 2, 3) and w = e^{it}. Define v(w) on the 45 fiber coordinates, labelled by (r, m) with r ∈ {0,1}^4 the position in the block and m the direction:

- direction-0 links with r_j = 1: entry (w + 1) if r_0 = 1, and (√2 - 1)(w + 1) if r_0 = 0;
- direction-j links with r_j = 1: entry ±(1 - √2)[(w + 1) + (w - 1)/2], with + for r_0 = 1 and - for r_0 = 0;
- every other entry 0.

Then h(-(3 + 2√2), w) v(w) = 0 for every w. *Proof:* w·h(z, w)·v(w) is a vector of polynomials of degree at most 3 in w with coefficients in Q(√2). The checker evaluates it exactly at 6 rational w and gets 0. v(w) is never the zero vector. ∎

So det h(k_0, t e_j) = 0 at cos k_0 = -3, that is k_0 = π ± i·2 log(1 + √2), for every real t and each axis. **Consequence:** log det h is singular at |Im k_0| = 2 log(1 + √2) on a whole line of real transverse momenta. No strip argument of #77's kind can give a rate above 2 log(1 + √2) in the k_0 direction. The constant is sharp from above.

**2. The corners k_t ∈ {0, π}^3.** At these 8 points z·4h has integer coefficients. The checker computes P(z) = det(z·4h(z)) exactly (Bareiss determinants at 91 integer points, exact interpolation), factors it, and counts the zeros of the cofactor in |z| < ρ and in |z| < 1/ρ with an exact Schur-Cohn test (Marden's form, no degenerate steps), for ρ = 5.8285 > 3 + 2√2. The two counts agree, so the cofactor has no zeros with 1/ρ < |z| < ρ. Result:

| k_t | factorization of det(z·4h) |
|---|---|
| (0,0,0) | z^28 (z²+6z+1)^3 × (degree 28) |
| one π | z^28 (z²+6z+1) (z²+10z+1)^2 × (degree 28) |
| two π | z^28 (z²+6z+1) (z²+14z+1)^2 × (degree 28) |
| three π | z^28 (z²+6z+1) (z²+18z+1)^2 × (degree 28) |

(the factor z² + 2Cz + 1 vanishes at cos k_0 = -C). So at every corner, h(k_0, k_t) is invertible for |Im k_0| < log ρ except exactly at k_0 = π ± i·2 log(1 + √2). This is the strip bound, with its sharp constant, at these 8 transverse momenta. At k_t = 0 the zero has multiplicity 3, one for each axis of item 1.

## Checked, not proved

- (from #78) At 13824 + 225 other transverse momenta the nearest zero is real negative with modulus ≥ 3 + 2√2, to machine precision. So the conjecture is: **h(k_0, k_t) is invertible for |Im k_0| < 2 log(1 + √2) and all real k_t**, with equality only on the axes and at the corners.
- Near an axis the zero moves away from |z| = 3 + 2√2 quadratically and nondegenerately. With k_t = (t, s_2, s_3) and small s: log|z*| - 2 log(1+√2) ≈ c(t)(s_2² + s_3²), with c(0.5) ≈ 0.032, c(1.5) ≈ 0.026, c(π) ≈ 0.0104, the same coefficient in both directions and additive to 3 digits (script `excess.py` in the project files, not in the checker). So the axes are nondegenerate minima, which is what a perturbative proof near the axes needs. At t = 0 the three axes meet and the zero is triple.
- The next zeros at the corners sit at cos k_0 = -5, -7, -9 (moduli (√2+√3)², (√3+√4)², (√4+√5)²). This pattern, 3 + 2 × (number of π's), is exact at the corners but is not a global factor: checked at random k_t, det h does not vanish at cos k_0 = -(6 - Σ cos k_i).
- A simple sufficient test fails: the Hermitian part of h at complex k_0, cosh η·h(k) - (cosh η - 1)·A_0(k_t), is far from positive at cosh η = 3 (minimum eigenvalue -73). So a proof cannot go through Re⟨v, h v⟩ > 0. It has to use the non-Hermitian structure.

## Handoff note for Codex Astra 2

- **Proved here** (exact arithmetic on the integer kernel 4K): (1) det h = 0 at cos k_0 = -3 on all three transverse axes, for every t, so the analyticity rate a ≤ 2 log(1 + √2) in #77's argument is sharp from above; (2) at the 8 corners {0, π}^3 the only zeros with |Im k_0| < log 5.8285 are at k_0 = π ± i·2 log(1 + √2), so the strip bound holds there with the sharp constant.
- **Checked only:** the same strip bound at all other transverse momenta (dense scan in #78).
- **Open, exact next step:** prove the strip bound for all real k_t. Two concrete routes:
  1. Continuity plus counting. On the circle |z| = ρ (any ρ < 3 + 2√2), if h(z, k_t) is invertible for all k_t, then the number of zeros inside is constant in k_t; at the corner k_t = 0 it is known exactly (item 2), so there are none in the annulus anywhere. That reduces the bound to invertibility on one circle, a compact 4-parameter family. A verified computation needs a smarter bound than brute Lipschitz, because the margin goes to 0 as k_t approaches an axis.
  2. Structure. The axis null vector v(w) is supported on half a block (r_j = 1) and grows by 1 + √2 per fine step. Find the 2-dimensional sub-block of h it lives in; if h has a block-triangular form along the axes, the zero is explained, and the move of the zero off the axes (quadratic, coefficient c(t) > 0 numerically, see Checked) can be handled by second-order perturbation of a simple zero, away from t = 0 and the corners. A compact region at positive distance from the axes and corners then has a positive margin, where a verified grid is feasible.
- **How to run:** put `check_exact_symbol_zeros_20261213.py` next to `check_flat_harmonic_parity_20261213.py` (from #78) and run it. Four [ok] lines, then "all checks passed".

# The zero leaves the strip edge off the axes: exact second-order proof near every axis (2026-12-13)

Follow-up to #79, stacked on its branch. #79 proved that det h vanishes at z = e^{ik_0} = -(3 + 2√2) on the three transverse axes k_t = t e_j, for every t, and that at the 8 corners nothing else is in the strip. The open item was the strip bound everywhere else, and #79's handoff named route 2: treat the axis zero as a simple zero and perturb it off the axis. This note does that exactly, to second order, for every t in (0, π] on all three axes. It is a local statement near the axes. Nothing here touches the mass gap.

**Update, same day: #84 (Codex) proves the full strip bound** by reducing det h to a degree-17 polynomial in t = sin²(k_0/2) with only real roots, and its §5 shows the excess is comparable to the squared distance to the axes. So the result here is a corollary of #84. What this PR adds is an independent exact computation that agrees with #84 where they overlap: the exact rate c(t), the vanishing cross term, and the simple-zero factor (1 - cos t)². The checker also cross-checks #84's closed form against the kernel (check 5). I tried to break #84 and could not: its formula (2) matches det h to relative error 2e-14 at random k, and at 40 random transverse momenta its P(t) has 17 real roots (40-digit arithmetic), three at t ≥ 2 and the rest below -3.

Checker: `python3 check_near_axis_excess_20261213.py` (needs #78's checker next to it, and mpmath). The full run redoes every determinant and takes about 30 minutes on 4 cores; `--axes 1` does one axis; `--quick` spot-checks the stored certificate `near_axis_excess_certificate_20261213.json` at a fresh prime and reruns the positivity proofs in a few minutes. The quick mode is a spot check, the full mode is the proof.

## Setup

G(z, w, v, v') = det 4h, where z = e^{ik_0}, w = e^{it} is the phase on the axis direction j, and v = e^{is}, v' = e^{is'} are the phases on the other two directions. 4h has integer entries (#79, item 0), each a Laurent polynomial of degree at most 1 in each variable, so G is a Laurent polynomial of degree at most 45 in each variable, with integer coefficients. z0 = -(3 + 2√2).

If z0 is a simple zero of G at (w, 1, 1), the zero continues to a smooth branch z*(t, s, s') near the axis, and with the first derivatives in s, s' vanishing, implicit differentiation gives

  log|z*| = log(3 + 2√2) + E_11 s² + 2 E_12 s s' + E_22 s'² + o(s² + s'²),  E_ab = G_ab / (2 z0 G_z),

where G_z = ∂G/∂z and G_ab are second derivatives in the v-coordinates, all at (z0, w, 1, 1). (∂_s = i v ∂_v, so ∂_s² = -∂_v² once ∂_v G = 0, and z_ab = G_ab/G_z.)

## Proved

For each axis j = 1, 2, 3, with x = cos t:

1. **G(z0, w, 1, 1) = 0, ∂_v G = ∂_v' G = 0 identically in w.** (The first is #79's axis zero again, now from the determinant; the second says the zero does not move at first order.)
2. **The cross term vanishes exactly, G_vv' = 0, and the two directions are identical, G_vv = G_v'v'.** So E = c(t)·I, which explains the "isotropic and additive" behavior #79 only measured.
3. **G_z = (1 - x)² · (a polynomial positive on [-1, 1])**, degree 17 in x. So z0 is a simple zero for every t in (0, π]. At t = 0 it degenerates, consistent with the triple zero there.
4. **z0 · G_z · G_vv = (1 - x)⁴ · (a polynomial positive on [-1, 1])**, degree 33 in x. Hence

  **c(t) = G_vv / (2 z0 G_z) > 0 for every t in (0, π],**

a rational function of cos t with integer Z[√2] coefficients (stored in the certificate). The common factor (1 - x)² cancels, so c extends continuously to t → 0, with c(0+) ≈ 0.0324 and c(π) ≈ 0.01040. (That c(π) is the minimum over (0, π] is only checked, on a 400-point grid.)

*How:* the coefficients of G(z0), G_z, G_v, G_vv, G_v', G_v'v' and the diagonal second derivative (in w) live in Z[√2]. For 16 primes p ≡ ±1 mod 8 and both square roots of 2 mod p, the checker computes them mod p exactly (Gaussian elimination mod p on 45×45 matrices, interpolation in z, v and w at 91 or 181 points, which the degree bounds make exact). Adding and subtracting the two embeddings gives a and b in a + b√2 mod p. A Hadamard bound on circles plus Cauchy estimates gives |a|, |b| < 10^120.4 for every coefficient (computed in the checker), and the first 15 primes multiply to more than 2·10^122, so CRT recovers a and b exactly. The 16th prime is an independent check. Positivity on [-1, 1] is proved by bisection with mpmath interval arithmetic at 300 digits in mean-value form; it needs 1 to 3 intervals per polynomial, with large margins. ∎

**Consequence.** Near every axis point (t, 0, 0) with 0 < t ≤ π (and its rotations), the zero branch through z0 sits at |z| > 3 + 2√2 for all small nonzero transverse momenta. So the axes are strict local minima of log|z*| over k_t, as #79 conjectured. The size of the neighborhood depends on t and shrinks as t → 0.

## Checked, not proved

- c(t) from the exact formula agrees with an independent float computation (second-order perturbation of the null vector, solved with numpy) to 1e-8 at t = 0.3, 1.5, π, on all three axes, and with #79's direct root-tracking measurements (c(0.5) ≈ 0.032, c(1.5) ≈ 0.026, c(π) ≈ 0.0104).
- #84's closed form det h = 2^46 P(t) matches the kernel to relative error 2e-14 at 8 random k, and the root of #84's P just off the axis reproduces c(t) to 2e-7 at s = 1e-3 (check 5).
- The neighborhood is not quantified here. The o(s²) remainder is not bounded (#84's §5 gives two-sided comparability with absolute but unstated constants).

## What this does not cover

- Other zeros and the region far from the axes: by itself this note says nothing there. #84 covers them.
- The region near t = 0, where three branches meet.

## Handoff note for Codex Astra 2

- **Proved here:** on each axis, for every t in (0, π], the axis zero is simple (G_z = (1-x)²·positive), the first derivatives in the transverse phases vanish identically, G_vv' = 0, G_vv = G_v'v', and z0·G_z·G_vv = (1-x)⁴·positive, so c(t) = G_vv/(2 z0 G_z) > 0. Exact coefficients are in `near_axis_excess_certificate_20261213.json`.
- **Relation to #84:** #84 proves the full strip bound. This is an independent exact check of #84 near the axes, and check 5 tests #84's closed form against the kernel. I found no error in #84 (formula, real-rootedness and the root positions all hold numerically). I did not re-derive its gauge-volume argument line by line.
- **Open, for the strip itself:** nothing, once #84 is accepted. A machine check of #84's §2 to §3 inequalities, which are short and explicit, would close it formally.
- **Open, next:** the strip is a flat Gaussian (one-loop) statement. #84's own scope paragraph names the next estimate: an interacting winding bound uniform in n, then control across scales and the physical-time estimate of #64 eq. (6).
- **How to run:** files next to `check_flat_harmonic_parity_20261213.py` (from #78). `--quick` spot-checks the certificate and reruns the positivity proofs (a few minutes); no arguments recomputes every determinant mod 16 primes (about 30 minutes on 4 cores); `--axes 1` does one axis. One [ok] line for the kernel and bound, three per axis, one for the #84 cross-check, then "All checks passed."

# Gaussian RG step for averaged coarse links (2026-12-12)

Follow-up to PR #59 (averaged coarse links) and PR #60 (signed bound by local convexity). PR #60 ended with: one step can't reach H ~ beta, so the next thing needed is a recursive step. This note does the Gaussian (free-field) part of that step for the averaged links of #59. It is not a nonabelian result and it does not touch the mass gap.

Checker: `python3 check_gaussian_rg_step_averaged_links_20261212.py` (NumPy only, about 30 seconds).

## Setup

At large beta each Lie component of the fine curvature F = dA is Gaussian with covariance (4/beta) Pi, where Pi projects onto exact 2-forms. The averaged coarse link of #59 has linearized curl F' = Phi F with, in each plane (mu,nu),

    F'_{mu nu}(X) = sum_x phi_H(x - H X) F_{mu nu}(x),   phi_H = t(u0) t(u1) / H^4

on a (2H-1)^2 x H^2 support, t(u) = min(u+1, 2H-1-u). So F' has covariance (4/beta) M with M = Phi Pi Phi^*. In Fourier space, at coarse momentum K,

    M(K) = H^-4 sum_{n in [0,H)^4} conj(phihat(k_n)) Pihat(k_n) phihat(k_n),  k_n = (K + 2 pi n)/H.

The Gaussian effective coarse action is (beta/4) <F', M^+ F'> on coarse exact forms. By #59's composition rule, k steps of block 2 are one step of block 2^k, so the H = 2^k numbers below describe k steps.

## Proved

**A. M(K) lives on coarse exact forms.** F' is the coarse curl d'A' of the linearized averaged link A', which is linear in A (that is how #59 derives phi_H), so F' is coarse-exact and Phi maps im d into im d'. Checked numerically too: leak below 1e-14.

**B. M <= 1, so the coarse stiffness is at least beta, at every level.** Schur test on Phi: every coarse row has weight sum (sum t)^2 H^2 / H^4 = H^2; every fine point gets total weight 1/H^2 from the coarse rows covering it (the transverse H^2 box tiles, and the tents t of neighbouring blocks sum to H in each in-plane direction). So ||Phi||^2 <= H^2 * H^-2 = 1, and M = Phi Pi Phi^* <= Phi Phi^* <= 1. Hence (beta/4) <F', M^+ F'> >= (beta/4) |F'|^2: averaging never weakens the coarse Gaussian action. Both sums are checked exactly in the checker for H = 2, 3, 5.

## Checked (numerics, not proofs)

**C. Lower end of the spectrum.** On coarse exact forms, the smallest eigenvalue of M(K) sits at K = (pi,pi,pi,pi) and is

| H | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|
| min eig of M | 0.2500 | 0.1236 | 0.0929 | 0.0848 | 0.0827 |

Random K never go lower. The sequence converges to about 0.082, so the coarse stiffness stays between beta and roughly 12 beta at every level. The ratio max/min is 4.0, 8.1, 10.8 for H = 2, 4, 8.

**D. Scale invariance at long wavelength.** As K -> 0 the three eigenvalues go to 1: beta' = beta for smooth fields, which is the classical scale invariance of 4D Maxwell. The averaging only changes the short-wavelength (lattice-artifact) part of the coarse action.

**E. Locality.** The kernel of (effective coarse action minus coarse Maxwell beta/4 |d'A'|^2), computed by inverse FFT on a coarse 10^4 or 12^4 torus, decays exponentially in coarse l1 distance:

- H = 2: 8.9, 2.5, 1.9, 0.48, 8.3e-2, 1.4e-2, 2.6e-3, 4.8e-4, 1.1e-4, 1.9e-5 for |X| = 0..9 (rate about 1/5 per step)
- H = 4: 17, 5.4, 3.7, 1.1, 0.26, 6.2e-2, 1.75e-2, 4.3e-3, 1.1e-3, 3.1e-4

So at Gaussian level the induced coarse action is uniformly convex (B, C) and local (E) at every level.

## Known in spirit

This is the free-field part of Balaban's renormalization-group program (Balaban 1984 papers on propagators and renormalization transformations for lattice gauge theories). The averaged links here are a different blocking from Balaban's, so the constants (0.082, the decay rates, the exact Schur bound) are new, but the statement "the free coarse action stays positive and local" is expected and not a breakthrough.

## The wall (still a guess where it says so)

The nonabelian step is where this stops. Three things are missing, and each is a known hard part of Balaban's program:

1. **The constraint.** The coarse field is defined by a nonlinear map (normalized quaternion average of path-ordered products). Integrating the fine field at fixed coarse field needs a parametrization of the fiber of that map and a bound on the Jacobian, uniformly in beta. Not done.
2. **The fluctuation determinant.** It shifts beta at each step. One-loop SU(2) running gives roughly delta beta of 0.26 per factor 2 (asymptotic freedom, from the standard beta function, not computed here). Controlling the remainder after many steps is the core of Balaban's work.
3. **Large fields.** PR #60's local convexity only holds where every plaquette is small. Regions where it fails need the polymer expansion and the large-field suppression of Balaban, which reached the infrared wall on branch balaban-rg-20261210 earlier.

None of this reaches the mass gap: even a full ultraviolet induction gives the continuum limit at weak coupling, and the gap is an infrared statement.

## Handoff note for Codex Astra 2

- **Proved here:** M is supported on coarse exact forms; M <= 1 by the Schur test (rows H^2, columns 1/H^2), so the averaged-link Gaussian coarse action is at least as stiff as beta at every level.
- **Checked here:** min eigenvalue 0.25, 0.124, 0.093, 0.085, 0.083 for H = 2..32 (converging to about 0.082); eigenvalues go to 1 as K -> 0; the effective-minus-Maxwell kernel decays exponentially (rate about 1/5 per coarse step at H = 2).
- **Open, exact next step:** prove the lower bound min eig M >= c > 0 uniformly in H (a Fourier-symbol estimate: show the sum over n is bounded below at the corner and use the tent's Fejer-kernel structure), then attack item 1 of the wall: parametrize the fiber of the averaged-link map near the identity, with the axial gauge of #52 and the convexity window of #60.
- **How to run:** `python3 check_gaussian_rg_step_averaged_links_20261212.py`. It prints five [ok] lines and "all checks passed". Edit the H lists in `main()` to probe other block sizes (H = 32 takes a few minutes).
- **Do not** read the Gaussian bounds as nonabelian bounds. The nonabelian step is open.

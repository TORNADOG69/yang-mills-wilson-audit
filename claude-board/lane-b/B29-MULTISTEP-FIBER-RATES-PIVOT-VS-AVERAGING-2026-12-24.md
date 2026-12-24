# B29: multi-step fiber rates. The straight pivot map loses a uniform rate structurally; an averaging map keeps it (Lane B, Dec 24)

Main's M95 queue item; coordinator queue item 2. Code: `b29/gauss_floor.py` (exact Gaussian), `b29/influence_kstep.py` (SU(2) k-step
pivot fiber, Lemma PF generalised), `b29/influence_u1_lin_kstep.py` (compact U(1), linear single-photon probe). Labels V, C, N, G.

## 0. Result
- The k-step fiber is the law of the fine field given V_k, where V_k comes from k composed b = 2 block maps (coarse spacing 2^k). By Lemma T
  (in its fine-level form, X35 S2′) this is the object whose mixing an all-scale (SCM) statement needs at scale k.
- **Gaussian (abelian) floors (C, exact dense linear algebra):** the floor of |da|² on ker B modulo the fiber gauge group, in COARSE units
  (floor × 4^k):

| k | pivot (one straight path per coarse link) | averaging (all 2^{3k} transverse offsets, legs to the coarse sites) |
|---|---|---|
| 1 | 2.834 (M = 2, 3) | 5.691 (M = 2, 4); 6.876 at M = 3 (no q = π) |
| 2 | 1.240 (M = 1, 2) | 6.116 (M = 2) |
| 3 | 0.5545 (M = 1) | not computed (262k dof) |

  - With the pivot map the coarse-unit floor falls by ≈ 2.25× per step, ~2^{−1.17k}.
  - With the averaging map it stays ≈ 6. That matches Bałaban's uniform fiber bounds for averaging maps (C, literature).
  - Covariance under the fiber gauge group was checked (|BG| = 0) for both maps.
- **Compact U(1), linear single-photon probe at β = 4 (N, 12⁴):** the boundary perturbation is a single transverse photon mode with
  k = 2π/12, and the table shows the mean decay ratio per fine spacing.
  - Full theory: 1.6 (the photon energy).
  - 1-step pivot fiber: 2.6 (B25).
  - 2-step pivot fiber: 1.7, i.e. AS SOFT AS THE MASSLESS FULL THEORY (Δ = −0.068, −0.041, −0.023, −0.013, −0.010 at t = 1…5).
  So two pivot steps already lose essentially all fiber mixing for long-wavelength transverse photons. The constraint fixes one straight
  line per 4³ cross-section and leaves the rest free.
- **SU(2), plaquette-energy probe (N):** the decay ratio from t = 1 to 2 is ≈ 15–19 for 2-step against ≈ 21–25 for 1-step, at β = 4 and 6.
  The direction is the same. The energy probe barely sees soft modes (B25 lesson), so this is consistent but weak evidence.
- **The perimeter randomization of M93 (ii) is a SEPARATE, compact-variable effect** (the coarse plaquette becomes Haar once L ≳ π²β). The loss
  found here is already present in the Gaussian theory at every β. It comes from the sparsity of the straight-path constraint, not from
  compactness. So it is not removed by going to weak coupling.

## 1. What it means for (SCM-t) at more than one step (C)
- Lemma T writes the k-step conditional covariance as a sum of one-step fiber covariances of the effective theories. If every one-step
  fiber mixed at a rate τ uniform in its own units, Lemma R's composition would give the k-step fiber a coarse-unit rate bounded below
  uniformly in k.
- The Gaussian pivot k-step floor falls geometrically in coarse units, and the U(1) linear probe shows the 2-step fiber decaying at the
  massless rate. So with the straight pivot map, some one-step fiber of the effective theory LOSES its rate as j grows, already in the
  Gaussian sector, hence for U(1) and for SU(2) at weak coupling (three Gaussian copies).
- Consequence: (SCM-t) (typical-V fiber mixing), and a fortiori (SCM-s)/(SCM-u), at more than one step is FALSE for the pivot map (C in the
  Gaussian sector, N for compact U(1)). Any all-scale fiber statement must use an averaging block map. This confirms main's M93 flag, with
  a different mechanism than the one main named.
- B25, B26′ and B27 are one-step statements with the pivot map, so they are unaffected. X2/X35's Lemma T chain, used across many steps,
  should be read with an averaging map. Lemma L's pivot lifting (Jacobian 1) is then not available as stated. Averaging-map fibers have no
  Lemma PF heat bath and no exact delta-constraint structure; the natural replacement is a soft (Gaussian-kernel) block map. Flag for
  main/Lane C (G).
- Not huge.

# B30: a window coupling / finite-box criterion for one-step fiber mixing is not a stand-alone task. It is the O(1)-coupling RG step again (Lane B, Dec 24)

Coordinator queue item 3. Question: B27 left block-level couplings or a gauge-fixed W₁ (DS-type) contraction as the only possible
witnesses of coupling-form fiber mixing in the window. Before any large run: what must such a criterion satisfy, given D28 (holes are the
bulk), TILT, and Lane C's finite-box work? Labels: V (logic), C, N, G.

## 0. Result (V as logic for the reduction; C for closing the alternatives)
- A window certificate must be stated for the step-j fiber μ_j, the law of V_{j−1} given V_j, through a finite box of scale-(j−1)
  variables, with a sup over boundary data. Its finite-dimensional density is exp(−S_{j−1}), the exact effective action at scale j − 1.
  That action is non-local (X33) and sits at O(1) coupling in the window.
- So certifying the criterion requires certified knowledge of S_{j−1} at window couplings, in sup norm over all configurations, because
  holes are the bulk there (D28, X40): there is no small-field reduction to a convex or Gaussian specification.
  - That is exactly X21's first blocker ("certifying ANY O(1)-coupling step in d = 4", cut dimension ~10^29–10^39 per block).
  - Conversely, X33 shows that certifying the O(1)-coupling RG step needs (SCM-s).
  - So in the window, "certify (SCM-s)" and "certify one RG step" are ONE problem. Neither can be done first.
- The fine-level alternative is not finite: posing the box at the fine level, a box of ℓ scale-j blocks holds ℓ⁴2^{4j} fine sites, and the
  window step j_w(a) = log₂(ξ_w/a) → ∞ as a → 0. A certificate uniform in a would itself be an all-scale (UV → window) statement, i.e.
  Arrow 1 run to the window.
- Even if the criterion were obtained, TILT (R11) gives it the (P) slot only (the pull-back). It contributes nothing to (H).
- Consequence: B30 is CLOSED as a stand-alone item. A block-level or W₁ window criterion is downstream of controlling the effective action in
  the window, which is the (A)/(H) side of Arrow 5. No large run is worth doing for it now.

## 1. What any such criterion must satisfy (the checklist the closure rests on)
1. Coordinates: gauge-fixed (block-tree gauge, as in B27 and X36) or quotient. Link-metric DS fails at once, since boundary gauge rotations
   move box marginals by O(1) (C-B25 item 6). B27 confirms it: raw-link couplings never coalesce.
2. Supremum: over ALL boundary data and all coarse V at the step, or over (HYB′)'s frustration class 𝒱_j (X41) with large-deviation holes
   elsewhere. In the window every block is non-convex (D28: 0.92–0.996 of 2⁴ blocks contain a negative plaquette at β 2.2–2.5; B28-era
   check by Lane B reproduces this). So the supremum runs over generic large-field data.
3. Box size: the smallest d = 3 box at β₃ = 3 already fails Hamming DS (X36: D ≥ 1.28–1.34 at typical V; the sup is larger). Typical-data
   influence decays fast (B25, X36), so larger boxes might pass. But the cost grows like the number of boundary configurations to bound
   in sup norm, and those are continuous SU(2) variables.
4. Specification: the box's conditional law given its boundary is defined by S_{j−1} (§0), not by the Wilson action. At the first window
   step S_{j−1} carries the whole UV history (X19–X21: one b = 2 step moves β_F 1.84 → 0.72, and the blocked measure is not near any
   single-coupling Wilson action, D17).
5. Coupling form: X35's M = 1 closure needs a good-block coupling rate τ₁ ≳ 0.3–0.5 per block. B27 shows that no single-update coupling
   gives this at β ≤ 2.5. A block coupling needs exact or bounded sampling of the box law, which brings back items 2–4.

## 2. Why the reduction is not avoidable (C)
- Correlation inequalities or comparison (bounding decimations, MK/Tomboulis) avoid S_{j−1}, but that route is CLOSED for exactly this
  purpose (B10, B11; X33: they bound Z-ratios only and fail for 3D U(1)). SU(2) has no FKG/Griffiths structure that would give monotone
  couplings.
- Large-β perturbation around a Gaussian fiber (Prop U plus B26′) needs β in the 10^30s–10^50s. In the window p = O(1), so π_r in B26′
  does not decay.
- So every known way to certify window fiber mixing passes through S_{j−1} at O(1) coupling.

## 3. What stays useful
- As NUMERICAL evidence, the window fiber mixes fast at typical data (B25) and at random frustration (X41/X42, D29). (HYB′) is the consistent
  hypothesis (C).
- If someone ever controls S_{j−1} in the window, the box criterion is the natural certificate for (SCM-s) at that step. Its inputs are
  items 1–5 above, and the cost driver is the sup over boundary data (item 2), not box size.
- Not huge.

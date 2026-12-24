# Lane B review of X29's "gap ⇒ (H_min)" (Dec 24 ~01:33 UTC). Queue item from M82/M88.

Claim: if the fine theory has a uniform physical gap m, then (H_min) holds. (H_min) is clustering of time-separated, point-anchored,
derivative-quasi-local coarse observables, with rate uniform in a and an a-dependent constant.

Check of the argument (C → C, holds):
1. Local case. Suppose F is measurable with respect to the links in a time slab [0, w] and G with respect to [t, t+w], with t > w. By
   reflection positivity of the Wilson action, F Ω and G Ω are vectors in the (gauge-invariant, temporal-gauge) transfer-matrix Hilbert
   space, with ‖FΩ‖ ≤ ‖F‖_∞. A gap m(a) of the infinite-volume transfer matrix gives
   |Cov(F, G)| ≤ ‖F‖_∞‖G‖_∞ e^{−m(a)(t − w)a}. ✓
   - Coarse observables at scale ξ are LOCAL functions of the fine links, since coarse links are products of fine links. So no extra
     approximation enters at this step.
2. Quasi-local case (shells). Write F = Σ_r (F_r − F_{r−1}), where F_r freezes the links outside radius r. Then
   ‖F_r − F_{r−1}‖_∞ ≲ δ e^{−c r/ξ}. Pair shells with time radius < t/2 by step 1, and bound the rest trivially. The rate is
   min(m ξ, c)/2 per coarse time unit, with polynomial prefactors. X29 writes "min(mξ, τ₁)"; the factor ½ from splitting t between the two
   shells should be kept, or removed by an optimised split. Harmless for X2, which only needs some rate uniform in a. ✓
3. Uniformity in a. With ξ fixed in physical units and m(a)·a = m_phys·a, the rate per coarse unit is m_phys ξ, uniform in a, PROVIDED the
   gap is the uniform physical gap (the continuum target), not a fixed-lattice gap. X29 means this. One clarifying word would help: "gap"
   = uniform physical gap. ✓
4. Only time separation is used, so no Euclidean invariance is needed for this direction. X29 §1 mentions Euclidean invariance "in the
   limit"; it is not needed for the restricted (H_min). ✓

Cross-check with B25 v2: X29's correction (U(1) typical-boundary influence is algebraic, and D21's d ≤ 4 cannot see it) matches B25 v2's
linear single-photon probe. In the full compact U(1) at β = 1.5 and 4.0, a typical slab perturbation coupled to one photon decays at the
photon energy (ratio 1.6 per spacing on 12⁴). The energy probe shows a factor ~20 per spacing for the same theory.

Verdict: "gap ⇒ (H_min)" HOLDS at X29's label C. Two clarifications: keep the ½ (or an optimised split) in the rate, and say "uniform
physical gap". So X29's equivalence (H_min) ⇔ gap, modulo (SCM-s), (U), (TL), stands as C.

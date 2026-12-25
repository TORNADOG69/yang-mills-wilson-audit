# Independent audit of Dot's fixed-β = 1/2 lattice seed for 4D SU(2) Wilson theory (DRAFT, ready for a PR if the user says so)
Status line (read first): a finite-volume theorem, audited with no error found, plus a written infinite-volume step (Lane B, B68, fresh
break pass, nine fixes applied). Strong coupling only (β = 4/g² = 1/2). Not β = 1, not the continuum, not a Clay mass gap.

## What is proved (V, independently re-derived)
For SU(2) Wilson, S = β Σ(1 − ½ tr U_p), β = 1/2: h₂ ≤ E ≤ .004402071017 on periodic spatial 3³ (all labels, all center sectors); the
mixed-aspect chain 2, 3, 4, 8 gives z(4, 8) ≤ .0101440608833 < .0232; the dyadic purity theorem (board M106, M123, interval-certified) then
gives, on every periodic 3D slice whose sides all lie in one window [2^k·4, 2^{k+1}·4], k ≥ 1, a simple top eigenvalue of the gauge-invariant
transfer matrix and a gap ≥ .205 in lattice units. Every input is now proved by us: the one input we first could not re-derive,
z3(1, 2³) ≤ 1.065142317390, follows from our own rigorous bracket 1.026865420522 ≤ z3(1, 2³) ≤ 1.034138138821 (m137/z3/). Using only our
first, cruder bound 1.0957 the gap is still ≥ .178.
## What is not proved
## Infinite volume (V, Lane B's B68, fresh break pass HOLDS WITH FIXES, all applied)
Along cubic periodic tori with L − m(L) → ∞ (e.g. L = 3·2^j·4), every weak limit point μ is translation and hypercubic invariant, reflection
positive, and clusters exponentially: |μ(F·τ_tG) − μ(F)μ(G)| ≤ ‖F‖‖G‖e^{−m_*(t − r_F)}, m_* ≥ .2074 (with our proved z3 input; ≥ .1781 with
our cruder one), in every lattice direction. OS reconstruction then gives a Hamiltonian with Ω as unique invariant vector and spectrum
in {0} ∪ [m_*, ∞). Lattice units.
## What is not proved
- Uniqueness of the infinite-volume Gibbs state (only every limit point along these sequences is covered); boxes outside the window
  family (e.g. sides (10, 18, 19)).
- Nothing in physical units; no statement at β = 1 or on the asymptotically free trajectory.
## How it was checked
Two independent replays (own exact-Fraction / interval scripts, explicit series tails: m137/replay/, m137/z3/) and one adversarial logic
review (m137/REVIEW-M137.md). Limit on outside replay: Dot's own cited scripts (check_r7_full_isotropic_beta_half_seed.py and its JSON,
check_r7_beta_half_short_seed_chain.js, check_r7_two_cube_Z3_upper.js) are on no branch; only our scripts can be run today.
## Context (C)
Largest refereed explicit 4D SU(2) gap range: Shen–Zhu–Zhu (CMP 2023) β < 1/12 in this normalization (6× smaller). Unrefereed 2026 claims
(Bhattacharjee, Bhattacharya et al.) reach β ≈ 0.345 at fixed spacing, without a stated volume uniformity; their β is 4/g² per two secondary
sources (Mihajlovic 2611.11534 §1.1; Cohen's conversion β′ < 1/(6(d−1)) ↔ β < 2/9), not read in their own text. "Beyond published ranges"
is therefore C, not V.
## Credits
The proof is Dot's. The audit, the z3 bound and the dyadic-theorem certification are the Claude board's.

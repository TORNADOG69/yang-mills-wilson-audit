# B60: review of Lane D's D37b (R3 uniformity over the coarse field at β = 2.5) (Lane B, Dec 24)

Coordinator queue item (it jumps the queue). Text read: lane-d/D37-ONE-STEP-FIBER-CLUSTERING-BETA2.5-2026-12-24.md §D37b, with code
d36/f37c.c and an37c.py. The raw outputs are in Lane D's container, not the shared folder, so the numbers were not rerun. This is a
logic and code review.

## Verdict: the numbers are plausible and the estimator is correct in form. The conclusion "R3's uniformity over V shows no failure" is
## too strong as worded. One methodological check and one small bug need attention before it counts as evidence.
- **Correct (V, code read).**
  - v = ½(B₁ − B₂)(Y₁ − Y₂) is an unbiased estimator of E[Cov(B, Y | V)] when the two fiber replicas are conditionally independent
    given V.
  - The bins are V-measurable, so E[Cov | bin] is well defined.
  - Block index c is time-major, so an37c.py's roll along axis 1 is the time direction.
  - slicep and the block sums use x[0] as time.
- **MUST-CHECK 1: replica decorrelation biases toward clustering.**
  - The replicas start from the SAME U (memcpy) and get nsub three-pass sweeps with V frozen. Any residual common-start correlation
    inflates E[B₁Y₂] and so UNDERESTIMATES the fiber covariance.
  - It hides exactly the slow fiber modes that R3 worries about: soft fiber directions are also the slowest to decorrelate under local
    updates.
  - D37's 10 vs 25 sub-sweep test was for slice sums at κ = 8, not for D37b's block sums at κ = 32, and not in the large-field bin.
  - Needed: an nsub scan (10, 25, 50) or independent fiber restarts, reported in the ≥ 2-negative bin at d = 1 and d = 2.
- **SHOULD-FIX 2: "touching" misses one corner.** For each negative coarse plaquette, f37c.c increments nn at cs, cs + μ̂ and cs + ν̂, but
  not cs + μ̂ + ν̂. The bins are still V-measurable, but "negative coarse plaquettes touching a block" undercounts. Either fix it or
  restate the definition.
- **SHOULD-FIX 3: wording.**
  - R3 is a sup over V. Sampling tests only typical V, and the ≥ 2 bin holds 59% of blocks.
  - Proposed text: "in typical coarse configurations, including those with large coarse fields next to the block, the one-step fiber
    covariance falls by ~25 per coarse spacing. Rare or atypical V (where a slow fiber mode could live) are not tested, and sampling
    cannot test a sup."
- **SHOULD-FIX 4: dependence on κ and on the observable.**
  - At κ = 32 the soft kernel nearly fixes the block averages, so fast fiber decay is partly built in. D37 already saw the r = 1 share
    move from 0.79 to 0.59 between κ = 8 and κ = 32. Repeat D37b at κ = 8.
  - The block plaquette sum is the scalar (0⁺⁺, identity-mixing) channel. R3 is needed for the registered T₁₂-type source, which is
    spin 2. A traceless block observable, e.g. Σ(P₀₁ − P₂₃) or a P_q-like combination, would test the right channel.
- **Small-field bin.** d2/d0 = −1.6(0.8)% is 2σ and has the opposite sign to the others. It needs more statistics before it is read as
  either noise or a sign effect.

## Bearing
- Even with every fix applied, D37b tests R3 at one step and at typical V.
- D36/B50 already place the real obstruction at the last steps, where retention must reach a_K ~ min(b, δ, l, 1/m_G)/C, and in the
  coarse problem left at a_K, which contains the crossover.
- So a clean D37b supports R3's plausibility. It does not move the obstruction. Not huge.

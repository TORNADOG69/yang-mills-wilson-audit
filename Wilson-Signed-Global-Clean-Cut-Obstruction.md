# A globally clean cut removes the normalized signed Wilson signal

Dec 15, 2026. This quantifies a restriction that is unacceptable for gluing the thin-slab estimates. It concerns the actual 4D Wilson periodic Gibbs law and the normalized **signed** reflected cut amplitude, not an abstract positive toy. It is a cut-level strengthening of the existing [global small-field obstruction, PR #88](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/88). No priority claim is made.

## Uniform lower tail in a conditional heat bath

For a single spatial link q, condition on all other links. With κ=β|S|≤6β and its maximizer q_s, the law is proportional to exp(κ q·q_s) against Haar on S³ (if S=0 the center is irrelevant). For **any** cap center q_c the probability of lying inside its geodesic radius δ is maximal when q_c=q_s: apply layer cake to the radial monotone density, bounding the intersection of two caps by their smaller volume, attained when concentric. The tail of the centered cap decreases as κ increases, by the monotone likelihood ratio in q·q_s. Consequently the outside probability is at least the centered value at κ=6β, even in the best-aligned exterior.

For β sufficiently large and 0≤δ≤1/4 this value is at least

    p_β(δ) = c exp[−C(1+β δ²)].

Indeed integrate the centered radial shell with angles δ+1/√β to δ+2/√β, whose Haar volume is at least c β^(−3/2) and where the exponential after subtracting its maximum is at least exp[−3 β(δ+2/√β)²]. The full normalized radial integral after subtracting the maximum is ≤C β^(−3/2) from 1−cos θ≥2 θ²/π² and sin²θ≤θ². All constants are independent of the conditioned links, cap center and cut location. A plaquette is inside a cap when varying one of its links, because multiplication and inversion in SU(2) preserve Haar and geodesic distances.

## Coupled cut and signed consequence

In one spatial cut, choose m≥c M³ plaquettes of a single orientation in sparsely placed disjoint cells. Distinguish one link in each so that no action plaquette contains two of the marked links; one may construct them on a spacing-four grid away from wrap seams. The condition on exterior links fixes the centers of the selected plaquette caps. The heat baths on the marked links are then independent, because no term in the Gibbs density involves two marked links. Conditional on the exterior, the count of plaquettes outside their caps stochastically dominates a Binomial(m,p_β(δ)) count. In particular
    P(all selected are inside) ≤ exp(−m p_β(δ)),
    P(fewer than (1/2)m p_β(δ) are outside) ≤ exp(−m p_β(δ)/8).
The latter follows from the usual binomial lower-tail estimate, or directly by multiplying the one-link conditional negative exponential moments. Both bounds persist after integrating the exterior.

At fixed macroscopic period P, M=P/a and β≍s=log(1/a). For **any** sequence δ(a)→0, p_β(δ)=e^(−o(s)), so m p_β(δ)≥e^((3−o(1))s). Thus the event A that all cut plaquettes have a shrinking deviation radius, or even that the selected marks have fewer than half the lower-tail estimate's number of defects, has superpolynomially small Wilson probability. In the reflected K² cut law used in [PR #131](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/131), |N|≤||F||_∞ K for the bounded half source. With the [PR #127](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/127) normalized baseline D_0≥c_(P,ε) a^(8+ε), it follows that

    ||1_A N||²/(Z D_0) ≤ ||F||_∞² P(A)/D_0 → 0.

The result applies to the baseline and each fixed tested separation in the same normalization. It remains true if one also imposes stronger interior restrictions, by positivity for K and the bounded-source comparison, not by an independence claim for N.

The local thin-slab estimates may be valid on clean caps, but keeping **only configurations with a clean whole cut** cannot approximate the normalized shear. A viable gluing estimate must allow many bad plaquettes at an arbitrarily chosen shrinking threshold, proving that their *effect* is controlled, not that such configurations are absent. This does not show the remaining defects produce long-time correlations, and it does not contradict a mass gap.

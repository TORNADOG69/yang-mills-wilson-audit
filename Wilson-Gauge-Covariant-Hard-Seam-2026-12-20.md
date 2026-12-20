# Gauge-covariant hard slab translation and private-path seam roughness

20 December 2026. Actual rectangular isotropic SU(2) Wilson law. Follow-up to #246, #247 and #262. The raw unmatched endpoint effect of #262 is removed, but a distinct closed-loop obstruction survives. No mass-gap claim.

## 1. Exact Haar-preserving gauge-equivariant map

Use axis 0 as tangential translation direction, axis 3 as the normal direction of a proper slab, all side lengths ≥3. Let k be an integer with 0<|k|<the temporal circle length L0. For each vertex z inside the slab let W_k(z) be ordered temporal parallel transport along that column from z to z+k e0 (negative k uses inverse transport). For every internal non-temporal spatial edge i, set

(T_k U)_i(z)=W_k(z) U_i(z+k e0) W_k(z+e_i)^(-1).

Leave ALL temporal links, crossing links, and exterior links fixed. The same formula on temporal links is identically U_0(z), since W_k(z) U_0(z+k e0)=U_0(z) W_k(z+e0). Given all temporal links and exterior/crossing links, the remaining link map is a permutation with fixed left/right Haar multiplications. Thus it preserves product Haar exactly. The path groupoid law gives inverse T_(-k). On the periodic integer cover T_(L0) may be a nontrivial Polyakov conjugation on the inside even when its spatial permutation returns to identity; do not silently identify k modulo L0 in the map itself.

Under a vertex gauge g, W_k(z) becomes g_z W_k(z) g_(z+k)^(-1), proving equivariance with respect to the original full lattice gauge group. Fully internal plaquettes transform by translation plus conjugation (so their total action is unchanged), exterior plaquettes unchanged, and crossing 30 plaquettes unchanged. Only 3i crossing plaquettes, i≠0,3, can change. Every gauge-invariant registered source whose full support stays inside the slab is translated exactly, not replaced by a different local polynomial. For μ=e^{-S}dH/Z and ν=(T_k)_*μ, its exact gauge-invariant likelihood ratio is R=exp(S(U)-S(T_(-k)U)). No gauge twirl is needed.

## 2. Closed seam loops with private bare temporal paths

On one lower seam at z with z+e3 inside, write a transformed crossing plaquette as

U_3(z) W_k(z+e3) U_i(z+e3+k e0) W_k(z+e3+e_i)^(-1) U_3(z+e_i)^(-1) U_i(z)^(-1),

where i is either transverse direction 1 or 2. This is a CLOSED gauge-invariant Wilson loop. The two adjacent long W paths are NOT independent. Instead pick only the first temporal side, freeze the entire opposite side and all other links, and condition on them. For |k|<L0 the first side has |k| distinct temporal links and each appears once. A temporal plaquette has its two temporal edges at the SAME temporal base time and neighboring transverse columns. Hence no plaquette contains two selected links of this private temporal side.

Choose candidate crossing faces at one fixed temporal start, on one interface, with fixed direction i and all transverse (1,2) coordinates. Pack bases so their private columns are nonadjacent in the two transverse spatial directions and no is another face's opposite column. Greedy selection on the periodic 2D nearest-neighbor graph suffices: K≥L1 L2/5. The chosen private temporal links of ALL these faces share no plaquette and each selected transformed loop depends only on its own active path plus the frozen complement. This is conditional independence of the selected variables, not an independence assumption on the two adjoining paths or on arbitrary plaquettes.

For each active link, its conditional density on the unit-quaternion S^3 has von Mises–Fisher form proportional to exp(β B·q), with ||B||≤6. Its mean quaternion has norm r(κ), κ=β||B||. Here r(κ)=I_2(κ)/I_1(κ) for κ>0 with r(0)=0; monotonicity follows by differentiating the one-dimensional log-normalizing integral (variance). Also 1-r(6β)≥c/(1+β): for large κ, restrict the Haar angle density sin²θ exp(-κ(1-cosθ)) to a shell θ∼κ^-1/2 for a positive fraction of its integral, where 1-cosθ≥c/κ; bounded κ is immediate by continuity. This is the same elementary SU(2) thermal attenuation as in #246.

Conditional on the frozen complement, multiply the conditional mean quaternions and fixed unit quaternions along the private path. Independence and the operator norm imply that the absolute expected normalized trace of each transformed loop is at most r(6β)^|k|. Thus the conditional mean of each transformed deficit is at least 1-r(6β)^|k|. Distinct packed transformed deficits are independent CONDITIONAL on that common complement.

## 3. Statistical separation for hard physical displacement

Let A be the packed K original crossing plaquettes. If r(6β)^|k|≤1/4, under ν=(T_k)_*μ the event E={Σ_{p∈A}d_p≥K/2} has probability ≥1-exp(-K/32), by conditional Hoeffding (variables in [0,2] with means≥3/4, then uncondition). The same event under μ obeys #36 with tilt s=β/2:

μ(E)≤exp(-βK/4+(3/2)K log2).

It follows that TV(ν,μ)≥1-exp(-K/32)-exp(-βK/4+(3/2)K log2). Hellinger affinity ≤sqrt(ν(E^c))+sqrt(μ(E)). Moreover KL(ν||μ)≥ν(E) log(1/μ(E))-log2 and Eμ R^p≥ν(E)^p μ(E)^(1-p) for each fixed p>1.

This gives near-singularity, entropy ≥c βK and divergent density Lp moments as K,β→∞ with |k|/(1+β)→∞. For a fixed physical transverse displacement with |k|∼a^-1, fixed nonzero interface dimensions and a coupling growing slower than a^-1, these hypotheses hold with K≳a^-2. This statement is conditional on that scaling, not a claim for arbitrary faster β or a one-fine-step shift. It is a true gauge-invariant bare perimeter effect, not the open unmatched-gauge endpoint effect of #262.

For comparison even a smooth deterministic abelian field can require a hard seam cost: take temporal connection A0=0 and periodic A_i(t)=f(t)H varying with t, others zero. The original normal seams are flat. Compare the i-winding loop traces at temporal positions t and t+b, where b is fixed physical and f is chosen so the absolute trace difference is bounded below on a positive-measure set of t. Whatever crossing gluing matrices one chooses, the difference of normalized traces of the two parallel loops is bounded by Σ along the loop sqrt(2 d_p) by telescoping products of unitary matrices. Hence Σ along that loop d_p≥c/(L_i/a), with L_i the fixed physical i circumference. Summing over disjoint loops indexed by t and the other tangential coordinate gives Σ_seam d_p≥c/a, action ≥cβ/a. This is a smooth configuration obstruction, NOT a typical Wilson lower bound; the statistical private-path result above is independent of this example.

## 4. Exact limits and remaining issue

This only rules out a small unmarked hard-seam likelihood comparison based on this bare map over a macroscopic shift. It is not a proof about a differently smoothed transport, optimized gluing, Wilson conditional correlations on physical retained variables, or the actual signed source loss. For invariant A, Eμ A−Eμ A∘T_k=Eμ[(1-R)A]; equivalently use the bounded signed score (1-R)/(1+R) under the arithmetic mixture. The total-variation separation alone says nothing about that pairing: a source wholly in the untouched slab is unchanged even though the seam laws separate. Nor does the construction identify a finite-cutoff stress Ward derivative. The needed Wilson-specific registered shear bound remains open. Main untouched.

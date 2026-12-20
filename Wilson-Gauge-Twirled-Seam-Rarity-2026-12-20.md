# Gauge-twirled raw slab translations concentrate on exponentially rare Wilson seams

20 December 2026. Actual finite isotropic SU(2) Wilson law, arbitrary rectangular periodic volume. Continuation of #247, #251, #252 and #261. This is a negative result about a specific elementary change of variables, not a counterexample to the mass gap, Ward identity, or gauge-covariant transport.

## 1. Exact elementary slab map

Use all side lengths at least 3, a proper nonempty slab between two normal-direction cuts, and a nonzero tangential lattice translation b modulo the periods. Let tau permute only links whose two endpoints lie in the slab, translating them tangentially by b; keep every crossing link and all other links unchanged. This is a product-Haar-preserving bijection. All fully internal plaquettes are permuted and fully external ones unchanged; only plaquettes spanning the two interfaces contribute to the action difference. Write d_p=1-ReTr(U_p)/2, S=β sum_p d_p, and μ=e^{-S}dH/Z. Let N be the number of vertices on one cut. There are M≤6N changed face positions (3 tangential orientations per interface); this upper bound suffices even for a one-layer slab.

With convention ν_raw=τ_* μ, its likelihood ratio is R(U)=exp(S(U)-S(τ^{-1}U)). This density need not be gauge invariant under the ORIGINAL vertex gauge action: the unchanged crossing links and the translated interior links have mismatched gauge endpoints. For actual gauge-invariant test observables it is legitimate to use the gauge-twirled density Rbar(U)=∫R(gU)dg, product normalized Haar over vertices, and ν=Rbar μ. It is positive, gauge invariant, and Eμ Rbar=1; for gauge invariant F, Eν F=Eμ F∘τ. This is density averaging, NOT unweighted averaging of a nonlinear seam score.

## 2. Deterministic packing and exact independent Haar seams

Choose tangential direction i such that b≠±e_i and b≠0 modulo the periods. Such an i among the three tangential directions always exists. Fix one interface, and orient a normal-i plaquette so its two inner vertices are v,v+e_i. After evaluating at τ(gU), unchanged crossing links see gauge vertices v,v+e_i, while the shifted inner link sees v-b,v+e_i-b (the sign of b reverses for τ^{-1}). The outer-site gauge matrices cancel as usual. Up to a conjugation the seam plaquette is therefore a product of fixed SU(2) matrices interleaved with four independent site gauges, each of these four appearing once (possibly inverted), e.g. the gauge factors have order g_v^{-1},g_{v-b},g_{v+e_i-b}^{-1},g_{v+e_i}. The four sites are distinct. This holds for EVERY fixed original U, not just a flat orbit. Integration over any one of its four independent Haar variables makes the product Haar.

There are N candidate faces of the chosen orientation. Each inner site can belong to at most four of these quadruples, so the conflict graph has maximum degree at most 12. Greedy packing gives a deterministic set A of K≥N/13 faces with mutually disjoint gauge quadruples. Under gauge averaging, the deformed holonomies of this packed set have independent Haar laws for every U (conjugation at outer sites is irrelevant to deficits, or condition on outer gauges). For any bounded function of their deficits, invariance and the change of variables now give

E_ν Φ((d_p)_{p∈A}) = E_μ Φ((d_p∘τ)_{p∈A}) = E_Haar^K Φ((1-ReTr(g_p)/2)_p).

Hence the ORIGINAL seam deficit coordinates of the transformed gauge-twirled probability ν are exactly independent Haar-deficit variables. This is an identity at every finite lattice and β. It does not say the full ν is a product measure.

## 3. Exponential separation of the two laws

Let E={sum_{p∈A} d_p≥K/2}. In the independent Haar-deficit law the variables lie in [0,2] with expectation 1 (normalized trace has Haar mean zero). By Hoeffding, ν(E^c)≤exp(-K/8). Under μ, #36, 'Inhomogeneous Wilson deficit sources', equation (1), applies to precisely these deterministic K distinct faces at s_p=β/2, giving

μ(E)≤exp(-β K/4+(3/2)K log2).

Consequently TV(ν,μ)≥1-exp(-K/8)-exp(-βK/4+(3/2)K log2), and the affinity ∫√(Rbar)dμ≤√μ(E)+√ν(E^c) by splitting the integral and Cauchy-Schwarz. Binary data processing gives KL(ν||μ)≥ν(E) log(1/μ(E))-log2. In particular for K→∞ and β→∞, TV→1, affinity→0 and KL≥c β N. This conclusion covers even a one-mesh-step nonzero raw translation on a growing cut. At fixed physical cut volume and refinement N grows; no need to exchange infrared and mesh limits.

For every fixed p>1, Hölder on E gives Eμ Rbar^p ≥ ν(E)^p μ(E)^(1-p), which grows at least as exp((p-1)(β/4-(3/2)log2)K) times (1-exp(-K/8))^p. Thus no cutoff-uniform L^p density comparison, even arbitrarily close to p=1.

A complementary likelihood estimate is pointwise. Discard all nonnegative deformed deficits except the packed K faces (use the packing for τ^{-1}); integrate the independent gauge factors. For z(β)=∫exp(-βd(g))dg, this gives

Rbar(U)≤exp(β sum_{p on both old seams}d_p(U)) z(β)^K,

and z(β)≤C β^{-3/2} for β≥1 by the Haar sin² angle measure and Gaussian scaling. For s=(3/4)K logβ, #36 bounds μ{β sum_old_seams d_p>s}≤exp(-s/2+(3/2)M log2). Off that exceptional set Rbar≤exp(-(3/4)K logβ+K log C). Thus at sufficiently large β a typical set of μ has likelihood ≤exp(-c N logβ), but Eμ Rbar=1. This supplies an explicit failure of source-independent uniform integrability of the raw seam density. It is stronger than a worst-case bound on microscopic links; the atypical event is itself gauge invariant.

There is also a direct sharper affinity estimate from the same pointwise bound: Eμ√Rbar ≤ z(β)^(K/2) Eμ exp((β/2)sum_old_seams d_p) ≤ z(β)^(K/2) 2^(3M/2). Therefore 1-TV≤affinity≤exp(-c N logβ) at sufficiently large β. The raw density has no greater affinity, by conditional Jensen under gauge averaging. For slabs with at least two inside slices, the two seam inside planes are distinct and their packings may be united, giving K≥2N/13. A raw half-slab temporal reflection has the same mechanism on nonfixed transverse time planes, with a packing of disjoint unmatched vertices; one may use a proper nonempty growing subset there, not fixed-point planes.

## 4. Scope and exact alternatives

The registered local shear and its translated partner are unchanged as fields in this comparison. For a gauge invariant separated pair A, Eμ A - Eμ A∘τ=Eμ[(1-Rbar)A]. The arithmetic mixture (μ+ν)/2 represents the difference exactly as 2 E_mix[A (1-Rbar)/(1+Rbar)], with a bounded gauge-invariant signed seam score. But the theorem above rules out treating the twirled density as a small perturbation on typical Wilson seams, or applying ordinary rare-event estimates directly to its shifted expectation. It does NOT give a source-relative bound on this signed pairing. Small Eμ(E), even combined with source moments, does not control Eν[A 1_E]. No assertion about the selected registered shear contraction follows.

The obstruction uses unmatched crossing endpoints. Gauge-covariant transport of the crossing links or a smoothly smeared, renormalized stress-force insertion is a DIFFERENT map/observable and is not ruled out. #261's separated continuum Ward identities remain valid under their hypotheses. The actual missing estimate is still the source-specific signed Wilson response through the ordered limits. No main change or mass-gap claim.

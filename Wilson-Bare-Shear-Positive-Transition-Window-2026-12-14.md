# A positive thermal transition window for the exact bare shear

14 December 2026. This uses the actual shear polynomial and smears of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64/files) rather than the single-slice observables of [#111](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/111). The trace setup is related to [#15](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/15); the specialization here pairs both orientations of the same transition into a positive probability distribution and retains only opposite spatial-reflection parities. It is a reduction, not a new decay estimate.

## The two endpoints integrated exactly

Use the real bare shear P_q and the radial bump at time 2 from #64, with the same finite lattice family, same reference unit and same ordered extraction. The local stencil has physical diameter O(a), so for sufficiently fine mesh the smeared insertion fits strictly inside the slab [1,3]. Reference integer translations lie exactly on the mesh, as used in #15. Let T=exp(−H) be one physical reference unit of gauge-projected Wilson transfer, using any common energy shift, and A the two-unit slab kernel with the bare weighted insertion integrated throughout that slab. Boundary spatial weights are split in halves and one integrates the temporal links. The reflected endpoint uses the adjoint slab. Time reflection about 2 leaves this real shear and its bump invariant, so A=A*. Spatial coordinate-one reflection J commutes with T and sends the insertion to its negative, so JAJ=−A. We may use simultaneous eigenstates of H and J with J signs ε_i=±1; A_ij=0 if ε_i=ε_j, including within degenerate energy levels of the same parity.

After shifting the right slab by n, the two blank intervals have lengths 2+n and P−6−n. Thus B_(N,p)(n), up to an overall n-independent factor that cancels in the ratio, is

    Tr(exp(−(P−6−n)H) A exp(−(2+n)H) A).

This is the exact periodic contraction of the two integrated endpoints. No spatial slice multiplication assumption or vacuum replacement is made. Set D=P−8>0. For an unordered pair i,j with E_i≤E_j and opposite parity, let δ=E_j−E_i and assign the nonnegative weight

    w_ij=|A_ij|² exp(−(P−6)E_i−2E_j)(1+exp(−D δ)).

Include opposite-parity energy ties as unordered pairs with δ=0; there are no diagonal terms. At the eligible cutoffs where the denominator in #64 is positive, normalize all w_ij by their sum, producing a probability measure ν_(N,p) on δ≥0. Evaluating the traces gives exactly

    B_(N,p)(n)/B_(N,p)(0) = ∫ [exp(−nδ)+exp(−(D−n)δ)]/[1+exp(−Dδ)] dν_(N,p)(δ),

for the shifts fitting the two separated slabs. In particular, for fixed n<D the difference from ∫exp(−nδ) dν_(N,p) is nonnegative and bounded uniformly in mesh and couplings by 2n/[e(D−n)]: the pointwise difference is exp(−(D−n)δ)(1−exp(−2nδ))/(1+exp(−Dδ)). This estimate uses only pairing of orientations and positivity, not a trace-tail estimate.

## Ordered limit and the remaining positive-weight estimate

Push the measures to x=exp(−δ) in the compact interval [0,1]. The zeroth moment is 1. For every fixed positive integer n, the error bound above and the established ratio convergence in #64 identify the ordered limiting n-th moment as R(n). These are exactly the moments of the normalized mixed shear spectral measure of exp(−H) in #64. Therefore for every continuous function of x the ordered outer limits of the mesh limsup and liminf both converge to its expectation in this mixed measure. Indeed approximate the function uniformly by polynomials, take the two limits for the finite moment list with the error bound, and then decrease the approximation error. No weak convergence at a fixed finite period or arbitrary diagonal limit is assumed.

For instance, for some physical M>0 it is enough to prove

    lim_(p→∞ along extraction) limsup_(N→∞) ν_(N,p)([0,M]) = 0.

Use continuous tests supported in δ<M to deduce that the limiting mixed measure excludes that open window. Conversely at continuity points M the ordered limsup and liminf of the window weights equal the limiting mixed weight, by continuous bracketing. Exclusion of [0,M) yields R(n)≤exp(−Mn), and the full-support phase argument and stress threshold comparison of #64 then give a selected mass gap at least M/2 under the hypotheses there. This criterion concerns the mixed measure, not a claim that the selected spectral measure equals the mixture. Weights for exact opposite-parity ties cannot be ignored in proving it.

The remaining Wilson estimate is explicit: show that **opposite-parity transitions with small physical energy difference carry vanishing weight relative to the shear trace at n=0**, including thermally occupied states. A bound on single-vacuum energy differences, an absolute estimate on A, or a numerical lack of low transitions at a fixed lattice does not supply it. The trace pairing was independently checked on 284 finite integer cases, including energy ties, without using floating point. No positive scale M is established here.

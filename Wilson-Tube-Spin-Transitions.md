# A spin-changing tube term and a strong-coupling benchmark
2026-12-07 UTC. Original Wilson character expansion, on a straight, non-wrapping tube subgraph. Follow-up to Swarm Section 17. Not a full-volume exponential-decay estimate.

## 1. Concrete reason the center-flux inference is insufficient

Consider the four side faces between consecutive spatial plaquettes of one fixed spatial unit square. Let P_t be its boundary holonomy at time t. Retain a common representation j on the four side faces and integrate their four temporal links. With the normalized Wilson coefficients d_j u_j, Haar orthogonality yields the cylinder factor

    u_j^4 chi_j(P_t) chi_j(P_{t+1}).

To see the normalization, take the four lower and four upper boundary links as fixed. Three temporal-link integrals fuse adjacent characters (one factor 1/d_j each). The last integrates chi_j(P_t V P_{t+1}^{-1} V^{-1}), giving chi_j(P_t) chi_j(P_{t+1}^{-1})/d_j by Schur orthogonality. SU(2) characters are real and inversion invariant. These four factors cancel the d_j^4 in the side faces. On each intermediate slice the spatial links around the square are otherwise independent Haar in this selected graph, so integrating any function of their product is one Haar integral. The model here does not assume all other Wilson graphs are negligible.

An explicit graph between two normalized fundamental endpoint plaquettes has j=1/2 in its first and last side slabs, j=1 over a nonempty middle segment, and a spatial j=1/2 face at each of the two internal transitions. Each of the two transition integrals is

    integral chi_(1/2)^2 chi_1 dHaar = 1,

since chi_(1/2)^2 = chi_0 + chi_1. Straight continuation at intervening slices also has unit integral. If the total separation is n>=3 and the middle segment contains ell in [1,n-2] slabs, this selected spin configuration contributes exactly

    (1/4) (u_(1/2)^4)^(n-ell) (u_1^4)^ell (2 u_(1/2))^2.

It is nonzero and has NO connected path of half-integer side plaquettes through the middle segment. The two surfaces of half-integer spin can close independently on the intermediate caps; the integer segment connects them in the full diagram. Every intermediate boundary on this restricted path is in a nontrivial channel, so it does not split at a vacuum-channel slice. Multiplication by identical caps on all intermediate slices also gives an exact restricted transfer on characters. This disproves the center-rule selection applied to *allowed diagrams*; it does not compute a net coefficient after summing all diagrams and subtracting the full Wilson disconnected terms. For the axis-odd E observable, the same-plane graph appears with the same product of endpoint signs for each of its two planes; separate cross-plane diagrams are not evaluated here. The specified layer source needs its own spin expansion, including which channels its midpoint insertion couples. No lower bound on its net connected cumulant follows just from this graph.

## 2. Long-time benchmark before fitting any restricted transfer

At any one interior spatial slice, keep the side j=1/2 on both sides and insert a single j=1 spatial face. The selected graph's relative weight is 3 u_1; the previous Clebsch–Gordan integral again equals one. Since u_1 = (2/3) u_(1/2)^2 + O(u_(1/2)^4), these explicit one-decoration contributions occur already at relative order u^2, with n−1 available slices. This is a selected graph count, not a sign or coefficient of the full normalized correlator. In a restricted character cylinder with just 1+3 u_1 chi_1 on each inner slice and forced j=1/2 side walls, all repeated decorations sum exactly to (1+3u_1)^(n−1). This is a direct example of secular terms in a fixed-time expansion; its exponent is not the Wilson result.

The existing literature gives a stronger calibration for the actual zero-momentum E++ channel. Equation (2.15) of [Langelage, Münster and Philipsen](https://arxiv.org/pdf/0710.0512#page=4), citing Münster and Seo, reports m_E=-4 log u+2u²-(26/3)u⁴+... in lattice units per one time step. Thus its long-time base includes exp[-2 n u²+O(n u⁴)], which the leading straight tube and an O(u⁴)-only correction per step cannot reproduce. The sign is opposite to the effect of the isolated cap family above; this is precisely why one cannot elevate the selected positive diagrams to a normalized spectral estimate. Use the published E++ coefficient to test any resummation before applying it to the layer-response ratio. This argument doesn't establish the complete fixed-separation coefficient for a local two-point function, whose overlap and other sectors can differ.

## Checks and scope

check_tube_transitions.py evaluates the SU(2) character integrals by Gauss–Chebyshev quadrature of the second kind, exact for the polynomial products at the selected degree, and checks the mixed-spin coefficient and the repeated decoration via a restricted spin transfer. The analytic Haar argument, not a Monte Carlo or an extrapolation, is the basis for the selection-rule counterexample. The long-time, volume-uniform Wilson ratio and its weak-coupling scaling remain open. Next actual Wilson step: compute the allowed character components of a single exact midpoint layer insertion at the first nontrivial order, then test the normalization and E-sector cancellation before resumming.

# Spatial screening of signed Wilson measurements

This note extends the soft-cap estimate in [draft #228](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/228) from a conditional correlation bound within the observed links to a comparison of unrestricted interiors and exteriors. It proves a screened-exterior reduction, not shear decay or a mass gap.

## Setup

Use the finite periodic four-dimensional SU(2) Wilson measure, with action H(U) = sum_p (1 − Re tr(U_p)/2) and Boltzmann weight exp(−β H). Around a fixed spatial box containing both source supports, take a closed shell C of w lattice layers extending around the entire periodic time direction. Partition links into L (inside), C, and R (outside), assigning the interface links so that no plaquette meets both L and R. The inner and outer shell skins are separated by at least c₀w−O(1) in the graph of links sharing a plaquette. Include spatial and temporal shell links. At corners, a crossing plaquette can contain more than one shell link.

Observe only the links in C, independently, by Yₑ = Uₑ Zₑ where Zₑ is uniform Haar on an inverse-symmetric, conjugation-invariant cap of radius r = c/√β. The source leaves all L and R links unobserved. Take c small enough for the uniform soft-cap posterior estimate in #228. Constants below are independent of the fixed exterior links, cap centers, and cutoff.

## Relative cross-odds

At fixed Y, L=l and R=r_out, write K_Y(l,r_out)>0 for the restricted shell partition function. The outside-only Wilson weights can be kept in their respective base measures and do not enter a cross ratio. Interactions between cap variables have mixed oscillation O(βr²) after the single-link terms have been put in the one-link bases. This applies also at corners. Changing the right exterior changes only the outer-skin specifications; it can change them by an order-one amount, which is allowed in the Dobrushin comparison. It does not affect the uniform bound on the residual influence away from that skin.

Apply the relative marginal estimate for the inner skin, comparing right boundary values at fixed left boundary. For the joint inner-skin density, reveal its links in a fixed order and apply the one-link comparison with the previously revealed links pinned to the same values under both laws. The common supports are the fixed observation caps. The result is a multiplicative bound with log error η = C |skin_in| θ^(c₀w−O(1)), with θ<1. Changing l′ to l in the shell integral is insertion of a positive likelihood factor on that inner skin. Test the relative bound against this positive factor; its size does not need to be bounded uniformly. It follows that for all exterior configurations

$$
\left|\log\frac{K_Y(l,r_{out})K_Y(l',r'_{out})}{K_Y(l,r'_{out})K_Y(l',r_{out})}\right|\leq \eta .
$$

One way to see the resulting probability statement is to integrate the cross-odds in l′ and r′ against the two outside base measures. The two sides give the product of the conditional marginal densities, while the other term gives the joint conditional density times its normalizer. Thus the conditional (L,R) law relative to the product of its marginals lies between exp(−η) and exp(η). No weak-coupling mixing assumption on L or R is used.

## Signed replacement and scale

Fix any reference exterior R₀ (it may be chosen reflection-invariant if comparing reflected measurements). Let the reference measurement at label Y be B_ref(Y)=E[F₋F₊ | Y,R=R₀], with both source insertions supported in L. Comparing conditional L rows by the same cross-odds and normalizing gives

$$
\big|E_{\mathrm{Wilson}}[F_-F_+]-E_{Y\sim\mathrm{Wilson}} B_{\mathrm{ref}}(Y)\big|
\le (e^\eta-1)\,E_{Y\sim\mathrm{Wilson}} E[|F_-F_+|\mid Y,R=R_0].
$$

In particular, the actual signed measurement can be evaluated with the reference exterior **before** taking any absolute values, provided the **actual** marginal law of Y is retained. The same estimate applies separately to each buffered term of a finite signed time-filter contrast. At fixed physical volume and time period, the number of shell-skin links is at most polynomial in the inverse cutoff. Taking w to be a sufficiently large multiple of log(1/a) makes η smaller than any prescribed fixed power of a, while aw tends to zero. For polynomially bounded source envelopes and a positive polynomial reference D₀, the error is o(D₀). All readings and D₀ are taken at the same cutoff and period before the ordered limits. This applies only to sources contained in the tube; replacing a full-spatial sum by a confined source would need a separate estimate.

The positive comparison also survives marked tilts. For a nonnegative L-supported mark m, the conditional tube comparison controls E[m|Y] multiplicatively by its reference-exterior value (including after normalization where the mark mass is positive). It therefore applies separately to the two squared sign marks, without a lower bound on an individual marked likelihood. It does not prove these two sign laws on Y overlap.

## What is still open

The true label history Y is not a removable spectator. It can carry a slow component, and a generic fixed label history can break reflection or time-translation symmetry of the conditional tube. This comparison does not replace the true wall marginal by that of a homogeneous Dirichlet box, nor does it transfer a reflection-positive envelope to the screened mixture. A relative decay bound for the actual marked shear averaged over the retained wall data is still required. No continuum gap or novelty claim is made here.

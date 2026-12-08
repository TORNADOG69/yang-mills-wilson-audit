# Exact Wilson weight of a two-square temporal chord
2026-12-08 UTC. Follow-up to Wilson-Tube-Integer-Chord-Budget.md. One selected family in the original open-time Wilson character expansion, not the net glueball coefficient.

Let distinct adjacent spatial unit squares A,B meet along just one link. They may be coplanar or folded. Write chi_A and chi_B for their fundamental traces (not half traces), and u and v for the normalized Wilson coefficients c_{1/2} and c_1. Consider a length T>=1 history with one slab carrying fundamental temporal plaquettes on the six outer edges and spin 1 on the shared edge. The other T−1 slabs are fundamental single-square tubes. At each end of the special slab use one fundamental spatial cap, on B where the single-square state is A, and on A where it is B. At an endpoint a trace insertion replaces the outer tube state; the cap is still a Wilson plaquette. Keep trivial representations elsewhere.

## Exact seam normalization

At the shared link the state chi_A chi_B belongs to spins 0 and 1, by the decomposition of two fundamental representations (the SU(2) fundamental is self-dual). Let P_0 and P_1 project onto those shared-link spins, with all other link spins fixed. Integrating out the shared link gives P_0(chi_A chi_B) = (1/2) chi_outer where chi_outer is the trace of the six-edge loop: orient the two loops oppositely along the link and use fundamental Schur orthogonality. Its squared Haar norm is 1/4 because the outer-loop holonomy is Haar. The unprojected squared norm is 1: conditional on the shared link, the three-link paths of the two squares are independent Haar, and a fundamental character has unit Haar norm. Hence the chord state P_1(chi_A chi_B) has squared norm **3/4**, with no truncation or fitted constants. In particular a local center/singlet check did not merely give a candidate; this selected graph is nonzero.

In temporal gauge the normalized temporal kernel on each link is convolution by the central Wilson weight, with eigenvalue c_j on its spin-j matrix elements. The residual gauge averaging acts as identity on the gauge-invariant states here. Thus propagation on the chord state costs u^6 v per slab. The two caps cost (2u)^2 and the ordinary single-square segments contribute u^{4(T−1)}. The selected history contributes exactly

    u^{4(T−1)} · (2u)^2 · (3/4) · u^6 v
    = 3 u^{4T+4} v
    = 2 u^{4T+6} + O(u^{4T+8}),

using v = (2/3)u^2 + O(u^4). This expression is for two unnormalized traces. Divide by 4 for two observables tr/2. For comparison the no-chord six-edge channel has norm squared 1/4 and the same two caps, giving u^{4T+4}; the chord does not modify that relative order-four weight.

## Projection that is safe before any diagram count

For this fixed pair and chord, both choices of single-square endpoint feed exactly the same chord state after multiplication by their complementary cap, since chi_A chi_B = chi_B chi_A. The selected contribution as a matrix of A/B endpoint choices is therefore the weight above times the 2×2 all-ones matrix. A source weighing A and B oppositely cancels this pair exactly, but a source giving them equal weights does not. In particular this is not a theorem that all such diagrams cancel in a spatially summed E channel: coplanar pairs get equal signs, and not every folded pair has to be in the same two planes chosen by the source. No other graph families or vacuum terms have been added.

This is a concrete strong-coupling diagram check; compare the full Wilson mass expansion of Langelage, Münster and Philipsen (https://arxiv.org/abs/0710.0512), whose spectral coefficients include all relevant connected contributions. Here one short excursion has a positive weight, not necessarily a positive net spectral correction at relative order six. We still need the spatial-decorations and vacuum-subtraction accounting at relative order four. Nothing here controls weak coupling or the continuum gap.

## Reproduction

Run python check_chord_exact_amplitude.py. It performs exact finite Haar quadrature on three independent unit quaternions using the 24-cell, matching all moments of degree <=4 used in the calculation. It verifies the shared-link conditional average, squared norms and orthogonality, and the symmetric/antisymmetric quadratic forms.

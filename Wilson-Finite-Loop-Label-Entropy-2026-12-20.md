# Finite Wilson cut-label occupancy by small-rotation entropy

2026-12-20. Follow-up to #237 and #239. **A cutoff-uniform finite-label occupancy result, not a shear-decay or mass-gap proof.** The registered source is still the selected symbolic P_q in #236; the loops below are candidate labels, not replacements for that source.

## 1. Direct Wilson perturbation bound

On a finite nondegenerate periodic four-dimensional lattice let mu be the normalized SU(2) Wilson measure with S(U)=beta sum_p (1-ReTr(U_p)/2). For a set L of m oriented independent positive links, fixed X_l in su(2), let R_t send U_l to exp(t X_l)U_l for l in L and leave the other links unchanged. Write mu^X=(R_1)_*mu. Haar preservation gives

D_KL(mu^X || mu) = E_mu[S(R_1 U)-S(U)].

For each plaquette, differentiating its four-factor product (inverted links give the same operator-norm bounds) gives |d²/dt² ReTr(U_p(t))/2| <= (sum_occ ||X_l||op)^2 <= 4 sum_occ ||X_l||op². Counting all six plaquette incidences of each link, |S''(R_t U)| <= 24 beta sum_l ||X_l||op². The expectation of the first derivative at zero vanishes by differentiating the invariant Haar integral of exp(-S(R_t U)). Taylor's formula therefore yields

D_KL(mu^X || mu) <= 12 beta sum_l ||X_l||op². (1)

This is an averaged change-of-variables bound, not a worst-case action comparison. A mixture of these rotations has the same bound by convexity. In particular, independently choosing uniform Haar rotations on balls of radius 3/sqrt(beta) at m links produces a law q with D_KL(q||mu)<=108m.

## 2. Uniform occupancy for wrapped loop labels

Choose m loops contained in the two spatial cuts, each with one private active link appearing once (either orientation) in that loop and absent from all the others. The loops can be long, but m must remain fixed. Let theta(W)=dist(W,I) in SU(2) with theta in [0,pi] under the round unit-quaternion metric. For an integer k>=2 label each loop by floor(k frac(sqrt(beta) theta(W))) in {0,...,k-1}. These are finite gauge-invariant labels.

Assume pi sqrt(beta)>=3 and 3/sqrt(beta)<=pi/2. For any initial holonomy, put s=sqrt(beta) theta(W). A complete unit period contained in [0,pi sqrt(beta)] lies at distance less than one from s; choose in it the center of the desired bin, at distance less than two from s. A radial geodesic moves the holonomy to that target. With delta=1/(4k), the ball of radius delta/sqrt(beta) about the target is entirely in the desired bin by the 1-Lipschitz property of theta. A private link realizes that holonomy motion by a group isometry, including for an inverse occurrence. Its target ball is contained in the jitter ball of radius 3/sqrt(beta). The ratio of Haar volumes is at least (4/pi²)(delta/3)^3, using the radial density sin²(r) and 2r/pi<=sin(r)<=r for r<=pi/2. Hence independently of the initial field each full label cell E has q(E)>=c, where c=[(4/pi²)(1/(12k))^3]^m.

Binary relative entropy gives D_KL(q||mu) >= q(E) log(1/mu(E))-log 2. With (1), every original joint cell obeys

mu(E) >= p_* := exp[-(108m+log 2)/c] >0. (2)

The bound is intentionally crude; it is uniform in lattice volume, beta and cut separation for fixed m,k under the stated geometry. It does not rely on a transfer spectral gap, a Gaussian approximation, or the probability of a near-flat box. It applies to the actual full Wilson law on the periodic lattice. For ordinary (nonwrapped) bins of scaled plaquette angles, an analogous argument is conditional on simultaneous scaled-angle tightness; unscaled broad holonomy bins are not justified by (2).

For any reference law on the same finite label alphabet, its reverse KL relative to the physical label law is at most log(1/p_*). Moreover, for any square-integrable mark F, h=E[F|label] obeys ||h||_p <= p_*^{1/p-1/2}||h||_2 for p>=2 because max|h|<=||h||_2/sqrt(p_*). These are facts about the COARSE forecast only. They do not imply the corresponding bound for the original unprojected forecast.

## 3. Reflection-compatible candidate labels

For distinct spatial coordinate directions i,j,k, take the two six-link chair words (i,k,-i,j,-k,-j) and (-i,k,i,j,-k,-j), rooted on the i-reflection plane. Their active k-links at root+i and root-i are private (side lengths >=3). They are interchanged by i-reflection. The difference of their wrapped integer labels is i-reflection odd, center even for contractible loops, and invariant under time reflection fixing that cut. Use disjoint copies on the two distinct cuts. The symmetry is compatible with one spatial shear reflection, not a proof of the remaining symmetries or a nonzero overlap with the registered shear.

For the actual marked forecast m=E[F|full cut] and Y these labels, the retained squared fraction is ||E[m|Y]||_2²/||m||_2². Formula (2) controls inverse probabilities of Y but gives no lower bound on that fraction. A source-specific comparison, with actual P_q, is essential. More loops cannot be inserted indefinitely while keeping the stated constants uniform. Wrapped labels can also discard physically relevant smooth information.

## 4. Why trace bounds alone cannot replace the occupancy test

For context, an exact two-state positive Markov transfer T=Pi+lambda(I-Pi) with invariant probabilities (1-eps,eps) has a fixed physical gap if lambda=exp(-ma). Let D multiply by state indicator 1, and put N=T^s[T^d,D]T^s, H=2s+d. In orthonormal coordinates the commutator is skew, so N=lambda^s[T^d,D]. Thus its relative kernel is zero on the diagonal, off diagonal of magnitude lambda^s(1-lambda^d). For the antipodal periodic cut law P=p_H² pi²/Z, Z=1+lambda^(2H), the normalized squared mark assigns all mass to off-diagonal endpoints, of unmarked probability 2 eps(1-eps)(1-lambda^H)^2/Z. Every normalized 2+delta moment diverges as eps->0 at fixed positive physical times. Upper transfer energies and trace remain bounded. This is a comparison model, not the actual SU(2) shear. It explains why a uniform physical bound on retained-label probabilities is a separate useful input and why retention of the original source must still be proved.

## Open step

Prove a source-relative approximation by a fixed number of gauge-invariant finite labels, or an appropriately controlled increasing dictionary, with the same actual Wilson source, common physical baseline and ordered limits of #64/#209/#210. Establish the late physical contraction independently. Neither (1) nor (2) gives uniform q<1 for the registered spectral reading. No continuum mass gap is claimed.

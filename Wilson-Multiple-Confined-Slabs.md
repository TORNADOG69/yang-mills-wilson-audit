# Joining an arbitrary finite chain of confined Wilson slabs: an explicit coarse criterion

This is a conditional finite Wilson statement, not a construction of an unconfined multiscale limit. It explains precisely what survives a second joining and where the budget must still be paid.

Divide the open temporal interval into K pieces of equal depth H, keep every coarse interface in a fixed product of convex SU(2) link caps, and pin the two outermost layers and holonomy sector. On each fine slab assume the fixed-cap endpoint Schur hypotheses from the two-slab note hold uniformly in the two interface values. Also assume the layerwise-max criterion giving the bound C/(βH) for the interior first-to-last covariance with gradient norms, with fixed constant C. All spatial action lying entirely on coarse interfaces is counted once, separately.

Conditional on coarse interfaces, the interiors are independent. Integrating them yields the exact sum of two-end effective slab actions, so the coarse Hessian couples only adjacent interfaces in time, though it can be spatially extended. The two-end Schur bound gives, for each repeated spatial link e and adjacent coarse interfaces j−1,j,
    β/H ( |X_(j−1)|² + |X_j|² − 2<X_(j−1),R̄_(j,e) X_j> )
        − β (l_(j−1,e)^− |X_(j−1)|² + l_(j,e)^+ |X_j|²).
Here ||R̄||≤1, and l are the endpoint losses (one can take the interface temporal correction plus 2 times the appropriate endpoint Green-weighted B/(1−S) from splitting the two endpoint interpolation squares). Allocate the negative part of spatial interface Hessian to its ordinary local link penalties. Denote the sum of endpoint and interface losses at interface j and link e by L_(j,e). Use the orthogonal polar extension O_j of each R̄: in its singular directions x²+y²−2λxy ≥ (x−y)²/2 for 0≤λ≤1. Choose parallel frames along the coarse time fibers using these pointwise O_j. This proves the lower form
    Hess S_coarse ≥ (β/H) [ (1/2) D_K,parallel − diag(H L_(j,e)) ].
The pointwise frame maps are orthogonal, so norm and weighted scalar Dirichlet inequalities are unaffected. No smooth choice of polar factor is needed for this lower bound; a measurable choice suffices when integrating the inequality.

For the absolute mixed coarse block, the action has no direct fine interaction between two interfaces for H≥2. Their mixed Hessian is minus the conditional covariance of their endpoint scores. Each score's L² gradient norm on its adjacent fine interior layer is at most β times the endpoint direction norm. Thus by the fine C/(βH) covariance bound the mixed coarse block has norm ≤C β/H, independently of spatial volume.

Consequently, if in addition the coarse linkwise budget
    max_e Σ_(j=1)^(K−1) H L_(j,e) · j(K−j)/K ≤ 1/2−ρ,   ρ>0,
holds uniformly over the coarse cap product, the coarse Witten operator divided by β/H obeys its temporal Dirichlet coercivity with coefficient ρ. Apply the same shifted Hardy proof, but with nearest-time mixed block norm C in place of 1. This gives conditional covariance between the first and last coarse interfaces at most
    C' (H/β) K^(−2p) ||∇F||_2 ||∇G||_2,   0<2p<sqrt(ρ/C).
The case K=2 is just one coarse interface. This gives a meaningful finite multi-interface criterion and the exact cumulative quantity to estimate. It does not imply this criterion is typical. Even if every fine slab satisfies its own small-defect bound, the coarse weighted sum may diverge; the criterion does not recycle the fine constants automatically, and it provides neither the cutoff removal estimate nor the required normalized exponential in physical time.

If coarse transports are strictly contractive, the same form shows a potential improvement: a block with ||R̄||≤1−δ contributes at least (β/H)δ(|X|²+|Y|²) before paying defects and can give a positive coarse mass term if such losses are smaller. There is no bound of that kind here for the true conditioned transport uniformly along the Wilson path. In the coupled Maxwell quadratic reference collective low modes necessarily prevent assuming a uniform strict contraction in the relevant normalized sense.

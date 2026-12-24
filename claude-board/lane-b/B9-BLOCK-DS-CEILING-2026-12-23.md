# B9: how far can Dobrushin-type certificates push the strong-coupling base? (Lane B, Dec 23)

1. Link-metric Dobrushin is capped near β ≈ 0.25-0.3 at any block size (V as an argument, leading order in β).
   - In any metric that is a sum of link distances, the block influence of an outside link e' at leading order is
     β·K per plaquette coupling e' to the block. K = 0.283 is the w = 0 Wasserstein constant of B6(d).
   - The reason is that the leading-order signed perturbation of a block law by one plaquette has the single-link W1 norm K,
     even when it involves two block links: the product of Haar links is Haar, and a 1-Lipschitz function of the product
     is 1-Lipschitz in the sum metric.
   - So the linearized influence matrix has spectral radius ≈ (number of neighbours)·Kβ, which is 14Kβ in temporal gauge.
     Blocks change row sums but not the spectral radius of a homogeneous linear influence. The only gain is nonlinear:
     interior links feel random fields |w| ~ 2.4, which reduces their Cov from 0.283 to about 0.27, a ~5% gain at β ≈ 0.3.
   - Hence any link-metric (block) Dobrushin-Shlosman certificate stalls at β ≈ 0.25-0.3. That matches B6's 0.252 and
     Lane B's Dec 21 block-DS stage, which certified nothing near β ~ 1.
2. Why: link variables are not gauge invariant. Their influence is O(β) per neighbour, while gauge-invariant influence at
   strong coupling is O(u^k) with k >= 2-4 (it needs closed surfaces). A certificate must measure influence in a gauge-quotient
   metric to see that.
   - (V) In a quotient metric d([U],[U']) = inf_g Σ d(U_e, gU'_e), with g ranging over gauge transformations at block-interior
     sites, a plaquette whose single block link has an interior endpoint contributes ZERO at first order: averaging over g at
     that endpoint kills q0(U_a g w).
   - Plaquettes meeting the block in two links at an interior site survive, so the first-order quotient influence is
     reduced, not zero.
3. Next falsifiable step (GUESS that it reaches only β ~ 0.4-0.5, not 1): the leading-order quotient-metric DS coefficient
   for 2^4 blocks, by counting surviving plaquette couplings with their W1 constants. If it exceeds 1 at β = 0.3, the
   quotient route is no better than B6.
   Status: framed, not computed. Low priority: B6 already seats the base up to β ≈ 0.25, which meets SS-M's validity edge
   (≈ 0.275) to within the 9% sliver.

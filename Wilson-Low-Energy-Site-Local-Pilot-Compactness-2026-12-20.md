# Low-energy Wilson site-cut local pilot compactness

20 December 2026. Actual finite SU(2) physical transfer and its ground Doob path. A cutoff-uniform finite-rank approximation in each fixed microscopic conditional link fiber for states in a genuine physical energy band. Not a finite-dimensional approximation of the full macroscopic cut and not the physical mass gap.

## 1. Actual low-band site derivative control

Normalize T by its physical Perron root lambda0. Use W=psi f in the spectral band 0≤H−E0≤Lambda, psi the normalized invariant positive Perron state, and pi=psi² Haar. A band hypothesis, not just a bound of the mean energy, is required. For a fixed link e, #255 section 2 in the original Wilson ring proves ||D_e T||_(S^P)≤C sqrt(beta) Z_P^(1/P), uniform in even auxiliary P, on the full-Haar map (derivative may leave the gauge-invariant range). Take P→infinity at each FIXED cutoff/volume to get ||D_e T||≤C sqrt(beta) lambda0. This is a derivative of elementary T, not of T^P. For a fixed pair e,f, the same even cyclic absolute kernel argument gives ||D_e D_f T||≤C beta lambda0: mixed derivative contains the product of two local first-action scores and a second action derivative bounded by C beta, supported on a fixed number of neighboring plaquettes. The deterministic tilt of #36 pays C^P by bounded multiplicity. This is the gauge-projected trace; do not replace it with an unprojected periodic trace. For invariant input the unprojected operator agrees with physical T. The band gives W=(T/lambda0)G with ||G||≤exp(a Lambda)||W||. Hence ||D_e W||²≤C beta exp(2a Lambda)||W||².

Differentiate the positive unprojected Perron integral psi=M K M psi, with the Perron normalization understood. Its score D_e log psi is the spatial half-action score plus the conditional temporal score, whose squared magnitude by Jensen is bounded by C beta² times the finite sum of spatial deficits and conditional temporal deficit. In particular under the actual marked law pi |f|², #265 section 3 bounds each spatial beta d moment by C exp(a Lambda)||W||². The symmetric temporal marked tail #277 integrates to E_rho[|f(U)|² beta d_tm]≤C(1+beta a Lambda)||W||², because 0≤d≤2 and the additive energy error is integrated only up to 2 beta. Thus the quotient derivative gives

    E_pi |D_e f|² ≤ C beta [exp(2a Lambda)+1+a beta Lambda] ||W||².     (1)

All constants are independent of volume and cutoff for the fixed link. This does not use fourth moments of f or the nonlocal polar map to electric labels. It extends to Hilbert-valued f in the band componentwise. It is an upper derivative control, not a lower response.

## 2. Middle conditional chart and marked truncation

Use the stationary three-slice law V,U,W_next from #278. Condition on neighbors and the complement of a color of links sharing no plaquette. At one live q, its exact vMF density is exp(kappa x), x=q dot s, kappa=beta|S| with S the sum of six unit staples. Let z=kappa(1−x). Exact identity for the six incident spatial/temporal deficits:

    sum beta d = beta(6−|S|)+z ≥ z.

If |S|<3, this sum is ≥3 beta. The event z>R or kappa<3 beta is contained in a fixed finite union of large-incident-deficit events. #265 spatial finite-band tail and #277 symmetric temporal tail on BOTH adjacent edges give

    E[|f(U)|² 1_bad] ≤ [C exp(−c R)+C a Lambda] ||W||²

for beta≥R and fixed R (the temporal energy cost at most twice). For good pins kappa≥3 beta and retained z≤R<kappa, the radial density is proportional to exp(−z) z^(1/2)(1−z/(2kappa))^(1/2)dz, independent of uniform angular n on S². Conditional on the retained cap, this normalized density is comparable to normalized z^(1/2)dz × Haar(n) on [0,R], with constants depending only on R. No lower bound for the ordinary probability of all links in a growing cut is used.

## 3. Finite fiber approximation of arbitrary low-band state

In the (z,n) coordinates the exact unit S³ gradient squared is

    z(2kappa−z)|partial_z f|² + [kappa²/(z(2kappa−z))] |grad_n f|².

It dominates kappa/R times the reference radial Jacobi Dirichlet form coefficient z(R−z), and kappa/(2R) times the unit sphere angular form. In reference radial weight z^(1/2)dz, degree n polynomials are eigenfunctions of the Jacobi form with eigenvalues n(n+3/2), by elementary Sturm–Liouville orthogonal polynomials. S² eigenvalue for degree l is l(l+1). Thus projection onto radial polynomial degree≤L and angular harmonic degree≤L in the reference cap gives error ≤C_R/(L+1)² times the reference energy; comparison of normalized weights gives same bound using cap Wilson energy. Equivalently take the best true conditional L² projection onto these cap tensor polynomials. Extend basis by zero outside z≤R and set it zero on bad pins. This is a finite-dimensional fiber (dimension (L+1)^3), not a global projection of finite rank. The cap mass is included when integrating all frozen data, so no conditional-tail denominator appears. Combined with (1), the projection Pi_e obeys

    ||f−Pi_e f||²_(three-slice law) / ||W||²
    ≤ C exp(−c R)+C a Lambda + C_R (L+1)^(-2)[exp(2a Lambda)+1+a beta Lambda].

At fixed physical Lambda on a scaling sequence with beta→infinity and a beta Lambda bounded (in particular logarithmic beta), choose R and then L fixed independently of cutoff to make the bound as small as desired in the refinement limit. The approximating coefficients are arbitrary functions of the frozen data and do not require knowledge of the registered coefficient table. For m FIXED independent links of the same color, the conditional projections commute: pin-dependent frames and concentrations do not depend on any other active links. The tensor approximation error is bounded by the sum of m individual errors. Different colors need not commute, and growing physical cut cardinality costs m; no global compactness claim follows.

## 4. Remaining spectral-source issue

This gives actual conditional microscopic relative compactness of low-energy ground-vacuum site vectors, including columns selected into a genuine finite-energy band. It does NOT show that the full finite-period antipodal marked matrix is in such a band, or that a fixed local collection captures its late shear. On a same-period half kernel T^s A T^r, changing the free pads by fixed physical delta gives an exponential estimate on entries with |E_i−E_j| large from a different guarded reading; this does not exclude high-high entries with small energy difference. No interchange of the auxiliary cutoff-wise period limit and the target ordered limit is used. Neither a large bare polynomial Rayleigh mean nor positivity of transfer excludes a tiny hidden slow spectral component. The actual registered propagated source needs collective retained variance on the full cut, and a physical lower response, not just local approximation. Uniform late-time D(u+b)<=qD(u), q<1, and the mass gap remain unproved. Main unchanged.

**Approximation scale and gauge frame.** All magnetic indices are included at every angular degree, so the projection range is independent of the choice of transverse frame. The error above is relative to the full source norm. Centering under the pinned product law is a contraction, so it also bounds the absolute error of centered innovations. A physical single-step innovation can be only O(a)||W||²; proving a retained fraction of that innovation from the present norm bound would require an o(a) error, not merely fixed small epsilon. The fixed-R, fixed-L theorem does not supply that sharper error.

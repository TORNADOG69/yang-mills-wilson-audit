# Marked folded temporal force and exact center-sign frustration reduction

21 December 2026. Actual finite isotropic SU(2) Wilson ring, original antipodal two cuts and the same registered mark. Complements #265, #277 and #282. The near-negative-center branch is separated by an exact conditional Ising model and a spatial cochain bound. No physical mass gap claimed.

## 1. A contact-free folded temporal deficit estimate

Use K, J, h=J/K and mu=K²/Z as in #282. Write t_p=ReTr U_p/2 and d_p=1−t_p. Choose a cut spatial link e; in either adjacent arc its action S_+ has exactly one incident temporal plaquette p and four half-weight spatial plaquettes on the fixed cut (nondegenerate lattice). Let X_i be the three fixed unit quaternion left rotations of e. Each X_i² S_+ ≤3 beta. For k=log K, derivative of the normalized positive bridge gives X_i k=−E[X_i S_+|C], and X_i² k=Var(X_i S_+|C)−E[X_i²S_+|C]. The directional square identity from #282 yields for any smooth cut-only mark, complex allowed,

    E_mu |h|² Var(X_i S_+|C) ≤3 beta ||h||²_mu + (1/2)||X_i h||²_mu,
    E_mu |h|² |X_i k|² ≤3 beta ||h||²_mu + ||X_i h||²_mu.

Set A_i=(1/2) sum_(four spatial faces s) X_i t_s. Then sum_i A_i²≤sum_s(1−t_s²)≤2 sum_s d_s. Spatial forces are deterministic conditional on C; X_i S_+=−beta(X_i t_p+A_i). The tangent identity sum_i(X_i t_p)²=1−t_p² gives, using conditional mean plus variance, the bound

    E_bridge,mu |h|²(1−t_p²)
    ≤ 27 beta^−1 ||h||²_mu + (5/2) beta^−2 ||grad_e h||²_mu +4 sum_(four spatial s) E_mu |h|² d_s.

By #265 the last sum is O(beta^−1 R_k) for the actual separated marked anchor. This is a marked estimate with the correct original antipodal ring, not a contact source square. It is conditional on controlling the actual gradient on the right. Summing over spatial edges gives the same averaged inequality, with the averaged gradient. No uniform sum-gradient budget is assumed.

The analogous higher folded moments follow from an exact full-ring force recursion. For a fixed X_i put F= X_i S_full. Haar integration by parts and |X_i F|≤C beta imply, with M_p(h)=E_ring |h|² F^(2p),

    M_p(h)≤ C_p beta M_(p−1)(h) + 2 [M_p(h) M_(p−1)(X_i h)]^(1/2),
    M_p(h)≤ C_p sum_(j=0)^p beta^(p−j) ||X_i^j h||²_mu.

Use Young then induction. This holds for complex h by D|h|²=2 Re(conj(h) Dh). Reflection at antipodal cuts gives F=Y+Y' with conditionally iid real forces given C, including the half spatial weights. Jensen on the independent copy gives E|Y+E Y|^(2p)≤E|Y+Y'|^(2p), and |E Y|^(2p)≤2^(-2p)E|Y+Y'|^(2p); the triangle inequality bounds the single-arc force. Subtract the spatial half force using #265 marked spatial face moments. Thus

    E |h|²(1−t_p²)^p ≤ C_p [beta^(−p) R_k + sum_(j=0)^p beta^(−p−j) sum_i ||X_i^j h||²_mu].

This would provide polynomially small unfolded-angle bad tails if thermal-scale higher derivatives of h were known. They have not been proved for the actual full-cut forecast; #255 numerator derivatives do not give them after division by K.

## 2. Exact conditional center Ising law

Freeze all spatial link values, all other temporal links, and the SO(3) projections of the first adjacent temporal connectors. Choose measurable SU(2) lifts tau_x of those projections at spatial vertices. Actual connectors are sigma_x tau_x with sigma_x in ±1; Haar disintegration gives equal sign priors. For a spatial bond e=(x,y), t_p=sigma_x sigma_y b_e where b_e is the fixed real half trace for the chosen lifts. Only the temporal plaquettes on this layer depend on these signs. Their exact conditional Wilson law is the signed Ising distribution proportional to exp(beta sum_e b_e sigma_x sigma_y). Since h(C) uses only the two actual spatial cuts, its squared marked weight is fixed in this conditioning. No source moment or independent bridge substitution is involved.

Let U(sigma)=sum_e |b_e| 1_{b_e sigma_x sigma_y<0}, U_min=min_sigma U(sigma), and N_v the number of spatial vertices. The conditional entropy bound H≤N_v log2 and free energy ≤ground energy give

    E[ U | fixed data] ≤ U_min + N_v log2/(2 beta).

On each configuration sum_p (1−t_p)=sum_e(1−|b_e|)+2U(sigma). The first term is bounded by sum_e(1−t_p²) from section 1. On marked expectation and division by spatial edge count N_e, this proves

    E |h|² average_p(1−t_p) ≤ E|h|² average_p(1−t_p²)
       +2 E|h|² U_min/N_e + [N_v log2/(beta N_e)] ||h||²_mu.

This is exact even with frustrated couplings or torus twists. A per-edge inference from the layer average requires translation invariance of the full marked density (or translates of source and probe averaged together); a fixed local smear is not automatically invariant. For nondegenerate rectangular tori N_e=3N_v. The remaining term is now a minimum center-sign frustration density, not a pointwise bridge kernel ratio.

## 3. A spatial cochain repair bound and Bianchi condition

Define bond sign alpha_e=sgn b_e (take either sign at zero), and a bad face when product of its four alpha_e is −1. Let B be the number of such faces. On an m-box in the spatial lattice, choose a root uniformly and use a path changing coordinates in order 1,2,3 to gauge the path signs to +. For a remaining edge in direction j, its mismatch is the product of face curls on the ribbons obtained by commuting its j step past the trailing coordinates k>j. For a fixed bad face in a (j,k) ribbon, the first k−1 edge coordinates are fixed and at most m choices of edge coordinate k use that face; the later root coordinates must match the face, probability m^(−(3−k)) in a full m-box, canceling the m^(3−k) free edge suffix choices. Hence expected use per bad face is at most C m. The same count with actual side lengths holds in remainder boxes. Choose a root costing no more than the expectation. Partition the torus into boxes of side at most m, discarding interbox bonds at cost C N_e/m for 1≤m≤min_i L_i. Since |b_e|≤1,

    U_min/N_e ≤ C [1/m + m B/N_e].

If all curls vanish globally, the only obstruction is the three winding signs; they can be moved onto three coordinate wrap planes with total cost at most N_v sum_i L_i^(−1). This includes nontrivial holonomy, not an assumption of triviality. Applied under the marked law (normalize by ||h||² if nonzero) the optimized bound is O(sqrt(delta)+1/L_min) where delta is the marked mean bad-face density.

Geometric relation: parallel transport the inward spatial links to the cut by the chosen temporal lifts. The two spatial plaquettes on corresponding faces have products a_p and b_p (up to conjugation). Bi-invariant distance compares a_p to (product alpha over its boundary) b_p with error ≤sum of the four temporal variables' distances to their nearest center. If both spatial plaquettes are within eta of +I and those four temporal plaquettes within eta of either center, with 6 eta<pi, curl is +. This follows from the triangle inequality and distance pi between the two centers. Thus bad-face density is bounded by fixed-threshold deficits on both spatial layers and folded temporal faces. The cut-spatial tail is paid by #265. The FIRST INWARD spatial marked tail is not controlled by that theorem, and a mean O(beta^−1) folded deficit only gives O(beta^−1/2) frustration via the repair bound. A sufficient sharp input would be normalized marked bad-face density O(beta^−2) (or better) with m≈beta and L_min≫beta; then the center part is O(beta^−1). This is an actual quantitative condition, not a proved estimate for the selected shear.

## 4. Pinned negative-center obstruction

Choose first spatial slice all I and inward slice flat with −I wrap links only in x1 direction, other links I; temporal projections identity. All spatial plaquettes exactly I and all temporal folds 1−t² zero, but bond sign product around each x1 winding row is −1. Every temporal sign assignment must leave at least one unsatisfied bond per row. A specified bond can even carry most of the conditional negative mass: replace the inward wrap links uniformly by −exp(cX/sqrt(beta)) for one fixed unit imaginary quaternion X. Spatial slices stay flat, all folds O(beta^−1), and weights on wrap plane |b|=cos(c/sqrt(beta)) while other weights are 1. On a fixed finite torus, as beta→infinity, minimum-cardinality unsatisfied configurations are single flat x1 walls (any transverse mismatch costs additional bonds). The wrap wall has relative Boltzmann factor exp(c² N_perp+o(1)) against each other flat wall. A wrap bond's negative probability tends to exp(c²N_perp)/(exp(c²N_perp)+L1−1). Thus good folded seam and flat spatial fields do not imply a pointwise true-deficit bound, even with a center Gibbs law. The layer average pays only the finite winding cost. This is a pinned conditional example, not an assertion of its probability under the unconditioned registered source.

The remaining actual estimates are the marked inward spatial tail, high folded tails/actual source derivative scale, and the collective late shear response. No cutoff-uniform contraction q<1 or continuum mass-gap proof follows. Main unchanged.

### Inward folded spatial deficit and two-layer sign swap

The first inward *folded* spatial deficit is controlled deterministically. Parallel transport its links to the cut in temporal gauge. By telescoping the four-link product in the bi-invariant quotient SU(2)/±I metric, distance of the inward spatial holonomy to the center is at most the cut spatial distance to center plus the four temporal side distances to center. Squaring and comparing the squared distances to 1−t² on the compact quotient gives

    1−t_inward-spatial² ≤ C[d_cut-spatial + sum_(four temporal sides)(1−t_temporal²)].

Thus the inward *quotient* curvature is not a separate unknown. The bad Ising curl can still come from the actual CENTER sign of an inward spatial plaquette. Controlling it calls for joint center signs rather than the temporal-only model.

For two adjacent temporal layers, freeze all quotient links and all signs except the intervening spatial slice. Multiplying each of its spatial link signs by the product of its neighboring temporal plaquette signs is an involution swapping those two temporal signs (their product does not involve the varied sign). The middle spatial face changes by the curl of that bond product. By the mod-two cube identity this equals the product of the two outer spatial face signs and the two cube center-monopole signs. If outer spatial signs agree and both cube products are +, the middle spatial energy is unchanged. If temporal trace magnitudes are also equal the sign swap is energy-preserving; otherwise energy difference is proportional to beta times magnitude mismatch on moved bonds. This is a possible collective relocation, not a universal comparison or a proof of center-sheet rarity.

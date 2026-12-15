# A layer-weighted thin-slab test

This extends the restricted Wilson interface response calculation without changing its fixed-end, fixed-product-cap hypotheses or its limitation to finite slabs. It replaces the requirement that every layer has the same small deficit by a depth-weighted condition. It does not bound the unrestricted cut ensemble.

For H bonds and interior layers j=1,...,H−1, suppose the same-layer Hessian is bounded below by β(2−ξ_j) with known ξ_j≥0 on the whole product chart. One can use the layer maximum spatial plaquette angle times an absolute constant plus the two adjacent layer maxima of squared temporal angles times an absolute constant. The norm of each neighboring-layer mixed Hessian is still at most β. Set

    S = Σ_(j=1)^(H−1) ξ_j j(H−j)/H.

If S<1, the bound on first-to-last layer covariance is

    |Cov(F,G)| ≤ ||∇_1 F||_2 ||∇_(H−1) G||_2 / [β H(1−S)].

Proof: let T_0 be the H−1-dimensional Dirichlet tridiagonal matrix with 2 on the diagonal and −1 off diagonal, and V=diag(ξ). The Green matrix is G_0(i,j)=min(i,j)(H−max(i,j))/H, by the two affine pieces and the unit jump. The eigenvalues μ_i of T_0^(−1/2) V T_0^(−1/2) are nonnegative and sum to S. Thus for S<1 the matrix T_0−V is positive and its inverse is nonnegative entrywise, for example by the convergent series from G_0 and the nonnegative V. The first/last entry of that inverse is 1/det(T_0−V), since the corner cofactor is 1. The latter determinant is H∏(1−μ_i)≥H(1−S); the inequality follows inductively for μ_i∈[0,1). The differentiated Neumann layer inequalities in the companion note now give the stated bound by comparison with this matrix. The same argument with the actual largest eigenvalue in place of the trace tests positivity, but the determinant depends on the full product.

For one nonzero deficit ξ_j the formula is exact for the comparison matrix: inverse corner = 1/[H(1−ξ_j j(H−j)/H)]. A defect next to a pinned end costs O(ξ_j), while the same defect in the middle costs O(H ξ_j). For constant deficits the criterion reduces to S=ξ(H²−1)/6. So location can matter substantially; this is not simply a different choice of an overall clean radius.

The integrated shear still requires controlling typical unrestricted configurations, not optimizing a deterministic chart only. In particular this uses the maximum over spatial links at a given layer, and a full-cut clean restriction already discards essentially all the normalized signed amplitude. A next estimate has to suppress the influence of spatially local defects without taking spatial maxima.

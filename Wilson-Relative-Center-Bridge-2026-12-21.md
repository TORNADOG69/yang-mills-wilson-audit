# Relative center sectors in the actual two-cut Wilson bridge

Status: finite-lattice result; independent audit passed. Follow-up to the marked adjoint-anchor construction (#291). No continuum contraction or mass gap is proved.

## 1. Exact center-fiber decomposition

Let the spatial cut be a periodic three-dimensional cubical torus. At each cut observe adjoint link matrices and the signed fundamental traces of all spatial plaquettes. Discard the Haar-null locus where a plaquette trace vanishes. Relative to a lift of these observations, any other lift has link signs s_e in Z_2. Equality of signed plaquette traces requires product_{e in boundary p} s_e=1 for every p. Modulo center-valued site gauge changes these signs form H^1(T^3,Z_2)=G=Z_2^3. Haar lift fibers are uniform before weighting. The same argument works after disintegration with respect to the observations, using measurable local sections. A diagonal twist of both cuts preserves the Wilson action, and preserves a gauge-invariant source supported in a contractible stencil, since the twist is a center gauge transformation there. Thus only the relative twist matters.

For equal reflected arcs, let B_g>0 denote the ordinary gauge-projected arc kernel at relative twist g and A_g the actual corresponding marked kernel, with source and arc length held fixed. The conditional cut law on g has probabilities B_g^2/sum_h B_h^2. The forecast is A_g/B_g. Write A,B as real vectors indexed by G (or use Hermitian products if complex). The unnormalized loss in squared forecast from forgetting g is exactly

    L = ||A||^2 - |<A,B>|^2/||B||^2
      = sum_{g<h} |A_g B_h - A_h B_g|^2/||B||^2.

This follows by expanding the weighted conditional variance, or by projecting A onto span(B). For unit constant group vector e_0, write A=A_0 e_0 + A_perp and similarly for B. Orthogonal projection off B gives

    sqrt(L) <= ||A_perp|| + |A_0| ||B_perp||/||B||.

All identities concern the actual same-ring arc law; there is no change of period or vacuum substitution. Normalization by the partition function and integration of the observed cut data give the corresponding global squared forecast loss. In particular the loss vanishes iff A is proportional to B on almost every fiber. This condition does NOT follow from ordinary kernel variation alone.

## 2. Actual unmarked bridge depends on invisible relative twists

Let T=M K M on the physical gauge-invariant link Hilbert space, with M the positive spatial half-action multiplier and K the product central Wilson convolution, restricted to gauge-invariant functions. With Haar normalization every SU(2) convolution multiplier is strictly positive at beta>0 (I_{m+1}(beta)/I_1(beta)>0). Gauge projection commutes with K. Thus T is positive, injective, and has a smooth analytic kernel on the compact finite product of link groups. Multiplication by M preserves injectivity. For nontrivial twist g, T commutes with the twist involution U_g.

At the flat configurations I and gI, their gauge orbits differ: a winding fundamental loop has opposite center value. Let eta=delta_[I]-delta_[gI] be the difference of normalized orbit evaluation measures. Strict positive definiteness of K extends to finite signed orbit measures by its strictly positive Peter-Weyl coefficients: vanishing of the positive-weight coefficient sum forces the measure to be zero. M is identical on the two flat orbits, so eta T eta>0. Hence T eta is a nonzero smooth L2 function. For H=2k>=2,

    eta T^H eta = ||T^k eta||^2 > 0;

for H=2k+1>=3, positivity and injectivity applied to T^k eta give the same strict conclusion. The H=1 case was just proved. Diagonal twist invariance and symmetry give

    eta T^H eta = 2 ( B_H(I,I) - B_H(I,gI) ).

Consequently B_H(I,I)>B_H(I,gI) for every finite integer H>=1. The difference B_H(U,V)-B_H(U,gV) is real analytic on the connected product of link groups (finite compact integrations preserve analyticity of the Wilson kernels). It is nonidentically zero by the displayed strictness. Hence it is nonzero off a Haar-null set. This extends to any positive-measure good-anchor event. For each finite lattice and finite arc the adjoint data and signed plaquettes therefore do not suffice to determine the ordinary bridge density.

## 3. Relation to horizontal localization

The localized horizontal projector in #291 uses only adjoint link matrices, so it is literally identical on these relative twist fibers. Even exact adjoint spectral control cannot, by itself, imply that the unmarked bridge is determined by that information. The determinant in Section 1 is the additional source-relative quantity. It may vanish even when B varies, because A/B can be constant. Conversely one needs a uniform bound on its integral relative to the actual registered shear baseline to remove this coarse information. No bound of that kind is obtained here.

## 4. Unresolved physical step

The target remains D(u+b)<=q D(u), q<1, uniformly at arbitrarily late physical watchpoints in the prescribed ordered limits. Finite-lattice strict twist dependence is not a uniform size estimate, and no statement about the selected source's asymptotic center dependence or continuum mass gap follows.

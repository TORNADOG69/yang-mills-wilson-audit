# The registered shear is not pointwise blind to all clean negative-curvature directions

Dec 15, 2026. A local geometric compatibility result for the precise degree-four polynomial of [PR #64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64), not for an assumed surrogate shear. It does **not** establish thermodynamic spectral overlap or a continuum gap result.

## Negative direction with nonorthogonal color axes

Take the homogeneous slab of the accompanying negative-curvature note, now with unit imaginary generators X,Y such that d=X·Y satisfies 0<|d|<1. The exact magnetic plaquette energy is 2(1−d²) sin²u sin²v. To see this, conjugate Y by e^(uX); its dot product with Y is d²+(1−d²)cos(2u), which determines the commutator's scalar part. Then the previous Hessian becomes

    β M³ [2 Σ(Δ f)² − 8(1−d²) sin²θ Σ f²].

Let H=4L and let f be linear between the five pairs (0,0),(L,L),(2L,0),(3L,−L),(4L,0). Then Σ(Δf)²=4L and Σ f²=(4L³+2L)/3. The Hessian is negative for sufficiently large Lθ, with d fixed. The variation is horizontal by the earlier proof, which does not use orthogonality. The baseline magnetic distance is 2√[2(1−d²)]sin²θ. Around j=2L, the profile is exactly f_(2L+s)=−s, independent of L on any fixed stencil contained in that affine segment.

## Match the actual registered polynomial at θ=0

Write P_q for the chosen degree-four local section evaluated on the raw shear q(B)=B_10·B_20+B_13·B_23. Only use its certified properties: gauge invariance, signed symmetry and radial-jet projection through degree four, specified in [Local.lean at the pinned revision](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Local.lean). No explicit Wilson clover formula for P_q is assumed. Work at the anchor j=2L; the surrounding spatial torus and slab can be taken larger than the entire stencil.

At the flat field P_q=0 by reflection oddness; its full first derivative is zero by global gauge conjugation invariance (every individual link tangent is an adjoint copy, with no invariant linear form). The local link tangent of the geodesic variation, with temporal coordinate n_0 relative to the anchor, is

    b_i(n)=a_i n_0,  b_0(n)=0,    a_1=−X, a_2=Y, a_3=0.

The radial jet B_{i0}=a_i/2, B_{0i}=−a_i/2 has link log tangent

    r_i(n)=a_i n_0/2,    r_0(n)=−Σ_i a_i n_i/2.

Indeed the polynomial radial potential is constant along its own oriented link direction. The difference b−r is the lattice forward coboundary of
φ(n)=Σ_i a_i n_i n_0/2. Use a vertex gauge exp(εφ(n)) or its inverse according to the link action convention; it can be chosen on the finite stencil and extended arbitrarily outside. Gauge invariance allows comparing the two second derivatives, and accelerations in the gauge-transformed links do not contribute because the flat-field first derivative vanishes.

On the actual test links from the pure first jet B, the logarithms are exactly h² r, since the potential is constant along the link. The section projection through h⁴ therefore gives

    (d²/dε²) P_q(exp(ε b))|_(ε=0) = 2 q(B) = (a_1·a_2)/2 ≠ 0.

Here the last pairing is the invariant color metric in the registration, a positive multiple of the quaternion Euclidean metric, so nonvanishing is unambiguous.

For θ≠0 the local second derivative is continuous in θ because P_q is a fixed finite polynomial in entries and conjugates; in the affine segment it is the same function of θ independently of L. It remains nonzero for all sufficiently small θ. Choose θ=c/√β and independently take L sufficiently large compared to 1/θ. Then both facts hold on the same actual clean Wilson configuration: the horizontal Hessian is negative, and the registered local shear has nonzero second variation in that direction. A proof attempting pointwise decoupling by shear symmetry alone must therefore use a different argument.

## Scope

The dependence detected is quadratic around each specified path at the chosen anchor; nothing here measures how frequently these arrangements occur. It is not a proof that the signed predictor has appreciable weight in an unstable mode after conditional averaging, or that its physical-time correlation does not decay. In particular no connection is made to a low-energy state of the limiting interacting theory. The construction closes a local symmetry loophole in the failed pointwise convexity approach.

## The very-small-plaquette neighborhoods in this example can be discarded in signed norm

This is an upper bound, not a claim that all bad curvature lives in such neighborhoods. Fix m cut plaquettes with a distinguished link in each, chosen so that no action plaquette contains two of the distinguished links and the selected plaquettes contain only their own distinguished link among the set. Keep the other links in both half interiors fixed. In the exact *full periodic* Wilson Gibbs law, the resulting conditional laws factor, and each density is the SU(2) heat-bath law with parameter β|S|≤6β (S is the six-staple resultant). Its normalized density relative to Haar is bounded by C(1+β)^(3/2), uniformly in S: about its maximum direction integrate a radius O((1+β)^(-1/2)) cap to lower bound its normalizer. Thus, for each selected plaquette the probability to have distance ρ=2√E≤K/β is ≤C_K β^(-3/2), using that each good distinguished link lies in a Haar cap of radius O(K/β). Conditional independence and integration give (C_K β^(-3/2))^m for all selected plaquettes. Spatial links on a single compact cut can be selected in a spaced row with m of order log(1/a)/log β at the registered scaling; the physical length of the row still tends to zero.

For an event E_cut depending only on the cut and a bounded half source F, the exact reflected law gives
    ||1_E_cut N||²/(Z D_0) ≤ ||F||_∞² P(E_cut)/D_0.
For the normalized smear convention of the earlier notes, ||F||_∞ is uniformly bounded; D_0≥c a^(8+ε) along the fixed-period baseline. Choosing m=ceil(16 log(1/a)/log β) then gives o(1) in this normalized norm. This applies to neighborhoods of the θ=c/√β homogeneous examples specified by small radii on those m cut plaquettes. One should not mistake failure of pointwise convexity there for evidence of sufficient prevalence to affect the physical correlation or to disprove an averaged covariance estimate.

# Marginal and rectangular rare-event bounds for the full antipodal two-cut shear forecast

20 December 2026. Base 9179cb5. Follow-up to [#250](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/250), [#239](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/239), and the registered moment construction in [#246](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/246). This is a direct estimate for the full two-cut forecast on single-cut events and rectangular events; it does not require a one-cut approximation. The result is fixed-period, on exact reflection-compatible geometry. Arbitrary joint events, generic nonantipodal collars, and the late contraction remain open.

## 1. Exact reflected geometry

Work on the actual Wilson torus, with compatible positive spatial or temporal transfer T on the gauge-invariant cut space. Take exact antipodal reflection cuts X,Y, total physical period P=2H, and K=T^H. Physical powers mean the corresponding aligned transfer steps. The joint cut law is

μ(dx,dy)=K(x,y)^2 dλ(x)dλ(y)/Z,  Z=Tr T^P,

where the kernel is real symmetric and positive. Let J=T^s A T^r be the actual mark-weighted half kernel, H=s+ℓ+r, with both free guards s,r strictly positive. A is a cell insertion of the actual registered source fitting inside ℓ=P/k, k even≥4; k reflected alternating copies must fit the original ring with separated supports and exact tiling. The full conditional forecast is f(x,y)=J(x,y)/K(x,y). No approximation by a function of one cut is used. In particular its squared-source measure is exactly

|f|² dμ = |J(x,y)|² dλ(x)dλ(y)/Z.

At finite cutoff the Wilson kernel is positive; if abstractly allowing its zeros this formula requires J to vanish there, as for bounded path marks. Set w(x)=diag T^P(x) and C=(Tr|A|^k/Z)^(1/k). The two cut marginals are both w dλ/Z. Complex marks use conjugate reflection in the adjoint, and the actual real shear is included.

## 2. A marked rectangle estimate, with no inverse kernel

For any measurable cut sets U,V write Π_U,Π_V for their multiplication projections. Then

E_μ[|f|² 1_(U×V)]=||Π_U T^s A T^r Π_V||_HS²/Z.

Use Schatten Holder with exponents P/s,k,P/r; the reciprocal sum is (s+ℓ+r)/P=1/2. For a projection Π and positive transfer, compression Jensen gives

||Π T^s||_(P/s)^(P/s) = Tr[(Π T^(2s) Π)^(P/(2s))] ≤ Tr(Π T^P)=Z μ_X(U).

Indeed 0<s≤P/2 implies P/(2s)≥1; choose an eigenbasis of the compact compressed positive operator in the range of Π, apply scalar spectral Jensen to each basis vector for the convex power, and sum. Positive heat is trace class at finite cutoff. The analogous bound holds for T^r Π_V. Substitution cancels every partition-function power:

**E_μ[|f|² 1_(U×V)] ≤ C² μ_X(U)^(2s/P) μ_Y(V)^(2r/P).**

Taking V or U to be the full cut gives direct single-cut tails. For a union of one-cut bad events, sum the respective bounds. Any joint event covered by rectangles has an upper bound given by the sum of these rectangle costs. No assertion that the cost is small for every event with small ordinary joint probability.

On the actual mesh a, require s,r fixed physically positive, or at least bounded below at a fixed period in the stated geometry, and compatible ℓ. For even k, Tr|A|^k=Tr[(A*A)^(k/2)] is the repeated separated sequence of original/reflected actual registered marks on that same ring; in the selfadjoint case simply Tr A^k. By the fixed-period separated convergence used in #246 and a common positive registered reference D0 of #64/#210, C²/D0 is bounded at each fixed suitable P through the mesh limit. Thus any per-cut ordinary rarity vanishing through mesh at each such P gives a full two-cut squared-marked tail vanishing relative to D0. Exponents can shrink and constants grow as P increases. There is no period-uniform late denominator bound.

## 3. Conditional squared-forecast moments on a single cut

The stronger functional estimate is E[|f|²|X=x]=v_X(x)=diag(JJ*)/w(x). Indeed integrating |J|² in y gives diag(JJ*), while integrating K² gives w. Similarly v_Y=diag(J*J)/w.

Apply the diagonal interpolation proved in #250 at exponent q>1, q≤k/2, with d=P(q−1)/(2q)≤s. The positive kernel JJ*=T^s A T^(2r) A* T^s equals T^d C' T^d with C'=T^(s−d) A T^(2r) A* T^(s−d). All powers are nonnegative. Schatten Holder reciprocal sum 2/k+[2(s−d)+2r]/P=1/q gives ||C'||_q≤||A||_k² Z^(1/q−2/k). Diagonal interpolation yields ||v_X||_{L^q(μ_X)}≤C², and similarly for Y with r. This supplies a cutoff-uniform marginal higher moment at fixed suitable period. It is a statement about conditional squared energy of the FULL forecast. It does not bound the higher moment of f itself on the joint law.

## 4. Scope for the replica covariance test of #239

The #239 law M draws retained data Z0 and uses the mixture of original and crossed endpoint pair draws. Its bad cross-ratio event is generally a joint function of four endpoint sets, not a per-cut exceptional set. The following is a sufficient special case where the present bound can be used.

Suppose a side forecast f_Z(x)=E[F|Z0,X=x] is genuinely an orthogonal projection of the original complete antipodal half forecast f=E[F|X,Y] (Z0 measurable from the cut pair) and its retained σ-field contains X. Then E[f_Z²|X]≤v_X by Jensen. Suppose also that Z0 belongs to one of the two physical cuts. Write Δf=f_Z(X)−f_Z(X') in the replica law. Conditional on Z0 the two X copies are iid with the original conditional marginal, including under the crossed mixture. For a bad event B at X, (Δf)²≤2(f_Z(X)²+f_Z(X')²) gives

E_M[1_(X∈B)(Δf)²] ≤ 2E[f_Z²1_B(X)] + 2E_Z[u_f(Z0)e_B(Z0)],

with u_f=E[f_Z²|Z0] and e_B=Pr(X∈B|Z0). The own-square term uses v_X; for cross-copy, u_f≤E[v_(cut containing Z0)|Z0]. Jensen and Holder bound both terms by the corresponding marginal q-norm times μ_X(B)^(1−1/q). If instead Z0 is a fixed finite alphabet measurable from the cuts with minimum cell probability p_*>0, e_B≤μ_X(B)/p_* and the cross term is bounded by E f² μ_X(B)/p_*. This alternative does not require Z0 to belong to one cut. It requires the actual fixed finite occupancy hypothesis (see #240 for specified eligible labels, not arbitrary continuous blocked data).

For a bad event on the corresponding left cut, use its Δf estimate and the unconditional squared Δg bound in Cauchy–Schwarz to bound the bad covariance term relative to the common D0. For a right-side event reverse roles; take sums for a union, or both marginal bounds for an intersection. Work with unnormalized squared increments to avoid needing individual V_f,V_g lower bounds. For a signed right difference one can either fit both source placements in the actual cell, or estimate each separate corresponding squared increment with |a−rb|²≤2|a|²+2r²|b|², same geometry and anchor. The good-event cross-ratio bound and the overall physical contraction comparisons of #239 remain independent.

In general retained interior Z0 need not be measurable from a cut pair; then adding Z0 can increase rather than decrease prediction norms, and this splice is invalid. The two complete antipodal intervals exhaust the periodic circle, so two arbitrary disjoint buffered source collars in #237/#239 need not both be represented by antipodal half forecasts. Different antipodal pairs can interlace, changing conditioning/interior support. The actual joint cross-ratio E has not been shown to be dominated by a suitable union or rectangle cover. Neither this geometry nor the necessary conditional occupancy/rarity may be assumed.

For unequal source arc length h the endpoint density is proportional to K_h(x,y)K_(P−h)(y,x), and f=J/K_h leaves an extra kernel ratio inside the squared forecast law. Thus the antipodal cancellation does not apply as written. There is a partial long-arc extension for single-cut tails: if an interval [X,Y] of length h≥P/2 contains the source strictly before the antipodal point Y0 from X, Markov factorization yields f_(X,Y)=E[f_(X,Y0)|X,Y]. Its squared X-marginal is then bounded by the antipodal estimate by conditional Jensen. Anchor Y similarly if the source fits the intersection [h−P/2,P/2] in interval coordinates. The short arc h<P/2 has no such implication; cannot repair both general disjoint collars this way.

## 5. Why marginal control does not imply joint control

For an abstract positive finite transfer, take T_λ=λI+(1−λ)11ᵀ/N on N even states, λ→1, and a fixed-point-free symmetric permutation S commuting with T. Let A=cS and J=cS T^(H−ℓ). Both marked conditional marginal energies tend to c², and C² tends to c². Yet the joint graph event y=Sx has ordinary μ-probability tending to zero and E[|f|²1_event]/c² tending to one. One may scale c down so the bounded marked kernel is pointwise dominated by a positive unmarked cell kernel; the relative ratios are unchanged. This is not an example in selected Wilson. It verifies that rare relations between typical cut states are not paid by controlling the marginal higher moments or the elementary rectangle bound alone.

**Remaining work:** show the actual shear-relevant bad joint events admit such per-cut/rectangular cost control in the required collar geometry, or supply an independent joint estimate, and then prove the good-event response gives physical contraction at arbitrarily late watchpoints. The rectangle and marginal interpolation estimates and replica restrictions were independently checked. No mass-gap proof claimed.

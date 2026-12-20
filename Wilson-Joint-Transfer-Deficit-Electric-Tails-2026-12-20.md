# Same-period joint marked transfer tails and finite-energy cut-cylinder control

20 December 2026. Actual finite Wilson transfer, following #36, #250–251, #260 and #263. Independent operator, geometry, and normalization checks. This supplies genuinely joint spatial-deficit tails for the registered antipodal forecast, plus a separate positive spin-label tail in the link-reflection representation. It does not establish a gap or control arbitrary joint matching events.

## 1. Repeated spatial deficit tilt

Use the physical gauge-invariant Hilbert space of a finite rectangular spatial torus. T=M Kβ M is the elementary positive Wilson transfer; M is the half spatial weight and Kβ the temporal convolution with gauge restriction. All powers below count ELEMENTARY lattice steps (physical time=a times the exponent). Let n≥3 be a compatible integer period, Z_n=Tr T^n. For any deterministic spatial face weights 0≤θ_p<1, let w=β Σ_p θ_p d_p on the cut, D=e^(w/2) (multiplication), and R=∏_p(1−θ_p)^(-3/2). The weight is gauge invariant and commutes with the gauge projection. Weakening exactly those same spatial couplings on EVERY time slice gives the transfer T_θ=D T D. No temporal or cut-crossing faces are claimed here.

By #36, the periodic partition ratio satisfies Tr(T_θ^n)≤R^n Z_n. Consequently

||D T^(1/2)||_(2n) ≤ R^(1/2) Z_n^(1/(2n)).        (1)

This uses the singular-value identity with (D T^(1/2))(D T^(1/2))*=T_θ; no noncommuting inequality is multiplied inside a trace. It is the SAME-period estimate, not an operator-norm bound followed by a shortened-ring trace.

## 2. Full antipodal two-cut squared forecast

On precisely the same even ring take two reflecting cuts with equal half-length n/2, K=T^(n/2). In #250 notation use a compatible even repeat count k≥4, marked-cell length n/k, and actual registered marked kernel A inside the cell. For common external free pads s,r≥1/2 satisfying s+r=n/2−n/k, write J=T^s A T^r. The full two-cut ordinary law is μ(dx dy)=K(x,y)^2 dλ(x)dλ(y)/Z_n (real symmetric positive kernel), and the signed conditional forecast is f=J/K. Put R_k=(Tr |A|^k/Z_n)^(2/k). For a signed or reflection-odd mark the adjoint and alternating original/reflected cell interpretation are exactly the ones in #250. Each repeated source must be a registered separated test with its guard; when a source is a fixed signed combination with common pads, use the actual resulting A. Different placements require a separate weighted triangle argument and appropriate anchors, not replacement by bare unfiltered moments.

Choose entirely independent deterministic spatial face arrays θ_L and θ_R on the two cuts, with weights w_L,w_R and constants R_L,R_R from section 1. The weighted moment is exactly

E_μ[|f|² exp(w_L(x)+w_R(y))] = ||D_L J D_R||_HS²/Z_n.

Factor

D_L J D_R = (D_L T^(1/2)) T^(s−1/2) A T^(r−1/2) (T^(1/2) D_R).

Use (1) at this SAME n, and Schatten Hölder with reciprocal exponents 1/(2n), (s−1/2)/n, 1/k, (r−1/2)/n, 1/(2n). Their sum is exactly 1/2. The heat norm factors are powers of Z_n, including ||A||_k = Z_n^(1/k) sqrt(R_k). Therefore

**E_μ[|f|² exp(w_L+w_R)] ≤ R_L R_R R_k.**          (2)

No factor Z_(n−2)/Z_n and no use of a cutoff-dependent p>2 forecast moment. The weight arrays may overlap geometrically across the two distinct cuts; their constants multiply because the two endpoint insertions are separate, not because of independent events. (2) is exact for the antipodal reflected law; unequal arcs have density K_h K_(n−h), and do not automatically fit.

For M distinct face slots on either or both cuts and X=Σ β d_p over those slots, optimize a common θ=1−3/(2v) for v>3/2, exactly as #36. This gives

E_μ[|f|² 1_{X≥vM}] ≤ R_k exp[-M(v−3/2−(3/2)log(2v/3))].      (3)

Arbitrary deterministic nonnegative face weights with individual θ<1 work in (2), including finite covers of rough-cell events. The cost in (3) retains the full Chernoff exponent under the full squared-forecast weight, without a shrinking marginal Hölder exponent. At each fixed suitable physical period, the registered separated arity-k anchor of #250 supplies the needed R_k/D0 bound under that theorem's hypotheses. No uniform bound in the subsequent period limit is asserted. Spatial cut-face cluster controls may now use two-cut deterministic arrays directly; neither arbitrary rare joint relations nor temporal plaquettes touching a cut are paid by this theorem.

## 3. Cutoff-wise vacuum and all fixed microscopic cylinder events

At each fixed spatial lattice and β, repeat the tilted slice on an AUXILIARY arbitrarily long temporal ring. The Nth-root limit of Tr(T_θ^N)/Tr(T^N) gives ||T_θ||/||T||≤R, since positive trace-class transfer powers converge at the spectral radius. Normalize T by its leading eigenvalue. Then ||D T^(1/2)||²≤R. If f is in the physical finite-energy band T≥exp(-aΛ), apply this to f=T^(1/2)g with ||g||≤exp(aΛ/2)||f||. Thus

∫ exp(w)|f|² dλ≤R exp(aΛ)||f||².         (4)

The same applies to a propagated j=T^s u with s≥1/2 against the earlier vector T^(s−1/2)u, not an unproved late baseline. No mass gap or global heat-trace ratio is assumed. Auxiliary period limit is at EACH fixed cutoff, used only to get estimates on the cutoff-wise vacuum and spectral band; target limit order is unchanged.

Let ψ be the normalized strictly positive Perron eigenfunction, π=ψ² dλ and Markov P(x,dy)=T(x,y)ψ(y)/ψ(x)dλ(y) after normalization. Differentiating the log of the elementary kernel along any single output link's unit-speed Haar geodesic gives a lower second derivative −Cβ: the underlying finite plaquette terms have bounded second derivatives times β; log of the positive gauge integral adds a nonnegative variance. The same lower bound for log ψ follows by its positive Perron integral. Hence for fixed x and all other output links, the one-link output conditional density has log Hessian bounded below by −Cβ. At its maximum the first derivative vanishes, and the β^-1/2 radius cap has density within a fixed factor of that maximum; integrating proves supremum ≤C(1+β)^(3/2) uniformly in x and spectators. Iterating via tower yields a jointly bounded density of any fixed family of active gauge-tree chart links, when frame-tree links are fixed/inactive.

For a fixed microscopic gauge chart of #263 and any chart-cylinder event E, split into E∩{|Y|≤R0} and the chart exterior; Y=√β logs. On the fixed bounded chart, #263 gives π density lower c_R0 β^(3m/2) and the Markov kernel above gives transition density upper C^m β^(3m/2). Therefore sup_x P(x,E∩chart)≤C_R0 π(E). On the finite-energy band in L²(π), P^{-1} norm≤exp(aΛ). Jensen and reversibility give ||1_(E∩chart) P g||_2²≤sup_x P(x,E∩chart)||g||_2². For the exterior chart use (4): fixed tree filling implies Σ_A βd≥c R0², with A surely in the spatial cut, hence finite-energy band mass outside ≤C_A exp(aΛ−c' R0²). In particular

||1_E 1_{energy≤Λ}||_op² ≤ exp(2aΛ) C_R0 π(E)+C_A exp(aΛ−c'R0²).       (5)

Choose R0 first large then δ=π(E) small: this is uniform vacuum absolute continuity of all finite-energy vectors on all events in a FIXED microscopic chart, not only analytic proxy functions. With growing charts dimension factors intervene (see #263); arbitrary whole-cut rare events are not fixed cylinders. For source-relative row recovery #260 one still needs control of nonlocal chart approximation and of high-energy/discarded columns, with the actual separated anchor. Estimate (5) is not such a global statement.

## 4. Electric endpoint tails in the link-reflection representation

There is a distinct exact positive Hilbert probe. Work again at fixed cutoff on the gauge-invariant Hilbert space. At β>0 temporal convolution Kβ is injective with dense range (positive SU2 character multipliers), M boundedly invertible, so polar decomposition of B=Kβ^(1/2)M gives a unitary U with B*B=T and BB*=That=UTU*. The transformed mark is Ahat=UAU*, and Jhat=UJU*. This is the link-reflection representation, NOT the original configuration cut coordinates.

For a chosen deterministic subset of spatial links (electric representation labels in temporal convolution), strengthen the corresponding temporal couplings β→2β on every transfer slab. Kβ has on spin j the unnormalized eigenvalue z(β) r_j(β), where r_j(β)=I_(2j+1)(β)/I_1(β). Let W multiply those Peter–Weyl components by the product of E(j)=r_j(2β)/r_j(β)≥1, and use identity elsewhere. Gauge projection commutes with this central multiplier. W^(1/2)Kβ^(1/2) extends boundedly as (z(β)/z(2β))^(m/2) K_strong^(1/2), where m is the number selected. Consequently W^(1/2) That W^(1/2) is precisely (z(β)/z(2β))^m times the corresponding strengthened link-reflection transfer. Its trace powers are bounded by R_el^n Z_n with R_el=(z(β)/z(2β))^m≤2^(3m/2), since increased deficit couplings decrease the Wilson partition function pointwise. The bound on z ratio is #36's elementary Haar-integral scaling. Unbounded weights are interpreted by the bounded product/closure or by increasing spectral truncations; polar B ensures W^(1/2)That^(1/2) has this bounded factorization, so the Schatten argument is legitimate.

Apply exactly the same endpoint half-step factorization as (2), now with transformed powers, arbitrary independent left/right selected subsets and W_L,W_R in the respective product-spin label bases. It gives

||W_L^(1/2) Jhat W_R^(1/2)||_HS²/Z_n ≤ R_el,L R_el,R R_k.      (6)

This is a positive weighted joint spin-network measure, with weights |matrix element Jhat|² summed over label degeneracies, and the SAME registered A transformed by the same unitary. No claim of a classical simultaneous position/representation measurement with (2), or that U is local on site cuts.

For completeness the actual electric weight controls high spins: let u_m(x)=I_(m+1)(x)/I_m(x), m≥1; Riccati u'_m=1−u_m²−(2m+1)u_m/x and comparison with g_c(x)=x/(c+sqrt(c²+x²)) give g_(m+1)≤u_m≤g_(m+1/2) (small-x Bessel series start ordered; lower-barrier RHS=g/x≥g', upper RHS=0≤g'). Hence log[u_m(2β)/u_m(β)]≥asinh((m+1/2)/β)−asinh((m+1)/(2β))≥c min(m/β,1). Sum m=1,...,2j to get log E(j)≥c min(j²/β,j) for β≥1 (and E(0)=1). Thus (6) controls thermal spin scale and high-spin tails of the transformed marked vector at both endpoints. It is an upper moment, not the lower bound on translation loss or cut overlap. Spatial and electric estimates concern different representations and are not a commuting joint classical phase-space law.

**Remaining:** actual source-relative localization/approximation on the full relevant physical cuts, including smooth collective and winding information not reduced to these deterministic deficit or fixed-chart bounds; uniform late-time contraction unproved. No mass-gap claim or change to main.

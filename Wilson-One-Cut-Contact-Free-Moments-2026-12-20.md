# Contact-free one-cut moments of the registered Wilson shear

20 December 2026. Base 9179cb5. Follow-up to [#239](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/239), [#246](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/246), and [#249](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/249). This supplies an actual one-cut forecast moment bound at a fixed compatible period, from separated registered source moments, without changing the Wilson coupling or introducing coincident insertions. It does not supply a two-cut approximation, a uniform late-period estimate, or a mass gap.

## 1. Setup and result

Work at a finite periodic Wilson lattice with positive transfer T on the physical gauge-invariant Hilbert space, in the chosen transfer axis. Use physical lengths as exponents: T^u below means the corresponding u/a powers of the elementary transfer (or spectral powers in the inequalities). Let P be the physical period, k≥4 an even integer, ℓ=P/k a compatible marked cell length. The actual real registered shear smear (or a fixed signed combination) is strictly inside the marked cell, with positive free guards at its endpoints. A is the marked-cell kernel and the unmarked cell is T^ℓ. If the mark is centered and reflection even then A=A*. Otherwise the adjoint corresponds to reflecting the source inside its cell. Use exact aligned cells and same actual Wilson lattice and coupling throughout.

Take one cut in the unmarked part of the circle, with strictly positive source-free external pads s,r satisfying s+r=P−ℓ. The actual conditional forecast at the cut is represented by

w(x)=diag(T^P)(x), Z=Tr T^P, μ(dx)=w(x) dλ(x)/Z,
J=T^s A T^r, m(x)=diag(J)(x)/w(x),

where λ is the base cut measure. In the Wilson model the diagonal of the positive-period kernel is positive. All insertions and cuts refer to actual periodic expectation, not an auxiliary observation channel.

Define C=(Tr|A|^k/Z)^(1/k). For any real p in the range

2≤p≤k,  min(s,r)≥P(p−2)/(2p),

we have

**||m||_{L^p(μ)}≤C.**

Thus for every strictly positive pair of free pads with compatible even k≥4 there is some p>2. In particular one-cut squared forecasts are uniformly integrable through the mesh limit at each fixed suitable P provided the normalized separated marked trace is bounded. No inverse transfer powers or changed-period partition ratio are needed. The available p can approach two as P grows with s fixed.

## 2. Weighted dual interpolation proof

Write q=p/(p−1)∈[1,2]. Test against a multiplication operator M_f, initially bounded on the cut. Use the weighted function space L^q(w dλ), not an unweighted diagonal operator norm.

At q=1, ||T^(P/2) M_f T^(P/2)||_1≤∫|f|w dλ by factoring M_f into its polar multiplication and two square roots and applying Schatten Cauchy–Schwarz. At q=2, the two one-sided placements T^(P/2) M_f and M_f T^(P/2) have Hilbert-Schmidt norm (∫|f|²w dλ)^(1/2). For every real 0≤u≤P/2 the same bound holds for T^u M_f T^(P/2−u), by interpolation along the strip in the exponent u; imaginary powers are isometries on the support of T.

Interpolate between the q=1 placement and any of these q=2 placements. Thus

||T^b M_f T^c||_q≤||f||_{L^q(w dλ)}

for every b+c=P/q and b,c∈[α,P/2], where α=P(1/q−1/2)=P(p−2)/(2p). More explicitly, complex interpolation between (b,c)=(P/2,P/2) at q=1 and (u,P/2−u) at q=2 yields the full interval of placements at q. Complex boundary factors from imaginary heat powers commute with the corresponding real heat powers and preserve the Schatten norms. Use finite spectral compressions on the support of T to justify analytic families; the endpoint contraction is uniform in the compression (compressed diagonals are dominated by w), then pass in trace ideals or by density for f. Positive continuous Wilson kernels provide the diagonal evaluation and trace-class positive heat powers at the finite cutoff; gauge projection is handled on its support.

The hypotheses p≤k and s+r=P(1−1/k) give s+r≥P/q. With s,r≥α, one can choose b≤r, c≤s in the interval above: require max(α,P/q−s)≤b≤min(P/2,r), a nonempty interval by these inequalities. Factor

T^r M_f T^s = T^(r−b) [T^b M_f T^c] T^(s−c).

Schatten Holder with the two outer exponents P/(r−b), P/(s−c) (∞ at zero) gives ||T^r M_f T^s||_{k'} ≤ Z^(1/k'−1/q) ||f||_{L^q(w dλ)}, where k'=k/(k−1). The exponent sum is (r+s−b−c)/P+1/q=1−1/k. Consequently

|Tr(A T^r M_f T^s)|/Z ≤ C ||f||_{L^q(μ)}.

Trace cyclicity identifies the left side with |E_μ fm|. Duality proves the stated p bound. There is no use of selfadjointness of A in this inequality; it is important for simple identification of its Schatten moment with a repeated physical mark.

## 3. Independent balanced-diagonal proof of the near-cut range

For r≥P/2 let v_x=T^(P/2)δ_x; its squared evaluation-vector norm is w(x). Cauchy–Schwarz gives pointwise

|m(x)|²≤diag(N)(x)/w(x),   N=T^s A T^(2r−P) A* T^s ≥0.

The expression uses only nonnegative heat exponents. Set d=P(p−2)/(2p)≤s. N=T^d C' T^d with C'=T^(s−d) A T^(2r−P) A* T^(s−d). Diagonal interpolation at exponent p/2 gives ||diag(N)/w||_{L^(p/2)(μ)}≤||C'||_{p/2}/Z^(2/p). This follows by interpolating the analytic map D↦w^(−z)diag(T^(Pz/2) D T^(Pz/2)) between its S1→L1 and S∞→L∞ contractions, at z=1−2/p. The latter uses the evaluation vectors v_x, the former trace-class diagonal duality. Schatten Holder with exponents P/(s−d), k, P/(2r−P), k, P/(s−d) sums reciprocals to 2/p because s+r=P−ℓ. Therefore ||C'||_{p/2}≤||A||_k² Z^(2/p−2/k), yielding the desired bound. Swap the pads and use A* if the other pad is long. This is an independent near-pad proof with same-period normalization, not a two-cut argument.

## 4. Actual registered fixed-period consequences and ordered limits

With even k, Tr|A|^k=Tr[(A*A)^(k/2)]. The transfer trace is exactly the alternating original/reflected marked cell product on the same ring. In the selfadjoint case it is Tr A^k. The k registered source supports are pairwise disjoint and all gaps strictly positive. For signed finite differences expand into finitely many terms, one registered mark in each cell. The full fixed-period separated convergence used in [#246](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/246), pinned [PublicWilson.lean](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/PublicWilson.lean), applies at each fixed suitable P for these registered arity-k test functions. For a fixed positive registered reflected anchor D0 as in #64/#210 this bounds C/√D0 on sufficiently fine meshes at that P. Bare scalar calibration cancels out at the same period. No coincident fourth moment is required.

For a cut event E, the estimate therefore gives E[1_E |m|²]/D0 ≤ C_P Pr(E)^(1−2/p), where C_P may vary with period, source geometry and p. This pays any ordinary rare event whose probability tends to zero as the mesh vanishes at each fixed compatible P. It does not control events merely uniformly small over P, since the exponent can shrink to zero and C_P can grow. For two one-cut forecasts on the SAME reference cut law with available exponents p_i>2 the product is controlled by Hölder as well.

Geometric compatibility matters: a reflection-centered slab of physical width b0 and nearest cut distance d0>0 to that support requires a containing cell b0<ℓ<b0+2d0 with proper guards, even k=P/ℓ≥4 and exact lattice tiling. For fixed positive b0,d0 and sufficiently large P the open interval P/(b0+2d0)<k<P/b0 contains even k, but the discretization and reflection alignment still need checking. No silently rounded periods; no claim for a buffer shrinking to zero on mesh refinement. For an asymmetric cell mark require reflected copies remain inside cells. A non-reflection-even mark can be treated by the alternating reflected cycle rather than identifying it with copies of one unreflected polynomial.

## 5. Conditional splice to a two-cut forecast

Suppose on the original same ring the actual two-cut forecasts f_i are approximated by compatible one-cut forecasts g_i as above, with ||f_i−g_i||₂≤ε_i(P)√D0. This approximation is a separate dynamical input; it is not proved here. On the event E, the norm of 1_E f_i relative to √D0 is at most C_(i,P) Pr(E)^(1/2−1/p_i)+ε_i(P). Hence

E[1_E |f_1 f_2|]/D0 ≤ ∏_(i=1,2)[C_(i,P) Pr(E)^(1/2−1/p_i)+ε_i(P)].

If ordinary event probability vanishes through the mesh separately at each such fixed P, the fixed-P limsup is ≤ ε_1(P)ε_2(P). If the approximation errors are independently proved to vanish in the subsequent extracted-period limit for the SAME placements, this would establish the ordered weighted rare-event disappearance. The equivalent squared-tail bound is ε_i(P)². None of this supplies a near-cut approximation or decay of the entire forecast. A two-cut bridge uses an off-diagonal denominator, unlike the diagonal cancellation in the one-cut proof; one cut alone does not separate both arcs of a periodic circle.

## 6. Scope and sharpness of the abstract exponent

Consider a positive two-state transfer with eigenvalues 1,λ→0 and a coordinate rare state whose vacuum overlap is ε=λ^(P/2), chosen so matrix entries are positive. Take A swapping the vacuum and excited eigenvectors. Then Tr|A|^k=2, Z→1, w_rare comparable to λ^P, and diag(T^s A T^r)_rare comparable to λ^(P/2)(λ^s+λ^r). For r≥s the contribution to the p-moment is comparable to λ^(P−p(P/2−s)), divergent for p>2P/(P−2s). Scaling A by a positive factor to enforce any fixed pointwise domination by a strictly positive cell kernel leaves the ratio of the sides of the norm inequality unchanged. Thus the asymmetry restriction is substantive in the abstract transfer setting, not a claim about the physical Wilson optimal exponent. For p>k, T approaching the identity on many states and a rank-one diagonal mark also defeats the abstract bound (normalized p-norm scales as dimension^(-1/p) instead of dimension^(-1/k)).

**Unresolved:** apply actual same-placement two-cut forecast approximation and source-relative physical contraction in [#243](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/243) or [#247](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/247). Three independent derivations/audits checked the interpolation and guards; the argument uses no conjectured mass gap. It is a fixed-period one-cut moment and ordered rare-event criterion only.

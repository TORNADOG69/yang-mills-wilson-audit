# Actual nested Wilson loss lower bound from finite-interaction-order near polynomial and ordinary residual moments

## Scope and criterion
Actual finite nondegenerate 4D raw SU(2) Wilson law, two nested physical near/far cut pairs surrounding the same specified source P. Markov separation: h_N=E[P|O_N], h_F=E[P|O_F]=E[h_N|O_F], with source support inside near arc. Define F_N=E h_N², V=Var(h_N|O_F), L=E V=F_N−F_F. Target L/F_N bounded below at the desired physical scales, not merely another fixed strip or antipodal correlation identity. No assumption L>0 is needed for the lower-bound theorem. All ordinary moments below use same cutoff, coupling, period and source.

For a near-cut polynomial g, assume:
- For each selected raw near spatial link, its dependence on that link alone belongs to Peter-Weyl irreps of dimension at most n≥2 after all other links fixed (n is dimension, not spin/highest weight).
- For each shared-plaquette independent color class of near links, g is a sum of functions each depending on at most d selected links in that class, with arbitrary coefficients in remaining links. A sum of bounded-support local polynomials achieves this, even if there are extensively many terms. No requirement that g itself depend on only d total links.
- Let R be any certified upper bound on E Var(h_N−g|O_F). The exact ordinary residual construction below gives one.

Then with K≤19 colors (K=6 on ordinary even torus),
A = e^{-12β} [Σ_{e near} E ||∇_e g||²]/[K d (n²−1)],
the actual nested forecast loss satisfies
L ≥ (√A−√R)_+².
In particular if R≤η² A, η<1, then L≥(1−η)² A. This is a source-polynomial certificate, not a blanket Poincaré estimate for all Wilson functions. Its constants are uniform in number of near links at bounded β,d,n. To prove physical source contraction one must also prove A/F_N≥δ>0 and the residual bound in the actual source scaling; these are NOT assumed true. Source g approximations with exploding total interaction order or near-norm tiny Dirichlet do not give the target.

## 1. Independent color masks and reverse Efron-Stein without width factor

Form conflict graph on selected raw near spatial links: join links occurring in a common action plaquette. Each raw link occurs in at most six plaquettes, each with three other raw links, so degree≤18, greedy K≤19. On an even periodic nondegenerate torus use explicit K=6 color=(spatial direction μ, parity sum of all coordinates including time). Distinct directions separate; parallel links in a plaquette differ by unit transverse shift, hence opposite parity. This works for selected links on both near cut time slices; far raw cuts distinct and not selected. Small aliasing needs separate geometry count.

For a fixed color I, let C_I be all raw links except those of I. It includes O_F. Conditional Wilson action has no plaquette involving two selected links, so these links are mutually independent vMF under conditional law given C_I. No independence of their unconditional law is asserted. For any square-integrable f set
E_I(f)=E Var(f|C_I), E_e(f)=E Var(f|all raw links except e), E_F(f)=E Var(f|O_F).
Since O_F⊂C_I, E_I(f)≤E_F(f). This is ordinary law of total variance; no sigma-nesting of near/far observations required.

Fix C_I and use product Hoeffding/ANOVA decomposition g=Σ_{J⊂I}g_J, orthogonal conditional product components, each mean-zero in every coordinate of its support. If g is sum of terms each depending on ≤d selected links, every g_J with |J|>d vanishes by conditional centering factors: a term supported on J0 cannot have component of any J not contained in J0. Thus
Σ_{e∈I} E[Var_e(g)|C_I] = Σ_J |J| ||g_J||²_cond ≤ d Σ_{J nonempty}||g_J||²_cond = d Var(g|C_I).
Integrate C_I. This reverse Efron-Stein inequality uses bounded interaction order d, not number of selected variables. It remains exact for arbitrary inhomogeneous conditional vMF distributions because only product structure is used.

## 2. Haar band bound for each actual raw link conditional variance

Fix all raw links except one selected near e. The conditional Wilson log density oscillation is ≤12β (six incident normalized plaquettes, each exponent range ≤2β), hence max/min conditional density ratio ≤exp(12β) relative to Haar. For any one-link band-limited g with irreps of dimension≤n, Haar Casimir operator with orthonormal left unit quaternion generators has eigenvalues j²−1 in dimension j, so
∫||∇g||² dHaar ≤(n²−1) Var_Haar(g).
For conditional probability density w with 0<l≤w≤u and u/l≤e^{12β},
Var_w(g)=∫|g−E_w g|² w ≥ l Var_Haar(g)
≥ l/(n²−1) ∫||∇g||² Haar
≥ e^{-12β}/(n²−1) ∫||∇g||² w.
This has one finite-energy ratio, not its square. Integrate frozen links and combine §1:
E_I(g)≥ e^{-12β}/[d(n²−1)] Σ_{e∈I} E||∇_e g||².
All derivatives are raw SU2 left-frame on selected links; gauge redundancy does not invalidate a lower bound for gauge-neutral g.

## 3. Noncircular loss comparison by triangle in conditional variance seminorm

For each color I, the conditional-centering map f↦f−E[f|C_I] is an orthogonal projection in L². Its norm triangle gives
√E_I(g) ≤ √E_I(h_N) + √E_I(h_N−g)
≤ √L + √R.
Sum the squared inequality over K colors and combine §2 to obtain A≤(√L+√R)². Rearrange exactly to L≥(√A−√R)_+². If instead the stronger loss-relative approximation E_F(h_N−g)≤ε² L is independently certified, this gives L≥ A/(1+ε)². The noncircular version above is preferable if residual R and polynomial gradient A are ordinary moments one can bound directly; it does not need a prior lower L.

## 4. Ordinary residual certificate using registered source polynomial controls

Choose any exact conditional-zero control C supported strictly inside the near source arc (may depend on near cut links): E[C|O_N]=0 under actual Wilson law. Arc Markov separation ensures E[C|O_N,O_F]=0. It is important that an arbitrary full-lattice control with only E[C|O_N]=0 need not have this stronger property; use the correct support or explicitly prove. Let B be any square-integrable far-cut function (e.g. polynomial on O_F), and g the near polynomial as above. Put Q=P−g−C−B. Then
E[Q|O_N,O_F]=h_N−g−B.
Conditional centering by O_F cancels B. Conditional Jensen or orthogonal projections onto nested SIGMA(O_N,O_F) and O_F yields
E Var(h_N−g|O_F) = E Var(E[Q|O_N,O_F]|O_F)
≤ E Var(Q|O_F) ≤ E Q².
This is exact despite non-nested raw O_N,O_F. Thus R=E(P−g−C−B)² is a sufficient ordinary-moment upper bound. One can also use two conditionally independent source arcs a,a' given far:
E Var(Q|O_F)= (1/2) E_aug,0 [Q(a)−Q(a')]².
Here Q includes common B and far cuts, which cancel in difference, and C controls must live in source arc. This is the same unmarked two-inner-arc augmentation of the loss mark note. It may produce a smaller residual than one-copy ordinary square, or allow a convenient far predictor B. No numerical conditional projection is required.

Optional lower witness to certify the loss-relative version directly: choose any near-cut polynomial w with E_aug,0(Δw²)>0. With Δ differences of two independent source arcs conditional far, the tower E[P|O_N,O_F]=h_N gives
E_aug,0(ΔP Δw)=E_aug,0(Δh_N Δw).
Since E_aug,0(Δh_N²)=2L, Cauchy implies
L ≥ [E_aug,0(ΔP Δw)]² / [2 E_aug,0(Δw²)].
This is a genuine ordinary positive two-copy witness. If this nonzero L_lower is available and R≤ε² L_lower, it certifies the relative polynomial approximation used in prior loss-marked near-link tail note. Same-period same-source scaling is mandatory.

By contrast a local raw-link heatbath residual A_I g=g−E[g|C_I] is orthogonal to P itself whenever P is supported strictly inside near and thus P measurable in C_I. Indeed E[P A_I g]=0. So replacing h_N by P in a raw near-link local covariance witness would trivially kill the signal, even if the actual forecast h_N depends on those links. Correct witness above uses two-copy source-arc bridge/conditional controls; one must not falsely identify the direct raw score with the propagated source.

## 5. How this joins the prior loss-mark finite-band and tail certificate

The prior positive Jackson approximation gives finite per-link band for selected coordinates with sup error controlled from per-link Lipschitz, but applying it to all links does NOT in general give finite interaction order d. Thus it cannot by itself yield A with width-uniform constants. The relevant g should be a sum of low-support actual source-responsive polynomials (for example a local registered stencil control plus its true physical transfer correction), or a certified sparse ANOVA approximation. This note provides the exact test: compute its raw summed Dirichlet A and compare ordinary/two-copy residual R. If R/A<1 and A/F_N survives the limit, no separate physical contraction argument is needed for this nested loss. If only E_F(h_N−g)≤ε² L and bounded PW per-link is established, prior denominator-free near-link tail result applies, but this alone is not a lower bound until interaction degree/Dirichlet also controlled.

At intermediate bounded β1.5–2.5, fixed d,n give width-independent constants (though e^{-12β} conservative). At asymptotic physical β→∞ this crude local density loss is not adequate, and even with improved angular/Poincare local constants the actual summed gradient may scale like a² times F_N for slow coherent modes. Then true physical-distance multistep structure remains necessary. The theorem does not contradict previous Maxwell or slow-low obstructions: those can have A/F_N→0, or require exploding interaction order to approximate forecast in loss-relative norm.

## Next falsifiable task
Construct actual g,C (and optional B,w) for registered near forecast using source controls already available in repo, demonstrate R≤η² A and A/F_N bounded in the intended physical regime. No assumed substitution of elementary clover for registered stencil. Test finite transverse examples with exact ordinary moments first. If sparse g fails due coherent slow source, identify specific interaction-order or gradient scaling obstruction, then replace with collective physical-range feature not another generic scalar Poincaré estimate.


## 6. Stronger exact local-variance Gram, no crude finite-energy coefficient

The reverse Efron-Stein part did not require the one-link band or gradient bound. Define instead the exact ordinary-moment quadratic form
A_exact(g) = (1/(K d)) Σ_{e near} E Var(g | all raw links except e).
By §1 directly, A_exact(g)≤ (1/K) Σ_colors E_I(g). Thus the same proof gives
L ≥ (√A_exact(g)−√R)_+².
There is no e^{-12β} or Casimir coefficient here, only finite interaction order d and color count K, independent width. For polynomial g this exact local variance can be computed without a global conditional forecast: freeze all raw links except e, vMF density exp(s·u) on unit quaternion u with normalizer Z(s)=2 I_1(|s|)/|s| (continuous value1 at s=0). Every quaternion monomial moment is the corresponding partial derivative of Z divided by Z. Multiplying by frozen polynomial coefficients gives E_e g and E_e(g²), hence local variance. Cross covariance of multiple polynomial features is the same finite calculation. Subsequent ordinary expectation over frozen links is under actual Wilson measure. A rigorous calculation or certified bound on those ordinary moments is still needed. If only crude derivative moments available, §2 remains a lower bound on A_exact.

## 7. Finite ordinary Gram optimization and exact consistency invariant

Fix a finite near feature basis g_a, each a sum of terms of bounded interaction order d common to basis. Let U be finite span of correct conditional-zero source-arc controls C and far-predictable B, whose support/tower properties were specified in §4. Use orthogonal projection onto U in ordinary L²(μ). Define residualized functions P~=P−Π_U P, g~_a=g_a−Π_U g_a, and real Gram data
p=||P~||², b_a=E[P~ g~_a], M_{ab}=E[g~_a g~_b].
For coefficients x, g=x·g_basis, the optimal ordinary residual over U is R(x)=p−2b·x+x^T M x. Let D be the exact local conditional-variance Gram divided by Kd from §6, or the smaller gradient Gram of §2. Then A(x)=x^T D x.

There is a useful exact invariant 0≼D≼M. Indeed A(g)≤E_F(g) by color reverse Efron-Stein and O_F⊂C_I. For every u=C+B in U, E[g−u|O_N,O_F]=g−B, so conditional Jensen gives E_F(g)≤||g−u||². Minimize over U to get E_F(g)≤x^T M x. This is a testable matrix ordering for numerical moment/checker construction, not an assumption. Also b is in range M, since a null residualized feature combination has zero inner product with P~.

For η∈[0,1), existence of x with R(x)≤η² A(x) is exactly quadratic feasibility:
inf_x [p−2b·x+x^T(M−η²D)x] = p−b^T(M−η²D)^† b.
Here M−η²D≽(1−η²)M, same kernel as M, and b in its range; a minimizer is the pseudoinverse times b. Strict negative minimum gives A(x)>0 and certified L≥(1−η)² A(x). For non-strict equality check A(x)>0 explicitly; a zero feature can otherwise make a vacuous certificate. This is actual source/control moment optimization, not a conditional forecast numerical solve.

Even a one-dimensional feature direction has a closed optimal scaling. For a fixed coefficient vector x, write a=x^T D x, m=x^T M x>0, b_x=b·x, p as above. Necessarily 0≤a≤m and b_x²≤pm. Apply the lower bound to scaled g=r(x·g_basis), choose the sign so b_x≥0, and optimize r≥0:
sup_r [r√a−√(p−2r|b_x|+r²m)]
= |b_x|√a/m − √[(p−b_x²/m)(1−a/m)],
for a<m; if a=m take the limit, giving |b_x|/√m. To verify, put t=r−|b_x|/m and residual Δ=p−b_x²/m. Maximize t√a−√(Δ+m t²); the maximizer t≥0 satisfies t²=aΔ/[m(m−a)] when a>0, Δ>0, and degenerate cases follow directly or continuously. Therefore
√L ≥ [ |b_x|√a/m − √((p−b_x²/m)(1−a/m)) ]_+.
Positive lower requires b_x²/m > p(1−a/m) (with a>0; trivial degenerate cases interpreted directly). This makes the actual precision needed in source control explicit: when the polynomial's color-local loss fraction a/m is small, residualized source regression must be correspondingly close to exact. The exact local vMF variance form can enlarge a relative to the crude finite-energy gradient bound, but cannot be asserted to fix the actual low-momentum source.

All moments p,b,M,D are finite ordinary one-law moments and explicit one-link conditional vMF integrals, with exact source polynomial coefficients and control identities required. This gives a standalone optimization target for the existing registered source polynomial-control library. No such Gram with a physically uniform positive margin has yet been computed or proved.


## 8. Ordinary two-moment upgrade for a slow physical source

A one-step color-local Dirichlet lower may scale like a² F_N for a coherent low-frequency physical source. There is a sharper noncircular polynomial-control version of the prior two-moment criterion. Let E_I denote the conditional expectation operator onto C_I (all raw links except color I), and H=(1/K)Σ_I E_I on full ordinary Wilson L². Each E_I is an orthogonal projection, so H is a positive self-adjoint contraction. Because O_F⊂C_I, H fixes every far-predictable function. Put Y=I−H, positive with spectrum [0,1]. For a near polynomial g define exact ordinary moments
B_1=⟨g,Yg⟩ = (1/K)Σ_I E Var(g|C_I),
B_2=||Yg||².
Conditional color law product vMF permits exact conditional evaluation of E_I g by finite polynomial link moments, so both B_1,B_2 are ordinary moments without global forecast evaluation. No claim of independence across colors. Finite interaction order is computationally useful but unnecessary for this inequality.

Since Y kills far functions,
B_1 = ⟨g−E[g|O_F],Yg⟩ ≤ √E_F(g) √B_2.
If B_2>0 then E_F(g)≥B_1²/B_2. Conditional variance norm triangle with actual h_N and residual upper R yields the improved explicit source loss lower
L ≥ (B_1/√B_2 − √R)_+².
If B_2=0 then B_1=0 and this test gives no lower (define zero). This is noncircular because R can be the actual ordinary source/control residual of §4. In particular if verified B_1≥c a² F_N, B_2≤C a⁴ F_N, R≤η² F_N with η<c/√C, one obtains L/F_N≥(c/√C−η)². Actual such moment estimates for the registered source remain open; this does not assert a generic local scalar gap.

A finite-iteration version: for integer j≥1, H^j still fixes far functions, hence ⟨g,(I−H^j)g⟩≤E_F(g), and the positive square-root seminorm triangle compares actual h_N with g using error at most √R (since 0≤I−H^j≤I and kills far). For y∈[0,1], 1−(1−y)^j≥j y/(1+j y). In the spectral measure of Y for g, Cauchy-Schwarz gives
⟨g,(I−H^j)g⟩ ≥ j B_1²/(B_1+j B_2).
Thus L≥(√[j B_1²/(B_1+j B_2)]−√R)_+². This connects the observable polynomial moment test to physical multistep relaxation without assuming global Poincaré. As j grows, the prior direct Cauchy lower is approached. A finite Gram basis can compute B_1 and B_2 as distinct positive quadratic forms; do not replace B_2 with a generic operator-norm upper if seeking diffusive a⁴ scaling.

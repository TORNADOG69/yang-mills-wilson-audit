# Soft-cap observation gives an unrestricted Wilson center-field reduction

Dec 15, 2026. This replaces the hard chart covering with an exact smooth observation law. It yields uniform conditional spatial-temporal locality on **every** auxiliary chart in the actual 4D Wilson law, with no all-clean restriction and no defect pins. The unresolved signed shear correlation is transferred to the center field, not proved small. This is a reduction, not a continuum mass-gap result.

## Exact observation law and uniform conditional curvature

For each link independently given U_e, generate C_e from the radial density
    K_r(U_e,C_e) = const * (U_e·C_e−cos r)_+^k,
with integer k≥5 fixed, 0<r≤1/4, and q·c the quaternion ambient dot product. Equivalently multiply U_e by independent conjugacy-invariant noise with this support. The normalizing constant is independent of U_e. The joint law is equivariant for local gauge transformations, and its U marginal is the original Wilson field. Conditional on C, the action on the convex product of geodesic caps {d(U_e,C_e)<r} is
    S_C(U)=S_W(U)−k Σ_e log(U_e·C_e−cos r)+constant.
Writing h=U_e·C_e−cos r>0 and θ=d(U_e,C_e), the cap Hessian is
    Hess(−k log h)=k cosθ/h I + k dh⊗dh/h² ≥ k cos r/(1−cos r) I.
The original Wilson action satisfies Hess S_W≥−24β I in the product metric: for each plaquette the second variation in quaternion group increments has absolute value at most (Σ_{e∈p}|x_e|)²≤4Σ_{e∈p}|x_e|², and each link is in six faces. Thus if r²≤k/(50β), the conditional negative log density is uniformly strongly convex, with Hessian ≥cβ I, independently of the center values, volume, and coupling. This does not claim the unconditioned Wilson action is convex. The added curvature comes from observing the centers.

## Conditional exponential covariance

On the link-interaction graph (two links adjacent if they share a plaquette), the off-diagonal blocks of the conditional one-form Witten operator are exactly those of the Wilson action Hessian, of norm O(β) and bounded graph degree. Its diffusion, Ricci and cap additions are diagonal in link *component* labels. The form is ≥cβ I. For source link set E conjugate by exp(γ d(e,E)); same Hermitian-part calculation as in the pinned-defect note gives loss ≤Cβ(coshγ−1)||u||². A fixed small γ independent of β gives a uniform inverse entry estimate. Thus for F,G supported on link sets E,T,
    |Cov(F,G | C)|
      ≤ (C_1/β) exp[−c_1 d(E,T)]
         ||∇F||_(L²(U|C)) ||∇G||_(L²(U|C))
uniformly in C. One can first restrict the product domain to smaller caps, use smooth bounded potentials with Neumann conditions there (the product-face weak form from #139), and pass to the increasing-domain conditional law by dominated convergence for smooth observables. The same bound extends to weighted Sobolev functions by approximation; the singular application below has integrable first derivative. No unconditioned covariance estimate was presumed.

For smooth fixed-stencil or polynomially weighted bare sources on physically separated supports, d(E,T) is order 1/a and their gradient sup norms grow at most polynomially in 1/a. With the #127 baseline D_0≥c_(P,ε) a^(8+ε) on the fixed-period registered path, the expected conditional covariance is therefore o(D_0) at each such separation. Exactly,
    Cov_μ(F,G) = E_C Cov(F,G|C) + Cov_C(E[F|C],E[G|C]).
Thus the hard signed correlation is entirely in the label-law covariance to this normalization accuracy. This does not turn the problem into a proof of center mixing.

## Posterior means are quasilocal functions of the centers

For a tangent change X at C_e, the observation score is J_X=k(U_e·X)/h on the cap. Differentiating the smooth positive-part density gives
    d_C E[F|C][X_e]=Cov(F,J_X | C)
for a source F independent of C. Its gradient is only on e. With s=r−θ, we have h≥c r s, |U_e·X|≤r||X||, and ||∇_U h||≤r. The ambient derivative calculation gives
    ||∇_U J_X|| ≤ C_k ||X|| [1/(r s)+1/s²].
The needed conditional inverse moments are uniform even if the Wilson staple pushes the link toward the boundary. Given all other links, the radial conditional density at fixed angular direction within the cap is proportional to
    sin² θ h^k exp(β U_e·A)
with ||A||≤6. Put L=6β+4/r. For 0≤s≤2/L, sin θ is comparable to r, h is comparable to r s, and the Wilson factor varies by at most a fixed factor because its log has θ derivative bounded by 6β. Compare the integral of s^(−m) in s∈[0,1/L] to the normalizing integral on s∈[1/L,2/L]. For m≤4 and k≥5 this gives ≤C_k L^m; on the rest, s^(−m)≤L^m directly. Average over angular directions and other links. Thus
    ||∇_U J_X||_2 ≤ C_k L²||X||.
Consequently the map from C to the posterior local mean has derivative at a set T of labels at most C_k L²/β times exp[−c_1 d(E,T)] times the source-gradient bound, in the natural product metric. The score gradient norm for many e is the square root of the summed squares because it has one separate gradient component at each e. This is a global chart-center derivative estimate: the conditional curvature holds for *every* C. It does not require a path remaining in a single fixed admissible cap chart while C moves. It follows that these posterior means can be spatially localized in the label variables, paying a polynomial dimension factor and exponential distance.

## Exact deconvolution alternative for fixed-degree sources

The stencils in #64 are fixed polynomials in fundamental link entries and conjugates, hence have finite Peter–Weyl degree at each of finitely many links. On degree n convolution by the central K_r noise acts by the scalar E[χ_n(V)/(n+1)] = 1+O(n(n+2)r²). This follows by centrality (Schur's lemma) and the normalized character's Taylor expansion, and the finitely many scalars are nonzero for sufficiently small r. Divide each such finite representation component by the corresponding product of scalars to construct a local label polynomial Q_r with E[Q_r(C)|U]=P(U) *exactly* for the fixed polynomial P. The support does not enlarge, and central convolution commutes with the endpoint gauge action, so gauge invariance is preserved. If two P stencils have disjoint link supports, center noise is independent there given U, so
    E_C[Q_r(C)_1 Q_r(C)_2] = E_U[P(U)_1 P(U)_2]
exactly, including centered forms. This also holds for disjointly supported smears. It shows the exact price of the regularization: the center field retains the original gauge-invariant separated signed correlations in local observables. The strongly mixing conditional field is not by itself a resolution; progress needs a substantive estimate on the induced center measure.

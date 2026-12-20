# Smooth Haar-preserving lattice translation flow: classical limit and actual Wilson bulk-score noise

20 December 2026. Actual finite SU(2) Wilson geometry, follow-up to #261, #264–265 and #267. Independent checks of the exact flow, smooth classical convergence and the quartic raw-score variance lower bound. No quantum Ward matching or mass gap is claimed.

## 1. An exact smooth gauge-equivariant flow

Let μ be the translation axis and a the mesh. Choose smooth profile v(x) independent of x_μ on the fixed physical torus; e.g. v is constant nonzero near a source plateau, zero near a separated spectator. For i≠μ take the midpoint value v_i(x)=v(x+a e_i/2). Put

P_+(x,i)=U_μ(x)U_i(x+e_μ)U_μ(x+e_i)^−1 U_i(x)^−1,
P_−(x,i)=U_μ(x−e_μ)^−1 P_+(x−e_μ,i) U_μ(x−e_μ),

V_i U_i(x) = [v_i(x)/(2a)] Im(P_++P_−) U_i(x),    V U_μ=0.

Use unit quaternions with Im the imaginary tangent part. All oriented plaquette terms are rooted at x, so this smooth finite-dimensional vector field is gauge equivariant. The product of compact group manifolds makes its bounded-time ODE flow globally well-defined. Its single-link Haar divergence, from differentiating the left tangent fields, is

3v_i(x)/(2a) [Re P_−−Re P_+].

Sum over x, using v_i(x)=v_i(x−e_μ) and conjugation invariance of the trace: the full divergence is exactly ZERO, hence the finite flow preserves product Haar. No use of an integer shift permutation or unmatched endpoint. A flat configuration with arbitrary flat holonomy is fixed exactly. The map is not generally action preserving.

## 2. Finite-flow consistency on smooth classical fields only

In an axial gauge along μ, fix its temporal links to identity away from the periodic seam and represent each non-μ column by unit quaternions q_n with orthogonal twisted periodic boundary q_(n+L)=H_left q_n H_right^−1. The flow is exactly

qdot_n=v_i Π_(q_n perpendicular) D_c q_n,
D_c q_n=(q_(n+1)−q_(n−1))/(2a).

Indeed Im(q_+q^−1)q=q_+−(q·q_+)q and Im(qq_-^−1)q=−q_-+(q·q_-)q. D_c is skew for normalized column l², including the orthogonal fixed twist. Take links sampled from a uniformly smooth classical connection on a fixed physical torus, in smooth axial gauge on its lifted μ coordinate. Let p_n(t) be its link sampled at translated μ-position x_μ+t v_i. Its first through third μ derivatives are O(a), hence the central difference error is O(a³); the tangential projection changes the residual by the same order. Write τ=pdot−v_i Π_(p perp) D_c p, ||τ||∞=O(a³).

For e=q−p, unit vectors obey e·q=|e|²/2 and e·p=−|e|²/2. Skewness gives the exact error energy derivative

(d/dt)||e||₂²=−v_i avg_n[(q·D_cq+p·D_cp)|e|²]−2〈e,τ〉.

Under bootstrap ||e||∞≤a, D_c q bounded since D_c p=O(a) and ||D_c e||∞≤||e||∞/a. Grönwall yields normalized ||e||₂≤C_T a³ over bounded physical flow times. Each column has O(a^-1) sites, so sup error O(a^(5/2)), closing the bootstrap. The profile is independent of μ but may vary transversely. In axial gauge A_μ=0, the actual continuum pullback link along the sheared edge differs from the translated midpoint sample by O(a³) by midpoint Taylor/path-ordering (uniform smooth derivatives). This includes normal as well as tangential non-μ links. Consequently flowed lattice plaquette logs differ from the smooth pullback logs by O(a^(5/2)); the latter are O(a²). The deficit difference per face is O(a^(9/2)), and the normalized action S_W/β over O(a^-4) faces differs by O(a^(1/2)).

For Φ_t(x)=x+t v(x)e_μ, ∂_μv=0, det DΦ_t=1 and ∇v∘Φ_t=∇v. The curvature transforms as F^t_ij=[F_ij+t B_ij]∘Φ_t with B_ij=(∂_i v)F_(μj)−(∂_j v)F_(μi). With the compatible normalization E(A)=(1/2)∫Σ_(i<j)|F_ij|², the classical energy difference is t∫Σ〈F,B〉+t²/2∫Σ|B|². It is bounded by C(|t| ||∇v||∞+t²||∇v||∞²) E(A), with no hard seam β/a cost in normalized action. This is the FORWARD pullback sign. It fixes the classical geometry, NOT convergence of the flow on the quantum Wilson ensemble. The cutoff normalization β and the actual selected stress renormalization are separate.

## 3. Exact nonlinear bulk artifact, even in a constant profile plateau

Let S_W=βΣ d_p. Haar completion for each active link is σ_e=V_e S_W−div_Haar V_e. For the full profile the divergences telescope, so Sflow=Σ_e σ_e=V S_W. The quadratic expansion at identity cancels in a constant profile: writing F=dA for the linearized cochains, the centered μ-difference is skew, and the extra term is an exact gauge difference. But this cancellation is NOT an exact nonlinear Wilson symmetry.

Use a periodic period-three μ,j texture, i distinct from μ,j, only U_i=e^{θ_n H} on one transverse j-column with θ=(0,x,y), others identity, disjoint other columns identity, replicate along unused directions. The flow acts on i-links with θdot_n=v[sin(θ_(n+1)−θ_n)+sin(θ_n−θ_(n−1))]/(2a); other link directions stationary. μi action derivative cancels exactly by a telescoping sine product. Two neighboring ij faces contribute 2Σ sin θ_n θdot_n. Therefore the unscaled score a Sflow/(βv) per replicated transverse copy is

[sin x+sin y−sin(x+y)] sin(y−x).

Its quartic coefficient is xy(x+y)(y−x)/2, nonzero (x=ε,y=2ε gives 3ε⁴). One can repeat the pattern on sufficiently large compatible tori to avoid any period-three alias; this shows the finite-range TRANSLATION-SUMMED analytic density has a nonzero ordinary fourth Taylor form Q4 on a genuine large lattice. Even arbitrarily small plaquettes do not remove this coefficient. It is a nonlinear bulk correction where ∇v=0, rather than a physical shell strain.

## 4. Actual finite Wilson raw-score variance lower bound

Suppose v is fixed nonzero on a physical open plateau of positive 4-volume. For β sufficiently large, the actual Wilson variance of this raw global flow score obeys

**Var_μ(Sflow) ≥ c a^−6 β^−2**                 (1)

as long as the plateau admits a regular packing of fixed lattice blocks. This is a raw contact-variance result, not a mass gap, not a bound on the actual signed separated pairing.

Proof: a nonzero monomial of Q4 uses at most four distinct links; choose a fixed finite active block supporting a direction v0 with Q4(v0)≠0. All score summands depending on these links lie in a fixed halo. The nonzero monomial from a large torus embeds there, since the density has finite stencil. Choose a finite enlarged local filling patch and fixed tree avoiding the active links; removal of at most four edges in the ambient 4D lattice cannot disconnect it (edge connectivity at least eight for finite cuts), so finite detour paths give a suitable enlarged patch. On the finite filling/incident-face good event all gauge-fixed logs in the halo are O(δ), δ=β^-1/2, with good-event probability bounded below by #36. The tree gauge depends only on frozen links.

On active links in this frame apply the Haar-preserving shifts exp(jδv0), j=0,1,2,3,4, freezing all others. On the good event each shifted affected face remains at angle O(δ); the conditional action likelihood ratio is bounded above/below by universal constants, as in #248. For the unscaled local analytic aggregate F, expand F(exp(t v0) exp(w)) in (t,w) with w=O(δ). The fourth difference at t=jδ kills degrees <4 in j, and the term with t^4 and w=0 is 4! Q4(v0) δ⁴; all remaining terms are O(δ⁵) uniformly on this good chart. This avoids assuming the cubic Taylor coefficient is zero. Frozen additive terms cancel in the fourth difference.

Subtract the SAME conditional mean of F (given the complement of the active block) in each of the five shifted terms, since its coefficients sum to zero. Cauchy–Schwarz and the bounded conditional likelihood change, integrated on G, imply E Var(F|complement)≥c δ^8. Multiplying by (β v/a)^2 gives E Var(Sflow|complement)≥c/(a²β²) per fixed block. Pack Θ(a^-4) such blocks separated by fixed halos in the physical plateau. No Wilson plaquette and no local score summand involves two active blocks. Given the complement the active block laws are independent, and the score decomposes as sum of functions of each block plus a frozen term. Conditional variances add; total variance dominates expected conditional variance, yielding (1). No assertion of uniform favorable frozen conditional probability was needed.

## 5. Exact contact cancellation and the genuine open quantum comparison

For any bounded smooth test F not depending on link e, E[σ_e|all other links]=0 by one-link Haar integration by parts, and E[Fσ_e]=0. Generally E[F Sflow]=Σ_e E[V_e F], and only links touching the actual source stencils contribute if F is their product. Profiles equal there give identical mixed scores despite the raw variance (1). This shows why the divergent raw noise does not disprove separated Ward matching; it does preclude pretending the unconditioned nonlinear bulk score is uniformly small or supported only on the transition shell. #265 site-deficit and polar electric tails are different representations, not a mixed control of the actual differentiated source.

A rigorous comparator is the ordinary one-mesh REGISTERED source translation difference quotient. On a compact separated test support space C_K^∞ at each fixed suitable physical period, PublicWilson.Converges gives pointwise convergence of all fixed test smear rows as continuous linear functionals. Uniform boundedness on the Fréchet test space yields equicontinuity. Exact torus summation by parts moves the mesh-step difference onto the smooth test, whose shifted difference quotients converge in C_K^∞ to its derivative (with the corresponding sign). Thus the actual discrete source difference has the ordered separated derivative limit without any asserted convergence rate. What is NOT proved is equality, on the actual registered normalized separated rows, of that discrete difference and Σ_e V_e P_q. A fixed smooth classical connection approximation is insufficient to establish this quantum operator matching. No mass-gap claim.

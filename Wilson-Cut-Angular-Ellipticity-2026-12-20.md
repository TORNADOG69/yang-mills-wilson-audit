# Cut-only angular ellipticity and contact-free differentiated transfer

20 December 2026. From [#250](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/250), [#251](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/251) and [#254](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/254). Actual marked two-cut forecast, not bare angular participation.

## 1. Exact averaged angular diffusion ellipticity on cut functions

In the original Wilson ring with nondegenerate periods, let C=(X,Y) be complete antipodal cuts. For each tested spatial cut link e require a free parallel link f in the adjacent time slice, off BOTH cuts, sharing exactly one temporal plaquette with e. Let m(C) be a smooth real cut function; q=U_e∈S³ and w=∇_e m tangent to q. Total staple S_e=S, sum of six unit quaternions in the U_e density convention; n*=S/|S|, g=Π_{q⊥}S, u=q·n*, radius r²=1−u²=|g|²/|S|². The gradient on the unit S² angular fiber of #254 (distinct from the heatbath variance) satisfies

    |∇_ang m|² = r² |Π_{q⊥∩g⊥}w|²
                = |w|² |Π_{span(q,w)⊥}g|²/|S|²
                ≥ |w|² |Π_{span(q,w)⊥}g|²/36.               (1)

For w=0 or degenerate radius use the zero lower bound, and for S=0 choose an exterior reference, with RHS zero. Freeze all links except f, in particular both cuts. Then S=S0+R q_f, where R is an orthogonal quaternion map determined by the other plaquette links. The conditional law of q_f is vMF with concentration 0≤κ≤6β. In its mode-perpendicular three-dimensional subspace each directional variance is E cosθ/κ (1/4 at κ=0), by integration of the derivative of sin³θ exp(κ cosθ), and is bounded below by c/(1+κ). The last bound uses positivity/continuity at small κ and monotonicity of mean alignment for κ≥1. The plane span(q,w)⊥ has dimension two when w≠0, and contains a unit direction whose R-transformed inverse lies in that transverse three-space. Consequently E|Π_{span(q,w)⊥}(S0+R q_f)|²≥c/(1+β), irrespective of S0. Since w is cut-measurable, integrating (1) gives

    E_W |∇_ang,e m|² ≥ c/(1+β) E_W |∇_e m|².               (2)

This averages over the off-cut spectator, not a pointwise estimate once every spectator is frozen. In particular, if a smooth cut function has angular heatbath variance zero at every eligible e, the derivatives on its angular spheres vanish a.e.; (2), positivity of the cut density and connectedness of the finite link product imply m is constant. This is strict finite-lattice detectability, not uniform contraction.

## 2. Differentiated marked transfer without contact moments

Use P EVEN integer lattice transfer steps, H=P/2=s+ℓ+r, k even with ℓ=P/k, positive guards s,r (at least one free step s≥1 for the differentiated endpoint). T is the gauge-projected positive selfadjoint Wilson transfer, extended by zero to full link-Haar Hilbert space, with pointwise positive kernel and Tr T^P=Z. Let A be the aligned marked cell operator of #251, J=T^s A T^r, K=T^H, m=J/K, and μ(C)=K²/Z. Write R_k=(Tr|A|^k/Z)^(2/k), the same repeated separated mark bound as #251. Assume β≥1.

For j=1,2 use fixed unit link invariant derivatives D^j in the differentiated endpoint coordinate. Pointwise |D^jT|≤C_j β^j T since only finitely many incident spatial/temporal plaquettes are differentiated inside the temporal Haar integral. A derivative may leave the physical invariant subspace; estimate on the full Haar Hilbert with T extended by zero, not an ungauged thermal trace. Expand the even-Schatten norm power Tr[((D^jT)*D^jT)^(P/2)] as a P-slice cyclic product. The absolute pointwise domination by T gives ||D^jT||_{S^P}≤C_j β^j Z^(1/P). Differentiating the first T of J and using Schatten Hölder with exponents satisfying 1/P+(s−1)/P+1/k+r/P=1/2 gives

    ||D^jJ||_HS²/Z ≤ C_j β^(2j) R_k.                        (3)

There is a sharper numerator estimate. For each SU(2) plaquette |D d_p|≤C√d_p and |D²d_p|≤C. Inside a differentiated one-step slab, |D^j e^(−S_slab)| ≤ C_j β^(j/2) poly_j(Σ_local X_p)e^(−S_slab), X_p=βd_p; j=1,2. Absorb the local polynomial into exp(εΣ_local X_p) for fixed small ε. In the same even cyclic trace, each spatial half weight recombines with its next half weight, and integrating fresh temporal gauge links restores the original homogeneous P-ring Wilson weight. A differentiated spatial link hits at most four spatial faces and one temporal face per slab; each interior spatial face occurs in at most two derivative lists, temporal faces only in their slab. Bounded multiplicity and ≤5P occurrences let #36 pay exp(CP), independent of volume or P. Taking the Pth root now gives ||D^jT||_{S^P}≤C_j β^(j/2) Z^(1/P), hence the improved numerator bound

    ||D^jJ||_HS²/Z ≤ C_j β^j R_k.                           (4)

This uses the original Wilson cyclic trace, not an entrywise-to-Schatten inequality for arbitrary non-even exponents. The undifferentiated positive kernel K still gives pointwise |D^j K|/K≤C_jβ^j by semigroup composition. Quotient differentiation and the K² cut-weight cancellation consequently imply ||D m||²_μ≤Cβ² R_k and ||D²m||²_μ≤Cβ⁴ R_k. Improving these quotient bounds would require JOINT marked moments of denominator scores (e.g. E_μ[|m|² |DK/K|⁴]), not just ordinary or marginal moments. #252 excludes fixed-touching faces, so it does not supply that input.

## 3. From angular diffusion to exact redraw loss

At fixed spectators W is the staple center and θ the alignment angle, q=W exp(θ n). The unit-sphere angular Laplacian is sin²θ(Δ_SU2−∂_θ²)−2sinθ cosθ∂_θ, with ∂_θ along the radial geodesic. Coefficients of the finite set of link derivatives are uniformly bounded, even at small radius; no inverse radius and no differentiation of an adaptive W. Integrate the squared bound over the original law using its cut marginal μ, giving E|Δ_ang,e m|²≤Cβ⁴R_k. Spherical integration by parts at each frozen fiber and global Cauchy–Schwarz give

    E |∇_ang,e m|² ≤ [E Var_ang,e(m) · E|Δ_ang,e m|²]^(1/2).

Together with (2) this gives the same-period contact-free criterion

    E Var_ang,e(m) ≥ c β^(-6) (E |∇_e m|²)^2/R_k.             (5)

If R_k=0 then m=0 and the nonzero-mark criterion is vacuous. For n eligible links, summing (5) and applying finite Cauchy–Schwarz gives the lower bound cβ^(-6)(Σ_e E|∇_e m|²)^2/(n R_k) on the SUM of individual redraw losses, not on their simultaneous or sequential composition. If R_k≤C_P D0 at fixed aligned period via #250–251, this is a criterion relative to the separated anchor, albeit with a cutoff polynomial cost. A source-specific gradient lower of an adequate size and physical accumulation are missing.

An exact alternative representation: with Q=cut conditional projection and P_ang the angular retained projection on full spectators and alignments, a buffered mark S is P_ang measurable. For B=P_ang Q P_ang, angular loss of QS equals ⟨S,B(1−B)S⟩ while ||QS||²=⟨S,BS⟩. B is alternating conditioning, not physical transfer. Bare angular innovation from #254 does not lower this distinct spectral loss.

Three independent checks audited ellipticity, gauge projection, even trace/Schatten exponents, quotient and polar Laplacian, and the source-relative limitation. **Uniform physical shear contraction and the continuum mass gap remain unproved.**

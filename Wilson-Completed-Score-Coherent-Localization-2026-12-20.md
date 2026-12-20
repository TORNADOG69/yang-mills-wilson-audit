# Completed Wilson score dictionary: uniform Gram budget and signed localization certificate

20 December 2026. Follow-up to #247, #265, #267–272. Gives an actual ordinary Wilson Gram bound and an exact conditional coarse-momentum test with finite-error rules. It does not prove the missing source overlap/localization or mass gap.

## 1. Local completed scores have a uniform ordinary Gram bound

Work with the actual finite isotropic Wilson law μ_full ∝ e^(−S_W) dH, S_W=β Σ_p d_p. Choose a fixed finite-stencil smooth gauge-equivariant vector field X rooted at a cut link whose tangent components are fixed linear combinations of Haar gradients of normalized plaquette traces (multiplication by a fixed bounded smooth local gauge-invariant polynomial factor is allowed). In particular require local ||X|| bounded by C times a sum of sqrt(d_p) for finitely many faces; div_Haar X and derivatives of the optional bounded factors have fixed-stencil bounds. This is NOT an arbitrary bounded vector field with thermal cost √β. Choose translates X_r along a tangential lattice cycle of length L. Let J_r=X_r S_W−div_Haar X_r be the completed ordinary Wilson score. For translations use the same local stencil, coefficient convention and orientation.

One-link or finite-product Haar integration by parts gives E J_r=0 and E[J_r F]=E[X_r F] for smooth F. The action gradient has local norm ≤C β Σ sqrt(d_p); hence |J_r|≤C(1+β Σ_{finite local faces} d_p), using products sqrt(d_p d_q)≤(d_p+d_q)/2. The #36 inhomogeneous deficit bound gives ||J_r||_2≤C uniformly in β≥1 and compatible period/volume. Optional multiplier f requires the completed score J_(fX)=f J_X−X f, not omission of its divergence term. Gauge/reflection parity of a proposed dictionary must be checked; symmetry-incompatible scores may have identically zero shear overlap.

For disjoint distant stencils where the tangent support of X_r does not meet the dependence support of J_s, E[J_r J_s]=E[X_r J_s]=0 exactly. Otherwise CS gives constant bound. The ordinary translation Gram has only boundedly many entries per row, and hence for arbitrary complex coefficients c_r

||Σ_r c_r J_r||_(L²μ_full)² ≤ Λ Σ_r |c_r|²                 (1)

with Λ independent of volume/coupling for the specified fixed local score shape. This uniform budget follows from the local completed divergence identity, NOT from decay of raw plaquette correlations. It also holds for a fixed finite family of such score shapes with bounded overlaps after a corresponding constant.

## 2. Reflected pair law and actual signed overlaps

Use identical antipodal spatial-transfer cuts C=(x,y), ordinary reflected pair law μ_C(dxdy)=K(x,y)^2 dλ(x)dλ(y)/Z, actual registered signed forecast m=J/K; equivalently W=J/√Z in Hilbert–Schmidt space. Multiplication by K/√Z is an isometry from L²(μ_C) to that HS kernel space and intertwines physical simultaneous tangential translation U. No change of Wilson measure; no hard seam.

Project the ordinary scores onto the cuts: g_r=E[J_r|C]. Optionally project them again onto a translation-equivariant finite atlas/dither label algebra. Conditional contraction preserves (1) with the SAME bound Λ, even though the marginal cut law may be very nonlocal. For a genuinely cut-projectable X (tangent changes cut links with cut-measurable coefficients), g is the completed marginal score. If X acts only on links off both cuts, g=0 by conditional Haar IBP; it cannot be a nontrivial cut witness. A plaquette entirely on a spatial cut provides a cut-projectable local field of the type above. Correct symmetry orientation must still be chosen for the actual shear.

The relevant signed dictionary coefficients are b_r=〈g_r,m〉_(μ_C). For smooth m and no extra hard-label projection this equals E[J_r m]=E[X_r m]. It is generally NOT E[J_r F_raw] for the separated raw source F_raw with m=E[F_raw|C]: the latter full Gibbs pairing is zero when F_raw is disjoint from the tangent support, and the unretained covariance compensates the projected overlap. More explicitly for buffered F_raw independent of the active cut links, a cut-projectable X differentiates the conditional remaining-link Gibbs measure and yields X m=−Cov(F_raw, X S_W | C); the conditional normalization subtracts the mean action derivative. This is the signed conditional covariance that must be localized, not a direct source contact. After projecting to a hard finite label, use the signed conditional overlap, not a derivative of a discontinuous binned function.

One may discard the #265-controlled bad spatial atlas configurations by a translation-invariant good event G on the full pair, obtained, for example, by requiring the prescribed rough-deficit cluster bound for every translated atlas origin and charging the deterministic covers by (2)–(3) of #265 (must beat the number of offsets). Set m_G=1_G m. Because G is invariant under simultaneous translation, the discarded and retained subspaces are orthogonal for BOTH the norm and shift loss. Thus ||(U^d−I)m||²≥||(U^d−I)m_G||². No unproved arbitrary marked L^q input. The dictionary may use this retained signed vector in its coefficient definition; its Gram bound still uses the ordinary full measure.

## 3. Momentum decomposition and a coherent finite tester

Let θ_p=2πp/L and ĝ_p=L^(-1/2)Σ_r exp(−irθ_p) g_r, for the ordinary cyclic tangent shift. They lie in orthogonal translation sectors (up to a consistent sign convention); G(p)=||ĝ_p||²≤Λ by (1) and projection contraction. Let b_r=〈g_r,m_G〉 and bhat(p) its unitary DFT, consistently conjugated. The projection of m_G onto the span of ĝ_p has squared norm |bhat(p)|²/G(p), interpreted as zero when G(p)=0 (then bhat=0). Therefore

||(U^d−I)m||² ≥ Σ_p 2(1−cos dθ_p)|bhat(p)|²/G(p) ≥ Λ^−1 Σ_p 2(1−cos dθ_p)|bhat(p)|².       (2)

For finitely many score shapes per translate, G(p) becomes the ordinary Hermitian Gram matrix and the projected mass is b*G^+ b, or for any predetermined coefficient v one has lower |v*b|²/(v*Gv)>0 if denominator positive. This is a coherent signed response estimate, not an inference from diagonal electric spin probabilities. If the good event and/or conditional label algebra are not translation-equivariant, one cannot use these orthogonal sector identities without carrying all translated atlas origins or transforming the random origin/dither variable along with the group action.

A directly computable version uses a finite bounded-score label partition at every translated patch, or its finite dictionary span ∪_r{g_i∘τ_r}. For a label j at origin r with ordinary mass q_j>0 independent of r, the local conditional mean coefficient is b_(rj)=E[m_G 1_(label j at r)]. A uniform random origin carried under translation gives exact averaged projection norm L^-1Σ_(r,j)|b_rj|²/q_j and chord L^-1Σ|b_(r+d,j)−b_rj|²/q_j. This single random-patch projection can dilute capture (an independent-site example with source at one site has capture ≤patch-size/L); a span of translated score functions avoids assuming otherwise. Arbitrary joint label denominators still need to be handled; (1) provides a Gram alternative without assuming independent label probabilities.

With certified errors ||b−bhat_est||≤ε_b and ||G−G_est||op≤ε_G for a fixed momentum block, a rigorous lower for any fixed tester v is

[(|v*b_est|−ε_b||v||)_+]²/[v*G_est v+ε_G||v||²],

using a positive upper denominator and the exact lattice chord multiplier. If overlaps were measured with m rather than m_G, subtract in the numerator √(η_bad D0)·√(upper v*Gv) if ||m 1_Gc||²≤η_bad D0 was actually certified from #265. A lower on the relative loss is divided by an UPPER certified reference D0, not its lower. Signs before squaring and correct ordinary reference measure are essential. This is an exact finite test, not a claim that its calculated lower is positive for the selected source.

## 4. A sufficient physical localization condition

A non-tautological sufficient condition can be given directly on the signed response profile b_r, not on the unknown whole source spectrum. Let I be a consecutive physical tangent window of M_loc lattice sites with ||1_(I^c)b||₂≤ε||b||₂. Let S be a low-frequency set with K points. Since each unitary DFT entry has modulus 1/√L,

||Π_S 1_I||op≤||Π_S 1_I||HS=√(K M_loc/L),

so ||Π_S b||≤(√κ+ε)||b|| with κ=K M_loc/L. This is an ordinary finite Fourier uncertainty bound. Suppose separately the actual projected score response satisfies ||b||²≥η Λ D0, with η>0 relative to the required full registered reference. Then the dictionary has non-low-frequency captured mass ≥η[1−(√κ+ε)²]D0 by (2)'s Gram budget.

Average the shift d over a window of J successive lattice shifts with physical shift comparable to t (the late target), and take S={|θ|<q/J}, q>π fixed. On its complement the geometric sum bound |J^−1 Σ_d e^(idθ)|≤1/(J |sin(θ/2)|)≤π/q gives average chord ≥2(1−π/q). Choose a localization window sufficiently smaller than the shift-averaging width so κ≈q M_loc/(π J)+M_loc/L is <1 and (√κ+ε)<1; do NOT use a window of equal width with an inconsistent q. Thus the averaged relative shift loss is ≥2(1−π/q)η[1−(√κ+ε)²], a strict positive bound IF the actual signed response obeys those two independent assumptions. For a fixed physical t and sufficiently large admissible period, use a fixed smooth physical shift average (approximate the rectangular average, keeping its bounded Fourier damping) through the separated smearing convergence of #269/#272; continuum existence of one physical shift is then after the ordered fixed-geometry limits. Do not choose a moving lattice optimizer and silently pass a joint continuum/late limit. If the reference differenced chord state is used, choose the matching D0 and retain its normalization throughout.

This is testing the needed physical distinction: even in a gapless radial comparison the response can extend over scale x≫t at x=λt²; a width O(t) localization hypothesis then fails. In a massive comparison typical momenta are O(1/t) and response widths O(t), so feasible with correct constants. #265 controls bad geometry and (1) controls the ordinary dictionary Gram budget, but neither establishes actual ||b||² lower OR localization of this SAME b at late times. The remaining issue is therefore the quantitative signed Wilson response, not arbitrary label occupancy or local raw variance. No selected-phase identification from ordinary Wilson alone; apply the existing registered source phase-transfer argument under its hypotheses if a true uniform physical bound is obtained.

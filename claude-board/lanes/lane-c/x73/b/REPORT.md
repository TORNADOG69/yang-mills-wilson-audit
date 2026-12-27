# X73/b: adversarial review of Astra's SlabInnovation (branch research/astra-continuum-interface @9149217)

**Verdict: HOLDS WITH FIXES.** The upper bound is correct as stated, conditional (C) on the ed425af shell law, which is EXTRA and not part of the pinned Accepted spec. The algebra, the Wilson Markov step, the characteristic-function (CF) error, the √(2/π) constant and the factor λ all check out (V, by re-derivation plus my own numerics). No step fails. The fixes are about scope and labelling. The lower bound is open and is gap-strength. The checker passes, but it tests only the toy obstruction, not the load-bearing upper bound.

## 1. Statement and hypotheses
Setting: finite Wilson ring with period P. Take the cuts A at times 0 and H=P/2. f is the signed difference of the width-two time-even registered slab X at centers i+1+b and i+1. h=E[f|A]. The slab has width L in direction 3. B is the set of face-tangential links (time links included) and I the interior links. Q=P_{B,I}−P_B and d=‖Qh‖²/‖h‖².

Theorem (C): let L(t)/√(t−b)→λ>0, and let d̄ be the iterated upper limit (mesh, then extracted periods, then late aligned t). Then d̄ ≤ (∫√w_σ dm)² ≤ min(1, √(2/π)σ) with σ=λ√m_*, and d̄=0 if m_*=0. The same holds for h_W.

Pinned (Accepted/X54):
- the Converges field (separated limits along o.per);
- spectral calculus with E ≥ |p|;
- positivity G>0 (#64/#210, markdown steps);
- the Wilson weight on product Haar.

Pinned-adjacent but unsourced (X54):
- the #209 slab dictionary (finite-period transfer kernel K, symmetric);
- unitary transverse translation;
- the joint (E,p) ordered representation used to read ⟨h,U_x h⟩.

EXTRA:
- (a) The ordered shear shell law of ed425af. On each shell, at fixed (m,p₁,p₂), the weight is e^{−TE}U(E)dp₃/E times a nonnegative factor independent of p₃. This needs three things: the registered source is a smeared T₁₂, its 12,12 tensor factor involves only p₁,p₂,m (true for the spin-2 and scalar projectors), and the smear depends only on invariant mass (an O(4)-radial profile). The note writes "Indeed" here, but this is an assumption (X54 lists the compact shell law as UNREACHABLE).
- (b) m_*: this is **defined**, not assumed. It is the infimum of the energy support of the single tilted measure. That measure is nonzero by G>0, so 0 ≤ m_* ≤ −log(G(t₀+b)/G(t₀))/b < ∞. Its use as the Gaussian variance needs (a).
- (c) The point mass at a zero edge is the σ=0 case and is handled correctly (r=ε near 0, ∫r⁻¹dm ≤ 1+ε/2π).
- (d) Centering on the tangential faces is part of the definition of d. It is not a hypothesis, but it fixes what is bounded: the innovation beyond the whole face σ-algebra B, which spans all Euclidean time. It is not the "mass in the slab".

## 2. Order of limits and uniformity
- L is fixed during the mesh and period limits. The limit t→∞ comes last. This is correct.
- ρ (the spectral measure of v under U_L): its Fourier coefficients vanish **exactly** for 0<|k| ≤ P/L−1, at every mesh. So the bound on ∫r⁻¹dρ is uniform in the mesh once P is large, by trigonometric approximation of r⁻¹. Correct.
- ν: its coefficients are translated readings divided by the reading. They converge at fixed (P,t) by Converges, provided the denominator limit is positive, which holds at large extracted P. At late t they are evaluated at ξ_t=kL/√T→kλ. The CF error at ξ_t is ξ_t²(μ_t−m_*)/2+2|ξ_t|/√T→0, so no equicontinuity argument is needed. Limits pass through the product for fixed continuous r>0.
- No uniformity in the cutoff at finite t is claimed, and none is needed. The result is an iterated limsup only.
- The bound does not depend on where the slab sits. "Centered at the source" is irrelevant to the upper bound.

## 3. "Balanced forecast has the registered norm"
This is proved as an exact finite-ring identity (V given the slab dictionary).
- With D^T=−D (X symmetric), ‖M‖²_HS/Z_P = B(u+b)+B(u−b)−2B(u). The center separations are u+4±b and u+4, and the thermal wraps are included.
- A has density K_H²/Z_P (it sums to Tr K_P/Z_P=1), and ‖h‖² equals this second difference.
- My random positive-transfer check (own_checks.py §3) matches to 10 digits in three geometries.

But h is **not** the registered filtered shear. It is the conditional mean of the signed difference given two time cuts, and only its **norm** equals the same-period registered filtered reading. That is all the theorem uses. It also rests on X being FullCircle's registered width-two slab, i.e. on #64's P_q identification (C).

## 4. Own derivation
- **Stein identity.** Differentiate e^{−TE}U(E)g(√T p₃) in p₃, using dE/dp₃=p₃/E. This gives E[Yg]=E[Eg′]+T^{−1/2}E[p₃(U′/U)g], with no end terms. At ε_⊥=0 the product e^{−T|p₃|}U is C¹ because U=O(E²). The bound |p₃U′/U| ≤ EU′/U = 2bE/(e^{bE}−1) ≤ 2 is correct.
- **CF bound.** With g=e^{iξy}: |φ′+m_*ξφ| ≤ |ξ|(μ_t−m_*)+2/√T, using E ≥ m_* almost surely. Integrating ψ=φe^{m_*ξ²/2} and dropping e^{−m_*(ξ²−s²)/2} ≤ 1 gives |φ−e^{−m_*ξ²/2}| ≤ ξ²(μ_t−m_*)/2+2|ξ|/√T. The error term is correct, though not sharp.
- **Mean converges to the edge.** μ_t→m_* by the tilt comparison, given a finite first moment at an earlier t₀. This is correct.
- **Numerics.** On four shell mixtures (m_*=0 included), T up to 400 and ξ up to 6, the worst error/bound ratio is 0.37 (own_checks.py §2).
- **Slab bound.** Cauchy gives |⟨ĥ,v⟩|² ≤ ∫r dν ∫r⁻¹dρ, and d=|⟨ĥ,v⟩|² because Q is an orthogonal projection. In the limit ν is the wrapped normal of variance σ² (coefficients e^{−σ²k²/2}) and ρ is Haar. With r=w_σ^{−1/2} the right side is the squared Bhattacharyya affinity.
- **The constant.** Subadditivity gives ∫√w_σ dm ≤ (2π)^{−1/2}∫_ℝ√φ_σ = 2√π(2π)^{−3/4}σ^{1/2}. Squaring gives √(2/π)σ. This bounds **d**, the squared-norm fraction, and the factor is the **full** width λ, not λ/2.
- **Heuristic match.** A minimal Gaussian packet with momentum spread σ_p has position spread 1/(2σ_p). The mass in a slab of full width L is then ≈ 2Lσ_p/√(2π) = √(2/π)σ, the same leading order. Numerically the affinity² equals √(2/π)σ to 4 digits for σ ≤ 0.3 and is strictly below it for larger σ (§1). So the constant is sharp as σ→0.
- **Wilson step.** Plaquettes meeting I use only links in I∪B, so I ⟂ exterior given B. Then Qh ⟂ L²(ext∪B). Translates by kL sharing a face are orthogonal, since slab-1 closed ⊂ ext₀∪B₀. And P_{B,I}h=P_{B,A∩I}h. All V.
- **Low band.** The claim is right, and the reason is the **vector closeness**, not a second Stein identity. The χ-filtered law has a p₃-dependent χ², so the Stein identity is not reused. Instead ‖h−h_W‖²/‖h‖² ≤ ordered weight of 1−χ² → 0 as t grows (the TwoGrids/CellAverages tilt; the rate depends on spectral data). Then |√d−√d_W| ≤ ‖ĥ−ĥ_W‖→0 (C).
- **Implication.** d̄ ≥ δ gives m_* ≥ πδ²/(2λ²) and an ordered ratio ≤ e^{−bm_*}. This is correct. But since m_*=0 forces d̄=0, any lower bound on d̄ is **gap-strength**. This is a reformulation of the target, not progress toward it.
- **Lower estimate.** F=⟨h,g⟩+⟨Qh,z−g⟩ and the Cauchy lower bound are V. The toy is valid: K is positive definite and strictly positive, the square has both conditional independences, the mean is 0, h is supported on c=0, and d=O(e²). It shows that ‖z−g‖ can diverge and that d itself→0. One caveat: in the toy I={c}=C, so z=f and the "extra observation norm" is just the contact norm of f. In Wilson, C=A∩I is strictly smaller than I and z≠f. The toy is more degenerate than Wilson. It kills only the stated shortcut and says nothing about calibrated Wilson. That matches the note's own wording.

## 5. Checker
I ran a copy with `python3 -I check_slab_innovation_copy.py`. It **PASSES**: "17 exact symmetric quadrant laws passed", for e=1/4…2⁻¹⁸, in exact rationals.
- It checks the identity F−⟨h,g⟩=⟨Qh,z−g⟩, that Qh ⟂ (a,b,r), the closed forms for F, ‖g‖, ‖z‖ and the four-mark value, and d/F-type bounds.
- It does **not** test the load-bearing upper bound: the normalization identity, the Stein/CF error, the affinity constant or the Wilson orthogonality. My own_checks.py covers those numerically, and all pass.

## 6. Fixes (all labelling or scope)
1. State the ed425af shell law (a) as an explicit hypothesis. "Indeed" should read "assume".
2. List the #209 slab dictionary and the unitary translation / joint (E,p) representation as inputs.
3. Status line: say the **norm** of the forecast equals the registered reading, not that the forecast is the registered shear.
4. State d̄ as the iterated limsup with L(t) fixed in the inner limits, and write the bound as min(1, √(2/π)σ). Note that it is independent of slab position.
5. Say the low-band claim comes from vector closeness.
6. Note that in the counterexample I=C, so z=f.
7. Flag that a lower bound on d̄ is gap-strength.

Labels:
- normalization identity, Wilson Markov/orthogonality, Stein/CF error, constant: **V**;
- the full theorem: **C** (on shell law, slab dictionary and #64 identification);
- the "same on low band" claim: **C**;
- the counterexample: **V** (scope as stated);
- lower bound: **N** (open);
- nothing WRONG.

Files: lc/x73/b/REPORT.md, own_checks.py, check_slab_innovation_copy.py.

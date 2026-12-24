# X16: does a gap in the registered shear's channel give the full neutral gap? (Lane C, Dec 23)

Follow-up to X15's flag. The registered source is the zero-momentum clover T₁₂ (X15). Its spectral measure ν lives in the spatial T₂ channel.
The board's "selected gap" (Arrow 7) is the bottom of supp ν. Question: selected gap > 0 ⇒ full neutral gap > 0? Infinite volume, continuum
(ordered) limit, one phase; main's phase-averaging issue (7′) is separate and not addressed here. Labels: V; C; N; GUESS.
Adversarial review applied (§5 lists the fixes). "Gap" here means the neutral (zero-flux) gap; flux, torelon and topological sectors are invisible
to T₁₂ and are not covered. X16 lives in infinite volume, while #210's ordered limit is mesh then period, so the converse attaches to an object
that rests on Arrow 8 (C).

## 0. Result
- (V) Forward: supp ν ⊂ spectrum of H on the neutral subspace, so selected gap ≥ full gap. In infinite volume ν is the p = 0 Källén–Lehmann
  density (or lim_L ν_L); a weak limit can only shrink the support, so this survives.
- Converse, by contrapositive: if the full neutral spectrum reaches 0, show supp ν reaches 0. It follows from three inputs.
  - (CR-T + W) The continuum limit of T₁₂^lat/Z_T, at zero spatial momentum, is the off-diagonal component of the theory's stress tensor
    (C: multiplicative renormalization as in X15, but needed in infinite volume, a separate input from X15's small box; plus the lattice
    translation Ward identity fixing Z_T; plus Lorentz restoration). Improvement terms ∂_ρ∂_σY_{1ρ2σ} include ∂₀²Y₁₀₂₀, which survives at p = 0;
    but in the UV there is no gauge-invariant dimension-2 Y, and in the IR other conformal families are orthogonal to T, so ρ ≥ ρ_T (C).
  - (IR) A gapless relativistic theory has a scale-invariant (conformal) infrared limit with a nontrivial stress tensor, or massless particles
    (C/GUESS: standard expectation, not a theorem in 4D).
  - (U) In a unitary 4D CFT, C_T > 0 unless the theory is trivial (V given Wightman axioms and T generating translations: if ⟨TT⟩ = 0 then T(f)Ω = 0, so T = 0 by Reeh–Schlieder, so
    P_μ = ∫T₀μ = 0 and the theory is trivial). For free massless particles C_T > 0 directly (V).
- Given these, in momentum space at p = (E, 0) the spin-2 projector built from π_μν = η_μνp² − p_μp_ν has π_ij = E²δ_ij, π₀μ = 0, so Π₁₂,₁₂ = ½ ≠ 0
  and ρ(E) = c·C_T·E⁴. Hence the zero-momentum correlator is ∫ρe^{−Et}dE = 24c·C_T/t⁵ (V given (IR)), a power law and not a contact term. So ν
  charges every neighbourhood of 0 and the selected gap is 0. Free-scalar check: pairs (k, −k) with amplitude ∝ k₁k₂/|k| also give E⁴.
- So: selected gap > 0 ⇒ full gap > 0, conditional on (CR-T + W) and (IR). Neither is the gap. (IR) is the weakest link, but it is an
  infrared STRUCTURE statement about gapless theories, not a quantitative estimate.
- R10 check (V as logic; the real point is that the lattice translation Ward identity normalizes against TOTAL momentum, so the full T₁₂^lat
  sees every sector): in SU(2) ⊗ U(1)-Coulomb, a registered shear built from SU(2) links is NOT the full stress tensor (the photon part is
  missing). (CR-T + W) fails there, and indeed selected gap > 0 with full gap = 0. So the argument correctly uses that, in pure SU(2), the
  plaquette T₁₂ is the WHOLE stress tensor. For 4D U(1) the shear is its full T and couples to photon pairs: selected gap = 0, consistent.
- Verdict: X15's flag is reduced to (IR) (C/GUESS). The selected and full gaps agree only in being positive, not in value: in gapped pure SU(2)
  the selected gap is about min(m(2⁺⁺), 2m(0⁺⁺)) ≈ 1.4 m(0⁺⁺). So the converse gives no quantitative lower bound on the full gap in physical units.
  If Arrow 7's converse is used, the board should record (IR) and Lorentz restoration as standing assumptions. Not huge.

## 1. Forward (V)
- ν is the spectral measure of H on the cyclic vector (T₁₂ − ⟨T₁₂⟩)Ω, which lies in the neutral (zero-flux, vacuum-orthogonal) subspace. Its
  support lies in the spectrum there.

## 2. Why the stress tensor couples to everything gapless (C)
- Massless particles: one-particle matrix elements of T_μν are fixed by normalization, ⟨p|T_μν|p⟩ = 2p_μp_ν. Crossing gives a nonzero pair amplitude
  ⟨p₁p₂|T₁₂|0⟩ near threshold (needs LSZ and analyticity, C). Pairs (k, −k) with k₁k₂ ≠ 0 then fill the T₂ channel down to energy 0.
- No particles (IR CFT): ⟨T T⟩ = C_T·I(x)/x⁸; C_T > 0 by (U). The zero-momentum transform gives ∝ C_T t⁻⁵.
- Both routes need the IR theory's stress tensor to be the limit of the UV one. That is automatic: T_μν is defined by translations, the same
  along the whole flow (C). The p = 0 component is not improvement-independent in general, but no gauge-invariant dimension-2 Y exists in
  the UV and the T family is orthogonal to the others in the IR (C).

## 3. What a lattice-rigorous version would need
- A lattice Ward identity strong enough to identify T₁₂^lat/Z_T with the generator of a continuum symmetry in the limit (C: Giusti–Pepe-type
  shifted boundary conditions do this numerically and perturbatively).
- A proof of (IR) for gapless limits, which is open in general (scale vs conformal invariance in 4D is proved only under extra assumptions).

## 4. For the board
- Selected (shear) gap ≥ full gap (V). Converse holds for pure SU(2) given (CR-T + W) and (IR) (gapless ⇒ nontrivial scale-invariant IR or massless
  particles), because the plaquette T₁₂ is the WHOLE stress tensor and C_T > 0 for any nontrivial IR. Fails, correctly, for the R10 product (SU(2)-only
  shear misses the photon stress tensor). Main's (7′) remains separate.

## 5. Review fixes (applied)
- Infinite-volume ν defined as the p = 0 Källén–Lehmann density; forward direction survives weak limits.
- CFT computation redone in momentum space (Π₁₂,₁₂ = ½, ρ ∝ C_T E⁴, correlator ∝ C_T t⁻⁵); not a contact term.
- Improvement independence at p = 0 was false as stated (∂₀²Y₁₀₂₀); conclusion kept via no dimension-2 Y in the UV and orthogonality in the IR.
- (CR-T) in infinite volume is a separate input from X15's small box; Lorentz restoration listed as an input; Arrow 8 dependence stated.
- "Selected gap is the full gap" withdrawn: equal in positivity only; selected ≈ 1.4 m(0⁺⁺) in gapped SU(2).
- Unitarity-bound line dropped.

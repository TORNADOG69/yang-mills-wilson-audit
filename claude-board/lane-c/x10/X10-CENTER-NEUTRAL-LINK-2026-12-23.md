# X10: the weakest statement tying the center sector to the neutral (e = 0) sector (R10 follow-up) (Lane C, Dec 23)

Coordinator queue item after X9. R10 (M59, V) says that center-twist data plus RP, locality and gauge invariance cannot give e = 0
clustering (SU(2) ⊗ U(1)-Coulomb product). PROOF-SKELETON now asks for a statement linking the center sector to e = 0 that holds for
SU(2) and fails for that product, and asks whether it is weaker than the gap or only restates it.
Labels: V; C; N; GUESS.

## 0. Result

- Candidate (SL, sector link), on spatial boxes of side L with any cutoff a ≤ a₀(L):
      Δ₀(L) ≥ c·√(ΔF_flux(L)/L) for all L,  ΔF_flux(L) := E_{e,0}(L) − E_{0,0}(L) for a unit electric flux e,
  with c > 0 independent of a and L, for a NAMED unit flux e (in the twisted box, a single-quantum sector e ∈ {(1,0,0), (0,1,1)}; for
  e = (1,1,1) ΔF is tunnelling-small, M64). Its asymptotic form:
      (SL∞) liminf_L Δ₀(L) ≥ c √σ_flux,  σ_flux := liminf_L ΔF_flux(L)/L.
- Status against the controls:
  - SL fails for the SU(2) ⊗ U(1)-Coulomb product: ΔF of the product is exactly SU(2)'s (the U(1) factor cancels in E_e − E_0), but
    Δ₀(L) ≤ min(2π/L, U(1) flux energies, Δ₀^{SU(2)}) → 0. V at a fixed strong-coupling lattice point; C in SL's continuum form, where it needs
    SU(2) confinement along the trajectory.
  - (V as logic) SL∞ holds trivially wherever σ_flux = 0 (deconfined 4D Z2; 4D U(1)). At finite L, 4D U(1) is NOT trivial: both sides scale
    as 1/L, so it needs c·e_R ≲ 2√2π.
  - (N/C) Expected true for SU(2):
    - at large L, m₀₊₊ ≈ 3.7√σ (c ≤ 3.7; β 2.3 data give c ≲ 3.5 at L√σ ≈ 2.2);
    - in the twisted small box, e = 0 A1 E·P ≈ 4.9–8.6 against single-quantum flux 4.2/P, so c ≲ 2.4–4;
    - in the untwisted small box, the e-sectors split only by tunnelling, O(e^{−c′/g}) (Lüscher–Münster, van Baal; C, recalled; the board's BO
      agrees), so SL holds there with a huge margin.
    - The open regime is intermediate L, where ΔF switches on.
- Relation to the gap (V as implications; C where noted):
  - SL∞ + confinement (σ_flux > 0) ⇒ gap ≥ c√σ.
  - Gap + confinement ⇒ SL∞ with c = m/√σ (needs Δ₀(L) → m, extra C input).
  - By X8, confinement in this sense ⇔ center disorder at exactly matching rates.
  - So for SU(2), IF σ > 0 (itself open; C), SL∞ ⇔ gap. SL at all L, cutoff-uniform, is stronger than SL∞: it also needs uniform positive
    gaps at every finite L (CT/BO plus the crossover). It is weaker than the gap only formally (it does not assert confinement).
    In substance it restates "confined ⇒ gapped" with a constant, i.e. M58's (TY-gap) in its corrected form: a link from flux energies to
    neutral energies, not from twist data alone.
- Obstruction inside pure SU(2) (C/GUESS): the real split is WINDING versus NON-WINDING flux. The center flip acts on a network as
  (−1)^{(half-integer crossings of the cut)}, so contractible loops of any spin, fundamental included, are center-blind, and integer-spin
  flux is center-NEUTRAL even when it winds. On the lattice every gauge-invariant state is a
  combination of closed spin networks (Peter–Weyl, V), but networks with only integer spins carry no center charge when opened, and their
  strings can break (adjoint screening). So center data bounds only winding half-integer content, and rigorously not even that. A proof of SL must
  also bound closed integer-spin flux energies (gluelump/adjoint-string data), which no center-sensitive input sees.
  - This is an internal version of R10's mechanism. The product's extra photon is replaced by SU(2)'s own center-blind integer-spin sector.
  - Caveat on counterexamples: the fundamental–adjoint (Bhanot–Creutz) first-order line ends at a critical endpoint where, by analogy with
    SU(3) (Heller 1995; C, recalled, check SU(2)), the 0++ mass vanishes while the theory is reflection positive and confining. That would
    break any lattice-GENERIC version of the missing lemma. So a proof must use the continuum trajectory, not just lattice structure.
- Verdict: no statement weaker than the gap was found that does the job. SL∞ is the cleanest precise link: it fails for the product, is
  expected for SU(2), and ≡ gap given confinement. Any proof needs control of the center-blind integer-spin flux sector. Not huge.

## 1. Details

### 1.1 Why SL fails for the product (V)
- In SU(2) ⊗ U(1)_Villain, the SU(2) center acts only on SU(2) links, so Z_e/Z₀ and E_{e,0} are those of the SU(2) factor, and ΔF_flux(L)/L → σ_SU(2)
  if the factor confines.
- The e = 0 sector contains the U(1) photon with E = 2π/L (lattice dispersion aside), so Δ₀(L) ≤ 2π/L → 0. Then SL fails for large L.

### 1.2 SL∞ and the gap (V)
- If σ_flux > 0: SL∞ gives liminf Δ₀ ≥ c√σ_flux > 0, a gap uniform in L for large L (given SL at a cutoff-uniform constant).
- Conversely, if Δ₀(L) → m > 0 and ΔF_flux(L)/L → σ > 0, then SL∞ holds with c = m/√σ.
- With X8 (center disorder ⇔ σ_flux > 0, via 1 − Z_k/Z = 2Σ_{e·k odd}Z_e/Σ_eZ_e), "center disorder + SL∞" ⇔ "confinement + gap".

### 1.3 The integer-spin sector (C/GUESS)
- Spin-network basis (V, Peter–Weyl): gauge-invariant L²(SU(2)^links) is spanned by networks with edge spins j_ℓ ∈ ½N and intertwiners at
  vertices.
- The center element −1 acts on an open line of spin j by (−1)^{2j}. So an electric-flux sector is fixed by the parity of half-integer
  winding, and integer-spin closed networks lie in e = 0 together with closed half-integer loops.
- The Hamiltonian's magnetic term changes spins by ±½ on plaquettes, so eigenstates mix both kinds. But a lower bound on Δ₀ from flux
  energies needs a bound on how much weight a low neutral state can put on integer-spin networks of large size at low energy. That is
  adjoint-string/screening physics (Casimir scaling then breaking; C, numerical literature), not center physics.
- Missing lemma, restated relative to the vacuum (GUESS shape; the absolute version is ill-posed, because at weak coupling Ω itself has most
  of its weight on networks of length ~ volume/a³): for neutral states ψ = AΩ, with A built from closed loops of PHYSICAL length ℓ (any spins,
  winding or not), ⟨ψ|(H − E₀)|ψ⟩/⟨ψ|ψ⟩ ≥ min(σ_* ℓ, m_*) − C/ℓ with σ_*, m_* > 0 in physical units. Center data gives nothing for
  non-winding loops.

## 2. For the board
- SL∞ is the candidate link: it fails for the R10 product and is ≡ gap given confinement, so it restates rather than weakens.
- Any proof must control the center-blind integer-spin flux energies (an internal R10 mechanism). Recorded as a named missing lemma
  (closed-flux cost for all spins).
- Next for Lane C: the d = 3 testbed (M61), resumed.

## Adversarial review (Dec 23)
Referee: nothing refutes the verdict. Fixed: Δ₀ bound for the product (U(1) flux states also count; V only at a fixed lattice point); the
untwisted small-box flux splitting is tunnelling-small, not g²/P; SL names its flux sector (e = (1,1,1) is tunnelling-small in the twisted
box); twisted A1 numbers 4.9–8.6; logic labels (SL∞ ⇔ gap only if σ > 0; finite-L SL needs CT/BO plus the crossover); the split is winding vs
non-winding; the missing lemma restated relative to the vacuum; the Bhanot–Creutz endpoint caveat; finite-L U(1) is not trivial.

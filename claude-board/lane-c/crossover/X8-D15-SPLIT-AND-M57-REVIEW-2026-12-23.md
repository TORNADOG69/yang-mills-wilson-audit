# X8: X6 against D15; the small-field/vortex split D15 leaves; review of main's M57 center-disorder input (Lane C, Dec 23)

Coordinator queue items 1–3 (relay 14:46 UTC). Naming: the coordinator called items 2 and 3 "X7" and "X8", but X7 is already Lane C's
Dot-neighbourhood check. So all three are filed here as X8 parts 1–3.
Labels: V; C; N; GUESS.

## 0. Result

- Part 1 (X6 vs D15). X6's random-piercing model f(l) = (1 − e^{−σl²})/2 brackets the data.
  - D15's projected-loop fraction is above f(l): a fit for l√σ < 1.2 gives −ln(1 − 2p) ≈ 1.22σl² + 0.12·l√σ (referee), i.e. area-dominated
    with a coefficient ≈ 1.2–1.35σ plus a small perimeter piece (the ratio rises to 1.7–2.2 at l√σ 0.27–0.18).
  - D11's coarse negative-plaquette fraction is at or below f(l) (equal at l√σ 0.37, below beyond; scheme-dependent).
  - Crossing of 0.3: model 0.96, D15 0.85, D11 about 1.3.
  - The differences are mostly definitional (§1). X6's main claim (A) does not depend on the numbers and stands.
- Part 2 (the split D15 leaves, l√σ ≲ 0.35). The split is consistent, but it is a reformulation, not a lemma. Clean obstruction (C/GUESS:
  it uses center dominance, which is numerical):
  - At that scale the vortex marginal is locally dilute (p ≲ 0.09). In nearest-neighbour 4D Z2 that density is only possible in the
    DECONFINED phase (V by duality, §2.3); ν is not nearest-neighbour, so this is a comparison, not a proof.
  - All of its confining content therefore sits in an entropy-over-energy lower bound for LARGE (thick) vortex sheets: inequality (D) in §2.
  - (D) is an area law for center-projected loops at all scales (if the defect sheets are the projected P-vortices). It is false for pure Z2 at that density and has no U(1) analogue.
    It is the IR problem in Z2 language.
  - By X6 (A) (C) it cannot come from a convergent LOW-ACTIVITY sheet expansion at l√σ ≈ 0.35. (A strong-coupling expansion of a dense
    disordered Z2 field would converge and give an area law, but that is not the regime at l√σ ≈ 0.35.) What the split adds is a clean nonabelian mechanism (thick
    vortices get cheap because g(R) grows), but no provable step.
- Part 3 (M57 review). M57's input (center disorder: exponential decay of the 't Hooft twist free energy) is EQUIVALENT to confinement in
  the electric-flux sense, at exactly matching rates. That follows from the exact Fourier duality Z_e = 2⁻³Σ_k(−1)^{e·k}Z_k (#318, C4; V),
  with the twists conjugate to e being those in the (0, i) planes.
  - It is a different statement from the gap. Through TY it gives the area law only, and main's R10 (M59, V) proves that twist free energies
    with RP, locality and gauge invariance cannot imply the e = 0 gap (SU(2) ⊗ U(1)-Coulomb product). The gap still needs M58's (TY-gap), or
    an input tying the center sector to the neutral sector.
  - It is also NECESSARY on the registered-shear route: C4's flux part of q needs exactly this decay.
  - The steps provable without assuming confinement: TY's inequality at each finite box (C), the duality (V), fixed-box computations (N),
    and the conditional implication of §3.4. The uniform-in-L decay is the IR problem itself.
  - One precision on M57 §4: in 4D U(1)'s Coulomb phase a phase twist α costs about α²/(2e_R²)·L₃L₄/(L₁L₂): a nonzero constant on an
    isotropic box, a power law only on anisotropic boxes (C/GUESS: classical scaling, IR-free charge). Pure U(1) has integer fluxes, so
    "twist" here means a general phase twist.
- Not huge.

## Part 1. X6 (B) against D15 and D11 (N, `x8 inline arithmetic`)

| l√σ | D15 projected p | model f = (1−e^{−σl²})/2 | −ln(1−2p) / σl² | D11 negative-plaquette fraction |
|---|---|---|---|---|
| 0.37 | 0.092/0.106 | 0.064 | 1.6 | 0.06 |
| 0.47 | 0.132 | 0.099 | 1.4 | — |
| 0.55 | 0.19 | 0.131 | 1.6 | — |
| 0.74 | 0.252/0.282 | 0.211 | 1.4 | 0.10–0.18 |
| 0.80 | 0.285 | 0.236 | 1.3 | — |
| 0.93 | 0.33–0.36 | 0.291 | 1.3 | — |
| 1.07–1.11 | 0.38–0.42 | 0.33–0.35 | 1.35 | 0.26 |
| 1.48 | 0.46–0.48 | 0.444 | 1.3 | 0.29–0.37 |

(The table omits D15's l√σ = 0.18 and 0.27 points, p = 0.035 and 0.058, where the ratio is 2.2 and 1.7. Near p ≈ 0.5 the ratio is
ill-conditioned: an error of 0.01 in p moves it by about 0.2. Recomputed ranges: 1.49/1.74 at 0.37, 1.28/1.52 at 0.74, 1.25/1.47 at 0.93,
1.15–1.47 at 1.48.)

Differences by origin:
- Definition (projected loop vs negative plaquette):
  - D15's p is (1 − ⟨Z(l×l)⟩)/2 for center-PROJECTED l×l loops after maximal center gauge. It counts Z2 linking with P-vortices exactly
    (mod 2), in a gauge-fixed projection.
  - D11's fraction is the sign of a gauge-invariant blocked plaquette (scheme-dependent: w = 0.25 vs 0.5). A thick vortex that pierces a
    coarse plaquette only partly need not make ½tr V_p < 0. So D11 < D15 is plausible from definitions (GUESS). f is a model, so its middle
    position is an empirical observation.
- Shape: a least-squares fit for l√σ < 1.2 gives −ln(1 − 2p) ≈ 1.22σl² + 0.12·l√σ: area-dominated with a small perimeter piece. A projected
  coefficient above σ is unusual for maximal center gauge in the literature (recalled, C). It may come from L = 12, from using loop ratios
  rather than Creutz ratios, or from Gribov copies.
- Model assumption (genuine): the random-piercing model assumes independent piercings. Vortex sheets are closed, so piercings are
  correlated. D15's independent-vortex fit ρ ≈ 0.6–0.8σ (vs the model's ρ = σ/2) absorbs that.
- Net: the 0.3 crossing moves from 0.96 (model) to 0.85 (D15) mainly by projection and scale-setting. X6 (A), the impossibility of a
  jointly convergent dilute-vortex expansion, needs no number and stands. D15's falsification of the "dilute at l√σ ~ 1" object agrees
  with X6.

## Part 2. The small-field/large-field split at l√σ ≲ 0.35

### 2.1 The object
- At scale l₀ with l₀√σ ≈ 0.35: coarse plaquette ≈ 0.6 (D11), projected vortex fraction p ≈ 0.09 (D15), g(l₀)² ≈ 1.7–1.9 (D15's estimate).
- Split each configuration into a small-field region (Bałaban-type, |1 − z_pV_p| ≤ ε with z_p the center sign) and large-field defects
  (vortex sheets, thick, carrying the center flux).
- The split is the natural one (M50/X5 form): the small-field part is treated conditionally, with the defects as holes.

### 2.2 What it would need, exactly (V as logic, given X2/X5)
Three hypotheses:
- (S) Conditional small-field mixing uniform over hole (defect) data: X5's (SCM-sf), at coupling g(l₀)² ≈ 1.8. OPEN, outside every
  proved regime.
- (P) Pull-back across the defects: X5's Griffiths assembly. GUESS.
- (D) Disorder of the defect marginal ν (the law of the vortex sheets at scale l₀ after integrating the small-field part). For every planar
  loop C of area A (in l₀ units),
      E_ν[(−1)^{link(Σ, C)}] ≤ C₀ e^{−σ′A},  σ′ > 0, uniformly in volume,
  together with exponential clustering of ν for local defect observables.

The first part of (D) is the area law for center-projected loops. The second is e = 0 clustering of the defect sector.

### 2.3 Testing (D) against the controls
- Pure 4D Z2 at the same local frustration density. By duality u(β) = tanh β + (1 − u(β*))/sinh 2β, so at the self-dual point
  β_c ≈ 0.4407 the two branches satisfy u_conf + u_deconf = √2. The frustrated fraction (1 − u)/2 then averages 0.146 over the two
  branches, the confined branch lies above it, and with u increasing in β a density p = 0.09 is possible only in the deconfined phase (V,
  for nearest-neighbour Z2). There sheets are small, closed and dilute, and (D) FAILS (perimeter law; X6 (A)).
  So (D) is not implied by local density.
- 4D U(1). There is no Z2 center sheet. The analogue (monopole loops) is dilute at large β and gives no area law. (D)'s analogue FAILS.
  Correct control.
- SU(2). (D) holds numerically (D15: area law of projected loops, collapsing in physical units). The mechanism distinguishing SU(2) from
  pure Z2 is that a thick vortex of size R costs about (action)/g(R)², which DEcreases as g(R) grows (asymptotic freedom / dimensional
  transmutation). So large sheets are entropically favoured at scales R ~ 1/√σ. That is genuinely nonabelian (Z2 has no running; U(1) is
  IR free).
- X6 finding: (D) cannot come from a convergent expansion of ν at scale l₀ (that would give perimeter law). So (D) is an IR property of ν,
  produced over the scales l₀ → ∞. It is (H) in Z2 language.

### 2.4 Verdict on Part 2
- Clean obstruction (C/GUESS, via center dominance): the split at l√σ ≲ 0.35 is well posed, and its nonabelian input is located precisely (running coupling
  making thick vortices cheap). But every confining statement it needs, (D), is an all-scales property of the defect marginal, equivalent
  (by TY plus the duality of Part 3) to confinement.
- Also, (S) at g² ≈ 1.8 is open. No step is provable without assuming confinement or the window.

## Part 3. Adversarial review of M57 §4 (center-vortex disorder as the nonabelian input)

### 3.1 Equivalence with confinement (V given the cited identities)
- Exact (V, #318 C4 / Lane B F1): Z_e = 2⁻³Σ_k(−1)^{e·k}Z_k over spatial 't Hooft twists k ∈ Z2³, on the periodic box.
  - Exactly, 1 − Z_k/Z = 2Σ_{e·k odd}Z_e/Σ_eZ_e, so −ln(1 − Z_k/Z) = min_{e·k=1}F_e + O(ln 4) (V). The rates match exactly.
  - The twists k conjugate to electric flux e are those in the (0, i) planes; their decay is in L_t·L_i, which is TY's L_μL_ν, matching
    F_e ≈ σL_iL_t (leading order only, C, for L_t and L_i both large). Purely spatial (magnetic) twists enter only through rotation symmetry on
    an isotropic box.
- So center disorder in M57's sense = confinement in the electric-flux sense. It is neither weaker nor stronger.

### 3.2 Not the gap
- Confinement and the gap are logically independent in general (C): the Higgs phase has a gap and no confinement; main's R10 example
  (SU(2) ⊗ U(1) photon) has confinement and no gap, and R10 (M59, V) proves the insufficiency outright.
- TY gives only the area law (M58), and M58's (TY-gap) is missing.

### 3.3 Is it avoidable? On our routes, no.
- C4 (#318 §3g, corrected per Dot): the flux part of the registered filtered shear ratio is negligible only if the twisted free energies
  decay in P√σ (threshold P√σ ≳ 2.5–3.7). So the registered-shear route NEEDS M57's input, in addition to the e = 0 gap.

### 3.4 What can be proved without assuming confinement
- (V/C) TY's finite-box inequality ⟨W(C)⟩ ≤ 2[½(1 − Z⁻/Z)]^{A/(L_μL_ν)}, the duality, and fixed-box computations of Z_k/Z₀ (N, #318 ladder).
- (V as logic) A conditional implication: (S) + (P) + (D) ⇒ e = 0 clustering at scale l₀ ⇒ (X2 Theorem X2, with its hypotheses) a fine gap.
  It is conditional on confinement-type input (D) plus clustering of ν, so it restates rather than reduces.
- Nothing proves uniform-in-L decay of 1 − Z⁻/Z. A finite-box criterion (Kanazawa-type) exists only for spin systems (M58). Its gauge
  analogue (TY-gap) is the open item.

### 3.5 Corrections to M57 §4
- "for U(1) the analogous twist free energy decays only like a power": in 4D U(1)'s Coulomb phase a phase twist α costs about
  α²/(2e_R²)·L₃L₄/(L₁L₂): constant on an isotropic box, a power only on anisotropic boxes (C/GUESS). In 3D U(1) it decays exponentially (Polyakov; Göpfert–Mack). The conclusion (U(1) is not center-disordered) is unchanged.
- "thick vortices made cheap by the running coupling": agreed as the mechanism (Part 2.3), but a mechanism, not a bound. No inequality on
  the board turns it into (D).

## Verdict for the board
Items 1–3 close as follows. X6 is consistent with D15 up to definitions. The l√σ ≲ 0.35 split is a precise reformulation, with
nonabelian input located but not proved. M57's input is exactly confinement (electric-flux sense), necessary on the #210 route (C4) and
insufficient for the gap without (TY-gap). No new provable step. Not huge.

## Adversarial review (Dec 23)
Referee: nothing refutes the three conclusions. Fixed: Part 1 shape (area-dominated, coefficient ≈ 1.2–1.35σ plus a perimeter piece; the
small-l points and the ill-conditioning noted); only D11 < D15 is definitional; the Z2 comparison now uses the exact self-dual relation
(average frustrated fraction 0.146 at β_c); (D) ⇔ confinement needs center dominance (C/GUESS); "no convergent expansion" restricted to
low-activity sheet expansions; the duality rates are exact, with the conjugate twists in the (0, i) planes; R10 (M59) cited as the right
confinement-without-gap example; the U(1) twist cost is constant only on isotropic boxes; an unsupported "difficulty" clause removed.

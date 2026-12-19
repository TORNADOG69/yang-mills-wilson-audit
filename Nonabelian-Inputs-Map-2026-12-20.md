# NA track: which nonabelian inputs could feed a lower bound on F(H)/B(H) (gap of ν)

Date 2026-12-19/20. Labels: **PROVED-lit** (theorem in refereed or standard literature), **PROVED-here** (short argument
given here), **CONTESTED**, **OPEN**, **CONJECTURED** (physics consensus / numerics), **UNREFEREED** (preprint not checked).
[v] = statement checked against the paper this session; [m] = citation or content from memory, re-check before quoting.
Frame (from Abelian-Gapless-Obstruction): free Maxwell / compact U(1) at large β meets every structural input of the shear
chain and is gapless. So an input counts only if it **fails for U(1)** in the regime that matters (β → ∞ along the mesh
sequence). Prop EQ: target ⇔ ν has a gap uniformly in the ordered limits ⇔ (Lemma MP) F(H)/B(H) ≥ c.

## 0. The common landing lemma (what any candidate has to deliver)
**Lemma L0 (PROVED-here, modulo the lift lemma used in Thm SC).** Infinite period: B(t) = ∫ e^{−tE} dν(E). If ν ⊂ [m, ∞)
then B(H−b)/B(H) ≥ e^{mb}, so F(H)/B(H) = 2(B(H−b)/B(H) − 1) ≥ 2(e^{mb} − 1). Conversely exponential clustering
|B(t)| ≤ C e^{−mt} of the source two-point function (infinite volume, Euclidean time) forces supp ν ⊂ [m, ∞) (Laplace
transform: ∫e^{−tE}dν ≤ Ce^{−mt} for all t ⇒ ν([0, m−ε)) = 0). At finite isotropic period P = L the thermal / wrap-around
corrections must be controlled volume-uniformly, as the lift lemma of Thm SC does (L³ cancels between signal and error).
So every candidate below is judged by whether it can give **exponential clustering of gauge-invariant local observables at
a rate m ≥ c·a(β) in lattice units** (a(β) = lattice spacing in physical units, a(β) ~ (6π²β/11)^{51/121} e^{−6π²β/11}
for SU(2) by two-loop asymptotic freedom), uniformly in volume. A rate fixed in lattice units at one β is a lattice gap, not
the target.

## 1. Center symmetry, 't Hooft flux, vortex free energy
**Exact statements.**
- Tomboulis–Yaffe inequality [v via Kanazawa]: E. T. Tomboulis, L. G. Yaffe, "Finite temperature SU(2) lattice gauge
  theory", Commun. Math. Phys. 100 (1985) 313. On the periodic torus, for a rectangle C in the (μ,ν) plane,
  ⟨W(C)⟩ ≤ 2[½(1 − Z⁻/Z)]^{A_C/(L_μL_ν)}, Z⁻ = partition function with a center (−1) twist on a vortex sheet V winding the
  two other directions. SU(N) version: T. Kanazawa, "Generalizing the Tomboulis–Yaffe inequality to SU(N) lattice gauge
  theories and general classical spin systems", arXiv:0808.3442 (2008). **PROVED-lit.**
- Mack–Petkova [m]: G. Mack, V. B. Petkova, "Comparison of lattice gauge theories with gauge groups Z2 and SU(2)",
  Ann. Phys. 123 (1979) 442; and "Z2 monopoles in the standard SU(2) lattice gauge theory model", Ann. Phys. 125 (1980)
  117. Write U = σ·V (σ ∈ Z2 center, V ∈ SO(3) lift); conditional on V the σ's form a Z2 gauge theory with V-dependent
  couplings; sufficient condition: if thin Z2 vortex free energy decays fast enough, Wilson loops obey area law. **PROVED-lit**
  (the implication); the hypothesis is **OPEN** at weak coupling.
- Yaffe [m]: L. G. Yaffe, "Confinement in SU(N) lattice gauge theories", Phys. Rev. D 21 (1980) 1574 (Z_N vortex criterion).
- Borgs–Seiler [m]: C. Borgs, E. Seiler, "Lattice Yang–Mills theory at nonzero temperature and the confinement problem",
  Commun. Math. Phys. 91 (1983) 329. Rigorous high-temperature (small fixed N_t, large β) center-symmetry breaking
  (Polyakov loop ≠ 0) and the center-symmetry/Polyakov-loop formulation of confinement. **PROVED-lit** [m].
- Numerics: T. G. Kovács, E. T. Tomboulis, "Vortices and confinement at weak coupling", Phys. Rev. D 57 (1998) 4054,
  hep-lat/9711009; "Computation of the vortex free energy in SU(2) gauge theory", Phys. Rev. Lett. 85 (2000) 704,
  hep-lat/0002004 [v titles]. F_v(L) decays ~ exp(−σL²) up to β ≈ 2.6. **CONJECTURED** (numerical evidence only).
- All-β claim: E. T. Tomboulis, "Confinement for all values of the coupling in four-dimensional SU(2) gauge theory",
  arXiv:0707.2179 (2007). **CONTESTED**: K. R. Ito, E. Seiler, "On the recent paper on quark confinement by Tomboulis",
  arXiv:0711.4930 [v]: the key step, existence of t* with α(t*) = α⁺(t*) (equivalently A(α) > A⁺(α)), is not proved for
  large β; reply arXiv:0712.2620; Ito–Seiler, "Further discussion of Tomboulis' approach to the confinement problem",
  arXiv:0803.3019 [v]: continuation t: 0 → 1 not justified, parameter r < 1 changes the flow at large β, and **the argument
  as written would apply equally to U(1), where deconfinement is known**. Not accepted as a proof.
- Chatterjee [v]: S. Chatterjee, "A probabilistic mechanism for quark confinement", Commun. Math. Phys. (2021),
  arXiv:2006.16229. G closed connected ⊂ U(n), d ≥ 2. Thm 2.4: exponential decay of correlations **under arbitrary boundary
  conditions** (Def 2.3) ⇒ unbroken center symmetry ⇒ area law for representations nontrivial on the center. Direction is
  gap ⇒ area law, not the converse.
**Fails for U(1)?** Yes, in the right way: in the 4D Coulomb phase a π-twist spreads into a uniform flux costing
β(π/L²)²L⁴/2 = O(1), so 1 − Z⁻/Z stays bounded away from 0 but F_v does not decay; Tomboulis–Yaffe gives no area law.
(PROVED-here as a classical-action estimate; the free-energy statement for Villain U(1) is STANDARD [m], Fröhlich–Spencer.)
**What it would give.** Area law = gap in the **e ≠ 0 electric-flux sectors** of the torus transfer matrix (energy ~ σL per
unit flux). The shear source is center-blind, e = 0. **No theorem goes from area law (or vortex disorder) to a gap in the
e = 0 sector.** Known implications run the other way (Chatterjee 2.4). No counterexample (area law + gapless e = 0 sector)
is known to me in a pure RP lattice gauge theory either; it is simply OPEN.
**Sub-lemma needed (OPEN):** "V1: if the twisted/untwisted ratio satisfies 1 − Z⁻/Z ≥ 1 − e^{−σL²} uniformly, then every
center-blind local observable clusters at rate ≥ c√σ." Plausible physics (flux-tube / closed-string picture of glueballs,
Isgur–Paton), no mathematical mechanism known.

## 2. Why U(1) is gapless and what replaces it
**Exact statements.**
- A. H. Guth, "Existence proof of a nonconfining phase in four-dimensional U(1) lattice gauge theory", Phys. Rev. D 21
  (1980) 2291 [m]; J. Fröhlich, T. Spencer, "Massless phases and symmetry restoration in abelian gauge theories and spin
  systems", Commun. Math. Phys. 83 (1982) 411 [m]. 4D compact U(1) (Villain; Wilson by comparison) at large β: perimeter
  law and massless photon (power-law gauge-invariant correlations). Mechanism: spin waves + monopole **loops** that are
  dilute (energy ∝ β·length) and only renormalize the charge. **PROVED-lit.**
- Contrast in 3D: M. Göpfert, G. Mack, "Proof of confinement of static quarks in 3-dimensional U(1) lattice gauge theory
  for all values of the coupling constant", Commun. Math. Phys. 82 (1982) 545 [m page] — Villain, monopole **points** form a
  Debye plasma. Wilson-action extension claimed by T. S. Tomar, arXiv:2611.38488 / Zenodo (2026) **UNREFEREED**; that
  preprint says the 3D mass gap for the Wilson action has no published proof. S. Chatterjee, "A short proof of
  confinement in three-dimensional lattice gauge theories with a central U(1)", arXiv:2602.00436 (2026) [v abstract]:
  covers G ⊇ full circle of scalars (U(n)), not SU(N), confinement only.
- Elitzur: S. Elitzur, Phys. Rev. D 12 (1975) 3978; rigorous form G. F. De Angelis, D. de Falco, F. Guerra, Phys. Rev. D
  17 (1978) 1624 [m]. Local gauge symmetry never breaks, for every compact group, U(1) included. **PROVED-lit**, no gap content.
- Dobrushin–Shlosman, "Absence of breakdown of continuous symmetry in two-dimensional models of statistical physics",
  Commun. Math. Phys. 42 (1975) 31 [m]. 2D only, and no-SSB ≠ gap: 2D XY has no SSB yet is gapless (Fröhlich–Spencer,
  Commun. Math. Phys. 81 (1981) 527, Kosterlitz–Thouless) [m].
- Modern reading (physics, not lattice-rigorous): the photon is the Goldstone mode of a spontaneously broken continuous
  U(1) electric 1-form symmetry (Gaiotto–Kapustin–Seiberg–Willett, "Generalized global symmetries", arXiv:1412.5148;
  Lake arXiv:1802.07747; Hofman–Iqbal arXiv:1802.09512) [m]. SU(2) has only a Z2 1-form (center) symmetry, so no
  Goldstone is forced.
**Fails for U(1)?** The 1-form statement does (Z2 vs U(1)). But "no continuous symmetry ⇒ gap" is **false** in general:
3D Z2 lattice gauge theory at its critical β is RP, has no continuous symmetry, and is gapless (dual to critical 3D Ising)
[STANDARD, Wegner duality]. So absence of a Goldstone can only remove one gapless mechanism; it cannot by itself bound
F(H)/B(H). **Sub-lemma needed (OPEN, and false without extra input):** "no continuous (higher-form) symmetry + no bulk
transition on (0,∞) ⇒ clustering". The no-transition part for 4D SU(2) is itself **CONJECTURED** (Creutz 1980 numerics).
Use: diagnostic only. It names what the proof must break: the IR-free fixed point (free Maxwell) is excluded only by
**asymptotic freedom** (coupling grows at large scale for SU(2), shrinks for U(1)), i.e. scale-dependent information,
consistent with §4 of the obstruction note.

## 3. Correlation inequalities
- Ginibre/GKS: J. Ginibre, "General formulation of Griffiths' inequalities", Commun. Math. Phys. 16 (1970) 310 [m]. Hold for
  compact **abelian** groups (Z2, U(1)) with positive-definite (Fourier-positive) interactions; give monotonicity in β,
  Wilson loops ≥ 0, comparison between models. For SU(2) no general GKS is available; E. Seiler, "Gauge Theories as a Problem
  of Constructive Quantum Field Theory and Statistical Mechanics", Lecture Notes in Physics 159, Springer (1982) [m]
  treats correlation inequalities in the abelian setting and uses cluster/polymer methods for nonabelian groups.
- Simon–Lieb: B. Simon, Commun. Math. Phys. 77 (1980) 111; E. H. Lieb, Commun. Math. Phys. 77 (1980) 127 [m]. Finite-box
  criterion for exponential decay, built on GKS; abelian/ferromagnetic only. No SU(2) gauge analogue known to me.
- Infrared bounds / Gaussian domination (Fröhlich–Simon–Spencer 1976) [m]: upper bounds of the form ĝ(p) ≲ 1/(βp²),
  compatible with a gapless theory; available for abelian quadratic actions.
- Mack–Petkova / Tomboulis–Yaffe reductions (§1) are the one SU(2)-specific use of Z2 inequalities, through the center.
**Fails for U(1)?** No: every inequality listed holds for U(1) (or for its Z2 subgroup). By the obstruction theorem none of
them, alone or combined with the structural inputs, can bound F(H)/B(H) below. Their only use is as transport devices once
a nonabelian input (§1 vortex decay, §4 curvature/AF) supplies the small parameter. **Sub-lemma (OPEN):** an SU(2)
correlation inequality that is false for U(1) (e.g. a Ginibre-type inequality that uses the S³ geometry). None known.

## 4. Rigorous gaps for nonabelian (or relevant) lattice theories beyond the textbook strong-coupling regime
- **Bakry–Émery / Ricci curvature** [v]: H. Shen, R. Zhu, X. Zhu, "A stochastic analysis approach to lattice Yang–Mills
  at strong coupling", Commun. Math. Phys. (2023), arXiv:2204.12737. SU(N): |β| < 1/(16(d−1)) (= 1/48 for d = 4 in their convention, β < 1/12 in this repo's SU(2) convention per Follow-up 12, uniform in
  N); SO(N) similar. Log-Sobolev + Poincaré for the Langevin dynamics, unique infinite-volume limit, **exponential decay of
  correlations for a large class of local observables (mass gap)**. Mechanism: Ric(SU(N)) is a positive constant; Hessian
  of the action ≲ 8(d−1)N|β|; curvature minus Hessian > 0. Follow-up with Higgs: arXiv:2401.13299. **PROVED-lit.**
  **Fails for U(1): yes, at every β** (Ric(S¹) = 0, the criterion gives nothing). This is the cleanest known input that is
  genuinely nonabelian. Limitation: curvature is O(1) while the Hessian grows ∝ β, so it is strong coupling only.
- Finite groups at weak coupling [v]: A. Adhikari, S. Cao, "Correlation decay for finite lattice gauge theories at weak
  coupling", Ann. Probab. 53 (2025), arXiv:2202.10375. 4D, finite G (possibly nonabelian), β ≥ (114 + 4log|G|)/Δ_G,
  Δ_G = min_{g≠1} Re(χ(1) − χ(g)); covariance of Wilson-loop functions ≤ C^{|B1|+|B2|} e^{−(β/2)Δ_G(L−1)}. Swapping
  argument, no cluster expansion. Related: S. Chatterjee, "Wilson loops in Ising lattice gauge theory", Commun. Math.
  Phys. (2020), arXiv:1811.09770; S. Cao, "Wilson loop expectations in lattice gauge theories with finite gauge groups",
  arXiv:2001.05627; M. P. Forsström, J. Lenells, F. Viklund, "Wilson loops in finite abelian lattice gauge theories",
  arXiv:2001.07453; M. P. Forsström, "Decay of correlations in finite abelian lattice gauge theories", arXiv:2104.03752.
  **PROVED-lit.** Mechanism: every defect costs ≥ βΔ_G (frozen phase; rate grows with β). **Δ_G = 0 for SU(2) and for U(1)**,
  so it does not separate them and cannot extend. Finite subgroups of SU(2) (e.g. binary icosahedral) freeze at large β
  (Petcher–Weingarten 1980 numerics [m]), an artefact of discreteness.
- Large N, strong coupling: S. Chatterjee, "Rigorous solution of strongly coupled SO(N) lattice gauge theory in the large
  N limit", arXiv:1502.07719; Chatterjee–Jafarov arXiv:1604.04777; J. Basu, S. Ganguly, "SO(N) lattice gauge theory,
  planar and beyond", arXiv:1608.04379; S. Cao, R. Nissim, S. Sheffield, "Expanded regimes of area law for lattice
  Yang–Mills theories", arXiv:2505.16585 [v]: U(N), area law for β ≤ β_0(d) uniformly in N (master loop equation
  contraction); no mass gap claimed. Contains U(1) at N = 1, so the mechanism is not nonabelian; strong coupling only.
- 2D: exact solvability (independent plaquettes); gap for every compact group **including U(1)** — does not separate.
- 3D Z2 via Wegner duality ↔ 3D Ising: gap off β_c (PROVED-lit via Ising results), gapless at β_c. Abelian, discrete.
- Weak-coupling continuum control: T. Bałaban, "Renormalization group approach to lattice gauge field theories I, II",
  Commun. Math. Phys. 109 (1987) 249; 116 (1988) 1; and later papers [m]: UV stability in finite volume. J. Magnen,
  V. Rivasseau, R. Sénéor, "Construction of YM4 with an infrared cutoff", Commun. Math. Phys. 155 (1993) 325 [m].
  M. Lüscher, "Some analytic results concerning the mass spectrum of Yang–Mills gauge theories on a torus", Nucl. Phys.
  B219 (1983) 233 [m]: small-volume spectrum E_1 ∝ g(L)^{2/3}/L from the quartic [A,A]² zero-mode potential. **PROVED-lit**
  (small volume, perturbative/Born–Oppenheimer). **Fails for U(1): yes** (abelian zero modes are free; photon gives
  L·E_1 = 2π fixed, while for SU(2) L·E_1 ∝ g(L)^{2/3} grows as L grows by asymptotic freedom).
- Other recent items: P. A. Faria da Veiga, M. O'Carroll, arXiv:2509.03513 [v abstract]: Haar density in gluon coordinates
  gives a positive local "mass term" ∝ g²C_2 (absent for U(1)); mass gap stated only as an expectation. Gauge-variant;
  in lattice perturbation theory the measure term is cancelled in the gluon self-energy by gauge invariance
  (Kawai–Nakayama–Seo, Nucl. Phys. B189 (1981) 40 [m]). arXiv:2606.19362 (claims a 4D SU(N) construction with mass gap)
  **UNREFEREED, not read**: treat as an input to check, not a result.

## 5. Candidate map: sub-lemma feeding F(H)/B(H), ranked by plausibility as a real route
| rank | input (fails for U(1)?) | sub-lemma that would feed L0 | status |
|---|---|---|---|
| 1 | Asymptotic freedom + curvature end-game (yes: U(1) IR free, Ric = 0) | **RG-BE**: along the mesh sequence there is a block scale ℓ_k ≈ fixed physical length at which the effective gauge-invariant block measure (Bałaban-type or Polchinski-flow, cf. Bauerschmidt–Bodineau multiscale Bakry–Émery [m]) satisfies a Bakry–Émery bound with K ≥ κ > 0 uniformly in mesh and volume; then Shen–Zhu–Zhu-type clustering in units of ℓ_k gives m ≥ c/ℓ_k physical, and L0 gives F(H)/B(H) ≥ 2(e^{mb} − 1) | end-game PROVED-lit (β < 1/48); RG part OPEN (this is the Millennium problem in a specific form) |
| 2 | Small-to-large volume bootstrap (yes: L·E_1 = 2π for U(1)) | **FV**: in the e = 0, zero-momentum, spin-2 sector, L·E_1(L) is eventually increasing and ≥ cL; small-L input Lüscher 1983; needs a rigorous finite-size recursion (no known mechanism controls the crossover L ~ Λ⁻¹) | small L PROVED-lit [m]; crossover OPEN |
| 3 | Center-vortex disorder (yes: F_v = O(1) for U(1)) | **V1** (§1): vortex free energy decay ⇒ clustering of center-blind observables at rate ≳ √σ; plus all-β vortex decay itself | Tomboulis–Yaffe PROVED-lit; vortex decay all β CONTESTED/OPEN; V1 OPEN, no known mechanism |
| 4 | Fixed-β finite-box mixing criterion (Dobrushin–Shlosman complete analyticity / Martinelli–Olivieri), computer-assisted at β ≈ 2 (neutral: criterion is group-agnostic; outcome would differ) | **FB**: a rigorous finite-box check implies lattice clustering at that β | would give a **lattice** gap at one β only; not the ordered-limit target; OPEN for gauge theories (gauge fixing in boundary conditions) |
| 5 | Haar "mass term" (yes) | measure term ⇒ clustering | gauge-variant; perturbatively cancelled; no route known |
| 6 | Correlation inequalities, Elitzur, no-SSB, finite groups, 2D, large-N strong coupling (no: all hold for U(1) or for both) | none possible alone (obstruction theorem) | — |

## 6. Candid conclusions
1. The only rigorously proved inputs that are false for U(1) and give clustering are **Ric(SU(2)) > 0** (Bakry–Émery, strong
   coupling β < 1/48 in 4D) and the **small-volume nonabelian zero-mode spectrum** (Lüscher). Both are local in scale; the
   missing piece in both is the same: carrying information across scales via asymptotic freedom. A proof of the shear target
   that avoids a multiscale argument is ruled out by the GUESS in obstruction note §4.3 (uniform-in-β local estimates reduce
   to U(1)³ as β → ∞); I found nothing in the literature contradicting that guess.
2. Center/vortex methods are the best-developed nonabelian confinement technology, but even a full proof of vortex
   free-energy decay at all β would give area law (e ≠ 0 sectors), not ν's gap; the area law ⇒ glueball gap link is OPEN.
3. Immediate, concrete use for the repo: **Shen–Zhu–Zhu replaces the cluster-expansion Theorem SC**. SC is proved at
   β ≲ 4e−7; SZZ gives exponential decay for SU(2) at β < 1/48 ≈ 0.0208 (five orders larger), for smooth local observables,
   which includes plaquette polynomials like the shear source. Still to check (OPEN, small): SZZ's constants are uniform on
   the periodic isotropic torus (their finite-volume statement) and the lift lemma closes with their rate. This is still
   strong coupling (gap there known since Osterwalder–Seiler 1978) — a consistency upgrade, not progress on the gap.
4. Claims to treat as unverified inputs: Tomboulis 0707.2179 (contested), arXiv:2606.19362, Tomar 2611.38488.

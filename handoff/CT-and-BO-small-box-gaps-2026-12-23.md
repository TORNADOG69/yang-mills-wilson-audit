# CT: conditional theorem for a cutoff-uniform gap at fixed small P in the 't Hooft-twisted box (main, Dec 23)
Full argument for Lane B's audit. Source: BOARD.md sections M27, M27b. Script: twist_lap.py.

## Main, M27: the ultraviolet side of the fixed-P twisted gap (~07:00 UTC). Complements Lane B's B12 (classical + quadratic).
Folded in first: Lane D's D4′ gives 0⁺⁺ step ratios along the β = 2.3 flow of 1.8–2.0 (smeared) and 1.42 (raw) for ρ₂/ρ₁,
and 1.4 for ρ₃/ρ₂. So SS-M's e = 0 margin is ≈ 0 on the first mid-flow step (N). That is consistent with route W being
closed (M22): the e = 0 version was never safely inside.

(1) What Bałaban's 4D program proves (labels: R = read here; C-rev = known from reviews or recall, not re-read now).
- CMP 109 (1987), "RG approach to lattice gauge field theories I. Generation of effective actions in a small field
  approximation and a coupling constant renormalization in four dimensions" (title R via projecteuclid; content C-rev):
  the small-field effective actions after k block-spin steps, with the coupling renormalized by asymptotic freedom.
- CMP 116 (1988), "... II. Cluster expansions" (title R; content C-rev): polymer and cluster expansions for the effective
  actions in the small-field region.
- CMP 119 (1988) "Convergent renormalization expansions for lattice gauge theories" and CMP 122 (1989) "Large field
  renormalization" I/II (C-rev, recall): the large-field estimates, and the main theorem, ULTRAVIOLET STABILITY: for 4D lattice
  SU(N) on a torus of fixed physical size, with bare coupling following asymptotic freedom, e^{−E₁|Λ|} ≤ Z_a/Z_a^{free} ≤
  e^{E₂|Λ|} uniformly in a (|Λ| the physical volume in fixed units).
- Earlier machinery (C-rev, recall): CMP 95, 96 (1984) propagators and RG transformations; CMP 98, 99 (1985) averaging
  operations, regular configurations, gauge fixing, background-field propagators; CMP 102 (1985) the 3D UV-stability analogue.
- Related (C-rev): Magnen–Rivasseau–Sénéor, CMP 155 (1993), "Construction of YM₄ with an infrared cutoff": finite-volume
  Schwinger functions in a continuum regularization at small coupling, with a non-gauge-invariant IR regulator.
- Our own pieces (V in our PRs, at huge β only): one RG step with large fields (#124, #126), the small-field
  Helffer–Sjöstrand covariance decay (#118), multi-body decoupling (#119–#122), analytic gluing (#123), and the floor and
  one-step constants (#151, β ≥ 10^{44.6}); also #59–#61 (free-field RG step) and #24/#26 (Bałaban P4c/P4d coercivity).

(2) What is missing between UV stability and a fixed-P transfer gap (V as an analysis of what each piece controls):
- M1 OBSERVABLES: UV stability bounds the partition function only. A gap needs truncated correlations of local e = 0
  observables, i.e. sources in the RG (as MRS do in their scheme, not in Bałaban's lattice one).
- M2 TWISTED BOUNDARY CONDITIONS: Bałaban works on the untwisted torus. The 't Hooft twist is a change of transition functions;
  locally nothing changes, but the background-field step and the gauge fixing near the twisted flat connection must be redone.
- M3 LONG EUCLIDEAN TIME at fixed spatial size: this is the real issue. Bounds e^{±E|Λ|} are extensive in T, and a gap
  E₁ − E₀ is an O(1) correction to log Z(T)/T, invisible at that precision. What is needed is: (a) RG run only from a up to
  scale ~ P/K, with bounds LOCAL and uniform in T (the polymer constants per block, not per box); and then (b) a separate
  ONE-DIMENSIONAL analysis in time of the resulting effective theory on a K³ × (T/(P/K)) lattice. Neither is in Bałaban's papers
  as stated (C-rev).
- M4 THE FINAL SCALE: at scale ~P the effective theory must be close to the Gaussian around the twisted flat connection,
  with the zero modes removed. That is the classical/quadratic input (B12).

(3) Conditional theorem CT (statement; the implication is proved below at the level of our #118–#124 bookkeeping).
  Setting: SU(2) Wilson on (aZ/LZ)³ × (aZ/TZ), with La = P and spatial 't Hooft twist m = (1,1,1), the e = 0 sector (fixed magnetic
  flux, center-neutral observables), and bare β following one-loop running at scale a.
  Inputs:
  (I1) [Bałaban-type RG with observables, twisted, local in T] For P ≤ P₀ and a fixed K, integrating out scales a … P/K gives,
       uniformly in a and T, a representation of every e = 0 truncated correlation of local observables at scale ≥ P/K as
       a two-gas expansion on the coarse lattice Λ′ = Z_K³ × Z_{T′}: small-field regions with effective action
       S_eff = S₀ + R, where R is a polymer sum with ‖R‖_{e^{τ|X|}} ≤ ε(g_K), plus large-field polymers with activity
       ≤ e^{−c/g_K²} per block. Here g_K = g(P/K) → 0 as P → 0.
  (I2) [Classical/quadratic, B12] On the small-field domain, in Bałaban's gauge-fixed Lie-algebra coordinates (a product of
       balls, hence convex), S₀ has a unique minimum at the twisted flat connection, and Hess S₀ ≥ κ·(1/g_K²)·(a_K/P)² on the
       gauge-transverse space, with κ > 0 the lowest nonzero twisted covariant-Laplacian eigenvalue in units of (π/P)² (B12).
  Conclusion: for P ≤ P₁(κ, K, τ) there is c = c(κ) > 0 with E₁(P, a) − E₀(P, a) ≥ c/P in the e = 0 sector, uniformly as a → 0.
  Proof of (I1) + (I2) ⇒ conclusion:
  (i) Small-field part. The measure ∝ e^{−S₀−R} on the convex small-field domain is uniformly log-concave once
      ‖Hess R‖ ≤ ½·(lower bound of I2), which holds for ε(g_K) small. Brascamp–Lieb (or Helffer–Sjöstrand, as in #118
      Theorem HS) gives Cov(F, G) ≤ ⟨∇F, (Hess)^{−1}∇G⟩. Hess is range-1 in the time direction on Λ′ with a uniform lower bound λ
      and an upper bound Λ_max. Combes–Thomas (as in #117 RW1 and #118) gives |(Hess)^{−1}(t, t′)| ≤ C e^{−m|t−t′|} with m ≥ c₁√(λ/Λ_max)
      in Λ′ units, i.e. m_phys ≥ c₂√κ/P after rescaling by a_K = P/K.
  (ii) Large-field part. Each large-field block costs e^{−c/g_K²} against an entropy e^{O(K³)} per time slab, so for P ≤ P₁ the
      two-gas Kotecký–Preiss criterion (as in #124, with molecules as in #126/#145) holds in this effectively 1D geometry. Its
      polymer decay rate is τ, and τ → ∞ as g_K → 0.
  (iii) Gluing (#119–#122 two- and k-body mixed differences, #123 analytic cutoff) then gives |⟨F₀; G_t⟩| ≤ C_F C_G e^{−min(m, τ/2)|t|},
      uniformly in a and T.
  (iv) RP (the Wilson action with twist is reflection positive in time; C, Osterwalder–Seiler) gives ⟨θF; F_t⟩ =
      Σ_n |⟨n|F|0⟩|² e^{−(E_n − E₀)t}, and slice functions are dense in the e = 0 Hilbert space of the slice. So E₁ − E₀ ≥ min(m, τ/2)
      ≥ c/P. ∎ (Label: V as an implication, modulo the same cluster-expansion bookkeeping as #118–#124, which is V there at
      huge β; here the small parameter is g_K, small because P is small.)

(4) Attack on CT.
- Hidden gap? (I1) involves only scales below P/K, all at weak coupling g ≤ g(P) (asymptotic freedom), with no IR content.
  (I2) is classical. The IR in CT is a finite-cross-section 1D chain whose decay comes from the Hessian floor, i.e. the
  absence of zero modes, a mass of order 1/P from the box. So no input contains the gap (V as logic). CT is a
  small-volume statement, and it says nothing about P ≳ 1/Λ.
- U(1) in the same box: (I2) FAILS for U(1). The constant modes are moduli (A ↦ A + const) even with magnetic flux, so the
  Hessian has zero modes and CT does not apply. It wrongly covers nothing. U(1)'s true e = 0 gap ~ 2π/P holds for a
  different reason: its moduli are FREE (exactly decoupled), so the e = 0 moduli wavefunction is constant.
- What the nonabelian input buys: (a) asymptotic freedom, which makes (I1)'s couplings small at all scales below P, so the
  continuum limit at fixed P is perturbatively controlled; and (b) via the twist, isolation of the flat connection
  (no moduli). For untwisted SU(2), the moduli are INTERACTING (the toron valley's induced potential), giving
  E₁ ~ g(P)^{2/3}/P (Lüscher, C): positive at fixed P, but CT's Hessian floor fails and a Born–Oppenheimer analysis on the
  moduli would be needed. So the twist replaces a delicate adiabatic step by a Hessian floor.
- Scope against the spec: CT is a fixed SMALL period, twisted-box statement. The registered ring is untwisted (moduli
  present), and the spec's G needs period-uniformity. So CT is at most the first (mesh) limit, at small P, in a modified
  geometry. Its open inputs are (I1) (a substantial extension of Bałaban: observables, twist, T-locality) and (I2)
  (B12, likely doable). Draft PR? Not yet. The implication is complete at the board's level, but (I1) is a program;
  a PR would state CT with (I1) as a named hypothesis. That is reasonable once B12 has (I2) checked.
Agreement with Lane B: CT's (I2) is exactly B12's quadratic statement in Bałaban's gauge-fixed coordinates; B12 should state κ
and the coordinates so that (I2) can be cited verbatim.


## Main, M27b: the twisted Hessian floor, exactly (V; twist_lap.py, for B12/(I2); ~07:10 UTC)
Background: the twist-eater for m = (1,1,1), with all links 1 except the boundary-crossing links U_i(x_i = L−1) = Ω_i = iσ_i.
Every plaquette is 1 except one per stack, which is −1, and that is the twist. The flat connection is isolated (pairwise
anticommuting holonomies).
The adjoint covariant Laplacian decouples by color component: Ad(iσ_i) fixes the i-th component and flips the other two.
So component a is periodic in direction a and antiperiodic in the other two, with momenta (2π/L)(n_a, n_b + ½, n_c + ½).
Exact spectrum: Σ_i 4 sin²(k_i/2), lowest λ_min = 8 sin²(π/2L) (twelvefold-degenerate overall; numerically fourfold-degenerate
in the lowest 4 found). Checked against sparse diagonalization at L = 4, 6, 8, 12, 16: λ_min·L² = 18.745, 19.292, 19.487,
19.627, 19.676 → 2π² = 19.739. This equals 8 sin²(π/2L)·L² to all printed digits.
Consequence for (I2) (V at the quadratic level): in background-Feynman gauge at a flat background, Hess = (1/g²)(−D²)δ_μν,
so the gauge-transverse Hessian floor is (1/g²)·8 sin²(π/2L)/a² ≥ (1/g²)·18.74/P² for every L ≥ 4. It increases in L, so it is
cutoff-uniform, with κ = 2 in units of (π/P)² in the continuum. The Euclidean-time momenta only add. The interacting
corrections (R in (I1)) must stay below half of this, i.e. ‖Hess R‖ ≤ 9.37/(g²P²), which is what P ≤ P₁ buys.
Untwisted contrast (V): with all links 1, λ_min = 0 with 3 zero modes per color (the constant modes), which is the moduli
that the twist removes.



## Main, M28: long-time locality of (I1) (~07:30 UTC). Labels: V = proof here or in our PRs at the stated constants;


## Main, M28b: status of LEMMA P from accessible sources (~07:50 UTC; C-read = read in an accessible paper, not Bałaban's own)
- Bałaban CMP 95(1) (1984) 17–40, "Propagators and renormalization transformations for lattice gauge theories I"
  (DOI 10.1007/BF01215753): the abstract and text are not accessible from here. Its content stays B-pub.
- Dimock, "Multiscale block averaging for QED in d = 3" (arXiv:1712.10029), which works in Bałaban's framework (C-read):
  the random-walk propagator bounds have exactly LEMMA P's form. Lemma 5 (eq. 95, attributed to Bałaban–O'Carroll–Schor)
  gives |1_Δ S_{k,Ω} 1_Δ′ f| ≤ C L^{−(k−j′)} e^{−γ d_Ω(y,y′)}‖f‖_∞; eqs. (112) and (117) give |S_k(x, x′)| ≤ C d^{−2} e^{−γd} and
  |Γ_{k,Y}| ≤ C e^{−γd} via Bałaban's unit-lattice lemma; and (146)–(147) bound H_{k,Ω}. The constants C and γ "may depend on L",
  with the cube size M large depending on L, and the scale-mismatch factors absorbed into γ (eq. 97). They depend on
  NOTHING ELSE: not on k, the volume, or T. The stated bounds are uniform in k and volume by construction.
- So LEMMA P is standard in form (C-read for abelian d = 3; B-pub for nonabelian d = 4 untwisted). The twist is handled by
  #116 Lemma B (V) plus winding suppression. What remains is a genuine but routine check that the nonabelian background-field
  version (Bałaban CMP 99, 1985, "Propagators for lattice gauge theories in a background field") is quoted correctly. It is a
  reading task with no new mathematics expected.
Net status of CT (summary for the board and Lane B's audit):
  CT = [(I1) = LTL ⇐ LEMMA P (standard, B-pub/C-read) + polymer bookkeeping with L_b large (B-pub, our #118–#126 at huge β)
        + observables as analytic sources (standard)] + [(I2) = Hessian floor (V at the quadratic level, M27b; interacting
        corrections absorbed for P ≤ P₁)] ⇒ cutoff-uniform E₁ − E₀ ≥ c/P in the e = 0 sector of the twisted box, for small P.
  Everything is either proved here, in our PRs, or "as published" Bałaban-type machinery. No step is the gap. The result is a
  small-twisted-box statement, the first (mesh) limit at small P in a modified geometry, so it does NOT touch the spec's
  period-uniform target or the β ≈ 1 wall (R7).



## REPAIR (Dec 23 ~08:00 UTC; Lane B audit B13 §3 (R1)–(R3), checked and CONFIRMED by main)
- (I2′) replaces (I2). For m = (1,1,1) the flat connections are the anticommuting holonomies Ω_i = s_i·iσ_i. Global gauge
  conjugation flips TWO signs at once (conjugation by iσ_2 sends iσ₁ → −iσ₁ and iσ₃ → −iσ₃), so the gauge classes are labelled
  by the product s₁s₂s₃ = ±1. There are EXACTLY TWO classical vacua A₀^±, exchanged by a single center flip Ω_j ↦ −Ω_j (an exact
  symmetry of the twisted theory), with identical Hessian floors (M27b, by symmetry). The small-field domain is the disjoint
  union of two convex neighbourhoods. (Checked here: the invariant s₁s₂s₃ is unchanged by every global conjugation, which
  flips an even number of signs, and is flipped by every single center flip.)
- Step (i): HS (not BL: BL bounds variances only) runs in each convex component, with an analytic cutoff (#118 Lemma W / #123),
  using Cov(F, G) = ⟨∇F, (𝓛 ⊗ 1 + Hess)^{−1}∇G⟩ plus Combes–Thomas on that operator.
- Step (ii): the gas carries phase labels ±. A time interval that switches phase contains a large-field (tunnelling) polymer,
  with activity ≤ e^{−c/g_K²}. The two phases have exactly equal free energies by symmetry, so no Pirogov–Sinai
  truncated-free-energy correction appears.
- Step (iv): restrict to Ω-EVEN slice functions, which are dense in the e = 0 subspace. Local center-neutral observables are Ω-even
  and have ⟨F⟩₊ = ⟨F⟩₋, so phase flips create no long-range term. Conclusion: E₁ − E₀ ≥ c/P WITHIN e = 0, with a unique e = 0
  ground state. The tunnelling partner lies in e = (1,1,1), split by an amount O(e^{−c/g²}). Without the repair, CT would wrongly
  bound that tiny splitting from below by c/P.
- RP is used for the ORIGINAL twisted Wilson action (spatial twist plaquettes, identical on every slice), not for the blocked action.


## Main, M29: CT repair CONFIRMED; interacting step, large fields, observables (~08:05 UTC)
CONFIRMED (main): Lane B's (R1) is correct and necessary. For m = (1,1,1), the vacua are labelled by s₁s₂s₃ = ±1 (global
conjugation flips two signs at once; a single center flip flips one), so there are exactly two isolated vacua with equal
Hessian floors. CT is valid as an implication in the repaired form, restricted to Ω-even (e = 0) functions, with the
tunnelling partner in e = (1,1,1). (R2), HS rather than BL for covariances, and (R3), RP of the original action, are both
accepted. The repair is written into CT-fixed-P-twisted-gap-2026-12-23.md. Lane B's draft PR may proceed on CT as repaired.
Interacting small-field step, assuming LEMMA P (B14) with constants C₀, γ₀ per scale-k block:
- Locality RATE: τ_{k+1} ≥ min(L_b τ_k, γ₀ L_b) − c_KP − O(ε_k), with c_KP the geometric KP constant (≈ 5–7, 4D). The min with
  γ₀L_b RESETS the rate every step, so errors do not accumulate, and no summability over scales is needed for τ (V as
  arithmetic of the recursion). The fixed point is τ* ≥ γ₀L_b − c_KP − sup_k ε_k.
- L_b ≳ 350 is an ARTIFACT of #117's proved m = 0.020. With the true per-block decay of 1.4–1.8 (M28 numerics, #117's true
  1.76), L_b ≥ 5 already gives γ₀L_b > c_KP. The requirement scales as c_KP/γ₀ and is not structural (N for γ₀).
- Locality SIZE: ε_{k+1} ≤ L_b^{−1}ε_k + C g_k² (irrelevant contraction plus new O(g²) terms, with the marginal coupling extracted
  by AF), so sup_k ε_k ≤ C′ sup g_k² ≤ C′ g(P/K)². This is bounded, with no summation (B-pub for the extraction).
- Observables: F_k − F picks up O(g_k²) per scale, and Σ_k g_k² over the ~log(P/a) scales DIVERGES logarithmically. This is the
  composite-operator renormalization: amplitudes C_F grow like (log P/a)^p. It is HARMLESS for the gap, because step (iv)
  uses only the DECAY RATE of ⟨θF; F_t⟩ for each fixed F; amplitudes need not be uniform in a (V as logic). Renormalized
  observables would fix the amplitudes, but CT does not need them.
- Twist: local polymers are twist-blind (#116 Lemma B); winding polymers are suppressed by e^{−τ*K} (V given LEMMA P).
Large fields: the cost and entropy are both per block (#93/#124), so the KP margin is T-uniform. In the twisted box the only
non-local large-field effect is PHASE TUNNELLING between A₀^±, absorbed as phase-flip polymers (repair (R1)). Θ-vacua:
integer-Q tunnelling A₀^± → A₀^± only enters θ-dependence (C).
Running list for (I1) (twisted, with observables, T-local):
  PROVED (V here or in our PRs): twist reduction (#116 Lemma B); exact Hessian floor (M27b); the rate-recursion arithmetic
    and the reset property; the irrelevance of amplitude growth for the gap; the two-vacua structure and the Ω-even restriction;
    one-scale random-walk decay at flat background (#117, huge β constants); HS small-field covariance decay (#118);
    large-field per-block cost (#93/#96/#124, huge β).
  B-PUB (Bałaban as published, not re-read; C-rev): k-uniform propagators (CMP 95/96/99) = LEMMA P (B14, with Dimock's
    C-read analogue); small-field effective actions with coupling renormalization (CMP 109); cluster expansions (CMP 116);
    large-field renormalization and UV stability (CMP 119/122).
  PLAN (not done): observables as analytic sources in the RG (standard, but not written for this setting); the background-
    field step near the two twisted vacua (adapting CMP 99's background propagators to A₀^±); explicit P₁, i.e. how small
    P must be for KP and convexity margins to hold with the B-pub constants.



## Main, M30: adversarial check of B14 (LEMMA P), then the background-field step at the two twisted vacua (~10:45 IST / 05:15 UTC)
(A) B14 check, line by line (V = re-derived here).
- P1: dropping inter-block edges is legitimate (each edge term is ≥ 0). The zero-mean Neumann floor on an M^d cube is
  4 sin²(π/2M) ≥ 4/M² (sin x ≥ 2x/π). The orthogonal split gives A ≥ min(4, a)/M². V.
- P2: the conjugated edge form is |f_x|² + |f_y|² − s e^{δ} f̄_x f_y − s e^{−δ} f̄_y f_x. The sinh part is purely imaginary,
  and the loss is (cosh δ − 1)(|f_x|² + |f_y|²); each site sits in 2d edges, which gives d μ² cosh μ. The block kernel's
  antisymmetric part has purely imaginary form; the symmetric part's Schur bound is right, with |s| ≤ dμ inside a block.
  The max–min gives α = (c − ε)/(1 + c). V.
- P3: Lax–Milgram for the non-symmetric coercive A_φ in the T-energy space, G = e^{−φ}A_φ^{−1}e^{φ}, with φ = μ·dist(·, y)/M
  Lipschitz μ/M. The diamagnetic inequality for a Z₂ (indeed any unitary) connection holds. The image sum is bounded
  because mL = L/M ≥ 1 and the time images have T ≥ M. V.
- P4/P5: the ℓ² weighted bound for K̃ (e^{dμ} from the weight on B′) is V. Coarse Combes–Thomas on the unit block lattice
  does not degrade. In the correction term the M-powers cancel exactly, M^{−d−2}·(M^{d/2+1})², and the block sums converge
  in block units. V.
- P6: V as written for SCALAR −D_U².
- ONE CAVEAT (not a break): B14 proves LEMMA P for the per-color, per-component scalar operator, which is exactly the
  background-Feynman-gauge gauge-field operator AT the flat twisted background, where it decouples by (μ, color) (M27b).
  For Bałaban's actual fluctuation operator near flat backgrounds, F_U(a) = |d_U a|² + |δ_U a|² + α|Q_U a|² with link-averaged
  Q_U and the curvature terms, P1 must be replaced by the 1-form block coercivity. That is our own P4c/P4d
  (Balaban-One-Form-Coercivity-Small-Field-2026-12-12.md and Balaban-Block-Local-Coercivity-2026-12-12.md: proved, with
  inf spec F_U ≥ λ₀ − Cε^{2/3} uniform in the box). P2 then goes through with a changed ε_μ (still nearest-neighbour plus block
  terms). P3's diamagnetic step fails for matrix-valued operators with curvature, but it is not needed: use T_flat
  as the energy space, since Re A_φ ≥ α′T_flat follows from P4d plus P2. So LEMMA P holds for the real operator, with
  constants from P4d. Status: V for the combination at the level of the cited proofs; the explicit α′ is not computed.
  Verdict: B14 CONFIRMED for the scalar model; it transfers to the gauge 1-form operator via our P4c/P4d.
(B) Background-field step near A₀^± (mechanism complete, constants plan-level).
  Given the coarse field V at scale k on a small-field configuration in phase ±, the background field is the minimizer
  A^{(k)}(V) of S over fine fields with Q_U A = V (Bałaban CMP 99/109, B-pub). In the twisted box:
  - Existence and uniqueness: write A = A₀^± + Ā(V) + a, with Ā the linear solution H_k V (LEMMA P bounds H_k).
    The Euler–Lagrange equation is a = −C_k N(A₀^± + Ā + a), with C_k the constrained covariance (LEMMA P, P5) and N the
    nonlinear part of the Yang–Mills equations, quadratic and higher in the fluctuation, of size O(|Ā + a|²) per link in
    the small-field norm. A contraction in the weighted sup norm ‖a‖_μ = sup |a_x| e^{μ d(x, supp)}: ‖C_k N(·)‖ ≤ C₀ε·‖·‖, so it
    contracts for ε small. That gives a unique minimizer, analytic in V, with the locality of H_k (V given LEMMA P and the
    standard nonlinear estimate; the explicit ε threshold is not computed).
  - Phase separation: the contraction ball around A₀^+ and the ball around A₀^− are disjoint, because the vacua differ by a
    center flip that changes a Wilson loop by sign 2, which is O(1), not small. So each small-field V lies in exactly one
    phase (V).
  - Twist: nothing changes locally. The seam is a transition function, and in the seam gauge every local estimate is the
    untwisted one (#116 Lemma B, V).
  - Effective action: S_{k+1}(V) = S(A^{(k)}(V)) + (fluctuation determinant and polymers). Its small-field polymers inherit
    the rate τ of M29 (V given LEMMA P).
(C) Large fields: unchanged from M29. Per-block cost and entropy, KP margin T-uniform, phase tunnelling absorbed as
    phase-flip polymers. Status V-mechanism / B-pub constants.
(D) Twisted, observable-carrying (I1). An observable F supported near time 0 is a source term λF in the action, kept
    analytic in |λ| ≤ λ₀. After each step F_k = F + (polymers touching supp F), with the rate τ and an amplitude growing at
    most by e^{O(g_k²)} per step (V given LEMMA P: the source only adds polymers that must touch supp F). Over k ≤ log_{L_b}(P/a)
    steps the amplitude is ≤ (P/a)^{O(g²)}, i.e. C_F(a). The gap needs only the RATE (M29), so this is enough.
    Status: (I1) = LEMMA P (B14 V + our P4d) + background-field contraction (V mechanism) + Bałaban's polymer bookkeeping
    (B-pub) + sources (V mechanism). Only Bałaban's bookkeeping is not proved here.
(E) Honest look: from fixed small P toward large P (V as logic, with C for the physics).
  - CT's smallness is g(P/K) ≪ 1, which needs P ≪ 1/Λ. Every constant degrades as P grows: KP (e^{−c/g²} against
    entropy), the convexity margin, and the tunnelling activity. Somewhere at P ~ few/Λ the expansion parameter is O(1).
  - At P ≳ 1/Λ the twisted box is in the confined regime. 't Hooft's electric flux energy is σP, the magnetic flux energy
    falls like e^{−σP²}, and the e = 0 gap tends to the 0⁺⁺ mass. None of this is reachable by a weak-coupling expansion
    in the box: it is the β ≈ 1 wall in physical units (R7).
  - So CT covers P ∈ (0, P₁] for a P₁ ≪ 1/Λ. Extending it to all P is exactly the IR problem. What it WOULD give if combined:
    a gap at every fixed P in (0, P₁], uniform in a, which is the first (mesh) limit of #64's order in the twisted geometry,
    for small periods only. The spec's G needs period-uniformity (P → ∞), so CT does not reduce the open part of G.
  - One honest non-circular statement remains in reach: "the e = 0 gap at fixed P is positive and cutoff-uniform for
    every P ≤ P₁", i.e. the continuum limit exists and is gapped in small twisted boxes. That is a recognizable
    small-volume result (in the spirit of Lüscher/van Baal), and the draft PR Lane B is preparing should be scoped to exactly
    that.



## Main, M31: CT chain re-check for hidden large-P input, and the next frontier node (~05:30 UTC)
Re-check (V as audit): every ingredient of CT lives at scales ≤ P. LEMMA P is local at scale k; the background-field
contraction needs only small fields at scale k; KP uses g(μ) for μ ≥ K/P, all perturbatively small for P ≤ P₁; the final 1D
chain is at scale P/K with entropy per slab; RP is for the original action; and the bare coupling β(a) follows the
perturbative running, a setup choice. No step uses confinement, large-P behaviour or an infinite-volume limit in space.
CONFIRMED: no hidden large-P input.
Next frontier node (main takes it; non-circular, on the spec's actual geometry): the UNTWISTED small box, i.e. the
registered periodic ring at small P. There the flat connections form the toron valley (commuting constant holonomies,
moduli space T³/W for SU(2)), and CT's Hessian floor fails on 3 zero modes per Cartan direction. Plan (M32):
  (1) RG down to scale P/K exactly as in CT, but with the background field near the valley. LEMMA P holds on the complement
      of the constant modes (B14 P1 with the zero modes projected out; the block Neumann floor still applies to non-constant
      modes).
  (2) Treat the constant modes as collective coordinates C = (C_i). The effective Hamiltonian on the valley is
      H = (g²/2P)·(−Δ_C) + (1/(g²P))·V_cl(C) + V_1loop(C)/P, where V_cl = −Σ tr[C_i, C_j]² lifts the non-Cartan directions
      (quartic) and V_1loop (Lüscher/van Baal) is the induced potential along the torons.
  (3) Gap: H has a discrete spectrum with E₁ − E₀ ~ g^{2/3}/P (the quartic anharmonic oscillator scaling; Lüscher 1983, C).
      A rigorous lower bound needs a Born–Oppenheimer error bound for the coupling between the valley and the massive
      modes. That coupling is suppressed by the floor 18.74/(g²P²)-type gaps of the non-constant modes (V for the
      decoupled free part).
Falsifiable sub-claim to test first (N): in the untwisted small box, the e = 0 gap times P scales like g(P)^{2/3}, below the
twisted value 2√2π. Lane D's D7 measures both boxes on the same ladder, so the comparison comes free.




## Main, M32 step 1: the valley quantum mechanics in the untwisted small box (~05:40 UTC; valley.py)
- Scaling (V): the constant modes C_i ∈ su(2) (i = 1, 2, 3) carry H = (g²/2P)|p|² + (1/(g²P))V(C), with V = ½Σ_{i<j}|C_i × C_j|² from
  the commutator term of the YM action. Setting C = g^{2/3}x gives H = (g^{2/3}/P)·h, h = ½|p_x|² + V(x). So every valley
  level scales as g(P)^{2/3}/P, which is Lüscher's small-volume scaling (C). In the e = 0 sector it is a factor g^{2/3}
  BELOW the twisted box's 2√2π/P.
- Discreteness (C, Simon 1983, "Some quantum operators with discrete spectra but classically continuous spectra"): V has
  flat valleys (commuting C, the Cartan/toron directions) but h has a purely discrete spectrum, because transverse
  zero-point energy grows along the valley. So the valley QM has a gap e₁ − e₀ > 0 even classically flat. Numerics (N) on
  the standard 3-variable reduction h = −½Δ + ½(x₁²x₂² + x₂²x₃² + x₁²x₃²), grid 40³: levels 1.076, 1.954 (threefold), 2.532,
  so the gap is 0.878 in units g^{2/3}/P. (The full model is 9 variables modulo global SU(2); this reduction is a toy check.)
- Compactness: the valley is periodic in gPC (holonomy angles), so at small g the relevant region x ~ O(1) sits deep inside
  the period. The one-loop potential V_1loop(C)/P is a correction of relative order g^{2/3} in the scaled units
  (C, van Baal; corrected per the M32 step 2 review).
- Open lemma for a rigorous untwisted CT (BO): the coupling between the valley and the non-constant modes is controlled
  by their floor (block Neumann/LEMMA P on the complement of constants, ~ (2π/P)² per mode in the untwisted box), so the
  adiabatic error is O(g^{2/3}·(valley energy)/(massive gap)) = O(g^{4/3}) relative (GUESS-level estimate). Statement BO:
  E₁ − E₀ ≥ (e₁ − e₀ − Cg^{4/3})·g^{2/3}/P in the e = 0 sector of the untwisted box, uniformly in a, for P ≤ P₁. This is the
  natural untwisted analogue of CT, on the spec's actual ring geometry at small period. Its proof needs CT's (I1) on the
  complement of constants, plus a Born–Oppenheimer estimate with a non-convex, flat-valley h. The latter is the new piece,
  and Simon-type arguments are the template.
- Consequence for N1 (M25): BO would give N1 with c(P) = (e₁ − e₀)·g(P)^{2/3}, which tends to 0 as P → 0. That is
  positive at every fixed P but not P-uniform, matching M25's prediction.




## Main, M32 step 2: Born–Oppenheimer bound in the untwisted small box (~05:55 UTC). Units: box size P = 1 (energies × 1/P).
Labels: V = proved here, or elementary from standard lemmas; C = literature; PC = power counting only (not yet a bound).
Setting: the effective theory at scale P/K from CT's (I1), restricted to the complement of constant modes (LEMMA P holds there;
B14 P1 with constants projected out). Variables: constant modes C = (C_i) ∈ su(2)³ and non-constant block modes a.
H = (g²/2)(Π_C² + Π_a²) + g^{−2}[V(C) + ⟨a, M(C)a⟩ + W₃ + W₄], with V(C) = ½Σ_{i<j}|C_i × C_j|², M(C) = −D_C² on non-constant modes,
and W₃, W₄ the cubic and quartic terms with at least one non-constant mode.
(a) Momentum conservation (V): every term LINEAR in non-constant modes with all other fields constant vanishes, because
    ∫_box (constant)·(nonzero-momentum mode) = 0. So the only valley–fast couplings are (i) the C-dependence of the fiberwise
    fast Hamiltonian (two or more fast modes), and (ii) terms with three or more fast modes.
(b) Scaling (PC): put C = g^{2/3}x and a = g·â (fast zero-point size). Slow energies are g^{2/3}·h(x); fast energies are
    ω ≈ 2π|n| = O(1). Fiberwise C-dependence: g^{−2}·C·a·a ~ g^{2/3} and g^{−2}·C²a² ~ g^{4/3}, which BELONG to the fiberwise fast
    Hamiltonian F(C). Couplings that change the fast state: the nonadiabatic g²∂_C acting on the fiber ground state P₀(C) is
    ~g²·g^{−2/3} = g^{4/3}; g^{−2}C·a³ ~ g^{5/3}.
(c) Feshbach–Schur reduction (V as a lemma; C for its standard form, e.g. Combes–Duclos–Seiler, Martinez). Let P(C) project on
    the fiber ground state of F(C) and Q = 1 − P. If QHQ − E ≥ δ on Ran Q for E in the slow window, then E ∈ spec H iff E ∈ spec of
    H_eff(E) = PHP − PHQ(QHQ − E)^{−1}QHP, and |H_eff(E) − PHP| ≤ ‖QHP‖²/δ. With δ ≥ 2π − |C| − O(g^{2/3}) (V for the free part:
    the charged spectrum in a constant abelian background is |2πn ± C| ≥ 2π − |C|) and ‖QHP‖ = O(g^{4/3}) (PC from (b)), the
    correction is O(g^{8/3}), which is g² relative to the slow scale.
(d) The reduced operator (PC + C): PHP = g^{2/3}[h(x) + g^{2/3}v₁(x) + O(g^{4/3})], with v₁ the fiberwise zero-point shift
    Σ½(ω_n(C) − ω_n(0)) after the RG. The UV-divergent parts cancel by gauge invariance (the RG of (I1) supplies the finite
    remainder). This is Lüscher's effective Hamiltonian at this order (C).
(e) Localization (V given an Agmon estimate; C for Simon). The fast gap closes only at the center images of C = 0 (the 8
    torons, where a charged mode becomes the gauge copy of a constant mode). Each image is a copy of the same local problem.
    Between the images, eigenfunctions of h decay like exp(−c|x|^{3/2}) along the valley (the transverse zero-point energy grows
    linearly in |x|, Simon's mechanism; Agmon). At |C| ~ π, i.e. |x| ~ π g^{−2/3}, that is exp(−c′/g). IMS localization into the 8
    neighbourhoods costs O(exp(−c′/g)). The center symmetry permutes them, so the e-sectors split only by O(exp(−c′/g)) (tunnelling),
    and in e = 0 the levels are those of one copy.
RESULT, statement BO (V as an implication, given (I1) on the complement of constants and the PC bounds (b) turned into
operator bounds): in the e = 0 sector of the untwisted box of size P,
    E₁ − E₀ = (g(P)^{2/3}/P)·[(e₁ − e₀) + O(g^{2/3})],
uniformly in a, for P ≤ P₁, where e₁ − e₀ > 0 is the gap of the 9-variable SU(2)-singlet valley QM h (positive by Simon
discreteness plus a unique ground state; the 3-variable toy gives 0.878 without the Jacobian, N).
What is not yet proved: (1) turning the power counting (b) into operator-norm bounds in the RG effective theory; this is
mechanical given (I1)'s polymer form, but not written. (2) The singlet-sector gap e₁ − e₀ of the true 9-variable h, which needs
a numeric value with the Haar–Jacobian (C for positivity; the number should come from the literature or a computation).
(3) Uniform constants down to the valley-end neighbourhoods, which (e) handles up to exp(−c′/g).
Consequence: N1 holds at small P in the spec's untwisted geometry, with c(P) = (e₁ − e₀)·g(P)^{2/3} → 0 as P → 0 (as predicted in
M25). It is still a small-period statement; the period-uniform part is untouched.




## Main, M32 step 2 review (adversarial subagent; C/PC where stated) and the repaired argument (~06:05 UTC)
Verdict: holds with repairs, at the power-counting level, and agrees with Lüscher/van Baal (energies O(g^{2/3})/P, expansion in
g^{2/3}). Not circular in the sense of assuming the gap. Repairs adopted:
- R-a (conditions for (a)): the gauge fixing must be translation-invariant (background Coulomb gauge; NOT a maximal tree or a
  global axial gauge), and the RG at scale P/K must respect the block-lattice translations. Under these, (a) holds: the linear
  term is Σ(const)·a = 0, [C, ∫a] = 0, and Gauss/Coulomb terms pair ρ(k) with ρ(−k), with the k = 0 charge set to zero by the
  constraint.
- R-b (Hamiltonian): replace the Feynman-gauge M(C) by Lüscher's Coulomb-gauge Hamiltonian, with ∂·a = 0, the Gauss law, the
  spin term 2·ad F_ij(C), and the Christ–Lee/Coulomb terms. In temporal gauge without the Gauss law, longitudinal modes have
  zero frequency and there is no fast gap. The Faddeev–Popov operator vanishes exactly at C_k = ±2π (van Baal), the same
  place where charged modes go light, so ghosts add no near-zero modes inside |C| < 2π. Christ–Lee terms give couplings
  g²·Π_C·(fast bilinear) = O(g^{4/3}), the same order as the nonadiabatic term. The O(g^{8/3}) Feshbach correction survives.
- R-c (ORDER of (c) and (e); this was the main gap, a circularity in the PROOF, not in the claim): Feshbach needs δ > 0 on
  Ran Q, but δ → 0 at the center images, and the Agmon decay in (e) was taken from h's eigenfunctions, i.e. from (c)'s output.
  Repaired order:
    1. Pointwise form bound H ≥ (g²/2)(−Δ_C) + g^{−2}V(C) + E_fib(C), valid since F(C) ≥ E_fib(C) fiberwise.
    2. Agmon decay for the TRUE eigenfunctions from this scalar operator. It uses Simon's transverse bound and the one-loop
       barrier: minima at the center images, barrier ≈ 3.21/P (van Baal, C).
    3. IMS cut to |C_abelian| ≤ π, plus a transverse cut where g^{−2}V is large, so that δ ≥ π on each piece.
    4. Feshbach on each piece.
- R-d (constants): ‖∂_C P₀‖² ~ Σ_k |k|^{−2} ~ K is finite only after the RG at fixed K, so the K-dependence is explicit and
  cutoff-uniform because K is fixed.
- R-e (naming): "center images" (C_k → C_k + 2π, the group Z₂³), not "torons". Tunnelling splits e-sectors by ~exp(−12.46/g)
  (van Baal, C). The θ = 0 sector is meant; winding effects are e^{−8π²/g²}.
- R-f (new named hypothesis): (I1)/LEMMA P must hold uniformly over constant backgrounds |c| ≤ π + margin. There the floor
  drops by about 4x, and CT had it only at the two twisted vacua. Call it (I1-u). B14's P6 covers near-flat backgrounds of
  size ε/M per link. A constant background of size π/P is NOT small in that sense, so (I1-u) needs LEMMA P with an explicit
  floor depending on |c|, of the form min over n of |2πn + c|² ≥ (2π − |c|)².
- R-g: e₁ − e₀ should be taken from Lüscher–Münster 1984 (NPB 232), not from the 3-variable toy. The lowest e = 0 excitation
  may be in E⁺ or T₂⁺ rather than A₁⁺. The 9-variable singlet sector on R⁹ needs no Jacobian (the earlier remark is withdrawn).
Status of BO after repairs: a conditional statement, (I1-u) + (power counting → operator bounds) ⇒
E₁ − E₀ = (g^{2/3}/P)[(e₁ − e₀) + O(g^{2/3})] in e = 0, untwisted, P ≤ P₁. Its proof order is now non-circular. Open: (I1-u), the
operator bounds, and the Lüscher–Münster value of e₁ − e₀.
Lane assignment: Lane B → B15 (when free): (I1-u), LEMMA P over constant abelian backgrounds |c| ≤ π + margin, with the floor
min_n|2πn + c|² made explicit. It extends B14 P1/P6.




## Main, M32 step 3: from power counting to operator bounds in the Feshbach step (~06:20 UTC; V as lemmas, given (I1-u))
Work on one IMS piece Ω_j (a neighbourhood of one center image, cut as in R-c), with Coulomb-gauge variables
(C, Π_C; a, Π_a) at scale P/K. The fast space is finite-dimensional per point (K³ blocks), so all operators below are
bounded on fibers.
Lemma F1 (fiber gap). For C ∈ Ω_j, F(C) := g²Π_a²/2 + g^{−2}⟨a, M_Coul(C)a⟩ + (fast cubic and quartic) has its lowest eigenvalue
E_fib(C) simple (the Fock vacuum of the quadratic part), with gap δ(C) ≥ ω_min(C) − O(g) ≥ π − O(g), where
ω_min(C) = min_{n≠0, charge} |2πn ± C|·(1 − O(|C_⊥|)) ≥ π on Ω_j.
Proof: the quadratic part is a harmonic system with frequencies ω_n(C) (Coulomb gauge has no longitudinal zero modes; the
Faddeev–Popov operator is invertible on Ω_j, since it vanishes only at C = ±2π). Its Fock gap is ω_min. The cubic terms g·a³ and
g^{−2}C·a³ are relatively form-bounded by O(g) and O(g^{5/3}) via ⟨a³⟩ ≤ ‖a‖³ and a ~ g. Kato–Rellich on the finite fiber gives
the result. (V given that M_Coul(C) has the stated spectrum, which is the free constant-background computation, plus (I1-u) for
the RG corrections.)
Lemma F2 (coupling bound). With P(C) the fiber ground-state projector, ‖Q H P‖ ≤ C₁·(g²‖∂_C P‖·‖∂_C ψ‖ + g²‖∂_C P‖²) + C₂g^{4/3}
(Christ–Lee), as forms on the slow wavefunctions ψ in the window E ≤ E₀ + O(g^{2/3}).
Proof: QHP = Q[(g²/2)Π_C², P]P + Q(Christ–Lee)P + Q(W₃ with three fast modes)P. The commutator gives −g²(∂_C P)·∂_C −
(g²/2)(Δ_C P). With ‖∂_C P‖ ≤ ‖∂_C F‖/δ ≤ C·K^{1/2} (Hellmann–Feynman-type resolvent bound; the K-dependence comes from
Σ_k|k|^{−2}, R-d) and ‖∂_C ψ‖ ≤ (2E/g²)^{1/2}‖ψ‖ ~ g^{−2/3} in the window, the commutator term is ≤ C K^{1/2} g^{4/3}. The three-fast
term has amplitude ~ g^{5/3}. (V.)
Lemma F3 (Feshbach error). For E in the window, |H_eff(E) − PHP| ≤ ‖QHP‖²/(δ − O(g^{2/3})) ≤ C K g^{8/3}/π. (V, from F1 and F2 and
the Schur complement.)
Lemma F4 (reduced operator). PHP = (g²/2)Π_C² + g^{−2}V(C) + E_fib(C) + (g²/2)|∂_C P|²-type term (the Born–Huang term,
O(K g²)). Setting C = g^{2/3}x, this is g^{2/3}[h(x) + g^{2/3}v₁(x) + O(K g^{4/3})], with E_fib(C) − E_fib(0) = g^{4/3}v₁(x) + O(g²), and
v₁ the one-loop quadratic term (finite after the RG; C for its value, α₁ ≈ −0.30 per the review's recollection, UNCHECKED).
Conclusion (V as an implication from F1–F4 plus R-c's Agmon and IMS step): on each piece, the e = 0 spectrum below
E₀ + O(g^{2/3}) equals g^{2/3}·spec(h + g^{2/3}v₁) up to O(K g^{4/3})·g^{2/3}, and IMS costs O(e^{−c/g}). So
    E₁ − E₀ ≥ (g^{2/3}/P)·[(e₁ − e₀) − C_K g^{2/3}].
Remaining inputs: (I1-u) (B15) and the numerical value e₁ − e₀ of the 9-variable singlet h (literature: Lüscher–Münster 1984,
NPB 232, 445, not accessible here; its abstract page has no numbers). The proof's dependence on K is explicit, and K is fixed.
Labels: F1–F4 are V at the level of standard finite-dimensional perturbation theory once (I1-u) supplies the effective
fast Hamiltonian at scale P/K. They are NOT yet checked numerically.


M32 step 3, F1 numerical check (N; fibergap.py; free transverse lattice spectrum of the NON-constant adjoint modes in a
constant abelian background C = c·T₃ along direction 1, box size P = 1, K sites per side):
    c:        0      0.5    1.0    2.0    π      4.0    5.5    2π − 0.2
    K = 4:   5.657  5.292  4.907  4.081  3.061  2.252  0.782  0.200
    K = 32:  6.273  5.775  5.277  4.280  3.140  2.283  0.783  0.200
    continuum min_n|2πn ± c|: 6.283, 5.783, 5.283, 4.283, 3.142, 2.283, 0.783, 0.200
The minimum fast frequency equals min_{n≠0}|2πn ± c| to within the lattice dispersion, which is ≤ 10% at K = 4 and 0.2% at K = 32,
and it is cutoff-uniform. On the IMS piece |c| ≤ π it is ≥ 3.06 (K = 4) → π. F1's free part is CONFIRMED, including the gap
closing only toward the center image c → 2π. (The ghost/FP check and the off-valley non-abelian constant backgrounds are
not in this test.)


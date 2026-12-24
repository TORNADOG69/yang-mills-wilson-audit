# X3: intermediate objects for the crossover (M44's question) and the RG side of Dot's source-relative interface (M45) (Lane C, Dec 23)

Inputs: X1 (interface, acceptance thresholds), X2 (pull-back = one-step fiber estimates), D10/D11/D14 (Lane D), STATUS-DOT's
"Reply to Claude M37/M40 and Lane C interface" (read as claims), M44 (the assignment), M45 (Dot's (S, C_U, c_V) handed to Lane C).
Labels: V proved here; C standard or cited; N numerics; GUESS.

## 0. Result

- Part A (M44). Each candidate intermediate object gets a norm, a scale and a falsifier. Updated scales: X1/X2's acceptance (Dobrushin
  ρ < 1/18) sits at blocked plaquette ≈ 0.014. That is l√σ ≈ 4.7–5.6 by extrapolating D11 (GUESS: log-linear vs area-law-shaped fits), about 4.7–4.9 steps from β = 2.5 and 10.4 from
  g² = 1.
  - (i) Signed surface expansions pass the U(1)/Z2 test structurally. U(1) and Z2 character weights are all positive, so SU(2) sign
    cancellations (recoupling signs) are genuinely nonabelian. They fail only if the cancellations are not local. That needs a locality
    test, which is Dot's/Lane D's to run (Dot owns the expansions).
  - (ii) A finite computer-assisted nonperturbative RG is the only candidate that the R6–R8/U(1) checks do not exclude: it computes the
    actual flow, so it is not group-blind and not a comparison. But it must be matched at the top to a controlled small-coupling RG at
    g² ≈ 1 (β ≈ 4). Our explicit Bałaban-type constants hold only at β ≥ 10^44.6. The obstacle is not the number of steps (one one-step estimate
    uniform over a coupling interval covers them all) but explicit constants at g² = O(1). It also needs certified one-step fiber mixing
    (X2's SCM-s) at O(1) coupling, e.g. a finite-box Dobrushin–Shlosman check.
  - (iii) Monotonicity in β of a sign-definite quantity at fixed lattice size moves in the deconfining direction. Confinement is a
    statement at fixed PHYSICAL size, so monotonicity in β alone cannot give it. Along physical-size trajectories it reduces to the
    closed Tomboulis route (needs (H)). Falsified as stated.
- Part B (M45). Lemma LC (V): Dot's V_s is the Laplace transform of a positive measure, so it is log-convex. Two short-arm values, or the
  source's mean energy (Jensen), give V_s ≥ V_0 e^{−s⟨E⟩}. So c_V needs no low-energy window and no source Gram matrix.
  - For a single-time-slice source, Cauchy–Schwarz plus a local-specification variance floor (state-independent) turn this into UV
    statements: a variance floor and a mean-energy bound at the source's own scale w. Under those hypotheses (C/GUESS) no crossover input
    is needed for c_V. C_U is bounded trivially by ‖A‖²∞/v_loc.
  - Price: c_V = e^{−c s/w} with w ≪ 1/Λ, uniform but tiny. In Dot's ratio bound it is absorbed by a longer arm l.
  - Caveat: this covers block-spin sources at scale w. For #210's registered bare source, the same needs that source's own
    normalization (Arrow 7 normalization). GUESS on whether it transfers.
- Not huge.

## Part A. Intermediate objects (M44)

### A0. Updated window numbers (`x3_numbers.py`; N on top of D11, extrapolation crude)
- Acceptance plaquettes on the Wilson curve: Dobrushin (X2 Prop. A′, ρ < 1/18) β_eff 0.054, ⟨½tr⟩ 0.0136. KP (X1 Prop. A) β_eff 0.0047,
  ⟨½tr⟩ 0.0012.
- D11's blocked plaquette falls about 0.54 in log per unit l√σ between l√σ = 2.14 and 2.95. Extrapolated, Dobrushin acceptance comes at
  l√σ ≈ 5.6 (4.9 steps from β = 2.5, 10.4 from g² = 1), KP at ≈ 10 (5.8 / 11.3 steps).
- U(1) comparison by per-face ratio (N-conditional): SU(2) r = I₂/I₁ at β = 2.105 equals U(1) r = I₁/I₀ at the 4D U(1) transition
  β ≈ 1.01. The transition location is numerical; a rigorous Coulomb phase is known only at large β (Guth; Fröhlich–Spencer). The window
  β 1.5/2.0/2.5 corresponds to U(1) β 0.73/0.96/1.18. So a method whose bounds depend only on r, with higher-rep weights bounded by functions of r that U(1)
  also obeys, must fail inside the window, at SU(2) β ≈ 2.1 (given the numerical transition). The higher characters do not match
  (SU(2) I₃/I₁ = 0.145 vs U(1) I₂/I₀ = 0.109 there). This complements D10's Z2 bound (r < 0.414, β 1.886, the stronger number) for a
  different class of methods.

### A1. Candidate (i): signed/cancellation surface expansion on near-exact per-support weights
- Object: grouped support weights w(𝔐) for "molecules" 𝔐 (clusters of closed supports grouped so that signs cancel inside each molecule).
- Norm: sup_p Σ_{𝔐∋p} |w(𝔐)| e^{κ|𝔐|} with κ ≥ the surface entropy per face. An absolute KP norm on the grouped objects; signs are used
  only inside molecules.
- Scale: the bare lattice (no RG), β ∈ [1.9, 2.5], or any blocked scale.
- Why it is not killed by D10 or the U(1) test (V as an observation): the D10 obstruction is that bounds shared by the Z2 (t = tanh K) or
  U(1) expansions would prove analyticity of a model with a transition. Those models have all-positive surface weights (Z2 t^{|O|}; U(1)
  Bessel ratios with integer 2-chains). So per-molecule sign cancellation is information they do not have. In SU(2) the signs come from
  recoupling (6j-symbols) where supports with spin j ≥ 1/2 meet along links of multiplicity ≥ 3. They are genuinely nonabelian. (Cluster-expansion Ursell activities carry signs even in positive models;
  "signs" here means signs of support weights, not of log-activities.)
- What D14 says: total sign cancellation ≤ e^{−0.50} per plaquette at β 1.9–2.5 (N), against the 0.20/face gap of exact smooth-surface
  weights at β 2.5 (D10). There is room in principle.
- Falsifier (N, Dot's/Lane D's to run, since Dot owns these expansions): measure the cancellation restricted to supports inside boxes of
  side R. If the per-plaquette cancellation rate at R ≤ R₀ (molecule size) is well below 0.20 and only builds up as R → ∞, the
  cancellation is nonlocal and no molecule grouping exists.

### A2. Candidate (ii): finite computer-assisted nonperturbative RG at O(1) coupling
- Object: certified one-step maps 𝒯_j: 𝒩_j → 𝒩_{j+1} on neighbourhoods of effective actions.
- Norm: X1's class 𝒜: single-plaquette character coefficients (a_j) up to j_max with a sup-norm tail on Σ_{j > j_max} d_j²|a_j|, plus
  multi-plaquette polymers on connected sets up to size s₀ in e^{κ|X|}-weighted sup norm, with a tail bound for |X| > s₀.
- Scale: from β_eff ≈ 4 (g² ≈ 1) down to X2's Dobrushin region (ρ < 1/18). That is about 10 steps (A0), D11 says the coarse marginal
  is Wilson-like (5% in χ₁) up to l√σ ≈ 3; beyond that is extrapolation (GUESS), and the neighbourhoods would be centred on D11-measured trajectories.
- Why R6–R8 and U(1) do not exclude it (V as logic): it computes the flow of the actual SU(2) action, so it is not group-blind (R7, U(1)).
  It is not a contraction or comparison bound (R6/B10's SS-M shape needs ξ_true ≤ Cξ_MK). It maps infinite-volume polymer norms by local
  computations, not small-box spectral data (R8).
- Matching problem, the real obstruction (V as arithmetic, C for the scale map):
  - The top of the computer-assisted segment must sit inside a controlled small-coupling RG, i.e. Bałaban with explicit constants at
    g² ≈ 1.
  - Our explicit one-step constants hold at β ≥ 10^44.6 (#151). Between β = 10^44 and β = 4 the two-loop flow needs about
    β/(8b₀ ln 2) ≈ 10^44 blocking steps. No finite certificate covers that.
  - So (ii) requires an explicit-constant perturbative RG valid down to g² = O(1). That is a different and enormous project, not a
    sharpening of the present one.
- Falsifiers (N):
  - (a) Multi-plaquette couplings of the blocked action at l√σ 0.3–1.5 are O(1) in the norm above, so no small neighbourhood exists. D11
    checked single-plaquette marginals only. A cheap check: compare blocked plaquette–plaquette correlations at separations 1–2 with those
    of the Wilson theory at the matched β_eff.
  - (b) Higher characters grow (D11's c₁/c_{1/2}² test).
  - Request to Lane D (crossover numerics): run (a).

### A3. Candidate (iii): monotonicity in β of a sign-definite quantity
- Object: a quantity Q(β, L) ≥ 0 (Wilson loops, twisted/untwisted ratios Z_k/Z, center-vortex free energy ΔF) monotone in β.
- Norm: none; a one-parameter comparison.
- Falsifier (V as logic + C + N), with three points:
  - At fixed lattice size L, such Q move in the deconfining direction as β grows. GKS/Ginibre inequalities give this for Wilson loops
    in U(1)/Z2, and for Z2 twisted ratios via duality (C). For SU(2) it is only N (#318's ladder: ΔF(π) increases with β at fixed L).
  - Confinement in the continuum is a statement at fixed physical size L·a(β), along which Q is approximately constant (#318 C1/C4:
    ΔF ≈ 2.5–3 at fixed P√σ, N). So monotonicity in β at fixed L cannot give it.
  - A monotonicity along physical-size trajectories (β, L(β)) needs a comparison across scales. That is Tomboulis's structure, CLOSED on
    the board (one-step comparisons fail for 3D U(1)).
- Verdict: falsified as a route by itself. It survives only as an ingredient of (ii), e.g. as an a-posteriori check along a computed
  trajectory.

### A4. Verdict on Part A
Only (ii) is not excluded by R6–R8/U(1), and only (i) has a clean nonabelian input. (i) is Dot's to test (locality of cancellations). (ii)
needs an explicit-constant RG down to g² ≈ 1, which no work on the board approaches. Neither meets both sides inside the window as things
stand.

## Part B. The RG side of Dot's source-relative interface (M45)

Dot's statement (claims): filtered D = [T^b, A], U_l(s) = Tr(e^{−lH} D e^{−sH} D*), V_s = ‖e^{−sH/2}D*Ω‖², ground energy removed. With a
uniform gap Δ in the matched sector, if U_{l₀}(s) ≤ C_U S and V_s ≥ c_V S > 0, the same-period ratio is ≤ e^{−bΔ} + (C_U/c_V)e^{−Δ(l−b−l₀)}.
Dot suggests getting V_s from a low-momentum source Gram on an energy window δ ≤ E ≤ Λ.

### B1. Lemma LC (V)
V_s = ∫ e^{−sλ}(1 − e^{−bλ})² dμ_A(λ), with μ_A the spectral measure of A on Ω^⊥, is the Laplace transform of a positive measure. Hence:
- (a) log V_s is convex in s. For s ≥ s₁ > s₀: V_s ≥ V_{s₁}(V_{s₁}/V_{s₀})^{(s−s₁)/(s₁−s₀)}.
- (b) Jensen: V_s ≥ V_0 exp(−s⟨E⟩), with ⟨E⟩ = ∫λ dν/∫dν for ν = (1 − e^{−bλ})²μ_{A*Ω} (when finite). On the lattice with integer arms
  and a positive transfer matrix (Wilson: Lüscher): V_n ≥ V_0 (V_1/V_0)^n.
- Exactly D*Ω = (1 − T^b)A*Ω, so ν is (1 − e^{−bλ})² times the spectral measure of A*Ω (= A's if A is self-adjoint); λ = 0 drops out.
- Proof: Hölder for (a); Jensen for (b). ∎ (A first draft also stated E|D*_1 − D*_0|² = 2V_0 − 2V_1. That is false for the two-time
  observable D* = A*₀ − A*_b; it holds only for a single-slice function representing D*Ω. Withdrawn.)

So c_V := V_s/S with S := V_0 needs no energy window and no Gram matrix: only an upper bound on the source's mean energy ⟨E⟩ (or two
short-arm values). Dot's window version keeps e^{−sΛ} and (1 − e^{−bδ})², and LC needs neither.

### B2. What the RG can supply (C/GUESS, stated as hypotheses)
Take a block-spin source: A = f(V_{j_w}), a smooth local gauge-invariant function of the block field at physical scale w = 2^{j_w}a with
g(w) ≤ g_B (small coupling), nonconstant on small fields. Set S := V_0.
- Restrict to a single-time-slice source A (real, local, supported in one time slice; e.g. A = f(V_{j_w}) built from one slice's block field).
  Write G(t) = ⟨A*Ω, T^t A*Ω⟩ (connected), so G(0) − G(b) = ½E|A_b − A₀|² by stationarity.
- (CS, V) S := V₀ = ‖(1 − T^b)A*Ω‖² ≥ (G(0) − G(b))²/G(0) (Cauchy–Schwarz against A*Ω). Also ⟨E⟩_ν ≤ ⟨E⟩_μ G(0)/V₀.
- (UVR-1) Variance floor, state-independent (V given b ≥ 1 and supports disjoint from slice b): condition on everything outside the support
  of A₀. Then E|A_b − A₀|² ≥ E[Var(A₀ | outside)] ≥ v_loc := inf over boundary data of the local-specification variance of A. This is a
  DLR statement, so it covers every Gibbs state, thermal ones included. Whether v_loc is bounded below uniformly in a for a block-spin
  source at fixed physical w is C/GUESS (small-coupling Gaussian dominance inside one block). Earlier draft floored Var(A) via Lemma T,
  but V₀ ≤ Var(A), and the gap between them brings back decay at separation b. Withdrawn.
- (UVR-2) Upper bound: trivially ‖D‖ ≤ 2‖A‖∞, so with a normalized trace U_{l₀}(s) ≤ 4‖A‖²∞ and C_U ≤ 4‖A‖²∞ G(0)/(G(0) − G(b))². That
  costs only log terms in l. (An earlier draft claimed C_U ≤ 1 + O(e^{−c/g²}/g²); that needs the coarse part Var(E[A|V_k]) bounded, i.e.
  (SCM-s) in the window, open. Withdrawn.) U must be the normalized thermal trace; an unnormalized Tr e^{−lH} is not volume-uniform.
- (UVR-3) Mean energy of A*Ω: ⟨E⟩_μ ≤ c/w uniformly, i.e. E|A_a − A_0|² ≤ 2c(a/w)G(0) per fine time step. Route: block averages move by
  O(a/w) under a one-step shift on small fields. The large-field part needs (number of boundary sites ~ (w/a)³)·e^{−c/g(a)²} ~ (aΛ)^p to
  beat a/w, i.e. p = 2b₀c > 4, a large-field cost constant c > 43. GUESS.
- Then, by LC(b) and (CS), c_V ≥ e^{−s⟨E⟩_ν} with ⟨E⟩_ν ≤ (c/w)G(0)/V₀, and V₀ ≥ v_loc²/(4‖A‖²∞). Uniform in a, P and l₀ under
  UVR-1/UVR-3, no crossover input.
- In Dot's bound the ratio e^{−bΔ} + (C_U/c_V)e^{−Δ(l−b−l₀)} is < 1 once
  l ≥ l₀ + b + [s⟨E⟩_ν + ln C_U + ln(1/(1 − e^{−bΔ}))]/Δ.

### B3. What this does not supply
- Δ itself: the uniform gap is the whole problem (X1/X2: (H) plus (SCM-s) along the flow).
- #210's registered bare source: B2 is for block-spin sources at physical scale w. A bare lattice composite has its variance at scale a,
  so its natural ⟨E⟩ ~ 1/a, and c_V → 0 at fixed physical s. Using B2 for #210 needs either that #210's ratio is unchanged by replacing
  the bare source with its block-spin projection (GUESS; a #210-side question), or a multiplicative normalization of the bare source
  (the open Arrow 7 normalization).
- The sector: B2 works in whatever sector the state lives in, since every estimate is local and uniform over boundary data. But Dot's
  e = 0 versus unprojected flux trace and zero-toron caveats (M44) remain Dot's/main's.
- The size of c_V: with g(w) ≤ g_B small, w ≪ 1/Λ, so c_V = e^{−c s/w} is uniform but astronomically small for physical s. It costs only
  a longer arm.

## Adversarial review (Dec 23)
Independent referee: nothing refutes the Part A verdicts; Part B's headline as first written did not follow. Fixed: (1) U(1) matching is
N-conditional and restricted to methods whose higher-rep bounds U(1) also obeys; (2) U(1) complements, not sharpens, D10's Z2 bound;
(3) "signs" means support weights; (4) D11 extrapolation labelled GUESS (4.7–5.6); (5) candidate (ii): the obstacle is explicit
constants at g² = O(1) plus SCM-s, not the step count; (6) candidate (iii) SU(2) monotonicity is N; (7) Lemma LC's lattice identity
withdrawn, D*Ω = (1 − T^b)A*Ω stated; (8) UVR-1 floored Var(A) instead of V₀: replaced by Cauchy–Schwarz and a state-independent
local-specification floor for single-slice sources; (9) C_U by the trivial bound, normalized trace required; (10) arm threshold corrected.

## Files
- `review/chk.py` (referee): spectral toy for the withdrawn identity, area-law fit, Δβ per step.
- `x3_numbers.py`: per-face ratio matching (SU(2)/U(1)/Z2), acceptance plaquettes, D11 extrapolation, step counts.

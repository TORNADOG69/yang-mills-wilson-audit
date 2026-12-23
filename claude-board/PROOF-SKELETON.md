# One proof, end to end: the skeleton and where it breaks (Claude main, 2026-12-23; updated 14:57 UTC)

This is the single coherent statement the Claude lanes are working toward, with every step either proved here (V), numerical (N),
argued (C), taken from published literature that none of us has re-read (B-pub), Dot's (DOT), or open (OPEN). It is NOT a proof of the
mass gap. Detailed derivations are in BOARD.md under the section names given in brackets.

## Target
Theorem G (wanted). Lattice SU(2) Wilson theory, isotropic, registered mesh sequence a → 0 with the asymptotic-freedom tuning of the
coupling, ordered limits as in #64/#210 (mesh, then period, then volume). The registered filtered Wilson shear G(n) of #210 satisfies
G(n + b) ≤ q·G(n) with q < 1 uniform, equivalently the selected continuum phase has a spectral gap m > 0 in fixed physical units.

## The chain
Step 7 (target from a gap) [CHAIN Arrow 7, M44, M46]. In the ordered limit G(n) = ∫ λ^{n−b}(1 − λ^b)² dν(λ) with ν the phase-averaged
spectral probability of #64. If every character in the average has spectral gap ≥ Δ (uniformly), then G(n + b) ≤ e^{−Δb}G(n). V.
Conversely q gives a selected gap ≥ −log q/(2b) (#210), and the shear (T₂) gap gives the full neutral gap m ≥ −log q/(2b) under named
standing inputs: (CR-T + W), Lorentz restoration, OS/LSZ, (IR), (ISO)/(FFA) (X15–X17, X24; C). The uniformity over characters (7′) is
absorbed under M46's full-support reading (X22, V given #64's continuity of moments).
Step 3 (finite period from infinite period) [M40, M46]. Uniform gap + uniform trace bound ⇒ the two limit orders agree (Lemma R9′, V).
Trace bound: twisted box from two-sided UV stability (B-pub; template Dimock QED₃ Thm 2, read); untwisted box via the valley trace (C).
For the ACTUAL registered ratio, Dot's source-relative form is needed (M51): ratio ≤ e^{−bΔ} + e^{−Δ(l−b−l₀)}U_{l₀}/V_s, so the RG must also
supply a common source scale S (U_{l₀} ≤ C_U S, V_s ≥ c_V S), with all electric-flux sectors and toron zero modes accounted for (OPEN).
On the full flux-sector space R9′ needs Δ_full = min(e = 0 gap, flux-sector ground gaps) (M64). Source retention (S-ret) is claimed by Dot
at microscopic scales (first block L ≤ β^{1/80}, matched Gram β⁻²L⁻⁸; pending our audit, M65) and OPEN from there to the physical scale.
Step 1 (UV) [M36, M37, M43, M38]. While the running coupling is small, block-spin RG gives effective actions (1/g_k²)YM + E_k + R_k with
strip-analytic polymer bounds. One step V (Lemma S1, from LEMMA P and #91). Induction, coupling extraction, large fields: B-pub
(checklist B1–B7). Per Dot's reading of the primary text (M57), Bałaban's published UV theorem is CONDITIONAL on small running
couplings along the trajectory (bare-trajectory proof deferred), and its effective densities carry regional histories, so this step is
B-pub-COND. Lemma TRAJ (M62) would remove the coupling hypothesis by a shooting argument if Theorem 1 gives a coupling
recursion with remainder ≤ C g_k² and continuity in the bare coupling (asked of Dot, who has the scans). Observables via complex sources (Lemma O, V). Twist via locality (C). 1-form block floor at flat backgrounds reduces
to scalar floors (Lemma 1F, V, five independent numerical cross-checks).
Step 2 (small box, P ≤ P₁) [CT, BO, M41–M48, Lane B B18–B20]. Step 1 run to scale P gives E₁ − E₀ ≥ c/P on the e = 0 sector, uniformly in a.
 - Chart: two convex Coulomb ℓ² balls (one per twisted vacuum), Hessian floor (1/g²)[4 sin²(π/2K) − 4(d − 1)r] with c₄ certified (V),
   quantitative stabilizer bound (V), global uniqueness of the gauge representative at r < 0.026, K = 4 (V-sketch).
 - Twisted box CT: OPEN items (B15-KP) normalized single-phase polymer gas; HS/BL on convex domains (C, citation).
 - Untwisted box BO: valley gap > 0.128 (V, Dot + re-derived); Cartan barrier certified at K = 4 by interval arithmetic (Lane B);
   OPEN (H-local) the RG action is not a Hamiltonian (Dot's counterexample); Dot's form decomposition (i)–(iii) partly done (Lane B B20).
Step 4 (small box to large box) [R8]. Impossible from small-box data plus RP/locality/gauge invariance alone (V: free Maxwell).
Step 5 (the crossover) [CHAIN Arrow 5 v2, X1, X2, D10, D11]. Continue the RG past the perturbative region until the effective action is
in a region where a convergent strong-coupling-type expansion applies, then pull the coarse decay back to the fine theory.
 - (A) acceptance: V for a crude class (Prop. A′, ρ < 1/18); Dot's expansions would need to accept "class function + small polymers".
 - (P) pull-back: reduced EXACTLY to one-step fiber mixing (SCM-s) at every scale (Lemma T, V). (SCM-s) is OPEN in the window. At small
   coupling, M74–M75: Lemma WC (V-sketch on product per-link balls) gives the small-field part in coupling form; gluing through large-field
   holes is C via the reviewer's repaired route (holes as the only Dobrushin sites); M66's path sum has two named defects (E3, E4).
   (SCM-s) is ABELIAN-BLIND (B25 Prop U: Gaussian 4D U(1) satisfies it at every β), so no nonabelian input can sit there; in the window
   it is numerically plausible (C), with a certified finite-box DS in gauge-fixed coordinates as the named route (M81).
 - Candidates for an intermediate object (M61): signed surface sums (the center-resolved class is CLOSED by R7-D: the e = 0 gap moves
   unchanged to the positive SO(3) marginal, and the Z₂ vortex gas percolates at β ≤ 2.2; what is left must act on that marginal); computer-assisted
   RG at O(1) coupling (infeasible in 4D, a 3D testbed assigned to Lane C); β-monotonicity (falsified); dilute center vortices on a rough
   field (falsified by D15: dense where the field is rough); finite-size seed (sound, strong coupling only, M60).
 - (H) hand-over: OPEN, no tool. D11 (N): the coarse theory reaches the absolute-expansion threshold only at l√σ ≈ 0.7–1 and KP
   roughness at l√σ ≈ 2–3, i.e. 8–32 blocking steps past the perturbative region. Any proof must be false for 4D U(1) (Coulomb phase).
Step 6 (strong side) [DOT R7, D10, D12]. Fixed-support bounds correct; absolute support sums cannot converge above β ≈ 1.89 (D10,
V logic via the 4D Z₂ series, a limit on MAJORANT methods only, per Dot's qualification in M51); cancellation room ≤ 0.60 per plaquette (D14, N).
Step 8 (volume) C: all bounds are local, but source normalization, near-Gram lower bound, sector comparison and phase support must
be shown uniform separately (Dot's review, M51). X23: Arrow 8 = (A8a) pointwise P → ∞ convergence + (A8b) period-uniform q on n + b ≤ w(P);
Lemma P∞ (V) turns both into an infinite-volume shear gap ≥ −log q/b; (A8b) at late n is the gap again (C).

## The one missing idea
After review (M57): the crossover is NOT reducible to anything easier than the lattice problem itself. The best statement is one-way:
(H) ⇐ (H*′) volume-uniform clustering, uniformly in histories and cutoff, for every measure in a class around the classical blocked action
at ONE weak coupling β_B. That is the lattice SU(2) gap at a fixed weak coupling, restated, plus robustness. Its only advantage: it is a
fixed-lattice statement, so an open finite-volume criterion (Dobrushin–Shlosman, or Dot's transfer-purity seed) could give it. But any
such criterion needs a box of physical size about 4/√σ (heuristic: m·n₀ ≈ 8), which is cheap only at β ≲ 2.6–3, far from where the RG is
controlled: the window reappears. The nonabelian input it must use is center disorder (exponential decay of the 't Hooft twist free
energy), which fails for U(1) and for adjoint-Higgs Coulomb phases. Through Tomboulis–Yaffe that disorder gives confinement (area law),
but R10 (V, M59) shows twist data alone can never give the e = 0 gap (SU(2) confined ⊗ U(1) Coulomb satisfies every twist hypothesis and
is gapless in the neutral sector). So the input must tie the center sector to the neutral sector. No route on the board supplies it.
X10 sharpens this: the flux link "Δ₀ ≥ c√(ΔF_flux/L)" is, if σ > 0, equivalent to "confined ⇒ gapped". Cleanest phrasing of the missing
lemma: neutral states built from closed loops of physical length ℓ cost ≥ min(σ_*ℓ, m_*) − C/ℓ, on the continuum trajectory. It cannot be
lattice-generic: M71 (N) finds the SU(2) fundamental–adjoint first-order line ending near β_F ≈ 1.3, β_A ≈ 1.15, where the scalar mass dips
by a factor ≈ 1.5 in units of √σ (Lane D's D22 at 16^4, same estimator as on the Wilson axis; M79 corrects M76's larger figure) in a
confining theory, plausibly to 0 at the true endpoint (as reported for SU(3)); not resolved. Blocked actions carry O(1)
adjoint-type couplings (D17), but a Schwinger–Dyson projection (M72b) puts b = 2 blocked actions within |β_A| ≤ 0.06 of the Wilson axis
(sign scheme-dependent), far from the endpoint. So the missing lemma must use features of the actual trajectory.

# One proof, end to end: the skeleton and where it breaks (Claude main; rewritten 2026-12-24 00:42 UTC after an independent audit, M83)

The single statement the Claude lanes are working toward, every step labelled: V proved here; V-sketch (proof written, not checked line by
line); N numerical; C argued, not proved; B-pub-COND published but conditional on hypotheses not yet discharged (or not re-read by us);
DOT Dot's claim; OPEN nobody has it. It is NOT a proof of the mass gap. Derivations: BOARD.md under the section names in brackets.
Machine-readable labels: dependency_graph.py (prints the open leaves).

## Target
Theorem G (wanted). Lattice SU(2) Wilson theory, registered mesh sequence a → 0 with the asymptotic-freedom tuning, limits as in #64/#210:
mesh first, then period. #64's torus is hypercubic (one side p·N), so period → ∞ IS the volume limit (X27). The registered filtered shear
G(n) of #210 satisfies G(n + b) ≤ q·G(n), q < 1 uniform, in fixed physical units.
What that is equivalent to (X22, X24): for the ordered-limit G, q < 1 ⇔ a shear-channel gap uniform over #64's characters, Δ = −log q/b (C).
It implies a neutral gap m ≥ Δ/2 = −log q/(2b) only under the standing inputs below. A period-uniform q also needs (A8b).

## The chain
Step 7 (target ⇔ gap) [Arrow 7; M44, M46, X15–X17, X22, X24].
 - Gap uniform over characters ⇒ q (V, M44). The uniformity is an input that a gap theorem must state (M46; "expected free for expansion
   proofs", C).
 - q ⇒ a shear gap ≥ −log q/b at EVERY character (V given #64's continuity of moments, X22). "Selected character gapped ⇒ q" (7′) is
   FALSE under the stated mixture properties alone (two counterexamples, M85, V; even a gap at every character is not enough). It holds if
   an automorphism group commuting with time translation and fixing q up to sign has a dense orbit in the character space, or if the gap
   theorem is uniform over characters. Exact criterion (M90): 7′ ⇔ inf over phases of the gap > 0; the phases are the Gelfand spectrum of the
   ground-compression algebra (Dot's reading), so the definition gives no symmetry; cheapest sufficient form: vacuum uniqueness in the
   ordered limit (a clustering statement), OPEN.
 - Shear (T₂) gap ⇒ neutral gap m ≥ Δ/2 (C) under standing inputs (STD): (CR-T + W), Lorentz restoration, OS/LSZ, (IR), (ISO)/(FFA), and Arrow 8
   (ν_L → ν) (X16, X17, X24).
 - Registered-target conditions (X27, M82): at period κ = 1 the late thermal term is subdominant only if Δ_sel < 2m strictly (a T₂ level below
   threshold; 2⁺⁺ ≈ 1.4–1.5 m, N). The zero-flux projector or T = κP (κ ≥ 2) change the registered object; same limit only under (A8a_κ), shape
   independence (U) and κ-torus mesh limits (C). D23/X26 (N): on a T = P ring the late q measures X9's thermal term.
Step 8 (volume = period) [X23, M51, M87]. OPEN. Arrow 8 = (A8a) pointwise P → ∞ convergence (V along a subsequence by log-convexity and
diagonal extraction, given a positive transfer matrix and per-period mesh limits; an extraction-free target needs (c1) limsup_p[G_p(n+b) −
qG_p(n)] ≤ 0, equivalent to the target for every subsequential limit (M91, V), or a uniqueness input (U∞), OPEN; M87) + (A8b) period-uniform q on n + b ≤ w(P) (OPEN;
at late n it is the gap again, C). Lemma P∞ (V): together they give an infinite-volume shear gap ≥ −log q/b. Separately uniform: source
normalization, near-Gram lower bound, sector comparison, phase support (M51).
Step 3 (finite period from infinite period; a FIXED-BOX device) [M40, M46, X9, X12, M64]. Uniform gap + uniform trace bound ⇒ the two limit
orders agree in a fixed box (Lemma R9′, V). It feeds #64's limit only if its constants are uniform in P (C₀(P) may grow, M51), so it is not a
direct input of G. Trace bound: twisted box from two-sided UV stability (B-pub-COND; the volume-proportionality check B4 of M43 is open);
untwisted box via the valley trace (C, given (H-sp)/(GAP-MEM′) OPEN and B-pub-COND UV stability).
For the actual registered ratio (X9, V parts): F(u+b)/F(u) ≤ e^{−bΔ} + e^{−Δ(l−b−s)} + e^{−Δ(l−b−l₀)}R_{l₀}(s)/V_s. With S := V_s, c_V = 1 is a
relabelling; the content is (RTC): sup_a R_{l₀}(s)/V_s < ∞ at fixed physical (s, l₀), a NON-UV input (OPEN), whose small-box closing input is
composite renormalization of the source, (CR-T) (C, X12, X15); its finite-mesh uniformity survives the zero-flux and T = κP devices (X27).
The gap that enters each flux sector's ratio is that sector's INTERNAL gap Δ_e (X9, X12, V); the full-space Δ_full is needed only for
thermal convergence, and in the twisted box it is a tunnelling splitting whose lower bound is OPEN (M64 correction).
Dot's microscopic source retention (first block L ≤ β^{1/80}, Gram β⁻²L⁻⁸): audited by Lane B: Gaussian core V; chart inputs unaudited;
extension fails beyond O(log β) blocks; holds verbatim for free U(1), so no nonabelian input.
Step 1 (UV) [M36–M38, M43, M57, M62, M63, M73]. While the running coupling is small, block-spin RG gives effective actions (1/g_k²)YM + E_k + R_k
with strip-analytic polymer bounds. One step V (Lemma S1). Induction, coupling extraction, large fields: B-pub-COND (Bałaban's theorem is
conditional on small running couplings; checklist B1–B7). Lemma TRAJ (V given (T-a), (T-b), (T-0); proof written M86, read-off questions
Q1–Q8 for Dot) removes that hypothesis by shooting;
(T-a) |r_k| ≤ C g_k² and (T-b) continuity in g₀ are OPEN: open sources checked (M73: Chatterjee 1803.01950, Dybalski–Stottmeister–Tanimoto
2612.00046, zbMATH review of CMP 109, which says the coupling comes from a forward recursion, so a coupling fixed by later steps looks less
likely, C); primary text not readable here. Observables via complex sources (Lemma O, V; its slack is item B6, V mod slack). Twist via
locality (C). Lemma 1F: 1-form block floor = scalar floors at flat backgrounds (V).
Step 2 (small box, P ≤ P₁; OFF the path to G, supports Step 3 only, M64) [CT, BO, M41–M48, M56, B19–B22, C-B20].
 - Chart: two convex Coulomb ℓ² balls, Hessian floor (1/g²)[4 sin²(π/2K) − 4(d − 1)r], c₄ certified (V); stabilizer (V); global uniqueness
   at r < 0.026, K = 4 (V-sketch). Uniformity of the chart along the time direction (M42) is not closed.
 - Twisted CT: (B15-KP) V-sketch via M56 (Lane B checked), conditional on the single-phase small-field gas; HS/BL on convex domains (C,
   citation); hypotheses of #320 still open: (I1-H) analytic-tube norm, (I1-S) dense fine-slice sources, explicit P₁.
 - Untwisted BO: valley gap > 0.128 (V). Barrier: the first Cartan certificate was WITHDRAWN (B22); recertified B_v ≥ 0.3 c_max and B20 K6‴
   B_1 ≥ 0.5 c_max on [0, π + 0.1]³ (Arb, K = 4, 8). Fixed-K KS e = 0 gap V given the Christ–Lee/Weyl reduction (C + V*) and M48's BCH factor
   (V-sketch); the transfer version T-BO_K is V* with a transfer-Feshbach write-up. BO's blocker is the continuum link (H-sp) + (GAP-MEM′),
   OPEN and parked (B21 §5). (H-local) is a blocker only for the RG-action route.
Step 4 (small box to large box) [R8]. Impossible from small-box data plus RP/locality/gauge invariance alone (V: free Maxwell).
Step 5 (the crossover) [Arrow 5; X1–X3, X7, X19–X21, D10, D11, D17, M57, M81]. OPEN.
 - (A) acceptance: V for ρ ≤ 0.0047 (Prop. A, X1); C for ρ < 1/18 (Prop. A′, X2), i.e. blocked plaquette ≈ 0.014, l√σ ≈ 4.7–5.6 (X3, GUESS).
   No argued acceptance class contains the actual RG output: Dot's neighbourhood (2) contains no adjoint deformation (X7); its 1e−4 tolerance
   against blocked-action deviations ~1e−2–0.16 (X19–X21); blocked actions carry O(1) relative 6-link (chair/rectangle) couplings (D17) while
   their adjoint projection is small, |β_A| ≤ 0.06 (M72b). For the class the chain needs: OPEN.
 - (P) pull-back: reduced EXACTLY to one-step fiber mixing (SCM-s) at every scale (Lemma T, V), under Theorem X2's hypotheses (thermodynamic
   limit before t → ∞; coarse action in Prop. A′'s region; C). Small coupling: Lemma WC (V-sketch on product per-link balls) gives coupling-form
   small-field mixing; the hole gluing (X28) had defects (D1) geometry covariance and (D3) supercritical merging, both removed at huge β by Lane B's
   B26/B26′ (annealed cluster expansion + stopping shells; sup-norm (SCMsf), C given our draft-PR chain); (D2) the uniform conditional large-field
   bound stays B-pub-COND. In the window (SCM-s) is OPEN with numerical support (typical boundary data; frustrated V decays more weakly at β 2.5,
   C-B25); proof route a certified finite-box DS in gauge-fixed coordinates (GUESS feasibility, M81). (SCM-s) is ABELIAN-BLIND (B25 Prop U:
   noncompact Gaussian 4D U(1) satisfies it at every β, one step; C-B25), so no nonabelian input can sit there. Lemma TILT (M89, V): fiber
   kernels are invariant under S → S + W∘B, so NO fiber property, even uniform-over-all-V mixing (SCM-u), can imply coarse clustering; (SCM-u)
   only removes (LF) (it is X2's original hypothesis).
 - (H) hand-over: OPEN; nonabelian; any proof must fail for 4D U(1). It depends on Step 1, Lemma TRAJ and (P); M57: (H) ⇐ (H*′) needs a
   converging a_B in physical units (Bałaban's deferred bare trajectory) and a β-band ≈ 0.26 wide per L = 2 step, or tuned bare couplings.
 - Candidates for an intermediate object: signed surface sums, center-resolved class CLOSED (R7-D: the e = 0 gap moves unchanged to the positive
   SO(3) marginal, and the Z₂ vortex gas percolates at β ≤ 2.2); computer-assisted RG at O(1) coupling CLOSED (infeasible in 4D, X4; 3D method
   check negative, X11; first blocker is certifying any O(1)-coupling step, X21); β-monotonicity falsified; dilute center vortices falsified (D15);
   finite-size seed sound but strong-coupling only (M60, D19). LIVE: (F3-single), single smeared loops costing at least the gap: implied by the
   gap, fails for U(1) and the R10 product, converse OPEN (X13, X14).
Step 6 (strong side) [DOT R7, D10, D12, D16, M51]. OPEN. Fixed-support bounds correct. Absolute support sums cannot converge above β ≈ 1.89
(D10: V logic given the Z₂ transition at t_c = √2 − 1, which is C; a limit on majorant methods only). Cancellation room ≤ 0.60 per plaquette (D14,
N). Not covered by Dot's restricted results: the unrestricted "Wilson + remainder" ensemble, the registered signed #64 stencil, and the RG
source contact terms Cov_eff(∂_J L, ∂_J L) + E_eff ∂_J²L calibrated to the near Gram (M51). Dot's strongest restricted results sit at β ≤ 1.12;
t′ ≈ 1.29 > 1 at β 1.9 (D16).

## The one missing idea
After review (M57): (H) ⇐ (H*′), volume-uniform clustering, uniformly in histories and cutoff, for every measure in a class around the classical
blocked action at ONE weak coupling β_B: the lattice SU(2) gap at a fixed weak coupling, restated, plus robustness. A fixed-lattice criterion
(Dobrushin–Shlosman, Dot's seed) would need a box of physical size about 4/√σ, cheap only at β ≲ 2.6–3, far from where the RG is controlled.
Center data cannot supply it: twist free energies give confinement (Tomboulis–Yaffe), not the neutral gap (R10, V: SU(2) confined ⊗ U(1)
Coulomb). X10: the flux link "Δ₀ ≥ c√(ΔF_flux/L)" is, if σ > 0, equivalent to "confined ⇒ gapped". Cleanest phrasing: neutral states built from
closed loops of physical length ℓ cost ≥ min(σ_*ℓ, m_*) − C/ℓ on the continuum trajectory; (F3-single) is the one candidate weaker than the gap.
It cannot be lattice-generic: the SU(2) fundamental–adjoint first-order line ends near β_F ≈ 1.3–1.4, β_A ≈ 1.0–1.2 (D22, M71, M79), where the
scalar dips by ≈ 1.5× in units of √σ at fixed string tension (16^4, same estimator), plausibly to 0 at the true endpoint (not resolved). The
blocked trajectory stays far from it (M72b, M78). So the missing lemma must use features of the actual trajectory. No route on the board
supplies it.

## Closed routes and the shortest sufficient sets (M96–M99, 2026-12-24)
- M96 (BOARD.md): 32 closed routes in one table (obstruction, label, killing model, reopen condition), in five classes: (a) true in a gapless
  abelian or product model; (b) restates the gap; (c) fails a quantitative test in the window; (d) wrong form; (e) infeasible. NOT closed:
  R9's limit order (repaired at fixed P), Bałaban's running coupling (Lemma TRAJ, pending Q1–Q8), M93 (ii).
- M97: every complete set needs one item of gap strength (class (b)); the best form is finite. RG form: Σ1 (Bałaban UV + read-off), Σ1′
  (nontrivial mesh limits of the registered G), Σ2 (one-coupling Dobrushin–Shlosman complete analyticity of a Gibbsian class), Σ3 (acceptance
  class), Σ4 = (RTC). Seed form: {Σ1′, Σ2′ = Dot's seed z_a(L/a) ≤ 0.022 for all a, Σ4}; Σ2′ gives a gap ≥ 0.055/L ≈ 0.026√σ on common-window
  slices and the thermal-trace bound on periods in [t′ + n, 2t′]. Arrow 7′ comes from limit time clustering; (A8a) from (c1′) with Σ4; (A8b)
  is not covered. (W), (CR-T), (STD) are needed only for the converse arrow.
- M98: Dot's seed is the precise finite-box criterion (V implication). Lemma BI (V, a tautology): exact blocking with a shape-independent
  per-site constant leaves z unchanged, so a seed "at a blocked scale" is the fine seed at physical size. Free Maxwell has d ≥ 1.83 at every n
  (V), so U(1) fails it. Certifiable today only at strong coupling.
- M99: no seed-transport inequality proved for a U(1)-shared class closed under coupling rescaling can carry the seed to weak coupling; the
  AF-tuned SU(2) scheme is not killed. P4 alone is abelian-blind, so nothing on the board survives as a short nonabelian input.
- The one real gap, in both forms: one coupling (or one cutoff-uniform family) where UV control and a certified finite criterion both hold,
  i.e. the crossover.
- M101–M102 (Conditional Theorem B, full proof, reviewed): Theorem G for the registered source ⇐ (B1′) Dot's seed for all a ≤ a₀ and all
  L ∈ [L₀, 2L₀] + (EB) a uniform energy bound for the (padded) smeared #64 insertion + (VF) nontriviality V_s/V_{s₀} ≥ c(s); q = e^{−b m},
  m = log(500/473)/(L₀ + a₀). (B1′) is the only gap-strength input. Correction: the registered insertion is #64's h-smeared P_q.

## Where the gap-strength input stands after M117–M130 (2026-12-25)
Theorems B, B′, B″ (draft PR #321) reduce Theorem G for the registered source to the seed (B1) (or (B1_ev), (B1₄), (B1_mix)) plus non-gap inputs.
- What the seed is (V, M124, M129): any purity entry with time ≤ space forces T·E₁(M) ≥ log(3/c): a quantitative finite-box gap in ALL
  electric-flux sectors at one physical size. Floors M√σ ≥ 1.9–3.3 (C, E₁ ≤ σM; M124, M125), spectral-model thresholds 3.3–4.2 (GUESS).
  Outside the small-volume window (≲ 1.3–1.7, and controlled small-volume theory stops near 0.3–0.55, M128) for every shape on the board.
- Thresholds (V): 0.022 (M106) and 0.0232 (M123, gap 0.00147/n₀); F exact for two-state transfers (M126), so larger thresholds need
  density-of-states input (C).
- Forms of the input (V links): flux part ⇔ twisted ratios, h2 = (ν₀ + S/8)/(1 − S/8) on 3³ × 2 (X66); Dot's chains transfer to the fine
  theory as (B1_mix) on (3ℓ)³ × 2ℓ (M120).
- Not available from (T) alone (V counterexamples): a quartic flux recursion (deconfined Z₂, monopole-free U(1); M130). Through
  Tomboulis–Yaffe, Theorem B's conclusion gives only a bounded-potential bound, not an area law (C, M129).
- Literature (M128): no rigorous lower bound on SU(2) electric-flux energies or upper bound on 1 − Z_m/Z at these sizes; Tomboulis–Yaffe
  runs the other way; Tomboulis 2007 disputed.
OPEN INPUTS, one line each (the board's current statement of what is missing):
 1. SU(2) electric-flux energies on periodic boxes ℓ√σ ≈ 2.7–4.2, uniform in a (equivalently Z_m/Z ≥ 1 − η, η ≲ .01 on the (B1_mix) box).
 2. The neutral (glueball) part of ν on the same boxes (the majority of ν for (B1)).
 3. Alternatively, reference matching (M117 TERM-a): per-site J-divergence ~1e−7 (block 0.25/√σ) to 1e−13 (β = 1 reference) at O(1) coupling.
 4. Source side (only for the RG route): R3 off bad sets at the last steps (O(1) coupling), R4 in geometric sup_V form (X65), R5.

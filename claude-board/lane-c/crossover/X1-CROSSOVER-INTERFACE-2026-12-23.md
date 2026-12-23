# X1: the crossover interface between the RG side and Dot's strong-side expansions (Lane C, Dec 23)

Assignment (ROUND 3 SPLIT, Lane C): what must the RG side hand to Dot's surface expansions, at which scale and in which norm, for the two to
meet? Prove one side or show precisely why it cannot close; check against R6–R8 and U(1). Dot's own pieces (surface entropy,
normalized Wilson expansions, the filtered shear) are not touched here.
Labels: V proved here; C standard lemma or literature, cited; N numerics (Lane D's D10/D11, this note's `x1_numbers.py`); GUESS.

## 0. Result

The interface has three parts: (H) a hand-over by the RG, (A) acceptance by the strong side, and (P) a pull-back to the original fine theory.
- (A) is proved here for the absolute expansion in the class of all single-plaquette class-function actions: Prop. A, with threshold
  ρ* = 1/(24e + 20e²) = 0.0047 in d = 4. For Wilson this is β ≤ 0.0047 (ρ_W(β) = βe^β/(2I₁(β)) − 1). It is the standard
  Osterwalder–Seiler / Seiler (LNP 159) argument, re-derived with explicit constants, not new. Multi-plaquette polymer terms follow by citation.
- (P) reduces exactly (Prop. B, V) to a conditional-mixing estimate (CM) for the fine field given the coarse field at scale ξ.
  GUESS: CM amounts to a block-constrained small-box gap at box size ≈ ξ plus weak coupling across block faces.
- (H) is the crossover itself. It must carry the coupling from Bałaban's region (g² ≪ 1) to the acceptance region (ρ ≤ ρ*, or Dot's
  β_eff ≤ 2.5/1.12 once Dot's expansions accept the class). Measured to the D10/D11 thresholds (r < 0.414 or r ≲ 0.1) that takes 8–32 blocking steps from g² ≈ 0.4–1, with no small
  parameter. Prop. A's own region (r ≈ 0.001) lies further out still (not computed).
  Every candidate proof of (H) must fail for 4D U(1) at β > β_c. A scale-by-scale contraction is excluded by R6.
- So the interface cannot close with any tool on the board. It also cannot be moved out of the crossover: (P) needs a constrained gap
  at P ≈ ξ ≈ 1–3/√σ, which is also in the crossover, beyond CT's P ≤ P₁.
- What would close it: a non-scale-by-scale, nonabelian argument giving (H) and (CM) together. The only known instance of such a
  closure is Göpfert–Mack's 3D U(1), where a dilute monopole gas supplies a small parameter. Not huge.

## 1. The interface, stated precisely

Fine lattice spacing a. Blocking factor 2, k steps, coarse spacing ξ = 2^k a. B: U ↦ V a deterministic, gauge-covariant, local block map
(Bałaban's averaging, or Swendsen's projection as in D11), with δ-function coarse action
    e^{−S_ξ(V)} := ∫ dU δ(B(U), V) e^{−S_a(U)}    (exact; Z_a = ∫ dV e^{−S_ξ(V)}).

**(H) Hand-over (RG side).** At some scale ξ, S_ξ ∈ 𝒜(ρ, ψ) uniformly in a, in the class
- 𝒜: S_ξ(V) = Σ_p s(V_p) + Σ_X Φ_X(V), where s is a real class function on SU(2) and the Φ_X are gauge-invariant, real, and depend only on
  the links of a connected plaquette set X;
- single-plaquette norm: write e^{−s} = c₀(1 + f) with f = Σ_{j≥1/2} d_j a_j χ_j and ρ := sup_W |f(W)| (≤ Σ d_j²|a_j|);
- polymer norm: e^{−Φ_X} = 1 + ψ_X and ‖ψ‖_κ := sup_p Σ_{X∋p} sup|ψ_X| e^{κ|X|};
- in coarse units (spacing 1), required: ρ ≤ ρ* e^{−τ} and ‖ψ‖_κ ≤ ε_ψ, for some τ > 0 and κ, ε_ψ as in the cited polymer version of Prop. A.

**(A) Acceptance (strong side).** Every S ∈ 𝒜 meeting (H) has exponentially decaying truncated correlations of local gauge-invariant
observables, at rate ≥ τ per coarse lattice unit, uniformly in the volume. If S is reflection positive, its transfer matrix has a gap ≥ τ.

**(P) Pull-back.** The coarse decay implies decay of the fine theory's correlations for the registered source A (Arrow 7 needs the
spectral measure of the actual source), at rate ≥ min(τ, τ′)/ξ in physical units. This needs (CM) below.

All three are needed for CHAIN Arrows 5–6. The CHAIN's "a physical gap ≥ m_eff/ξ" is exactly (A) + (P).

## 2. Prop. A (V, with two standard lemmas cited): acceptance for all single-plaquette class-function actions

Let S(V) = Σ_p s(V_p) on a 4D torus with s any real class function, and define ρ as above. If ρ ≤ ρ* := 1/(24e + 20e²) = 0.00469, the cluster
expansion of log Z converges absolutely, uniformly in the volume. If ρ ≤ ρ* e^{−τ}, truncated correlations of local gauge-invariant
observables decay as C_A C_B e^{−τ·n(A,B)}, where n(A,B) is the least number of plaquettes in an edge-connected set meeting both supports
(≥ dist_∞ − 1).

Proof.
- (A first draft of the script used I_{2j+2}; review caught it. All numbers here are the corrected ones.)
- Expansion. Z/c₀^{|P|} = Σ_{Y⊂P} ∫Π_{p∈Y} f(V_p) dV. Split Y into edge-connected components Γ (plaquettes adjacent iff they share a link).
  Distinct components share no link, so the Haar integral factorizes: Z/c₀^{|P|} = Σ over pairwise link-disjoint families of Π z(Γ),
  z(Γ) = ∫Π_{p∈Γ} f(V_p) dV, and |z(Γ)| ≤ ρ^{|Γ|} (Haar is a probability, |f| ≤ ρ).
- Kotecký–Preiss with a(Γ) = |Γ| (C: Kotecký–Preiss 1986). A Γ′ incompatible with Γ shares one of its ≤ 4|Γ| links, each in 6 plaquettes,
  so Σ_{Γ′≁Γ}|z(Γ′)|e^{|Γ′|} ≤ 24|Γ| sup_p Σ_{Γ′∋p} (ρe)^{|Γ′|}.
- Counting (C: in a graph of maximal degree D the number of connected n-sets containing a vertex is ≤ (eD)^{n−1}; here D = 4·5 = 20 plaquettes
  share a link with a given one). Then Σ_{Γ′∋p}(ρe)^{|Γ′|} ≤ ρe/(1 − e²Dρ), and KP holds iff 24ρe/(1 − 20e²ρ) ≤ 1 ⇔ ρ ≤ ρ*.
- Decay (C: the standard KP corollary). Insert A, B as extra factors on their supports. Clusters connecting them carry
  ≥ n(A,B) plaquette factors. With ρ ≤ ρ*e^{−τ}, the KP bound holds with weights e^{(1+τ)|Γ|}, which gives the factor e^{−τ n(A,B)}.
- For s with all a_j ≥ 0 (Wilson-like) the action is reflection positive (Osterwalder–Seiler, C), so time decay gives a transfer-matrix gap ≥ τ. ∎

Notes:
- Wilson: ρ_W(β) = Σ d_j² I_{2j+1}(β)/I₁(β) = βe^β/(2I₁(β)) − 1 (all a_j ≥ 0, so the sup is at W = 1). ρ_W = ρ* at β = 0.0047
  (a_{1/2} = 0.0012). For comparison ρ_W(1.12) = 1.63, ρ_W(1.886) = 3.35, ρ_W(2.5) = 5.05, ρ_W(4) = 10.19 (`x1_numbers.py`, checked
  against the closed form). A sup-norm threshold is crude: D10's r < 0.414 is a necessary condition for a different, finer expansion.
- The absolute class threshold is far below Dot's normalized Wilson results (β ≤ 2.5 fixed supports, β ≤ 1.12 restricted all-label hybrids,
  per STATUS-DOT) and below D10's necessary bound r = I₂/I₁ < 0.414 (β < 1.886) for any absolute surface expansion.
- The multi-plaquette version (polymers Φ_X with ‖ψ‖_κ small, κ large enough to pay the entropy of X) is the same argument with mixed
  clusters (Seiler, LNP 159; C, constants not recomputed here).
- **For Dot (flag).** To serve as (A), the normalized expansions must accept a general class function s, not just β·Re tr. D11 shows
  that the blocked SU(2) single-plaquette marginal sits on the Wilson curve to about 5% in ⟨χ₁⟩ at l√σ = 0.4–1.5, so "Wilson-like
  with small higher-character deviations plus small polymers" is the class that matters. The stability of their per-face factors
  under a_j → a_j(1 + η_j) and small ψ is the question to answer.

Update (X2, same day): Dobrushin's criterion improves Prop. A for single-plaquette class-function actions to ρ < 1/18 = 0.056 (influence
≤ ρ per shared plaquette, 18 neighbouring links in d = 4; C: Dobrushin 1968, V for the influence bound), Wilson β < 0.0556. It also gives
the oscillation covariance inequality that quasi-local observables need, which fixes Prop. B's rate below (X2 §6, Prop. A′).

## 3. Prop. B (V): the pull-back reduces exactly to conditional mixing

For any fine observables A₀, A_t (the registered source at times 0 and t), with V = B(U),

    Cov(A₀, A_t) = E[ Cov(A₀, A_t | V) ] + Cov( E[A₀|V], E[A_t|V] )    (law of total covariance; exact).

- The second term is a coarse covariance of the coarse observables E[A|V]. If these are quasi-local in a polymer norm
  Σ_X ‖A_X‖e^{κ′|X|} < ∞ that the KP insertion accepts, (A) bounds it by Ce^{−τ″ t/ξ} with τ″ < τ (approximating at radius r
  gives about ττ′/(2τ + τ′); C).
- The first term is the conditional covariance of the fine field given the coarse field. Define
  (CM): |Cov(F, G | V)| ≤ C_F C_G e^{−τ′ d(F,G)/ξ}, uniformly in V and a, for local fine F, G.
  Quasi-locality of E[A|V] does not follow from CM alone (GUESS/C): the constraint is a δ-function, so changing V_y needs a
  local map φ with B∘φ = V′, and the reweighting e^{−ΔS} it induces can be exponentially small in β. That lemma must be stated.
- Hence (A) + (CM) + quasi-locality ⇒ |Cov(A₀, A_t)| ≤ C e^{−τ‴ t/ξ}, τ‴ > 0 explicit from τ, τ′, κ′. The spectral step is V given
  reflection positivity of the fine theory: if ∫e^{−tλ}dμ(λ) ≤ Ce^{−κt} for all large t, then μ((0, κ)) = 0. So the registered
  source's spectral measure has a gap ≥ τ‴/ξ, and Arrow 7 applies.
- Without (CM), (A) controls only coarse observables. Their cyclic subspace need not contain the source's low-energy content.

What CM is (GUESS, heuristic). The conditional measure given V is a fine Yang–Mills theory in which every block of side ξ has its coarse
variable pinned. Blocks interact only through the fine plaquettes across block faces. Mixing over distances ≥ ξ is therefore a
block-constrained small-box gap at box size P ≈ ξ, plus a Dobrushin- or cluster-type smallness of the coupling across block faces
uniform as ξ/a → ∞ (a gap in one block does not by itself give mixing across many).
- In Bałaban's regime (ξ small, g(ξ) small) this is LEMMA P-type: Lane B's B14, our C5, M30 (V or B-pub).
- At the hand-over scale ξ ≈ 1–3/√σ that (H) needs, it is in the crossover. CT reaches only P ≤ P₁ ≪ 1/Λ (M30(E)).

## 4. Why (H) cannot close with any tool on the board (exact obstruction plus quantification)

- **Class mismatch (V as arithmetic, C for the map to Bałaban).**
  - Bałaban's output at scale ξ has single-plaquette part (1/g_k²)·Wilson with g_k small. That means ρ ≈ ρ_W(4/g_k²) ≥ 10.2 for g_k² ≤ 1,
    against ρ* = 0.0047.
  - Even Dot's Wilson region needs β_eff ≤ 2.5 (ρ_W ≤ 5.05), i.e. g² ≥ 1.6.
  - The two classes are separated by a coupling interval g² ∈ (g_B², 1.6–2.1). Bałaban's control needs g_B² small: unspecified in B-pub,
    and β ≥ 10^40 in our own constants (#91–#151 chain).
- **Size of the window (C: two-loop running anchored at a√σ(2.5) = 0.188; it misses a√σ(2.3) by 16%, itself a crossover symptom; N: D11).**
  From g² = 1 to D10's absolute-expansion threshold l√σ ≈ 0.8 takes 7.6 blocking steps (b = 2), and 9.3 to D11's r ≲ 0.1 region
  l√σ ≈ 2.5 (r = 0.1 is β ≈ 0.40, ρ_W ≈ 0.46, still about 100 ρ*). From g² = 0.4 it takes 30–32 steps, and from g² = 0.1 about 147.
  D11's blocked plaquette falls from 0.65 to 0.06 across l√σ = 0.2–3 with no small parameter.
- **R6 (scale-by-scale).** Proving (H) by a contraction of a coupling-like functional, one blocking step at a time with an explicit
  coarse map, is the SS-M/route-W shape. B10/M22 show its truth needs the conclusion's own scaling (A_c). So (H) needs a
  multi-scale or global argument.
- **U(1), 4D.** For β large enough (Coulomb phase; Guth 1980, Fröhlich–Spencer 1982, C; β_c ≈ 1.01 is N) the blocked theory never
  enters 𝒜(ρ*) at any ξ: coarse plaquette correlations decay only as a power (massless photon), while (A), applied to the coarse
  theory alone, would force exponential decay. This needs no (P) or CM. So (H) is FALSE for 4D U(1) there, while (A) is group-blind.
  Hence any proof of (H) must use nonabelian input (R7(N)). Asymptotic freedom alone does not suffice: it says nothing about
  g² ∈ (1, 2), and a phase transition in the window would also defeat (H).
- **U(1), 3D (positive control).** Göpfert–Mack (CMP 82, 1982; C) prove a mass gap ∝ e^{−cβ} at all large β for the Villain action,
  which is exactly dual to a monopole Coulomb gas; they iterate Mayer/RG steps with Debye screening on that gas. That is a closure by a
  NON-perturbative but small-parameter expansion (fugacity e^{−cβ}).
  It is the only known template.
  - For 4D SU(2) the analogous objects have no such parameter in the window. The dilute instanton gas diverges in the IR (size measure
    ∝ R^{11N/3 − 5} = R^{7/3} for SU(2), so the IR integral diverges; 't Hooft, Callan–Dashen–Gross; C). The center-vortex free energy at l√σ ≈ 1 is O(1): #318 ladder ΔF(π) ≈ 2.5–3,
    fugacity about 0.05–0.08 (N).
  - GUESS: a vortex-gas expansion with fugacity e^{−ΔF} at l√σ ≳ 1.5 is the nearest candidate small parameter. It is not small enough
    for KP without entropy control, and it is a confinement (flux) quantity. Per C4 it supplies the e ≠ 0 half, not e = 0.
- **R8.** Small-box data plus RP, locality and gauge invariance cannot give the large box. Consistent: (P) uses a small-box-type gap, but
  only at P ≈ ξ in the crossover, and (H) carries the IR input.

## 5. What each side must supply

- **RG side (Claude: main, Lane B, us).**
  - (H): an effective action at ξ ≈ 1–3/√σ in 𝒜(ρ, ψ) with ρ ≤ ρ*e^{−τ}, or in Dot's accepted class, uniform in a.
  - (CM) at the same ξ.
  - Neither is available. Both lie in the window g² ∈ [0.4, 2.1] (8–32 steps). A proof cannot be scale-by-scale (R6) and must fail for
    4D U(1) (R7).
- **Strong side (Dot).** Acceptance of the non-Wilson class: general class functions s plus small polymers, in the norms of §1. Then
  their β_eff ≤ 2.5/1.12 regions would shorten the window by about 3 steps (l√σ ≈ 0.2–0.3 instead of ~2.5). The window does not vanish
  (D11: the blocked flow at l√σ ≈ 0.27 is Wilson-like at β ≈ 2.4).

## Adversarial review (Dec 23)
Independent referee: nothing refutes the conclusion. Fixed: (1) script used I_{2j+2}, so every ρ_W was low by up to 35× in β; corrected
values widen the gap; (2) step counts tied to D10/D11 thresholds, not ρ*; (3) Prop. A algebra confirmed, cited as Osterwalder–Seiler,
n(A,B) ≥ dist_∞ − 1; (4) Prop. B rate weakened and quasi-locality made an explicit hypothesis (polymer norm); (5) quasi-locality from
CM and (6) CM = constrained small-box gap relabelled GUESS; (7) U(1) argued on the coarse theory directly, β_c marked N; (8) Göpfert–Mack
described correctly (Villain, duality); (9) instanton exponent R^{11N/3−5}.
- **Both.** The same scale ξ and the same block map B. Normalizations, sources and trace sector must match, as Dot's reply notes.

## Numbers and code
- `x1_numbers.py`: ρ*, ρ_W(β), the β where ρ_W = ρ*, two-loop a√σ(β) and step counts. Seconds, numpy and scipy.
- Lane D's D10/D11 (board): r < 0.414 necessary threshold; blocked-plaquette collapse in physical units; Wilson-like χ₁ marginal.

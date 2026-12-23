# Adversarial review of BOARD M74 (Lemma WC and the hole gluing), with M66 context

Reviewer: subagent, 2026-12-23. Inputs read: BOARD.md "## Main, M66" and "## Main, M74"; m74/wc_toy.py;
Fiber-Small-Field-Covariance-2026-12-14.md (#118: setting, Lemma W, Theorem HS, Prop D); BOARD M50, the B14 (Lemma P) and C5 log entries.
Scripts and outputs in /home/claude/review-m74/ (all runs < 5 s, 1 core):
wc_toy_copy.py (M74 toy rerun), test_nonproduct.py, test_product_disks.py, rates.py, test_gluing_selfloop.py.

## Verdict in one line each
- (1) Lemma WC: **CORRECT WITH FIXES.** The abstract lemma is right, including the almost-sure claim. The fixes are about
  hypotheses that must be stated (product structure, C^2 up to the boundary) and about the SU(2) application (units, which rate τ, which distance).
- (2) Hole gluing: **WRONG as written.** The Dobrushin site structure breaks the Dobrushin condition at every β. The path sum diverges
  at every τ the floor can prove. The percolation factor and the merge radius are wrong. A repaired route exists (sites = holes only,
  Λ integrated out, #118 Prop D for the influences, Lemma WC for the oscillations). It is a sketch (label C) and is given below.

---------------------------------------------------------------------------------------------------------------------

## (1) Lemma WC

### What I checked, item by item

**(a) Sign of the reflection term in the weighted norm: correct, and the product structure is essential.**
Tanaka's form: dX = b dt + √2 dB − n^X dL^X, with n^X in the outward normal cone N_K(X). For K = ∏K_i we have
N_K(x) = ∏N_{K_i}(x_i). So ⟨W²z, n^X⟩ = Σ_i w_i²⟨X_i − Y_i, n_i⟩ ≥ 0, because ⟨X_i − Y_i, n_i⟩ ≥ 0 by convexity of K_i (Y_i ∈ K_i).
The same holds for the Y term with the opposite sign. Corners, where several factors sit on their boundary at once, are covered,
because the normal cone splits factor by factor.
The statement is FALSE without the product structure, or when W is not constant on each factor (not just the proof):
- test_nonproduct.py: take K = box ∩ {x1 + x2 ≤ 0} (convex, not a product), W = diag(10, 1), and V_a = |x − c_a|²/(2ε) with c_1 − c_2 = (0, 1).
  The claimed bound is D/λ' = |W(c_1 − c_2)| = 1. Jensen gives a lower bound valid for EVERY coupling, ess sup|W(X − Y)| ≥ |W(m_1 − m_2)|.
  That lower bound is 3.74 at ε = 1, 4.49 at ε = 0.1 and 4.92 at ε = 0.01, and → 5.02 as ε → 0 (projections onto the half-plane).
- Same file: K_i = one disk in ℝ² with weight diag(10, 1) inside that one factor gives 0.945 against the claimed bound 0.400.
  With weight constant on the disk the bound holds (1.34 ≤ 4.0).
Consequence: WC does NOT apply to Bałaban's plaquette small-field sets {|1 − U_p| ≤ ε}, which are not products in the link variables.
Nor does it apply to any cutoff that couples links. It does apply to #118's Ω_ρ = {|b_l| ≤ ρ for every fiber link}, a product of per-link balls in
b = √β a coordinates, with ψ = e^{γ f} constant on each block (hence on each link factor). M74's "per-link small-field balls in the #118 coordinates"
is the right setting. It must be stated as a HYPOTHESIS: the fiber measure on Λ is exactly e^{−V}1_{Ω_ρ}, i.e. the small/large split is
done on per-link fine-field balls, not on plaquettes.

**(b) Is "segment Hessian" right? Yes.** ∇V_1(X) − ∇V_1(Y) = ∫₀¹ Hess V_1(Y + s(X − Y)) ds·(X − Y) = A(X, Y)(X − Y) holds exactly when
V_1 ∈ C² on a neighbourhood of the segment, and the segment lies in K by convexity. So you need V_1 ∈ C² (C^{1,1} suffices) up to ∂K.
In the fiber this needs the pivot formulas to be smooth on the closed ball. #118 Prop O gives that near flat; state it.
Also ⟨Wz, WAz⟩ = ⟨Wz, (WAW⁻¹)Wz⟩ ≥ λ'|Wz|² is right as written.

**(c) Use of ∇V_1 − ∇V_2 at Y: correct.** −(∇V_1(X) − ∇V_2(Y)) = −A(X, Y)z − (∇V_1 − ∇V_2)(Y). Only V_1 needs the floor. V_2 may be non-convex.
It only needs a Lipschitz gradient on K, so that the Y diffusion exists and is ergodic. Cauchy–Schwarz then gives |⟨Wz, W(∇V_1 − ∇V_2)(Y)⟩| ≤ D|Wz|.
test_product_disks.py checks a product of 30 disks in ℝ² with non-convex V_2. The bound holds: observed max |W(X − Y)| = 1.97 against D/λ' = 9.42.

**(d) The noise cancels exactly, so the estimate is pathwise.** z = X − Y has no martingale part, because the noise is additive and
synchronous. So u = |Wz|² is of bounded variation and u' ≤ −2λ'u + 2D√u. At u = (D/λ')² the right side is ≤ 0, so the ball {|Wz| ≤ D/λ'}
is forward invariant. (Writing d|Wz| at z = 0 is sloppy; the u form avoids it.) One can even keep |Wz_t| ≤ e^{−λ't}|Wz_0| + D/λ'.

**(e) Existence and the stationary limit: correct, with citations to add.** Strong existence and pathwise uniqueness of reflected SDEs in a convex
domain with Lipschitz drift, with no boundary regularity needed (so the corners of a product of balls are fine): H. Tanaka, Hiroshima Math. J. 9 (1979);
Lions–Sznitman, CPAM 37 (1984). So the synchronous pair is well defined on one probability space.
Each marginal is a reflected Langevin diffusion with normal reflection on a compact set. It is reversible with respect to e^{−V_a}1_K and
uniformly elliptic, so its invariant law is unique and the law of X_t → μ_a.
Joint stationarity is NOT needed. The Cesàro averages of the law of (X_t, Y_t) are tight, since K × K is compact. Any limit point has marginals
μ_1 and μ_2, and is supported in the closed set {|W(x − y)| ≤ D/λ'} (Portmanteau). So "almost surely" is right, i.e. a W_∞ statement in the
weighted norm. This needs D to be a sup over K, as stated. An L²(μ) average of the force difference would only give an L² (W_2) statement.
A cleaner proof avoids reflection altogether. Use #118's smooth confinement Σ_l φ(|b_l|): φ convex and increasing, so the term is convex per link and
block-diagonal, and it commutes with W. The floor survives. Run plain Langevin on ℝ^n, then let φ → the indicator. μ_φ → μ in TV, and the
support property passes to the weak limit because the set is closed.

**(f) Relation to the Helffer–Sjöstrand hypothesis.** For all x, y ∈ K the segment condition is EQUIVALENT to the pointwise floor
Herm(W Hess V_1(x) W⁻¹) ≥ λ' on K. Take y = x for one direction (A(x, x) = Hess V_1(x)). For the other, averaging over the segment
preserves the bound, since the map H ↦ Herm(WHW⁻¹) is linear. So WC uses the same input as the sharp-cutoff HS bound.
#118's Theorem HS proof uses the floor on the slightly larger Ω_{ρ+η0} (smooth cutoff, then a limit). WC only needs it on Ω_ρ.
Herm(WAW⁻¹) = Herm(W⁻¹AW) for symmetric A, so the floor holds for e^{+τd} and e^{−τd} weights alike. That lets one centre the weight at the
TARGET instead of the source, which gives the superposition bound |z_l| ≤ λ'⁻¹(Σ_j e^{−2τd(j,l)}|Δ∇_j|²)^{1/2} when several sources differ.
WC's conclusion differs from HS's. It is a W_∞ bound for a NON-infinitesimal, possibly non-convex change V_2, with an L^∞ norm on the force.
HS gives covariances with L²(μ) norms. Neither implies the other in full.

**(g) SU(2) chart, Haar measure, curvature: no obstruction in the #118 setting.**
- Haar in exponential coordinates has density ∝ (sin r / r)², so −log J = f(r) = −2 log(sin r / r). f' = 2(1/r − cot r) ≥ 0 and f'' = 2(csc²r − 1/r²) ≥ 0
  on (0, π). So f(|x|) is convex on the ball. Its Hessian is per-link (block-diagonal), so it commutes with W and only raises the floor.
  The pivot Jacobian weights are not convex, but #118 puts them in E(b) via #96 Theorem 1, which is where they belong.
- Group curvature does not enter. The diffusion runs in the flat chart with the pushed-forward density, so WC is a statement about measures on ℝ^n.
  Chart displacements turn into group distances via the Lipschitz constant of exp on the ball, which is 1 + O(ρ²/β).
- Product structure holds in the #118 fiber, because the pivots are solved out and the free fiber links each live in their own ball.

### Errors in the SU(2) application paragraph of M74
1. **Units.** In b = √β a coordinates, ∇_b V = √β ∇_a S, and λ' is O(1) (#118: floor 2/121). A boundary change of size δ (chord, a-units) gives
   D_b ≲ C√β δ e^{τ}|N_Λ(B)|^{1/2}, so |Δb| ≲ C√β δ/λ', i.e. |Δa| ≲ Cδ e^{τ}|N_Λ(B)|^{1/2}/λ'.
   M74's "C_b β δ|B|^{1/2}" overestimates by √β (b-units) or β (a-units). That is harmless as an upper bound, but it is wrong bookkeeping and it feeds w*.
2. **|B|^{1/2} should be |N_Λ(B)|^{1/2}**, the number of Λ sites whose potential depends on B. Add the e^{τ} for weights at distance ≤ 1.
3. **Which τ.** The rate is the weighted-floor rate, not a numerical decay rate. rates.py gives:
   - #118 Lemma W (full fiber, sup-distance weight, C = 94.5): γ < 0.0187 per block (0.0211 with C = 74), before the e^γδ loss.
   - B14 P2 (Gaussian, d = 4, a = 4): μ < 0.267 per block (the board uses μ = 0.2, α ≈ 0.42).
   - C5 (1-form floor): μ < 0.083.
   M66's "τ₁ ≈ 1.75–3.6 per block" is B14's NUMERICAL G-decay rate (label N), which neither WC nor HS delivers.
4. **d_Λ must be the graph distance in Λ for the Hessian's coupling graph** (range-1 blocks in the sup norm), so that f = d_Λ(·, B) is
   1-Lipschitz for every coupled pair, as Lemma W needs. A path through Λ in the nearest-neighbour graph is not enough at diagonal neighbours next to a hole.
5. **"For any hole shape and frozen data" needs two stated hypotheses.** First, the corridor links (in H) stay in their small-field balls whatever the
   hole content, so that every plaquette touching Λ is small-field for every hole configuration (M50's corridor argument was for frozen data).
   Second, the restriction 1_Λ K 1_Λ keeps the floor. That second point is fine: a compression of A ≥ λ is ≥ λ, and Lemma W is already stated for 1_Ω K 1_Ω.

**Corrected statement (1).** Let K = ∏_i K_i with each K_i ⊂ ℝ^{n_i} convex and compact, W = diag(w_i I_{n_i}) with w_i > 0, and V_1, V_2 ∈ C²(K).
Suppose Herm(W Hess V_1(x) W⁻¹) ≥ λ' > 0 for all x ∈ K (equivalently, the segment condition for all x, y), and D := sup_K |W(∇V_1 − ∇V_2)| < ∞.
Then W_∞^{|W·|}(μ_1, μ_2) ≤ D/λ': some coupling has |W(X − Y)| ≤ D/λ' a.s.
The statement fails in general if K is not such a product or W is not constant on each factor (counterexamples above).
Label: V for the abstract lemma (standard synchronous coupling; Tanaka 1979). The SU(2) corollary is V-sketch at huge β, inheriting #96/#118,
with rate τ = the weighted-floor rate (≤ 0.019 per block with #118's constants) and D ≲ C√β δ e^{τ}|N_Λ(B)|^{1/2} in b-units.

---------------------------------------------------------------------------------------------------------------------

## (2) Hole gluing

### Errors

**E1 (fatal): the Dobrushin condition fails for M74's site structure, at any β, any merge radius, and any choice of weights.**
M74 takes fattened clusters as TV sites and Λ components as sites with a weighted-displacement metric. Then:
- C_{H,Λ}, the influence of the ADJACENT Λ component on a hole, is ~ β|∂H| per unit displacement, divided by the metric weight at ∂H.
- C_{Λ,H}, the effect of a hole flip on the adjacent component, is ≥ (weight at ∂H) × (mean shift). In a-units that is O(|∂H|^{1/2}/λ').
- The product does not depend on the weights and is ~ β|∂H|^{3/2}/λ' ≫ 1. A 2-cycle with nonnegative entries forces spectral radius ≥ √(C_{HΛ}C_{ΛH}) > 1.
  Dobrushin's condition (a row sum < 1 in any weighted norm) implies spectral radius < 1, so it fails.
Merging separates holes from EACH OTHER, not from Λ, so "every off-diagonal influence involving a cluster is ≤ β⁻¹" is false.
Exact toy (test_gluing_selfloop.py): two Ising "holes" at the ends of a Gaussian chain (floor βm², coupling βh).
M74's product C_{s,Λ}C_{Λ,s} is β h² G̃_11 = 6.1, 61, 6100 at β = 10, 100, 10⁴, whatever the separation n. Spectral radius ≥ 2.5, 7.8, 78.
Yet the true system decays. The exact hole-hole influence with Λ integrated out is tanh(βh²G̃_1n) = 3e−3 at β = 100, n = 20, and 8e−12 at n = 60.
The exact Cov(φ_1, φ_n) at β = 100, n = 60 is 3e−12. So the method fails, not (necessarily) the conclusion.

**E2: a Λ component cannot be one Dobrushin site.** At small p the complement of the holes is one percolating component. A site carries ONE fixed
metric, independent of which neighbour is the source. Lemma WC's weights are source-centred (w_i = e^{τd(i,B)}), so they are not a site metric.
With one site for all of Λ, all spatial decay through Λ is lost.
Dobrushin's theorem itself does allow per-site Polish spaces and metrics (Dobrushin 1970; Föllmer 1982), so "mixed metrics, big sites" is not
the obstruction. The obstruction is the size of the influences (E1).

**E3: the final path sum diverges at every provable τ.** The bound Σ_γ ∏(e^{−τ} or ·) carries the entropy (2d)^ℓ over lattice paths in Λ, so it needs
2d e^{−τ} < 1, i.e. τ > ln 8 = 2.079 (d = 4). The provable weighted-floor rates are ≤ 0.267 (Gaussian B14), 0.083 (1-form C5) and 0.019
(#118 full fiber) per block (rates.py). M66 met the threshold only by using the numerical G-decay 1.75–3.6, and even 1.75 < 2.08.
Path entropy in Λ must not be paid at all: the weighted resolvent (HS or WC) already sums all Λ paths.

**E4: the percolation factor "(2w* + 1)^d p per block" is wrong** (and so is M66's p' = 3^d p).
The events {block b within w* of a large-field block} are strongly dependent along a path. One large-field block covers up to
(2w* + 1) consecutive blocks of a straight path, and up to (2w* + 1)^d of a winding one.
So P(k given path blocks all fattened) ≤ (C_w p)^{k/(2w*+1)^d}. The per-block cost is ~ p^{1/(2w*+1)^d} (Liggett–Schonmann–Stacey domination
gives the same picture), not (2w*+1)^d p. M66 similarly needs p^{1/3^d} rather than 3^d p.
At huge β this is still tiny, because p = e^{−cg^{−2η}} and w* = O(log β), but the stated rate changes to ~ c g^{−2η}/(C w*)^d.

**E5: the merge radius is circular.** w* uses |∂H|_max. That is a global, unbounded random quantity (it grows with the volume), and merging itself
increases |∂H|. It needs a size-dependent rule w(H_k, H_j) and a lemma that merged clusters have exponentially small size.
With w(s) ~ log s and p super-polynomially small in β, such a lemma is standard to set up but has to be written.

**E6 (minor): the TV sensitivity is correct as an estimate**, with the β bookkeeping off. For μ ∝ e^{−H}, ν ∝ e^{−H−Δ}: TV ≤ tanh(osc Δ/4) ≤ osc Δ/4,
and osc Δ ≤ Cβ Σ_{l ∈ N(H)} δ_l. So TV ≤ min(1, Cβ Σ_l δ_l) is fine, also in expectation over a coupling of the Λ data.
It needs the hole Hamiltonian's dependence on Λ links to be local and O(β)-Lipschitz (Wilson plaquettes plus pivot maps with block range 1).
In consistent units the round-trip gain is ~ C²β|N_1|^{1/2}|N_2|e^{−τℓ}/λ', not C²β²|∂H|²e^{−τℓ}/λ'. The overestimate is harmless.

**E7: missing hypotheses.**
- (i) Locality of the step-j effective action between hole and Λ (range one). Exponential tails would couple every hole to all of Λ and enter both E6 and the floor.
- (ii) Corridor contents stay in the small-field balls for every hole configuration (as in (1).5).
- (iii) The UNIFORM conditional large-field bound p (B-pub-COND in general).
- (iv) The term Cov(E[f | V_j], E[g | V_j]) is outside this argument (as in M66). Say where it is handled.

### Repaired route (label C; sketch, not checked line by line)
Condition on V_j, so the hole geometry H = ∪H_k (fattened clusters, corridors included) is fixed. Λ = H^c.

1. **Sites = holes only, TV metric, Λ integrated out.** Hole k's conditional density given the other holes is ∝ e^{−H_k(σ_k)} Z_Λ(σ_k, σ_rest).
   Changing σ_j → σ_j' multiplies it by Z_Λ(σ_k, σ_j')/Z_Λ(σ_k, σ_j). So C_kj ≤ tanh(ε_kj/2), with ε_kj = sup |Δ_{σ_k}Δ_{σ_j} log Z_Λ|.
   By #118 Prop D: ε_kj ≤ λ'⁻¹ e^{−τ d_Λ(N_k, N_j)} sup‖∇_Λ U_k‖‖∇_Λ U_j‖ ≤ Cβ|N_k|^{1/2}|N_j|^{1/2} e^{−τ d_Λ(N_k, N_j)}/λ' (b-units).
   Prop D is the covariance form, uniform in frozen data. The interpolations are linear in the potential, so the floor holds along them if it holds at the 4 corners.
   The hole's self-feedback (E1) cancels exactly here: in the toy it is the s-independent constant G̃_11 s² = G̃_11.
2. **Dobrushin condition.** Use the merge rule d_Λ(H_k, H_j) ≥ τ⁻¹[log(Cβ/λ') + log|N_k| + log|N_j| + C log(...)].
   Then sup_k Σ_j C_kj ≤ 1/2. Handle E5 with a size-dependent radius and a cluster-size lemma, and E4 with the corrected per-block factor.
3. **Covariance.** Cov(F, G) = E[Cov(F, G | holes)] + Cov(F̃, G̃), with F̃ = E[F | holes].
   - First term: HS with the holes frozen, decaying through Λ. Λ components are conditionally independent.
   - Second term: Föllmer's covariance estimate for the hole system, ≤ ¼ Σ_{k,m} osc_k(F̃) D_km osc_m(G̃) with D = Σ_n C^n.
     Lemma WC (here genuinely needed: a non-infinitesimal hole change) gives osc_k(F̃) ≤ Σ_l ‖∂_l F‖_∞ |z_l| ≤ C√β|N_k|^{1/2}e^{−τ d_Λ(F, N_k)}‖∇F‖_∞/λ'.
   - No Λ path entropy appears (E3 avoided). The entropy is only over chains of holes, and the percolation estimate pays for it.
4. **Average over V_j** with the corrected percolation factor of E4, giving a rate ~ min(τ', c g^{−2η}/(C w*)^d) with τ' < τ.

The rate τ is then the weighted-floor rate (≤ 0.019 per block with #118's constants), much smaller than M66's figure. Only its positivity matters.
In the window (p = O(1), D15) nothing changes, exactly as M74 says.

## Effect on the CHAIN
- WC (abstract): V. WC on the #118 fiber: V-sketch at huge β, once hypotheses (1).1–5 are written in.
- SCMsf leaf: the move from OPEN to C is justified only via the repaired route above, not via M74's text.
  M74's gluing as written should be marked WRONG (E1, E3) and replaced by the repair, which stays at label C.
- M66 needs the same corrections (E3: τ₁ is not 1.75–3.6; E4: 3^d p → p^{1/3^d}).

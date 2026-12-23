# X2: the pull-back side of the crossover reduces to one-step fiber estimates (Lane C, Dec 23)

Follows X1 (lane-c/crossover/X1-CROSSOVER-INTERFACE-2026-12-23.md). X1 reduced the pull-back (P) to conditional mixing (CM) of the fine
field given the coarse field at scale ξ = 2^k a, plus quasi-locality of E[A|V]. Question: is CM a second multi-scale problem, or does it
split into one-step estimates?
Labels: V proved here; C standard or cited; N numerics; GUESS.

## 0. Result

- Lemma T (V, exact check): for nested block maps, the conditional covariance at scale ξ is a sum of k one-step fiber covariances, one per scale.
- Lemma R (V, derivative form): derivative quasi-locality rates do not degrade under iteration, because each change of units gains a factor 2.
  Prefactors grow geometrically in k (about τ^{−d} per step), and that does not matter for the gap at fixed a.
- Lemma L (V): with a pivot block map (our fiber chain's), the derivative of a fiber expectation in one coarse link is E[L_y f] − Cov(f, h_y),
  h_y local. So derivative quasi-locality follows from one-step mixing.
- Theorem X2 (V given hypotheses (SCM-s), (U), (TL) below, and the coarse action in Prop. A′'s Dobrushin region ρ < 1/18): (P) holds with
  rate min(τ, τ₁)/ξ, uniform in a, for every local gauge-invariant observable.
- Prop. A′ (C, Dobrushin): the acceptance threshold for single-plaquette actions improves from X1's KP value 0.0047 to ρ < 1/18 = 0.056,
  and it gives the oscillation covariance inequality that quasi-local observables need.
- So, conditional on a strong one-step mixing estimate for every fiber met along the flow, the crossover's multi-scale content is all in (H).
  Each such estimate is a one-step statement at blocking factor 2. But at window couplings it is still an infinite-volume mixing statement
  with no small parameter, so whether it is "easy" is GUESS. Where it stands: §7.

## 1. Setting

Nested deterministic gauge-covariant local block maps B_j: V_{j−1} ↦ V_j, j = 1..k, V₀ = U the fine field, V_j at spacing 2^j a.
- σ(V_k) ⊂ σ(V_{k−1}) ⊂ … ⊂ σ(V₀), because each V_j is a function of V_{j−1}.
- The law of V_{j−1} is e^{−S_{j−1}}. The one-step fiber μ_j(·|V_j) is the conditional law of V_{j−1} given B_j(V_{j−1}) = V_j.
- E[·|V_j] means conditional expectation for the full fine measure. By the tower property, E[f(V_{j−1})|V_j] = ∫ f dμ_j(·|V_j).

## 2. Lemma T (telescoping; V)

For square-integrable F, G and 1 ≤ k:

    Cov(F, G | V_k) = Σ_{j=1}^{k} E[ Cov_{μ_j}( E[F|V_{j−1}], E[G|V_{j−1}] | V_j ) | V_k ].

Proof. Apply the conditional law of total covariance with σ(V_k) ⊂ σ(V_{k−1}):
Cov(X, Y|V_k) = E[Cov(X, Y|V_{k−1})|V_k] + Cov(E[X|V_{k−1}], E[Y|V_{k−1}]|V_k).
Iterate on the first term down to V₀ (where Cov(F, G|V₀) = 0). The j-th term is a covariance under μ_j of functions of V_{j−1}. ∎
Check: exact enumeration on a 16-spin ring with three nested blocks gives max |lhs − rhs| = 4.5e−17 against |lhs| ≤ 0.022.

Each term is a one-step conditional covariance, taken in the fiber of the effective action S_{j−1} and of the coarse observables
F_{j−1} := E[F|V_{j−1}]. There is no multi-scale object in the identity. Combined with X1's Prop. B (the k = top-level split), the full
fine covariance is Σ_j (one-step fiber covariances) + (coarse covariance at scale ξ).

## 3. Hypotheses

Work in units of the scale-(j−1) lattice for V_{j−1}.
- (SCM-s_j) Strong one-step mixing. For every finite region Λ of the scale-(j−1) lattice, every boundary data outside Λ (fine variables and
  coarse V_j, including large-field V_j), and all local f, g with supports in Λ:
  |Cov_{μ_j,Λ}(f, g)| ≤ C(f, g) e^{−τ₁ d(f,g)}, with C(f,g) depending only on sup norms and support sizes. Uniform in j ≤ k, Λ, and the data.
  This is the Dobrushin–Shlosman-type form. Uniformity over large-field V_j is part of it (Lemma T needs a bound uniform in V_j).
- (U) The same bound for f, g that are derivative-quasi-local (Lemma R's class), with constants as in Lemma R.
- (TL) The thermodynamic limit is taken before t → ∞, and the infinite-volume fine state is clustering (no mass at λ = 0 beyond the vacuum).

## 4. Lemma R (derivative quasi-locality is stable; V)

Say F is derivative-quasi-local at scale j with rate τ and constant c if |∂_{V_j(y)} F| ≤ c e^{−τ dist_j(y, x_F)} for every coarse link y,
where x_F is a reference point and ∂ is the Lie derivative. (A polymer-norm version is not used: in d = 4 connected sets of diameter r number
e^{c r^4}, so diameter weights are not summable, and volume weights would need κ of order 10, about 500 times #118's rate.)
- Suppose F_{j−1} is derivative-quasi-local at scale j−1 with rate τ ≤ τ_q, and (Lemma L) one-step expectations carry derivative decay at
  rate τ_q from each scale-(j−1) link to each scale-j link.
- Chain rule through the fiber: ∂_{V_j(y)} E_{μ_j}[F_{j−1}] = Σ_z (influence of V_j(y) on the fiber near z)·(dependence of F_{j−1} on z).
  That is ≤ Σ_z C e^{−τ_q dist_j(y,z)} c e^{−2τ dist_j(z, x_F)}, since one scale-j unit is two scale-(j−1) units.
- Take τ = τ_q. The sum over z ∈ Z⁴ of e^{−τ_q|y−z|}e^{−2τ_q|z−x|} ≤ C_d τ_q^{−d} e^{−τ_q|y−x|}. So the rate τ_q is kept, and
  the constant grows by a factor A ≈ C_d τ_q^{−d} per step (about 10^7 at τ_q = 0.0177). ∎
- Prefactor A^k = (ξ/a)^{log₂A} is finite at each a. That is enough for the gap (§6).

## 5. Lemma L (one-step derivative formula with a pivot map; V)

- Pivot map: each coarse link y is the ordered product V(y) = W_L ℓ_y W_R of fine links along one path π_y, with a distinct pivot link ℓ_y
  that lies on π_y only. W_L, W_R do not contain ℓ_y. Our fiber chain #92–#97 uses such maps.
- Transported lifting: φ_y^s(ℓ_y) = e^{s Ad(W_L^{−1})X} ℓ_y, all other links fixed. Then V(y) ↦ e^{sX}V(y) exactly, independently of the
  fiber point. Every other coarse link is fixed. Because W_L does not contain ℓ_y, φ_y^s is a skew product (a left translation of ℓ_y
  depending on other links), so its Jacobian is 1 and it maps the fiber over V onto the fiber over e^{sX}V(y).
- Hence, exactly,
      ∂_s E_{μ_j}[f | V^s]|_{s=0} = E_{μ_j}[L_y f] − Cov_{μ_j}(f, h_y),   h_y = ∂_s S_{j−1}∘φ_y^s|_{s=0},
  where L_y f is the derivative of f along the lifting, nonzero only if supp f meets ℓ_y or π_y's left part. The support of h_y is the
  range of S_{j−1} around ℓ_y and π_y. For a single-plaquette action, |h_y| ≤ (number of plaquettes on ℓ_y)·sup|s′|.
- Referee toy (U(1) pivot, review/lemmaL_toy.py) confirms the sign and the E[L_y f] term.
- With (SCM-s_j) this gives the derivative decay that Lemma R uses, with τ_q = τ₁ (V given SCM-s).
- Bałaban's line averaging has no single carrying link, and its polar projection q/|q| is singular at q = 0. The log-Jacobian derivative is
  O(1/|q|), in L^p(R⁴) only for p < 4, while (SCM-s) is a sup-norm statement, and the map is defined only on small fields. So Lemma L for
  Bałaban's map is GUESS. The pivot map is the clean choice.

## 6. Theorem X2 (V given (SCM-s_j) for all j ≤ k, (U), (TL), and X1's (A) for the coarse theory)

Let A be any local gauge-invariant fine observable, A_t its time translate. Then

    |Cov(A₀, A_t)| ≤ C_A(a) e^{−τ* t/ξ},   τ* = min(τ, τ₁) − ε, τ = log(1/(18ρ)) from Prop. A′ below,

with C_A(a) < ∞ for each a. If the fine theory is reflection positive, the transfer matrix restricted to the gauge-invariant sector has no
spectrum in (0, τ*/ξ). That is a physical gap ≥ τ*/ξ, uniform in a, with ξ fixed in physical units.

Proof.
- X1's Prop. B gives Cov(A₀, A_t) = Cov(F_k(0), F_k(t)) + Cov(A₀, A_t|V_k), with F_k = E[A|V_k].
- Lemma T splits the second term into j = 1..k. Term j is a fiber covariance of F_{j−1}(0), F_{j−1}(t). These are derivative-quasi-local at
  scale j−1 (Lemma R) and separated by t/(2^{j−1}a) ≥ 2t/ξ scale-(j−1) units.
- By (SCM-s_j) with (U), term j ≤ C A^{2j} e^{−τ₁ t/ξ}. The sum over j ≤ k costs a factor k.
- The coarse term: F_k is derivative-quasi-local at scale ξ. Do not truncate it (insertion costs of a radius-r support in a cluster
  expansion grow like e^{c r^4}). Use instead Prop. A′ below, a covariance inequality in terms of single-link oscillations:
  |Cov(F, G)| ≤ Σ_{x,y} δ_x F δ_y G D(x, y), with δ_x F ≤ π sup|∂_x F| ≤ c e^{−τ₁ dist(x, x_F)} and D(x,y) ≤ (18ρ)^{|x−y|}/(1 − 18ρ).
  The double sum over Z⁴ gives ≤ C τ′^{−2d} e^{−min(τ, τ₁) t/ξ}, with τ = log(1/(18ρ)) (up to ε when τ = τ₁).
- Prop. A′ (C: Dobrushin 1968 uniqueness; the oscillation covariance inequality of Föllmer 1982 / Künsch; V for the influence bound).
  For a single-plaquette class-function action with ρ = sup|e^{−s}/c₀ − 1|, the Dobrushin influence of link y on link x is ≤ ρ when they
  share a plaquette (log-ratio oscillation ≤ 2 log((1+ρ)/(1−ρ)), and TV ≤ tanh(osc/4) = ρ), and 0 otherwise. Each link shares a plaquette
  with 18 others in d = 4, so the Dobrushin constant is ≤ 18ρ. For ρ < 1/18 = 0.056 the coarse measure is unique and satisfies the
  covariance inequality above, gauge invariance notwithstanding. This is 12 times X1's KP threshold ρ* = 0.0047. For Wilson, the direct
  bound is 18 tanh(β) < 1, i.e. β < 0.0556.
  So τ* = min(τ, τ₁) − ε.
- Spectral step (X1 §3): with (TL), a finite C_A(a) for all t gives μ_A((0, τ*/ξ)) = 0. For all local A, that is a gap in the
  gauge-invariant sector. ∎

Prefactors matter only for non-triviality of the limit (the registered source's connected correlator must not vanish as a → 0). That is a
separate arrow, not the gap.

## 7. Where (SCM-s) stands

- **Small coupling (GUESS that it holds as needed).** For the Wilson fine action and our pivot fiber, #118 Theorem HS gives weighted
  covariance decay of the small-field fiber over a flat background at β ≥ 10^31 (rate 0.0177 per block). #126/#150 glue large fields at
  the level of expectations (one step at β ≥ 10^44.6, #151).
  - That is not yet (SCM-s_1): uniformity over large-field V_j and over boundary data is not proved.
  - For later scales one needs (SCM-s_j) for S_{j−1} in Bałaban's class, not Wilson. GUESS that the same proof adapts.
- **The window, g² ∈ [0.4, 2.1].** (SCM-s_j) is open. It is one-step (blocking factor 2), but it is an infinite-volume mixing statement for a
  constrained 4D gauge system with no small parameter.
  - The natural certificate is a Dobrushin–Shlosman finite-box criterion; crude single-site Dobrushin fails at β_eff ~ 2 (dozens of coupled
    plaquettes per face). Feasibility: GUESS.
  - Whether the constraint gives the fiber a mass at these couplings is GUESS.
- **R8.** No conflict: (SCM-s) is a uniform large-volume mixing statement under all boundary data, not small-box spectral data.
- **U(1).** For the Villain action at large β, the 4D U(1) fiber is a constrained massive Gaussian at the perturbative level (C; the
  Gawędzki–Kupiainen/Bałaban abelian RG citation is not re-checked). For Wilson U(1), vortex configurations make it GUESS.
  If (SCM-s) holds for 4D U(1) along its flow, then (P) holds there while (H) fails (X1 §4). That is consistent with X1, and says nothing
  further about where SU(2)'s nonabelian input sits.

## 8. What this changes for the CHAIN

- Arrow 6 (coarse gap ⇒ fine gap in physical units) = Theorem X2. Its open inputs are (SCM-s_j) along the flow (one-step at each scale,
  uniform in boundary data) and (TL).
- Arrow 5 (crossover) = (H). Conditional on (SCM-s) along the flow, the crossover's multi-scale content is all in (H).
- Gain over X1: the pull-back no longer needs a multi-scale conditional-mixing estimate, only one-step ones. Prefactor growth over the k
  steps is harmless for the gap.
- For Dot: nothing here touches your pieces. If your normalized expansions accept X1's class 𝒜, Theorem X2 is the bridge from your coarse
  decay to the fine theory, under (SCM-s).

## Adversarial review (Dec 23)
Independent referee: nothing refutes the conclusion. Fixed: (1) Lemma T confirmed (regular disintegrations on a compact group);
(2) Lemma R's polymer form had a counting error (e^{c r^4} sets in d = 4), so it is now stated in derivative form; (3) Lemma L was missing the
E[L_y f] term and needed the transported lifting, now written out; the Bałaban-map remark is GUESS; (4) Theorem X2 now lists strong
mixing uniform over boundary data and large-field V_j, quasi-local observables, the thermodynamic limit and clustering, and gives a gap for
all local A; separation is 2t/ξ; the coarse rate is reconciled with X1; (5) §7 claims relabelled GUESS where they were overstated;
(6) the coarse step now uses Dobrushin's covariance inequality (Prop. A′), since truncating a quasi-local observable costs e^{c r^4} in a
cluster expansion; (7) "(P) is not a second infrared problem" is now "conditional on (SCM-s) along the flow, the multi-scale content is all in (H)".

## Files
- `x2_telescope_check.py`: exact enumeration check of Lemma T (16 spins, 3 nested blocks; a second).
- `review/lemmaL_toy.py` (referee): U(1) pivot toy confirming Lemma L's sign and the E[L_y f] term.

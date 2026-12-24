# X35: replacing uniform (SCM-s) by an annealed hypothesis, and Lemma T's pull-back re-proved (Lane C, Dec 24)

Coordinator queue item 2. Inputs: X2 (Lemma T, L, R, Theorem X2), M50/M66/M74/M75 ((SCM-sf′)+(LF), Lemma WC, holes), X5, Lane B's B25 v2 (compact U(1) fiber chirally
ordered at flux-π V). Script x35_check.py. Labels V; C; N; GUESS. Adversarial review applied (v2): the covariance kernel is restated as an operator bound, the top
step moved to Langevin form (C), the tail estimate redone in M75's hole form, the Z₂-inheritance argument downgraded to GUESS, the schedule relaxed to S ≤ 1/2.

## 0. Result
- Where X2 used the sup over V (§1): (S1) the Lemma-T terms need only FULL expectations; (S2) Lemma L bounds a fiber covariance at FIXED V_j; (S2′) Lemma L needs h_y
  local, but S_{j−1} is the exact (non-local) effective action, so h_y must be taken at the fine level; (S3) Lemma R's chain rule multiplies two V-dependent factors on one
  sample; (S4) Prop A′ (Föllmer) uses sup oscillations of F_k; (S5) C(f, g) depends on sup norms. Only S2, S3 iterate over scales.
- Weakest annealed form that closes (§2): (SCM-a) = L^{r_j} MOMENT bounds, under the actual measure, on the fiber transport velocity Ξ^{(j)} (a genuine random vector field)
  and a weighted L^q → L^s bound on the fiber resolvent 𝓛^{−1} restricted to gradients of gauge-invariant functions, with schedule S := Σ_{j≤k} 1/r_j ≤ 1/2 and rate only
  τ·2^{−(k−j)} needed at step j (in scale-(j−1) units).
- Theorem X35 (C; V for Steps 1–2 given (SCM-a); Step 3 needs a coarse Langevin/Bakry–Émery input that is NOT established): X2's conclusion |Cov(A₀, A_t)| ≤ C_A(a)e^{−τ* t/ξ},
  C_A(a) < ∞ for each a.
- Exact break under plain L¹ annealing (§4): Lemma R's chain rule ∂_yF_j = E_{μ_j}[Σ_z ∂_zF_{j−1}·Ξ_{z,y}] multiplies two functions of the same V_{j−1}; with fixed moment order
  the Hölder exponents run out after finitely many composed steps (step 1 is free since A is smooth). Counterexample to the STEP (V): a = b = Q·1_E with ‖a‖₁ = ‖b‖₁ = e^{−cd},
  E[ab] = e^{+c′d}. A model-level counterexample (per-step L¹ mixing at every scale, no fine clustering) is OPEN, so "does not imply" is not claimed.
- What the schedule needs (§5, M75 hole form): with per-hole factor M, the L^r rate is −(1/r)·log(2d(e^{−rτ₁} + M^r p_j)). If M > 1 (DERIVATIVE quantities can amplify in holes),
  the schedule (r_j growing at least like (k−j)^{1+δ}) needs log(1/p_j) ≳ r_j log M, faster than asymptotic freedom's log(1/p_j) ~ g_j^{−2η}, so the fine-scale tail FAILS. If M = 1
  (influences in COUPLING/TV form, crossed freely, M66/M74), it closes iff the window large-field density is below the entropy threshold p < 1/(2d) = 1/8 per block, with
  τ_max = 0.51, 0.27, 0.08 for p_window = 0.02, 0.05, 0.1 (x35_check.py; growth exponent η barely matters). So the annealed route must be run in coupling form, and it is
  (SCM-sf′)+(LF) again with the window bottleneck p_window < 1/8.
- Lane B (§5): compact U(1) at flux-π V is chirally ordered, so its fiber influence does not decay there; annealed (SCM-a) for U(1) then turns on the flux-π density in U(1)'s
  coarse measure. No contradiction either way (U(1) never reaches the coarse Dobrushin regime). Not huge.

## 1. The sup uses in Theorem X2
- (S1) Prop B + Lemma T: Cov(A₀, A_t) = Cov(F_k(0), F_k(t)) + Σ_{j≤k} E[Cov_{μ_j}(F_{j−1}(0), F_{j−1}(t) | V_j)], full expectation. No sup used. (V)
- (S2) Lemma L: ∂_s E_{μ_j}[f | V^s]|₀ = E_{μ_j}[L_y f] − Cov_{μ_j}(f, h_y) at fixed V_j; X2 bounded the covariance by (SCM-s) at that V_j.
- (S2′) Lemma L's h_y = ∂_s S_{j−1}∘φ_y^s is local only for a local action. S_{j−1} is the exact effective action of scale j−1 (non-local). Fix: lift to the fine field (compose the
  pivot liftings down to scale 0), so h_y is the derivative of the local Wilson action along the composed lifting, and the fiber is the fine fiber over V_j.
- (S3) Lemma R: the pointwise bound at step j is the input of step j+1.
- (S4) Prop A′: Föllmer's δ_x = sup oscillation of F_k.
- (S5) C(f, g) from sup norms.

## 2. The annealed hypothesis (SCM-a)
- Velocity (V that it exists in finite volume: the pivot fiber is a connected product of compact groups with smooth positive density, so the fiber generator 𝓛 has a gap on
  mean-zero functions and Ξ_{·,y} := (lifting direction) − ∇𝓛^{−1}h̃_y, h̃_y = h_y − E_{μ_j}h_y, is a well-defined random vector field): ∂_{V_j(y)}E_{μ_j}[f | V_j] =
  E_{μ_j}[Σ_z ∂_z f·Ξ_{z,y} | V_j]. Hypothesis: ‖Ξ^{(j)}_{z,y}‖_{L^{r_j}(μ)} ≤ C e^{−τ_j d(z,y)}.
- Covariance: Cov_{μ_j}(f, g | V_j) = E_{μ_j}[⟨∇f, ∇𝓛^{−1}g̃⟩ | V_j] (Helffer–Sjöstrand / integration by parts; 𝓛^{−1} is an OPERATOR, not a random matrix). Hypothesis
  (resolvent form): for g with ‖∂_w g‖_{L^q(μ)} ≤ e^{−ϑ d(w, x_g)}, ‖(∇𝓛^{−1}g̃)_z‖_{L^s(μ)} ≤ C e^{−min(ϑ, τ_j) d(z, x_g)}, with 1/s = 1/q + 1/r_j (gradients of gauge-invariant g only;
  the gauge zero modes sit in that restriction).
- Schedule: S = Σ_{j=1}^{k} 1/r_j ≤ 1/2, τ_j ≥ τ·2^{−(k−j)}, uniformly in k.
- (TL) as in X2. Every bound is an average over the actual measure; nothing is required at a single V.

## 3. Proof
p_0 = ∞, 1/p_j = 1/p_{j−1} + 1/r_j (so p_j ≥ 2). 𝒟_j(p, ϑ, c): ‖∂_{V_j(y)}F‖_{L^p} ≤ c e^{−ϑ d_j(y, x_F)}.
- Step 1 (Lemma R in L^p; V given (SCM-a)). Jensen then Hölder: ‖∂_yF_j‖_{p_j} ≤ Σ_z ‖∂_zF_{j−1}‖_{p_{j−1}}‖Ξ_{z,y}‖_{r_j}. With d_{j−1} = 2d_j and X2's convolution bound
  (valid for very different rates): F_j ∈ 𝒟_j(p_j, ϑ_j, A_jc_{j−1}), ϑ_j = min(2ϑ_{j−1}, 2τ_j) − δ_j (scale-j units). Take δ_j = ε m_j/j² with m_j the step's rate, so the
  total rate loss is a convergent product, and A_j ≤ C_d(δ_j m_j)^{−d}; Π A_j ≲ 2^{O(dk²)}, finite at each a (the first draft's A_j ≤ C_d ε^{−d} was wrong; harmless).
  F_{j−1} has rate ≥ (1−ε)τ2^{−(k−j)} in scale-(j−1) units.
- Step 2 (Lemma T terms; V given (SCM-a)). E|Cov_{μ_j}(F_{j−1}(0), F_{j−1}(t)|V_j)| ≤ Σ_z ‖∂_zF_{j−1}(0)‖_{p_{j−1}}‖(∇𝓛^{−1}F̃_{j−1}(t))_z‖_{p′}, with exponents
  2Σ_{i<j}1/r_i + 1/r_j ≤ 2S ≤ 1. Separation 2^{k−j+1}t/ξ units, rate ≥ (1−ε)τ2^{−(k−j)}, so ≤ C Π_{i≤j}A_i² e^{−(1−ε)τ t/ξ}; summing over j costs k.
- Step 3 (top term; C, input NOT established). Föllmer's inequality needs sup oscillations, so it must be replaced. Route: coarse Langevin dynamics under a POINTWISE weighted
  Bakry–Émery condition (Ricci + Hess S_k ≥ κ in a weighted norm; SU(2)'s positive Ricci curvature helps, U(1) has none). Then ∇P_s is a differentiable flow with |∇P_sF| ≤
  e^{−κs}P_s|∇F| pointwise, stationarity gives L^p bounds with no exponent loss, and Cov(F, G) = ∫₀^∞ E[Γ(P_sF, G)]ds (with G, not P_sG) gives decay at min(κ-rate, τ). Heat-bath
  Glauber only gives Lipschitz (sup) bounds, which reinstates S4. (D-W) at ρ < 1/18 is not established either: Prop A′ is a TV influence bound, not W₁.
- Step 4 (spectral; as X2 §6). ∎ (C overall: Steps 1–2 are V given (SCM-a); Step 3 needs the coarse Bakry–Émery input; the 2/p_k ≤ 1 requirement there is met by S ≤ 1/2.)

## 4. The exact break under plain (L¹) annealing
- The step: Step 1's Hölder. With a fixed moment order r for every j, 1/p_j = Σ_{i≤j}1/r grows past 1 after r composed steps (the first step is free because p_0 = ∞).
  The chain rule multiplies ∂F_{j−1} and Ξ^{(j)} on the SAME sample V_{j−1}; nothing makes them independent.
- Counterexample to the step (V; x35_check.py, exact + Monte Carlo): a = b = Q·1_E, P(E) = e^{−(2c+c′)d}, Q = e^{(c+c′)d}: ‖a‖₁ = ‖b‖₁ = e^{−cd}, E[ab] = e^{c′d}. This breaks the
  composed bound at the second step.
- Why the two factors could be large on the same rare V (GUESS): where a frustrated or large-field cell degenerates the fiber floor, Ξ is large (resolvent ~ 1/floor) and the
  previous F has its steep transition there. Inheritance of such cells across scales is exact for U(1) (abelian Stokes: coarse flux = product of fine fluxes) but NOT for
  SU(2) (sign tr of a product is not multiplicative), so for SU(2) the coincidence of rare events across steps is a guess.
- A model-level counterexample is OPEN.

## 5. What the schedule needs (hole form), and Lane B
- M75 hole form: off holes the influence decays at τ₁ per block; each hole block contributes a factor M; a block is a hole with probability ≤ p_j (uniform conditional
  bound). The L^r norm along paths gives rate −(1/r)·log(2d(e^{−rτ₁} + M^r p_j)) (X5's correction of M50: holes are not rare events of probability e^{−cd} per path).
- M > 1 (derivative/velocity quantities, which can amplify in holes): the schedule forces r_j ≳ (k−j)^{1+δ} at fine scales, so one needs log(1/p_j) ≳ (k−j)^{1+δ}log M, while
  asymptotic freedom gives log(1/p_j) ~ g_j^{−2η} ~ (k−j)^η with η < 1. The fine-scale tail FAILS. (The first draft's single-event model hid this.)
- M = 1 (influences in coupling/TV form, holes crossed freely, M66/M74): rate ≈ (1/r)log(1/(2d(e^{−rτ₁} + p_j))) and choosing r_j ≈ c_j2^{k−j}/τ with c_j = log(1/(2dp_j)) gives
  S = Σ_m τ2^{−m}/c_{k−m} ≤ 1/2 iff τ ≤ τ_max; this needs p_window < 1/(2d) = 1/8 and gives τ_max = 0.51, 0.27, 0.08 for p_window = 0.02, 0.05, 0.1 (one-loop g² from 2.1,
  p_j = p_w^{(g_w²/g_j²)^η}, η = 0.5–0.9). So the annealed route has to be written in coupling form (Lemma WC-type couplings with a.s. displacement, M74), and then it is
  (SCM-sf′)+(LF) with the window bottleneck p_window < 1/8. D15's window vortex density is O(1); whether the large-field BLOCK density is below 1/8 at blocking factor 2 is the
  open number (N would settle it).
- Lane B (B25 v2): compact U(1) at flux-π V is chirally ordered, so influences do not decay there; (SCM-a) for U(1) turns on whether flux-π cells are below threshold in its
  coarse measure. No contradiction either way: U(1)'s flow never reaches the coarse input of Step 3, so Theorem X35 proves nothing for U(1). For SU(2), (SCM-a) needs either
  fiber mixing at frustrated V (B25's SU(2) null tests within 2σ, N) or sparse frustrated blocks. GUESS: the first is the nonabelian lead.

## 6. For the board
- Theorem X35 (C): X2's pull-back holds with uniform (SCM-s) replaced by L^{r_j} moment bounds (velocity Ξ; resolvent restricted to gauge-invariant gradients) under the actual
  measure, schedule Σ1/r_j ≤ 1/2, rate τ2^{−(k−j)} at step j. Steps 1–2 V given that; the top step needs a coarse pointwise Bakry–Émery input (not established; Föllmer/Glauber
  reinstates a sup). Sup uses: S1 none; S2/S2′/S3 become Hölder in Lemma R with fine-level h_y; S4 moves to the coarse dynamics.
- Plain L¹ annealing breaks at Lemma R's chain rule (two factors on one sample); counterexample to the step: ‖a‖₁ = ‖b‖₁ = e^{−cd}, E[ab] = e^{c′d}. Model-level counterexample OPEN.
- Hole form: with per-hole amplification M > 1 the fine-scale tail fails against asymptotic freedom; with M = 1 (coupling form) it closes iff the window large-field block
  density is < 1/8 (τ_max 0.51/0.27/0.08 at p = 0.02/0.05/0.1). So annealing must be done in coupling form, and it is (SCM-sf′)+(LF) again.

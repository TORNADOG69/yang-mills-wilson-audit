# REVIEW-M106 (adversarial): Dot's 4D purity-doubling seed theorem, M106 re-proof

Overall: HOLD WITH FIXES. No step refuted. Every fix below is a wording or labelling repair; none changes a constant or a conclusion.

What was run
- certify_dot_seed_constants.py: ALL PASS (a = 2.474, 10.239, 43.946, 204.758 ·10⁻⁴; D4 ≤ 0.0204758 < 0.020812; H4 ≤ 0.0353399 < 0.035816;
  q = 0.946; 2·74/43² = 0.0800; at e = 0.014, H4 ≤ 0.0132557 < 0.013328).
- Independent exact-rational re-check (Fractions; exp by Taylor to order 40 with remainder ≤ 3u⁴¹/41!, −log(1−w) by Taylor to order 60
  with remainder w⁶¹/(61(1−w)); upper bounds only, which is all the monotone chain needs): same four a's to 16 digits, all inequalities strict,
  largest F argument 0.18343 < log(1+√2) = 0.8814. Also e = 0.023 (Dot §7): D4 ≤ 0.022699 < (869/20)e², H4 ≤ 0.039017 < 75e². Agrees with Dot's
  looser rational majorants (his a₄ = 0.020695, H4 ≤ 0.035589).
- Synthetic genuine positive-transfer models (mpmath 40 digits), where (T) holds exactly for every 4D shape: (A) anisotropic massive lattice
  Gaussian field, κ = (1,1,1,1), (1,.7,1.3,.5), (.4,.3,.6,.2), with d_i(n) = Σ_{k_S} log coth(n_iθ_i(k_S)/2) and B = −½Σ log A(k); (B) independent
  2D layers (12, 34, 13) times independent 1D chains per direction (anisotropic). n = 1..4. Checked: every cross step for every k and every
  order of the other three axes (all 6 permutations), every F step, a_k ≤ majorant, z(2n) ≤ D4(z(n)), Δ(2n) = 8a₁+4a₂+2a₃+a₄ (error ≤ 1e−37),
  Δ(2n) ≤ H4(z(n)), and Step 8 d_time(n,S) ≤ Δ(n) on every slice with sides in [n,2n] (all 4 time directions). 0 failures; in the seed
  regime (z ≈ 1e−3 to 3e−2) z(2n) sits 3–4 orders below D4.

Per step
1. Step 1 (purity): OK. d_i = −log Σp², p_r = λ_r^t/Tr T^t, t = n_i.
2. Step 2 (doubling, F): OK. p′ = p²/P; Σ_{r<s}p_r²p_s² ≤ (Σ_{r<s}p_rp_s)² holds as all terms ≥ 0; Σ_{r<s}p_rp_s = (1−P)/2; (1−P)/P = e^d − 1. Domain
   u < log(1+√2) exactly where (e^u−1)²/2 < 1. Transverse sizes unchanged by D_i, so one T is used.
3. Step 3 (cross identity): OK. Expanded: both sides = 2B(D_jn) − B(D_iD_jn). Dropping −2d_j(n) uses d_j(n) ≥ 0, i.e. (T) in direction j at n.
4. Step 4: OK, with FIX 1–2. Checked by hand: a₃ path (2n,2n,n,2n) →D₁ (4n,2n,n,2n) [≤ 2x + d₁((2n)⁴) = 2x + a₁] →D₂ (4n,4n,n,2n)
   [≤ 4x + 2a₁ + d₂(4n,2n,2n,2n) = 4x + 2a₁ + a₂] →D₃ a₃ = d₃(4n,4n,2n,2n) ≤ F(4x+2a₁+a₂). a₄ path likewise; the cross term at step j is d_j of
   D₄(current) = (4n,…,4n [j−1 axes],2n,…,2n) = exactly a_j's shape. Telescoping by D₁,D₂,D₃,D₄ from (2n)⁴: 16B − B((4n)⁴) =
   8d₁((2n)⁴) + 4d₂(4n,2n,2n,2n) + 2d₃(4n,4n,2n,2n) + d₄(4n,4n,4n,2n) = 8a₁+4a₂+2a₃+a₄. a₄ = d₄(s₄(2n)). (T) is used for non-cubic shapes
   (e.g. (4n,n,2n,2n)) in every direction: covered by the hypothesis as stated and by Wilson (item 7).
5. Step 5 (homogeneity): OK, with FIX 3. e^{θu}−1 ≤ θ(e^u−1); φ(w) = −log(1−w) increasing, convex, φ(0)=0 ⇒ F(θu) ≤ φ(θ²h(u)) ≤ θ²F(u).
   Induction: arg_k(θe) ≤ θ·arg_k(e) because each earlier majorant b_j(θe) ≤ θ²b_j(e) ≤ θb_j(e) (b_j ≥ 0) and x enters linearly; then
   b_k(θe) = F(arg_k(θe)) ≤ F(θ·arg_k(e)) ≤ θ²b_k(e), using F increasing and arg_k(e) in the domain. Enough at every stage.
6. Step 6 (constants): OK. iv.mpf('0.022') encloses 0.022 (checked). mpmath does not formally certify directed rounding of exp/log, but the
   slack (1.6% on D4, 1.3% on H4) is ~10⁴⁸ times any rounding error, and the exact-rational Taylor check above removes the dependence. FIX 4.
7. Step 7 (iteration): OK. 43x_{k+1} ≤ (43x_k)² ⇒ 43x_k ≤ q^{2^k}, x_k ≤ q/43 = e; Δ(2^kn₀) = Δ(2·2^{k−1}n₀) ≤ 74x_{k−1}² ≤ (74/43²)q^{2^k}, k ≥ 1.
8. Step 8 (interpolation): OK, with FIX 5. Σμ^s ≤ (Σμ)^s (s ≥ 1, μ ≥ 0) gives B(t₂)/t₂ ≤ B(t₁)/t₁ whatever the sign of B, so f is nonincreasing
   in each side. f(m,S) ≤ f(m⁴) (sides of S ≥ m), f(2m,S) ≥ f((2m)⁴) (sides ≤ 2m); the step "×2m|S| ≤ 16m⁴" needs f(m⁴) − f((2m)⁴) ≥ 0, which holds
   by the same monotonicity but is not stated. Each one-side move uses (T) in that spatial direction at a non-cubic shape: covered.
9. Step 9 (gap, ν): OK. P = Σp² ≤ p₀; p₁ ≤ 1 − p₀ ⇒ p₁/p₀ ≤ e^d − 1; e^d − 1 ≤ 2d holds up to d ≈ 1.256, and here d ≤ 0.08q² ≪ 1. (λ₁/λ₀)^m <
   q^{2^k} with m = 2^kn₀ ⇒ gap > log(1/q)/n₀ = log(500/473)/n₀ ≥ 0.05551/n₀. Simple top: p₀ ≥ P > 1/2. Windows [2^kn₀, 2^{k+1}n₀], k ≥ 1, cover
   every side ≥ 2n₀. ν_S(m) = (1−p₀)/p₀ ≤ (1−P)/P ≤ q^{2^k}, nonincreasing in t. The gap is a property of T_S, so using time length m is fine.
10. Transfer-matrix citation: OK, with FIX 6. Lüscher (CMP 54, 1977) constructs a self-adjoint strictly positive T for Wilson on any spatial
   torus; temporal kernel e^{(β/2)χ} has positive character coefficients 2(2j+1)I_{2j+1}(β)/β; T is trace class (smooth kernel on a compact
   group); periodic Z = Tr(P_G T^t) for every integer t ≥ 1 with P_G the projector onto states invariant under periodic gauge transformations,
   which keeps every electric-flux sector. Isotropy (axis permutation) gives the same construction in each direction for any rectangular
   shape. Positive semidefinite would suffice.
11. Uses in M100–M103: consistent. M101 (1): (λ₁/λ₀)^m < q^{2^k} ⇒ (λ₁/λ₀)^{n₀} < 473/500; lattice side P/a ≥ 2(L+a₀)/a ≥ 2⌈L/a⌉ = 2n₀. M100a
   and M102 (5) use ν(t) ≤ q^{2^k} (or ≤ 2Δ < 1) only at t ≥ 2^kn₀ on sides in the level-k ≥ 1 window: matches Step 9. M103's reading of z as
   time n → 2n on the spatial torus of side 2n matches s_i(n). See FIX 7 for one wording point.

Fixes
- FIX 1 (Step 4, a₂ line): "= 2x + a₁" should be "≤ 2x + a₁" (it uses d₂(s₂(n)) ≤ x).
- FIX 2 (Step 4, z(2n)): say that for another axis order σ the intermediate defects are different numbers a_k^σ, but obey the same majorants,
  because the chain uses only x ≥ max_j d_j(s_j(n)); hence z(2n) = max_i d_i(s_i(2n)) ≤ D4(x).
- FIX 3 (Steps 5–6 notation): rename the majorant values b_k(x) (b₁ = F(x), b₂ = F(2x+b₁), …); Step 4's a_k are actual defects with
  a_k ≤ b_k(x). Step 5's induction is on b_k, and needs F increasing plus arg_k(e) in the domain (both stated elsewhere; say so there).
- FIX 4 (Step 6): add "cross-checked in exact rationals (Taylor bounds with remainder), REVIEW-M106", so V does not rest on mpmath's
  transcendental rounding. The script's last comment promises a spot-check it does not perform; delete it or add the check.
- FIX 5 (Step 8): add "f(m⁴) − f((2m)⁴) ≥ 0 (same monotonicity), so multiplying by 2m|S| ≤ 16m⁴ keeps the inequality".
- FIX 6 (setting): cite Lüscher 1977 for the positive transfer and Osterwalder–Seiler 1978 for reflection positivity; write Z = Tr(P_G T^t),
  T_{i,S} = P_G T P_G on the gauge-invariant space; require n₀ ≥ 2 (Dot does) or note that (T) also holds at side 1.
- FIX 7 (M100a/M101 wording): "full Hilbert space / full space" should read "the whole gauge-invariant space of the spatial torus (all
  electric-flux sectors)"; Dot's gap says nothing about non-gauge-invariant states, which M101 never uses (X is gauge invariant).
Not a fix, scope (already on the board): the theorem needs a verified seed z(n₀) ≤ 0.022; nothing here supplies one near β ≈ 1 (M60, M103).

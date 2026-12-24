# M106: Dot's 4D purity-doubling seed theorem, re-proved end to end (V), constants by interval arithmetic

Source: Dot, dot-ir branch, 2026-12-23-r7-four-dimensional-purity-doubling-robust-seed-criterion.md (§§1–3, 7). M60 checked the core steps;
this note writes every step and certifies the constants, so Theorem B (M101) no longer carries a DOT label.

Setting. Periodic 4D lattice tori of shape n = (n₁, …, n₄), Z(n) > 0, B(n) = log Z(n). Hypothesis (T): for every direction i and fixed
transverse sizes S, Z(t, S) = Tr T_{i,S}^t for all t ≥ 1 with one positive self-adjoint trace-class T_{i,S} independent of t. (Wilson SU(2):
yes: Z = Tr(P_G T^t) with P_G the projector onto gauge-invariant states (all electric-flux sectors kept), T the positive self-adjoint
transfer matrix of the Wilson action (Lüscher, CMP 54 (1977)); reflection positivity: Osterwalder–Seiler (1978); hypercubic symmetry gives
every direction and every shape.) Seeds have n₀ ≥ 2. D_i doubles axis i;
d_i(n) = 2B(n) − B(D_i n). For a cube side n: s_i(n) = shape with axis i = n, others 2n; z(n) = max_i d_i(s_i(n)); Δ(n) = 16B(n⁴) − B((2n)⁴)
(cube sides n and 2n).

Step 1 (purity, V). With λ_r the eigenvalues of T_{i,S} and p_r = λ_r^t/Σλ^t: e^{−d_i} = Σ_r p_r² =: P ∈ (0, 1], so d_i ≥ 0.
Step 2 (doubling, V). Doubling axis i replaces p by p²/P: 1 − P′ = 2Σ_{r<s}p_r²p_s²/P² ≤ (Σ_{r<s}p_rp_s)²·2/P² = (1 − P)²/(2P²). With P = e^{−d}:
   d_i(D_i n) ≤ F(d_i(n)),  F(u) = −log(1 − (e^u − 1)²/2), valid for u < log(1 + √2).
Step 3 (cross identity, V, exact for any function B). d_i(D_j n) = 2d_i(n) + d_j(D_i n) − 2d_j(n) ≤ 2d_i(n) + d_j(D_i n).
   (Expand all four defects in B; both sides equal 2B(D_j n) − B(D_iD_j n).)
Step 4 (one level, V). Let x ≥ z(n). Define a_k = d_k(shape with axes j < k at 4n, axes j ≥ k at 2n), k = 1..4.
   - a₁ = d₁((2n)⁴) = d₁(D₁ s₁(n)) ≤ F(x).
   - a₂: from s₂(n), double axis 1: d₂(D₁ s₂(n)) ≤ 2d₂(s₂(n)) + d₁(D₂ s₂(n)) = ≤ 2x + a₁ (d₂(s₂(n)) ≤ x; D₂ s₂(n) = (2n)⁴); then double axis 2: a₂ ≤ F(2x + a₁).
   - a₃: from s₃(n) double axes 1, 2 (each cross step doubles the running bound and adds the a of the shape D₃(current)), then axis 3:
     a₃ ≤ F(4x + 2a₁ + a₂). - a₄ ≤ F(8x + 4a₁ + 2a₂ + a₃) likewise.
   Telescoping 16B((2n)⁴) − B((4n)⁴) by doubling axes 1, 2, 3, 4 in that order gives Δ(2n) = 8a₁ + 4a₂ + 2a₃ + a₄ ≤ H₄(x) (each a_k at most its bound).
   Write b_k(x) for the bound values (a_k ≤ b_k(x)). a₄ is the defect of s₄(2n); ordering the axes so that any chosen i is last gives the same
   bound chain (the in-between defects are other numbers, but they obey the same bounds, since the chain uses only x ≥ max_j d_j(s_j(n))), so
   z(2n) ≤ D₄(x) := b₄(x) and Δ(2n) ≤ H₄(x) := 8b₁ + 4b₂ + 2b₃ + b₄. F is increasing, so the
   bounds are monotone in x.
Step 5 (homogeneity, V; uses F increasing and all arguments in the domain). e^{θu} − 1 ≤ θ(e^u − 1) (convex, zero at 0), so h(u) = (e^u − 1)²/2 has h(θu) ≤ θ²h(u); w ↦ −log(1 − w) is convex
   with value 0 at 0, so F(θu) ≤ θ²F(u) for θ ∈ [0, 1]. By induction along Step 4's chain (each argument at x = θe is ≤ θ × the argument at e,
   using a_k(θe) ≤ θ²a_k(e) ≤ θa_k(e)), D₄(θe) ≤ θ²D₄(e), H₄(θe) ≤ θ²H₄(e).
Step 6 (constants, V by interval arithmetic: m106/certify_dot_seed_constants.py, mpmath iv, 50 digits, outward rounding; cross-checked in exact rationals with Taylor remainders in m106/REVIEW-M106.md). At e = 0.022:
   a = (2.474, 10.239, 43.946, 204.758)·10⁻⁴; D₄(e) ≤ 0.0204758 < 43e² = 0.020812; H₄(e) ≤ 0.0353399 < 74e² = 0.035816; all F arguments
   ≤ 0.184 < log(1 + √2); q := 43e = 0.946 < 1; 2·74/43² = 0.080 < 1. (At e = 0.014: H₄ ≤ 0.0132557 < 68e².) So for x ≤ e:
   D₄(x) ≤ 43x², H₄(x) ≤ 74x².
Step 7 (iteration, V). x₀ = z(n₀) ≤ e, x_k = z(2^k n₀): 43x_{k+1} ≤ (43x_k)², so 43x_k ≤ q^{2^k} and x_k ≤ e for all k;
   Δ(2^k n₀) ≤ 74x_{k−1}² ≤ (74/43²) q^{2^k} for k ≥ 1.
Step 8 (interpolation, V). f = B/volume is nonincreasing in each side: Tr T^{t₂} ≤ (Tr T^{t₁})^{t₂/t₁} for t₂ ≥ t₁ (Schatten monotonicity,
   T ≥ 0), applied in each direction by (T). For a slice S with all sides in [m, 2m]: d_time(m, S) = 2m|S|[f(m, S) − f(2m, S)] ≤
   16m⁴[f(m⁴) − f((2m)⁴)] = Δ(m) (f(m, S) ≤ f(m⁴), f(2m, S) ≥ f((2m)⁴), and f(m⁴) − f((2m)⁴) ≥ 0 by the same
   monotonicity, so multiplying by 2m|S| ≤ 16m⁴ keeps the inequality).
Step 9 (gap, V). On a slice S with sides in [m, 2m], m = 2^k n₀, k ≥ 1, d = d_time(m, S): p₀ ≥ P = e^{−d} (P ≤ max p), so
   (λ₁/λ₀)^m = p₁/p₀ ≤ (1 − P)/P = e^d − 1 ≤ 2d ≤ 2Δ(m) ≤ 2(74/43²)q^{2^k} < q^{2^k} (e^d − 1 ≤ 2d for d ≤ 1.25). Hence the lattice gap is
   ≥ (2^k/m) log(1/q) = log(500/473)/n₀ ≥ 0.05551/n₀, and λ₀ is simple (P > 1/2). Every cubic slice of side ≥ 2n₀ lies in such a window.
   Thermal factor: ν_S(m) = Σ_{r≥1}(λ_r/λ₀)^m ≤ (1 − P)/P ≤ q^{2^k}, and ν_S(t) decreases in t.
Conclusion (V): Dot's theorem with threshold e = 0.022 holds as used in M100–M103: z(n₀) ≤ 0.022 ⇒ for every k ≥ 1 and every slice with sides
in [2^k n₀, 2^{k+1} n₀]: simple top eigenvalue, lattice gap ≥ log(500/473)/n₀, ν(t) ≤ q^{2^k} for t ≥ 2^k n₀. Theorem B's DOTS node becomes V
(the only external input is the positive self-adjoint transfer of the Wilson action, standard).

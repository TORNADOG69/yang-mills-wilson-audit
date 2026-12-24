# X36: one-step fiber mixing for d = 3 SU(2) at one window coupling, smallest block, explicit finite-box criterion (Lane C, Dec 24)

Coordinator queue item 3. Setting: d = 3 SU(2) Wilson, β₃ = 3.0 (inside X33's window, a_{1/2} ≈ 0.57–0.76 at β₃ 3–6, and the one place a finite box is runnable), blocking factor 2,
pivot map (coarse link V(X, μ) = U(X, μ)U(X+μ̂, μ), X even). Scripts x36_dobrushin.py, x36_fiber_ds.py, x36_cv.py (x36_analyse.py, x36_split.py are the withdrawn first-draft estimators). Labels V; C; N; GUESS.
Adversarial review applied: conventions and gauge fixing confirmed; pivots removed from ∂Λ; estimator replaced by a cross-validated one with a null control.

## 0. Result
- Gauge-fixed coordinates (V): set the first half of every coarse path to 1 (gauge at the midpoint sites), so the pivot equals V; at each face- and body-centre site set one
  link pointing back along its first odd direction to 1. This fixes the fiber's gauge freedom completely (coarse sites are not fiber symmetries: they move V). The fiber is
  then a product of SU(2) Haar measures on the remaining links times e^{−S_Wilson} with V and the boundary frozen; each free link sits in 4 plaquettes; on the 4³ periodic
  test lattice, 112 of 192 links are free, with 5–11 free neighbours each.
- Criterion 1, single-link Dobrushin (C): C_xy = sup TV between the link-x conditional laws (von Mises–Fisher on S³) when one staple changes. At the case R = 0 (the other
  three staples cancel), a′ = −a, the TV has a closed form (1D quadrature, checked by the referee): 0.8592, 0.9395, 0.9899 at β₃ = 3, 4, 6. Row sum ≥ 11 × 0.859 = 9.45
  (≥ 4.3 for the least-connected link) at β₃ = 3. Threshold 1. FAILS by an order of magnitude. Label C because realizing R = 0 needs a choice of V and data (the
  sup is over those too). Failing a sufficient condition says nothing about mixing itself.
- Criterion 2, Hamming Dobrushin–Shlosman on the smallest box (two blocks per side): Λ = the 76 free links of [0, 4]³, ∂Λ = the 72 FREE links outside Λ sharing a
  plaquette with it (pivots are V, a parameter of the fiber, not spins; the first draft wrongly counted 30 pivots). DS needs Σ_{y∈∂Λ} k_y < |Λ|, with k_y the sup over
  single changes at y of the Hamming–Kantorovich distance on Λ, which is ≥ Σ_x TV_x. So D(Λ) := (1/|Λ|) Σ_y sup_r Σ_x TV_x(r) < 1 is necessary (V, the inequality chain).
  Cross-validated lower bound (x36_cv.py): per y, choose ONE rotation and per x one test set {⟨u_x, m_x⟩ > t} or the mean test on the first half of the chain; estimate
  Σ_x(P′(A_x) − P(A_x)) linearly on the second half; block jackknife on the total; null control by circularly shifting the reweighting factors (destroys the signal).
      seeds 11/12/13 (40000 samples, three independent V at β₃ = 3):  D_free ≥ 1.343 ± 0.017, 1.326 ± 0.017, 1.373 ± 0.019   (nulls −0.005, 0.045, 0.009, each ± 0.017)
      seeds 1/2/3 (16000 samples):                                       1.124 ± 0.028, 1.129 ± 0.028, 1.224 ± 0.027   (nulls 0.015, 0.027, −0.038)
  3σ-safe lower bounds 1.28–1.32 at 40000 samples. So the Hamming DS criterion FAILS on the smallest box, in these gauge-fixed coordinates (N: statistical, at typical V and
  data; the true DS sup over V and data is larger still). The mean-only test gives only ≈ 0.63, so the result needs set-type test functions. The first draft's numbers
  (3σ-cut 0.94–1.00, point estimates 1.7–2.2) were noise-inflated (max over rotations taken inside the sum over x, and biased norms) and are withdrawn.
- Decay profile (N, soft beyond distance 2 where values are 1–2× the null floor): typical-data influence per pair 0.11 (adjacent), 0.03, 0.010, 0.0025 at distance ≈ 1.4, 2,
  2.7 fine units. Every free link of the smallest box is within one fine spacing of a face (38 at 0.5, 38 at 1.0), which is why the box fails.
- What this says: at the smallest block size the fiber at β₃ = 3 is not certifiable by single-link Dobrushin (≥ 9.45) or by Hamming DS on the smallest box (≥ 1.29).
  A larger box would push typical-data numbers down, but a typical-data number below 1 is only a lower bound and certifies nothing; certification needs the sup over coarse
  data, which is X35's issue (frustrated / large-field V). So the bottleneck at the smallest box is size, and beyond it the sup over V. Stopped here: going further is
  box-size tuning (constant-tightening). The DS numbers depend on the coordinates (this gauge) and the single-site metric (Hamming).
- Not huge.

## 1. Details
- Fiber conditional of a free link u: density ∝ exp(β⟨u, K⟩) on S³, K = Σ_p conj(staple_p) over its 4 plaquettes (quaternion form; ½tr = q₀). Heat bath: u = a·K̂ with a₀
  sampled ∝ √(1 − a₀²)e^{κa₀}, κ = β|K|; checked by the full-lattice plaquette ⟨½tr U_p⟩ = 0.624 at β₃ = 3, L = 8.
- Single-link TV: sup over the other three staples R (including the cancelling case R = 0) and over the changed staple a → a′, by search (300 trials) with 4·10⁵-point Monte Carlo
  integration on S³. A found configuration gives a lower bound on the sup, so the Dobrushin row sums are lower bounds (rigorous up to the Monte Carlo integration error,
  ≲ 0.01; realizability of R = 0 by actual link values is C).
- Box influences: one full-lattice configuration per seed (L = 8, 250 heat-bath sweeps), gauge-fixed, then the box fiber run with everything outside frozen. For each boundary
  link y and each of 9 rotations r ∈ {π/2 about ±e_i, π about e_i}, the changed law by reweighting with w = exp(β Σ_{p∋y}(Re(r q_y S_p) − Re(q_y S_p))), kept only if the effective
  sample size ≥ 300. Test functions: indicator sets {⟨u_x, m_x⟩ > t}, t on a 10-point grid in [−0.9, 0.9], or ⟨u_x, m_x⟩/2 (range 1); TV ≥ E′f − Ef for any f with range in an
  interval of length 1. Selection (rotation per y, m_x, t_x) on samples 1..N/2, estimation on N/2..N, 10-block jackknife on the total.
- Conventions (referee check): Re(q_l·S) equals ½tr of the plaquette to 4e−16 for all four link positions; the vMF sampler matches I₂(κ)/I₁(κ) at κ = 0.3, 3, 9; gauge fixing is
  a forest rooted at the even sites (legitimate tree fixing, Haar preserved, fiber gauge fully fixed); pivots frozen at V.
- Data: seeds 1–3 at 16000 samples, seeds 11–13 at 40000 samples (different V each).

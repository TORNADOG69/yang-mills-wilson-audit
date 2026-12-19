# MBE track: a multiscale Bakry–Émery lemma that would close route 1, and what exists of it

Date 2026-12-20. Inputs (read as data): Nonabelian-Inputs-Map-2026-12-20.md (NA, route 1 = "RG-BE"),
Shen-Zhu-Zhu-Shear-2026-12-20.md (SZZ track), fiber notes on `research/fiber-*` (#92-#99, #115-#126, #145-#151,
multistep interface, later-steps tree). Labels: **PROVED** (argument here), **STANDARD** (cited; [v] statement read
this session, [m] from memory, re-check), **CHECKED** (numerics, scripts here), **GUESS**, **OPEN**.
Scripts: `check_endgame_hessian.py`, `hess_fast.py`, `flux_scan.py` (numpy only; run with `python3 -B`).

## 0. Summary
* MBE is stated in §2 as four hypotheses (fiber BE, large-field gas, transfer, endgame BE). Together they give a
  Poincaré constant P_0 <= C 4^{k*} in fine units, i.e. a Langevin gap ~ (2^{k*} eps)^{-2} in physical units.
* The repo proves the tree-level fiber BE at every step and the interacting one at a single step, for beta >= 10^44.64.
  It does not touch transfer, iteration or the endgame. Free U(1)^3 satisfies hypotheses 1 to 3. The whole nonabelian
  content therefore sits in hypothesis 4 and in the running of beta from about 10^44 down to 0.1.
* New and small (§4): **Lemma E**, PROVED. It is a Bakry–Émery endgame criterion for any local effective action
  S = sum c_g Re Tr U_g, with constant A(S) = sup_e sum_{g ∋ e} |c_g| len(g) n_g(e). For the plain Wilson action this is
  SZZ's 1 - 12 beta. The table gives the windows for improved actions. Lemma E' is the polymer version in the repo's
  Lemma P norms. **H8** (GUESS, CHECKED): the sharp Hessian constant is 8 beta, not 12 beta, attained at pi-flux. If it
  holds, the endgame window widens to beta_repo < 1/8.

## 1. Objects in the repo's language
* Lattice eps Z^4 with periodic side L_phys/eps. Level-k lattice: 2^k eps Z^4, block factor 2. U^(k) are level-k
  links, built by Bałaban-type averaging U^(k+1) = Av(U^(k)) (#78/#80 conventions).
* Block measures: mu_k(dU^(k)) ∝ exp(-S_k(U^(k))) prod dHaar, with mu_0 = Wilson with weight e^{(beta/2) Re Tr U_p}.
  The disintegration is exact: mu_k = ∫ mu_k^fib(· | U') mu_{k+1}(dU'), with U' = U^(k+1).
* Fiber F_k(U') = {U^(k) : Av U^(k) = U'}. Coordinates: comb gauge, closed-form pivots (#92), 45 fiber links per
  block, b = sqrt(beta_k) a with a in su(2) exponential coordinates.
  Fiber potential: V_k(b; U') = S_k(U(b; U')) - sum_e log w_e - sum_l log h(|a_l|). Here w_e is the pivot weight
  (512 at flat) and h = (sin s/s)^2 is the Haar density.
* Effective action ansatz (Lemma P hypothesis (E), multistep-interface note): S_k = beta_k W + E_k + (large-field gas).
  E_k is a polymer sum analytic on a polydisc R_E, with norms eps_0 and eps_w.
  Running: beta_{k+1} = beta_k - 0.2575 + O(1/beta_k) per doubling. This is the one-loop SU(2) value 8 b_0 ln 2,
  b_0 = 22/(48 pi^2), STANDARD [m] (Bałaban CMP 109 (1987) 249 for the rigorous small-field version).
* Gradients at level k are taken in the bi-invariant metric |X|^2 = -Tr X^2 on each level-k link. In this metric
  Ric(SU(2)) = 1: SU(2) is S^3 of radius sqrt 2 (PROVED, a one-line check). This agrees with SZZ's
  (alpha(N+2)/4 - 1) at N = 2.

## 2. Statement: Multiscale Bakry–Émery lemma (MBE). The conjunction is OPEN; it is the target, not a result
Fix beta_0 = beta(eps) along the mesh sequence, with asymptotic-freedom tuning. Let k* = k*(eps) be the first step
with beta_{k*} <= beta_IR. There are constants lambda_f, gamma, kappa > 0, C < ∞ and summable eps_j, all independent of
eps and L, such that:
* **(MBE-1) Fiber BE, k < k*.** On the good set G_k (all fiber links small field, pivots on the + root), for every
  admissible U': Hess_b V_k + beta_k^{-1} Ric >= lambda_f. The weighted (Combes–Thomas) version holds too:
  Herm(psi Hess_b V_k psi^{-1}) >= lambda_f/2 with psi = e^{gamma x_0}.
* **(MBE-2) Large fields.** Bad blocks at step k carry activity <= e^{-a(beta_k)} with a(beta_k) -> ∞ as
  beta_k -> ∞. They form a KP-convergent gas whose rate satisfies Prop R's condition (kappa > gamma_s/2), so the gas
  can be re-expanded at level k+1. This is Bałaban's hierarchical large-field regions.
* **(MBE-3) Transfer.** For gauge-invariant F, tau_k := sup |grad' E_k[F|U']|^2 / E_k[|grad F|^2 | U'] satisfies
  tau_k <= 4 e^{eps_k}. Here grad' is measured in level-(k+1) units, and the sup runs over F and U' in the good set,
  with polymer dressing outside it.
* **(MBE-4) Endgame BE.** At level k*, on the torus of side L_phys/(2^{k*} eps): Ric - Hess S_{k*} >= kappa on
  every configuration. Lemma E or E' (§4) gives a checkable sufficient condition.

**Conclusion** (PROVED given MBE-1 to MBE-4 in product form, via Lemma TS iterated):
P_0 <= sum_{k<k*} (prod_{j<k} tau_j)/lambda_f + (prod_{j<k*} tau_j)/kappa <= C' 4^{k*}/min(lambda_f, kappa).
So the Langevin gap is >= c (2^{k*} eps)^{-2}, which is O(1) in physical units because 2^{k*} eps ≈ l_IR.
Turning this into spatial clustering at rate ~ 1/l_IR, and then L0 / Prop EQ for F(H)/B(H), is SZZ Cor 4.11-type
work with LSI and finite speed: EXT/OPEN. MBE-2 makes P_0 a dressed statement, not a pure curvature one; see §3.
**U(1) sanity check** (PROVED at the level of mechanisms): the free U(1)^3 limit has the same fiber Hessian K (K is
color-diagonal, #95), so it satisfies MBE-1 and MBE-2 trivially. The Gaussian block spin gives tau ≈ 4 (scaling,
GUESS, not computed). MBE-4 fails for U(1) at every k: beta does not run and Ric(S^1) = 0. This is consistent with
the Abelian-Gapless obstruction. **All the nonabelian content of MBE is in reaching beta_{k*} <= beta_IR, and in MBE-4.**

## 3. (a) What the repo's one-step results give. All at a single step and flat background unless noted
| MBE piece | repo result | status | beta |
|---|---|---|---|
| MBE-1 floor, tree level, step 0 | H = D*D >= 0.1047 (left inverse, 32^4 grid), true 0.112 (#151) | PROVED, one double-precision step | any |
| MBE-1 floor, tree level, every step n | H_{Q_n} >= H_W >= 0.1047, top <= 24,659 (Q_n >= W #172, Q_n <= (pi/2)^12 W #173; later-steps note) | PROVED (tree level) | any |
| MBE-1 interacting | Hess V >= K - delta on small field, delta = C_act t/(1-3t) + C_J/beta (#96 Thm 1); C_act loose by ~10^10 | PROVED | delta small needs beta >~ 10^31 |
| MBE-1 weighted | Herm(psi M psi^-1) >= (sqrt l0 - (cosh g - 1)4.32)^2 - sinh^2 g (4.32)^2; RW1 rate 0.07, K 155.9 (#151); later steps CHECKED 0.092 -> 0.27 at rate 0.1 | PROVED step 0; CHECKED n <= 4 | — |
| Covariance decay on fiber | weighted Helffer–Sjöstrand: Cov <= e^{-gamma d}/lambda' ‖grad F‖‖grad G‖ (#118 Thm HS) | PROVED | gamma 0.02 (old floor) to 0.07 (#151) per block |
| MBE-2, one step | bad block cost rho^2/1422 (#93); Gaussian normalization (#95); good/bad decoupling (#96 Thm 2); forest bookkeeping (#150) | PROVED, one step | full one-step route: **beta >= 10^44.64** (#151) |
| Interface | Lemma P (F1-F6 survive analytic E_k), Prop R (iterates iff kappa > gamma_s/2); iterable parameters at 10^41.47 (multistep-interface branch) | PROVED | 10^41.17 to 10^41.47 |
| Curvature term | Haar factor -2 log(sin s/s) is the chart image of Ric > 0; its Hessian in b is in [0, 1/beta] (#96 proof) | PROVED | negligible at beta >> 1 |
**Reading:** at beta >= 10^41 the fiber BE comes from the action, i.e. the Gaussian floor. The nonabelian curvature
term is O(1/beta). MBE-1 as proved is therefore an abelian-quality statement. Nothing in it can know about the endgame.

## 4. (b) What is missing, and the literature
1. **(O1) Output form** (OPEN; multistep-interface §4). Write mu_{k+1}'s action as beta_{k+1} W + E_{k+1}, analytic in
   the coarse field. This needs background analyticity of the fiber covariance and extraction of the beta shift. It is
   also exactly what defines tau_k in MBE-3: d/dU' of the fiber law. **The repo has no transfer estimate at all.**
2. **(O2) Large fields across steps** (OPEN): MBE-2 beyond one step.
3. **Iteration length.** From beta = 10^44.64 to beta_IR ~ 0.1 is about **1.7·10^45 doublings** at 0.2575 per step.
   This is fine only if every constant is uniform in k and every error is summable (Bałaban's structure). The
   one-step theorem itself stops being valid once beta_k drops below its threshold (~10^41 to 10^44, set by the crude
   C_act; even optimistically, #118 item (4) puts it at ~10^11).
4. **The intermediate regime** beta ∈ [~0.1, threshold]. The SU(2) crossover is at beta ≈ 2.2-2.6. No method controls
   it. Lemma E needs beta_IR < 1/12 for the Wilson form (1/8 under H8) and smaller for improved actions. **This gap is
   the Millennium problem in this language.** MBE restates it; it does not shrink it.
5. **Metastability caution.** STANDARD-unrefereed [v abstract and summary]: J. Piazza, H. Shen, "Log-Sobolev inequality
   for 2D SU(N) lattice gauge theory at all couplings", arXiv:2610.35286 (Oct 2026). They prove a volume-uniform LSI in
   2D by a two-scale disintegration with Bakry–Émery for the marginal and Holley–Stroock for the blocks. They state
   that the constant cannot be beta-uniform (an example with an LSI constant >~ beta^{1/3}, from non-minimizing
   critical points), and that conditioning in d >= 3 produces nonlocal loops. Together with the repo's Prop O (no
   global analyticity of the fiber density), this means MBE-1 can only hold on G_k, and MBE-2 has to be a polymer
   statement, not a curvature one.

Literature status:
* Bałaban's program (STANDARD [m]): CMP 109 (1987) 249 and 116 (1988) 1 (small-field effective actions, coupling
  renormalization, cluster expansions); CMP 122 (1989) 175, 355 (large-field R operation). Result: UV stability of the
  4D finite-volume partition function. No IR end, no gap. The rigorous exposition for scalar fields is J. Dimock,
  "The renormalization group according to Balaban" I-III, arXiv:1108.1335, 1212.5562, 1304.0705 [v ids].
* Multiscale Bakry–Émery (STANDARD [v]): R. Bauerschmidt, T. Bodineau, B. Dagallier, "Stochastic dynamics and the
  Polchinski equation: an introduction", Probab. Surveys 21 (2024), arXiv:2307.07619, **Thm 3.6**. Hypothesis:
  Ċ_t Hess V_t Ċ_t - ½ C̈_t >= λ̇_t Ċ_t along the Polchinski flow V_t = -log E_{C_t} e^{-V_0(·+ζ)}. Conclusion:
  LSI with 1/γ = ∫ e^{-2λ_t} dt. V_0 need not be convex.
  Applications [v ids]: high-temperature spin systems arXiv:1712.03676 (Bauerschmidt–Bodineau, J. Funct. Anal.);
  continuum sine-Gordon arXiv:1907.12308; φ^4_2, φ^4_3 arXiv:2202.02295 and near-critical Ising arXiv:2202.02301
  (Bauerschmidt–Dagallier).
  **arXiv:1902.04074, named in the brief, could not be confirmed as a Bauerschmidt–Bodineau paper. Do not cite it.**
  No gauge-theory application is known to me. No gauge-covariant Polchinski decomposition for nonabelian lattice
  fields is known to me (OPEN; Gribov / gauge fixing).
* Two-scale criterion for block decompositions (STANDARD [v title/venue]): N. Grunewald, F. Otto, C. Villani,
  M. Westdickenberg, Ann. IHP Probab. Stat. 45 (2009) 302. Also F. Otto, M. Reznikoff, J. Funct. Anal. 243 (2007) [m].

## 5. (c) Concrete new sub-lemmas
**Lemma TS (two-scale Poincaré). PROVED** (a standard argument; close to GOVW and Otto–Reznikoff). Let
mu(dx dy) = e^{-V} on X × Y (product chart, flat metric). Suppose Hess_xx V >= lambda_f on every fiber, the marginal nu
satisfies Poincaré with constant P_nu, and ‖Hess_xy V‖ <= B. Then
P_mu <= 1/lambda_f + (1 + B^2/lambda_f^2) P_nu.
*Proof.* Var F = E Var(F|y) + Var_nu(E[F|y]). The first term is <= E|grad_x F|^2/lambda_f by Brascamp–Lieb. Next,
w·grad_y E[F|y] = E[w·grad_y F | y] - Cov(F, w·grad_y V | y). By Helffer–Sjöstrand with A >= lambda_f,
|Cov| <= (B/lambda_f) ‖grad_x F‖_{L2(mu_y)}. Then apply Cauchy–Schwarz. ∎
*Use and limit.* This is the per-step inequality behind the MBE conclusion, with tau_k = 1 + B^2/lambda_f^2. With the
repo's numbers, lambda_f = 0.1047 and B ~ 176 (only a placeholder: Gershgorin of K; the real B is the coarse-field
Hessian, which is O1 and not computed), it gives tau ≈ 2.8·10^6 per step against the ≈ 4 that MBE-3 needs. **The
HS-covariance transfer loses six orders per step.** So MBE-3 cannot come from Lemma TS with crude B. It needs the exact
cancellation built into the Polchinski criterion (the −½ C̈ term) or the block-spin scaling, i.e. a genuine
computation of d/dU' at tree level from #172's Q_n. That computation is the next small item (OPEN, feasible).

**Lemma E (endgame BE for loop actions). PROVED.** Let S = sum_g c_g Re Tr U_g over closed lattice loops g (any sign of
c_g, length len(g), n_g(e) = number of traversals of edge e). Let mu ∝ e^{S} prod dHaar on SU(2)^E with
|X|^2 = -Tr X^2. Then |Hess S(v,v)| <= A(S)|v|^2 with A(S) = sup_e sum_{g ∋ e} |c_g| len(g) n_g(e). If A(S) < 1, then
Bakry–Émery holds with K = 1 - A(S). This gives LSI(2/K) and Poincaré(1/K) on every finite torus, uniformly in volume
(Bakry–Émery on a compact manifold; SZZ Cor 4.4, STANDARD [v]).
*Proof.* Take the geodesic Q_e(t) = e^{tX_e}Q_e. The exponential chart at Q is normal for the bi-invariant metric, so the
Riemannian Hessian is f''(0). For a loop, U_g(t) = e^{tZ_1}···e^{tZ_l} U_g with Z_i = ±Ad(·)X_{e_i} and |Z_i| = |X_{e_i}|.
Inverse links give Q^{-1}e^{-tX}, which has the same form. f''(0) is a sum over i, j of Re Tr(W Z_i W' Z_j W'') with
unitaries W, so |f''| <= sum_{i,j} |Z_i|_HS |Z_j|_HS = (sum_i |Z_i|)^2 <= l sum_i |X_{e_i}|^2. Sum over g. Then
Hess(-S) + Ric >= (1 - A)|v|^2. ∎ For S = (beta/2) sum_p Re Tr U_p (repo convention), A = (beta/2)·4·6 = 12 beta, which
reproduces SZZ's K_S = 1 - 12 beta (CHECKED by enumeration, script line (1)).
**Lemma E' (polymer endgame). PROVED** (the argument of Lemma P part (1)). If S_{k*} = sum_X S_X, each S_X gauge
invariant and analytic on the polydisc of radius R per link coordinate around every real configuration (not only small
field), then A <= 2 m · sup_e sum_{X ∋ e} |X| sup|S_X| / R^2 (Cauchy plus Schur, m = 3 coordinates per link). So MBE-4
reduces to **2 m eps_w(S_{k*}) / R^2 < 1 at gamma_s = 0**, a statement in the repo's own norm. The difference from
Lemma P is that the polydisc must surround every real configuration, large fields included.

Windows from Lemma E (CHECKED counts on a 5^4 torus: 6 plaquettes and 18 rectangles of size 1x2 per edge), with
S = (beta/2)[c0 Σ plaq + c1 Σ rect], c0 = 1 - 8 c1:
| action | c1 | A(S) | BE window |
|---|---|---|---|
| Wilson | 0 | 12 beta | beta < 0.0833 (= SZZ 1/12) |
| tree-level Symanzik | -1/12 | 24.5 beta | beta < 0.0408 |
| Iwasaki | -0.331 | 61.65 beta | beta < 0.0162 |
| DBW2 | -1.4088 | 223.3 beta | beta < 0.0045 |
RG-improved actions have negative c1 and pay |c1| twice, so the endgame asks *more* of the flow than plain Wilson does.

**H8 (sharp Hessian constant). GUESS, CHECKED.** For the 4D SU(2) Wilson action, sup_Q λ_max(Hess S)/beta = 8 =
(1/2)·4d, not 12. It is attained at the Z_2 pi-flux configuration (every plaquette = -1), where Hess S = (beta/2)·(the
frustrated curl-curl form, top eigenvalue 16). Evidence, computed with exact finite-difference Hessians:
* L = 2 and L = 4 tori: identity 0; pi-flux 8.000; Haar samples 3.8 to 4.3; random quaternion-group configurations
  up to 4.4; random-move ascent from pi-flux, Haar and quaternion starts never exceeds 8.000.
* Uniform abelian flux theta = 2 pi k/16 in all 6 planes (L = 4): λ_max/beta rises monotonically from 0 to 8 as theta goes 0 -> pi.
* All values are <= A = 12 (Lemma E).
If H8 holds, the Wilson endgame window is beta_repo < 1/8 (+50% over SZZ). This is sharp for pointwise Bakry–Émery
with Ric = 1, because pi-flux attains 8. A proof needs a covariant bound sum_p [-|w_p|^2 cos θ_p - sin θ_p <C_p, N_p>] <= 16|v|^2
(w_p = covariant curl, C_p = sum_{i<j} [Z_i, Z_j], U_p = cos θ_p + sin θ_p N_p). Per-plaquette Cauchy–Schwarz
only gives 24. **OPEN, small.** Not huge: it moves strong coupling only.

## 6. Status table
| item | label |
|---|---|
| MBE statement (MBE-1..4) and its Poincaré conclusion via iterated Lemma TS | statement; conclusion PROVED given hypotheses |
| MBE-1 tree level all steps (floor 0.1047, top 24,659) | PROVED (repo) |
| MBE-1 interacting, MBE-2, one step at beta >= 10^44.64 (iterable 10^41.47) | PROVED (repo, one double-precision step) |
| MBE-3 transfer; O1, O2; iteration over ~1.7e45 steps; intermediate beta | OPEN |
| MBE-4 via Lemma E / E' | PROVED criterion; whether RG delivers A(S_{k*}) < 1 is OPEN |
| H8 (8 beta sharp, window 1/8) | GUESS, CHECKED (L = 2, 4; flux families; ascent) |
| Lemma TS crude transfer 2.8e6 vs needed 4 | PROVED inequality; B value placeholder (GUESS) |
| arXiv:1902.04074 attribution | not confirmed |

## Handoff (Codex Astra 2)
* Proved here: Lemma E, Lemma E' (endgame Bakry–Émery for any loop or polymer effective action), Lemma TS. Checked: H8.
* Open next, smallest first:
  (i) prove H8 (covariant curl-curl bound 16);
  (ii) compute the tree-level transfer tau_0 for the flat fiber from #80/#172 kernels (Gaussian d/dU' of the
  fiber mean), to see whether it is ≈ 4;
  (iii) O1.
* Run: `python3 -B check_endgame_hessian.py 2 20` (~1 min); `python3 -B hess_fast.py 4 25` (~6 min);
  `python3 -B flux_scan.py 4` (~1 min).

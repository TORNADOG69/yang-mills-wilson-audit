# R1G: two-slice / Dirichlet-form route to (R1) for 4D SU(2): what closes, what provably cannot

20 Dec 2026, R1G track. Labels: PROVED, STANDARD (cited), CHECKED (numerics, not proof), GUESS, OPEN. No gap claim.
Inputs: R1-Autocorrelation-2026-12-21.md (Lemma J, Prop FF, (GA)), Mark-Entropy-Bound-2026-12-21.md (Cor D3, c_0),
Joint-Face-Tail (Thm CB entropy ball). Setting: periodic Wilson SU(2), weight exp(beta sum_p t_p), t_p = ReTr U_p/2,
d_p = 1 - t_p in [0,2], isotropic torus side L = period P, N = L^4 sites; S local, gauge invariant, mean zero.

## 0. Summary
1. **Identity (PROVED).** 1 - rho_1 = E_vac(S_0 - S_1)^2/(2 Var S) is the Dirichlet form of the ground-state (Doob)
   chain. It is an identity, so the suggested route is exactly as hard as (R1); no slack is gained.
2. **No-go for the Brascamp-Lieb/Poincare increment bound (PROVED, Gaussian model).** For a source of Wick degree k the
   BL/Poincare increment bound is exactly k times the true increment, so the route gives rho_1 >= 1 - k(1 - rho_1):
   vacuous unless rho_1 > 1 - 1/k. Plaquette sources have k = 2 and rho_1 ~ 0.019: the route gives nothing, at any beta,
   L, even where the measure IS Gaussian. CHECKED (heat bath 6^4, beta 4/8/16): even the EXACT one-link conditional
   variance is only 0.55 Var(d_p), so the local versions of the route give rho_1 >= (something <= -0.26): vacuous.
3. **What does close (PROVED, L-uniform, explicit):** free energy f = log Z/N = 6 beta - (9/2) log beta + O(1) both sides
   (Lemma FE), hence <d_p> <= 5.63/beta; single-link variance lower bound Var(d_p) >= 3.7e-3 beta^{-2}(1 - 5.63/(beta-1.67))
   (Lemma VL); so Mark Cor D3's c_0 = log(||S||^2/E S^2) <= 2 log beta + 7 (was GUESS) for any source with an exposed link.
4. **eps <= E_* uniformly in L: OPEN.** It is strictly stronger than (R1) (eps >= gamma), depends on the whole UV
   spectral tail of S Omega, and is not controlled by any finite set of slice correlations. Recommended target instead:
   spectral weight sigma_S([0, Lambda]) >= c (Lemma TR), equivalent in strength to (R1) up to constants.

## 1. The exact identity. PROVED (standard Doob transform)
T > 0 self-adjoint, strictly positive kernel (Osterwalder-Seiler), top eigenvalue lambda_0 = e^{-E_0}, eigenvector
Omega > 0. Doob kernel p(x,dy) = T(x,y) Omega(y) dy/(lambda_0 Omega(x)): Markov, reversible for pi(dx) = Omega(x)^2 dx.
T~ = Omega^{-1}(T/lambda_0)Omega on L^2(pi), H~ := -log T~ = (H - E_0) transported. For f in L^2(pi):
  <f,(1 - T~)f>_pi = (1/2) int int pi(dx) p(x,dy) (f(x) - f(y))^2
                   = (1/(2 lambda_0)) int int Omega(x) T(x,y) Omega(y) (f(x) - f(y))^2 dx dy = (1/2) E_vac (f(U_0) - f(U_1))^2,
with (U_0,U_1) adjacent slices of the infinite-time vacuum path measure (ring P: replace by E_P, g(0) - g(1)).
So 1 - rho_1 = E(S_0 - S_1)^2/(2 Var S) and eps = <S,H~S>_pi/<S,S>_pi. With sigma_S the spectral measure of H~ in S:
  rho_1 = int e^{-lam} dsigma_S,  1 - rho_1 = int (1 - e^{-lam}) dsigma_S <= eps = int lam dsigma_S.
Lemma TR (PROVED, one line): rho_1 >= e^{-Lambda} sigma_S([0,Lambda]) for every Lambda; Jensen gives e^{-eps}.
Remark (PROVED-level): the sequence g(n) = int e^{-n lam} dsigma determines sigma (Hausdorff), but g(0..m) for finite m do
not bound int lam dsigma (add weight w at lam = M: changes g(n >= 1) by O(w e^{-M}), eps by wM). So eps is not a
two-slice (or m-slice) quantity; Lemma TR's sigma_S([0,Lambda]) is the natural local target.

## 2. Prop NG (no-go for the increment route). PROVED in the Gaussian model; CHECKED for SU(2)
(a) Gaussian case. x ~ N(0, Sigma) (the linearized, gauge-fixed field of R1 §3 on the full ring), f in the k-th Wiener
chaos (Wick degree exactly k). Ornstein-Uhlenbeck: E[grad f^T Sigma grad f] = k Var f exactly (chaos k is the eigenspace
k of the OU generator). Brascamp-Lieb for this measure IS the Poincare inequality Var f <= E[grad f^T Sigma grad f], so for
f = S_0 - S_1 (degree k if S is) the BL increment bound is k E(S_0 - S_1)^2 = 2k(1 - rho_1) Var S, and the route yields
  rho_1 >= 1 - k(1 - rho_1)   (true, but vacuous unless rho_1 > 1 - 1/k).
For quadratic f = x^T Q x directly: Var f = 2 tr(Q Sigma Q Sigma), E grad^T Sigma grad = 4 tr(Q Sigma Q Sigma), ratio 2.
Lower bounds on Var S do not rescue it: Cramer-Rao type bounds give <E grad S, (E Hess)^{-1} E grad S> = 0 for centered
quadratic S, and the true ratio Var S/(BL increment) is already fixed above. With k = 2, rho_1(Gauss) = 0.019 (R1 §3,
CHECKED): BL route gives rho_1 >= -0.96. Any non-Gaussian refinement can only add error terms.
(b) SU(2) with local conditioning. Split E(S_0 - S_1)^2 = E Var(S_1|G) + E(E[S_1|G] - S_0)^2, G = sigma(all but the links of
supp S at t = 1). If the first term is bounded BL-style with the degree-2 loss factor 2 (sharp by (a)), the bound is
>= true increment + E Var(S_1|G), so the route gives <= rho_1 - E Var(S_1|G)/(2 Var S) <= rho_1 - E Var(S_1|G_l)/(2 Var S)
(G_l ⊇ G: one link free). If instead Var S is lower-bounded by a one-link conditional variance (the only L-uniform tool,
Lemma VL), even the EXACT increment gives <= 1 - 2(1 - rho_1) Var S/(2 E Var(S|G_l)).
CHECKED (mc_cv.py, 6^4, 300 sweeps, exact vMF conditional variance for link U_0(x) of the (0,1) plaquette):
| beta | <d_p> (3/(4b)) | b^2 Var d_p | rho_1 | Inc/Var = 2(1-rho_1) | Var/E Var(d|rest_l) |
| 4 | 0.2007 (0.1875) | 0.404 | 0.024 | 1.952 | 1.83 |
| 8 | 0.0965 (0.0938) | 0.387 | 0.023 | 1.954 | 1.81 |
| 16 | 0.0474 (0.0469) | 0.380 | 0.019 | 1.962 | 1.81 |
So the two variants give <= 0.02 - 1/(2*1.81) = -0.26 and <= 1 - 1.96*1.81/2 = -0.77. The suggested route ("increment
<= C E|grad S|^2/beta_eff, Var >= c E|grad S|^2/beta, ratio O(1)") needs C/c <= 2(1 - c') with true C/c = 2(1 - rho_1)
= 1.96: relative precision ~2% on both constants, L-uniformly. It cannot give (R1).
Same-scale bounds (both Theta(beta^{-2}) uniformly in L) ARE provable (§3) but only yield c_0, not rho_1.

## 3. What is proved uniformly in L
**Lemma FE (free energy). PROVED.** For beta >= 1, even L, N >= 4.5 log beta + 16:
  6 beta - 4.5 log beta - 20.86 <= f(beta) <= 6 beta - 4.5 (1 - 1/L) log beta - 0.677 (1 - 1/L).
Upper: bound spatial plaquettes by e^{beta}; temporal gauge on all temporal links except slice t = L-1 (a forest, exact);
bound that slice's 3N/L temporal plaquettes by e^{beta}; each spatial-link chain is then a product of L - 1 independent
increments, each int e^{beta ReTr W/2} dW = a_0 = 2 I_1(beta)/beta <= sqrt(2/pi) e^beta beta^{-3/2}
(I_1(x) < e^x/sqrt(2 pi x): STANDARD, CHECKED 40 digits on [1e-3, 1e5]). Lower: Thm CB's maximal-tree ball, radius
delta^2 = 3/(32 beta): every plaquette angle <= 4 delta, t_p >= 1 - 8 delta^2, Haar(ball) >= (2/(3pi)) delta^3 (1 - delta^2/5)
(constant 19.80, +0.06 for the (1 - delta^2/5)^3, +1 for the extra tree link at the stated N).
**Cor FE. PROVED.** f convex, f'(beta) = 6(1 - <d>) (isotropic torus: all plaquettes equivalent), so with beta' = 0.13 beta,
  <d_p> <= (f(beta) - f(beta'))-bound  =>  <d_p> <= 5.63/beta + 0.86 log(beta)/(L beta).   (true: 0.75/beta, CHECKED)
**Lemma VL (variance lower bound). PROVED (explicit constants computed, consts.py).** Fix a link l of plaquette p. Given all
other links, u = U_l has density prop. to exp(beta <u, a>) on S^3 (a = conj of the staple sum, |a| = |A| <= 6) and
d_p = 1 - <u, w>, |w| = 1. Writing t = <u, a_hat>, s = kappa(1 - t), kappa = beta|a|, density of s prop. e^{-s} s^{1/2}
(1 - s/(2kappa))^{1/2} on [0, 2kappa]. Two-point bound Var s >= P(s <= 1.05) P(s >= 3.3)(2.25)^2 >= c_1 = 0.1337 for kappa >= 10,
so Var(t) >= c_1/kappa^2; transverse Var <u, e_perp> = E sin^2/3 >= 0.353/kappa >= c_1/kappa^2. Hence for kappa in [10, 6 beta]
  Var(d_p | rest) >= c_1/(36 beta^2).   (CHECKED sharp form: kappa^2 Var_par -> 3/2, min(Var_par, Var_perp) decreasing.)
|A| >= Re(uA) = 6 - sum_{q ni l} d_q, so P(beta|A| < 10) <= 6<d>/(6 - 10/beta) <= 5.63/(beta - 1.67) by Cor FE. Total variance:
  Var(d_p) >= E Var(d_p | rest) >= 3.71e-3 beta^{-2} (1 - 5.63/(beta - 1.67))  (beta >= 8, L >= log beta), uniformly in L.
CHECKED: true beta^2 Var = 0.38-0.40, so the bound is a factor ~100 low but has the right scale and no L.
**Cor C0. PROVED.** If S = sum_p c_p d_p has an exposed link (in exactly one plaquette p* of supp c; true for one plaquette,
any planar smear such as 2x2; false for closed surfaces), Var S >= c_{p*}^2 Var(d_{p*} | rest) as above, and
||S - ES||_inf <= 2||c||_1. Thus c_0 = log(||S||_inf^2/Var S) <= 2 log beta + log(||c||_1^2/c_{p*}^2) + 7.0 + o(1),
L-uniform. This upgrades Mark Cor D3's "c_0 = O(log beta + log N_sm) (GUESS, needs a variance lower bound)" to PROVED for
exposed-link sources (log N_sm enters through ||c||_1/c_{p*}). Upper moment, for the record: E d_p^2 <= (8(20.5 +
4.5 log beta)/beta)^2 (1 + o(1)) from Thm CB's tail (PROVED, vacuous below beta ~ 200), so Var S = Theta~(beta^{-2}).

## 4. Status of the requested bound eps <= E_*
- OPEN for 4D SU(2), beta >= beta_1, uniformly in L. Not reachable by §2-type local arguments (Prop NG).
- PROVED in the Gaussian model and flat-background mixtures (R1 Prop FF): sigma_S supported in [0, k w_max], so
  eps <= k w_max = 2 arccosh 7 = 5.27 for plaquette sources, all beta, L.
- PROVED but useless: for each fixed L, eps < infinity (log operator monotone, T >= e^{-c beta L^3} K, -log K ~ j log j on
  representation j); the bound is extensive (Mark §6).
- Reduction (GUESS-level, not proved): eps <= E_* would follow from (GA) PLUS uniform integrability of lam under sigma_S;
  (GA) alone gives only rho_1 via finitely many g(n). For Cor D3 one needs only rho_1, so Lemma TR's target
  sigma_S([0, Lambda]) >= c is the right weaker statement: it is implied by (GA) at Lambda = 2 w_max + 1 (CONDITIONAL on GA),
  and it implies rho_1 >= c e^{-Lambda}.
- Heat-bath consistency: rho_1 = 0.019-0.024 (beta 4-16, this track) matches vf-wt 0.019-0.020 and Gaussian 0.019.

Files (r1g_20261221): vmf.py (Bessel/vMF variance checks), consts.py (c_1, FE constants), mc_cv.py (heat bath, copy of
vf-wt mc_rho1.py conventions + exact conditional variance), mc_b{4,8,16}.out. Run: python3 vmf.py; python3 consts.py;
OMP_NUM_THREADS=1 python3 mc_cv.py 6 8 300 3.

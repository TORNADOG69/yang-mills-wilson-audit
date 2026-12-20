# Thermal-scale derivative bounds for the registered forecast h = E[S|C]  (DH track)

20/21 Dec 2026. Labels PROVED / STANDARD / CHECKED / GUESS / OPEN. No mass-gap claim. Inputs read (as data): #283 §1
(marked folded deficit, needs ||X^j h|| <= C beta^{j/2} ||h||), Mark-Entropy note §1 (h = E_mu[S|C], |h| <= ||S||_inf),
#cut-angular-ellipticity (existing quotient bounds ||Dm||^2 <= C beta^2 R_k, ||D^2 m||^2 <= C beta^4 R_k).

## 0. Summary
1. PROVED exact derivative formula (D1): X_i h = E[X_i S|C] + beta Cov(h', X_i t_p | C), h' = one-step-inward forecast.
2. PROVED j=1 bound: ||grad_e h||^2_mu <= beta^2 E|h'-h|^2 (1-t_p^2) <= beta^2 (||h'||^2 - ||h||^2) (Pythagoras).
3. PROVED sup-norm thermal bound ||grad_e h||^2 <= 44 beta ||S||_inf^2 (L >= log beta). It is USELESS for #283: fed into
   #283 §1 it reproduces the trivial bound E|h|^2(1-t_p^2) <= ||S||_inf^2 E(1-t_p^2); relative loss Lambda_inf ~ e^{tau gamma}.
4. PROVED j=2 formula (D2) and bound ||X^2 h||^2 <= 2beta^2 E|h'-h|^2 + 2beta^4 E|h'-h|^2|B|^4 (B = centered force).
5. PROVED obstruction to naive absorption into #283 §1 (coefficient 5/2 > 1). Reduction: thermal j=1,2 bounds follow
   from two joint inputs (I1) innovation-marked force moments, (I2) O(1) relative one-step innovation. (I2) PROVED in the
   one-cut stationary model by log-convexity; OPEN for antipodal two cuts. (I1) OPEN (GUESS: Gaussian constant ~3).
6. CHECKED (U(1) rotor ring toy): every inequality holds; the j=1 bound is tight within factor ~3.

## 1. Setting (as #283, Mark-Entropy §1)
Ring law of the isotropic SU(2) Wilson torus (side = period = P = L), antipodal cuts C = (C1,C2) at times 0, H = P/2.
S = registered bounded path insertion supported in arc 1, h = J/K = E[S|C], mu = law of C. e in C1 a cut spatial link,
X_i (i=1,2,3) unit left quaternion rotations of U_e. In arc 1 exactly one temporal plaquette p contains e; the four
spatial cut plaquettes at e are C-measurable. Facts: |X_i t| <= 1, sum_i (X_i t)^2 = 1 - t^2, X_k X_i t(UW) = t(q_k q_i UW),
so |X_k X_i t| <= 1. Let tau_1 = first temporal layer, C1' = first inward spatial slice, Fhat = sigma(C, C1', tau_1),
  h' := E[S | Fhat] = E[S | C1', C2]   (Markov; equality needs S independent of C1 and tau_1),   Y_i := X_i t_p.
Then h = E[h'|C]. By gauge invariance one may put tau_1 = 1 inside the conditional integral; then t_p = t(U_e U_{e'}^*).

## 2. j = 1
Thm D1 (PROVED). For every C: X_i h = E[X_i S | C] + beta Cov(h', Y_i | C).
Proof: given C, arc 1 has density prop. to exp(-S_arc1); the only e-dependent non-deterministic term is -beta t_p
(spatial cut halves cancel in J/K). Differentiate the ratio: X_i h = E[X_i S] + Cov(S, beta Y_i | C), and
Cov(S, Y_i|C) = Cov(E[S|Fhat], Y_i|C) since Y_i is Fhat-measurable. QED. If S does not touch e, the first term vanishes.
Cor D1a (PROVED, pointwise, complex S allowed). With A := h' - h (E[A|C] = 0), X_i h = beta E[A Y_i | C], so by
|E[Z|C]|^2 <= E[|Z|^2|C] and Cauchy-Schwarz respectively
  |grad_e h|^2 <= beta^2 E[|h'-h|^2 (1-t_p^2) | C],     |grad_e h|^2 <= beta^2 Var(h'|C) * E[1-t_p^2 | C].
Cor D1b (PROVED). ||grad_e h||^2_mu <= beta^2 E_ring|h'-h|^2(1-t_p^2) <= beta^2 E|h'-h|^2 = beta^2(||h'||^2 - ||h||^2).
No beta-, L- or cutoff-dependent constants: the formula is exact. Same for e in C2 with the slice adjacent to C2.

Lemma U (PROVED; standard free-energy convexity). d(beta) := E(1-t_p) satisfies, for beta >= 2,
  d(beta) <= (2/beta)[c_* + (3/4)(1/L + 1/(3L^4)) log beta],  c_* <= 10.2  (so d <= 22/beta once L >= log beta).
Proof sketch: f = |P|^-1 log int exp(beta sum(t_p - 1)) is convex, f' = -d (all plaquettes equivalent by lattice
symmetry), so d(beta) <= 2(f(beta/2) - f(beta))/beta. Lower bound: maximal-tree gauge, non-tree links (3N+1 of them) in
geodesic balls of radius beta^{-1/2} (Haar mass >= 0.15 eps^3, each plaquette beta(1-t) <= 8): f >= -(3/4)(1+1/(3N))log beta - 9.0.
Upper bound: axial gauge, keep only the 3N(1-1/L) temporal plaquettes t(U_{x,t-1}U_{x,t}^*), integrate along time, each
<= 3.1 beta^{-3/2}: f <= -(3/4)(1-1/L) log beta + 0.57. Note: the Haar IBP E[(X S_full)^2] = E[X^2 S_full] <= 6 beta only
bounds the FULL six-plaquette force at e, not the single arc force X S_+ = -beta(Y + A_spatial); the brief's "unmarked
bridge force variance is O(beta) by IBP" needs Lemma U (per-plaquette), not IBP alone.
Cor S (PROVED, sup-norm). Var(h'|C) <= ||S||_inf^2 and Cor D1a give ||grad_e h||^2 <= beta^2 ||S||_inf^2 E(1-t_p^2)
<= 2 beta^2 ||S||^2 d(beta) <= 44 beta ||S||_inf^2 (L >= log beta). Same order as the existing route.

## 3. What #283 §1 actually needs, and why Cor S fails
#283 §1: E|h|^2(1-t_p^2) <= 27 beta^-1 ||h||^2 + (5/2) beta^-2 ||grad_e h||^2 + 4 sum_s E|h|^2 d_s, last = O(beta^-1 R_k).
For a THERMAL marked deficit (O(beta^-1) times the mark scale) one needs ||grad_e h||^2 <= C beta max(||h||^2, R_k)
(e-average suffices), and for the p-th moment ||X^j h||^2 <= C_j beta^j max(||h||^2, R_k), j <= p. Relative to ||S||_inf^2
is not enough: Cor S turns the gradient term into 110 beta^-1 ||S||_inf^2, the same as the trivial bound
E|h|^2(1-t_p^2) <= ||S||^2 E(1-t_p^2) <= 44 beta^-1 ||S||^2; normalized by ||h||^2 the loss is Lambda_inf = ||S||^2/||h||^2
>= e^{tau gamma} (gamma ~ 3.9 CHECKED in Mark-Entropy §5). Existing quotient bounds (beta^2 R_k, beta^4 R_k) are one power
beta^j short; D1b is also beta^2-scale, now relative to the one-step innovation instead of R_k.

Prop A (PROVED: naive absorption fails). Insert D1b-first form: (5/2)beta^-2||grad h||^2 <= (5/2)E|h'-h|^2(1-t_p^2)
<= (5/2)(1+delta) M + (5/2)(1+1/delta) M',  M = E|h|^2(1-t_p^2), M' = E|h'|^2(1-t_p^2) (p is just OUTSIDE the arc of h').
The coefficient of M is >= 5/2 > 1, so no absorption; the (1/2) in #283's directional identity is forced by the
cancellation of 2E|h|^2|Xk|^2, so the loop closes only if the innovation is decoupled from p (input I1 below).

## 4. j = 2
Thm D2 (PROVED). If S touches neither e nor tau_1, with B_i := Y_i - E[Y_i|C]:
  X_k X_i h = beta Cov(h', X_k X_i t_p | C) + beta^2 E[(h'-h) B_i B_k | C].
(Differentiate E[A Y_i|C]: X_k A = -X_k h is C-measurable and E[B_i|C] = 0; X_k E[Z|C] = E[X_k Z|C] + beta Cov(Z, Y_k|C).)
For two different links e != e2 of C1 the first term is absent (p(e) does not contain e2). Mixed C1/C2 derivatives: same
formula with h'' := E[S|C1', C2'] (reveal both inner slices); general j is the joint-cumulant expansion of h'' against
the j boundary forces (PROVED, routine), each term carrying one factor (h''-h).
Cor D2 (PROVED). ||X_k X_i h||^2 <= 2 beta^2 E|h'-h|^2 + 2 beta^4 E|h'-h|^2 B_i^2 B_k^2 <= (2 beta^2 + 32 beta^4) E|h'-h|^2.
Crude scale beta^4 (matches the existing beta^4 R_k); thermal beta^2 needs the conditional fourth force moment.

## 5. Reduction to two joint inputs
(I1_m) innovation-marked force moments: E|h'-h|^2 (1-t_p^2)^m and E|h'-h|^2 |B|^{2m} <= C_m beta^-m E|h'-h|^2, m = 1, 2.
(I2) relative one-step innovation: eps_1 := (||h'||^2 - ||h||^2)/max(||h||^2, R_k) <= C.
Prop R (PROVED). (I1_1)+(I2) => ||grad_e h||^2 <= C_1 C beta max(||h||^2,R_k); (I1_2)+(I2) => ||X^2 h||^2 <= (2+2C_2) C beta^2 max.
Then #283 §1 with p <= 2 gives the thermal marked folded deficit. (Alternative single input: E|h'-h|^2 <= C beta^-1 R_k.)
Prop E (PROVED, one-cut stationary model h = E[S|C_0], S at slice r, P reversible Doob transfer, s = E[S|C_r]):
eps_1(r) = f(r-1)/f(r) - 1 with f(r) = <s, P^{2r} s>, log-convex. Hence eps_1(r) is nonincreasing in r,
eps_1(r) <= f(0)/f(1) - 1, and eps_1(r) <= (f(0)/f(r))^{1/r} - 1 <= Lambda_2^{1/r} - 1. With the Mark-Entropy bound
log Lambda_2 <= c_0 + r gamma this is O(1) (R1-type local constant), not o(1); eps_1 <= C/beta (the single-input route)
would need log Lambda_2 <= C r/beta, i.e. correlations decaying slower than e^{-r/beta} at separation r (GUESS at
weak coupling with r << correlation length and power-law decay: needs r >~ beta log beta; OPEN).
Two antipodal cuts: h' has NON-antipodal cuts (1,H), its law is T^{H-1}T^{H+1}/Z, not K^2/Z, so ||h'||^2 is not a
trace and neither Prop E nor the R_k Schatten bound applies directly. OPEN.
Remark (GUESS/OPEN). Summing D1 over e in C1 with tau_1 = 1: sum_e |grad_e h|^2 <= beta^2 Var(h'|C) lambda_max(Gamma(C)),
Gamma = conditional covariance of {Y_{e,i}} (functions of distinct inward links e'). lambda_max = O(beta^-1) would be a
sum-gradient budget; it needs conditional clustering of the inward slice. Not proved.

## 6. Checks (CHECKED, not proofs): rotor_check.py -> rotor_check.out
U(1) ring, T = exp(b cos(x-y) + (b a/2)(cos x + cos y)), grid n = 400, cuts 0, H, centered cos at r; exact kernel derivatives.
- D1b holds everywhere; beta^2 E|h'-h|^2 sin^2 / ||grad h||^2 in [2.8, 3.7] (bound tight within ~3).
- (I1_1): beta E|h'-h|^2 sin^2 / E|h'-h|^2 = 1.9 - 2.9 for beta = 4..64 (unmarked beta E sin^2 = 0.8 - 0.98): Gaussian-3-like.
- ||grad h||^2/(beta ||h||^2) <= 0.88, ||X^2 h||^2/(beta^2 ||h||^2) <= 0.39: thermal in all 18 runs.
- eps_1 <= 1.41, nonincreasing in r (b=4,a=0: 0.33 -> 0.14); crude beta^2 eps_1 route overshoots by ~beta (up to 90 vs 0.9).
Caveat: in this toy h varies on O(1) scales (a = 0) or the pinning scales with beta (a > 0); it does not model the
1/sqrt(beta) fluctuation of gauge-invariant local composites in 4D, where thermal scale is the natural scale.

## 7. Status
PROVED: D1, D1a, D1b, Lemma U (explicit, uniform in L >= log beta), Cor S, Prop A, D2, Cor D2, Prop R, Prop E (one cut).
CHECKED: toy table above. GUESS: (I1_m) with Gaussian constants (~3, ~15); eps_1 = O(1) for the antipodal registered forecast.
OPEN: (I1) and (I2) for the actual SU(2) two-cut forecast, uniformly in beta, L, cutoff; hence thermal ||X^j h||. No q<1, no gap.
Run: OMP_NUM_THREADS=1 python3 -I rotor_check.py 400   (~1 min).

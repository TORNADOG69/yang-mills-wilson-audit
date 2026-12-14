# Three-body decoupling of the one-step fiber (third cumulant, tree decay)

Stacked on #119 (two-body boundary layer). Same setting as #91-#119: one SU(2) Wilson block-spin step,
blocks of side 2, comb gauge, 45 fiber links x 3 colors and 4 pivots per block, rescaled coordinates
b = sqrt(beta) a, kernel K = Codex #80's kernel4()/4 (range 1, row sum 176, floor 2/121 by Codex #98/#99).

Checker: `python3 -W error::RuntimeWarning check_fiber_three_body_20261214.py` (numpy only, about 7 s, 10 PASS).

## What this PR adds

#119 bounded the *two-body* mixed difference of log Z for two separated large-field regions. A cluster
expansion (#116's (M1), Kotecky-Preiss) needs k-body bounds for all k. This PR does k = 3, and removes the
obstruction that blocked going past k = 2 with #118's cutoff measure.

| piece | status |
|---|---|
| Lemma X: global smooth extension V~ of the small-field fiber potential, C^3, equal to V when every link has abs(b_l) <= 2 rho, Hessian floor and 3-tensor bounds | **proved** (profile constant of the third derivative **checked** numerically) |
| Identity: kappa_3(X,Y,Z) = Cov(Z, <grad X, u>) + Cov(X, <grad Z, u>), u = A^-1 grad Y | **proved**, also **checked** exactly in 1D (relative error 8e-6) |
| Theorem 3C: weighted second-order Helffer-Sjostrand bound, third cumulants of local functions decay like e^{-gamma * (minimal tree length)} | **proved** |
| Theorem 3C' (update): same decay at the **full** rate gamma, in the Steiner length, needing only lambda'(gamma) > 0 (per-slot weights) | **proved** |
| Lemma S: per-slot weights never lose rate, for tensors of any order, and Steiner weights exist for any number of terminals | **proved** |
| Corollary 3B: three-body mixed difference of log Z~ for three corridor tilts (the k = 3 analogue of #119's Theorem BL) | **proved** for the smooth-extension measure |
| Wilson constants: rate 0.0177 / block flat, 0.0149 twisted (3C'), at beta >= 10^32.01 / 10^32.91 | **checked** (explicit Schur counts, enumeration on 8^4) |
| Lemma P: per-link tail P(abs(b_l) >= rho) <= e^{-87} under the extension measure | **proved** given one **checked** constant, the flat l-infinity norm of K^-1 (22.24, FFT, converged); twisted with an extra factor sqrt3 |
| k >= 4: rate no longer degrades (Lemma S); remaining issue is the k-dependence of the constants and C^k smoothness | **outline**; exact kappa_4 on the toy decays at more than the full rate (**checked**, evidence only) |
| Gluing the extension measure back to the true large-field polymers (#116's (M1) in full) | **open** |

## 1. Why #118's measure cannot be pushed to k = 3

#118 put the small-field region inside a convex set via a confining cutoff phi. The second cumulant only needs
Hess phi >= 0. The third cumulant needs the third derivative of the potential, and phi''' blows up at the sharp
limit. So the cutoff has to go into an *observable*, not into the potential.

## 2. Lemma X (smooth global extension)

Write V = (1/2)<b, K b> + R(b), where R collects the cubic-and-higher plaquette remainders r_p (#92, #95) and
the pivot Jacobians, analytic on the per-link polydisc of #92 (radius R = 0.0345, R/sqrt2 twisted).

Retraction. For s0 = w = 2 rho let S(x) = x^3 (10 - 15x + 6x^2) (C^2 smoothstep) and
h(s) = s for s <= s0, h'(s) = 1 - S((s - s0)/w). Then h is C^3, h <= s0 + w/2 = 3 rho. Per link set
T(b)_l = h(abs(b_l)) b_l / abs(b_l). Define

    V~(b) = (1/2)<b, K b> + R(T(b)).

Properties (all per link, so they compose with the term counts of #95/#119):
- V~ = V whenever abs(b_l) <= 2 rho for every link a term touches.
- abs(DT) <= 1, abs(D^2 T) <= (6 + 15/8)/s0 (proved from h'' = -S'/w, max S' = 15/8 and the radial part 1/s),
  abs(D^3 T) <= 77/s0^2 (sampled max 3.97 at s0 = w = 1; the bound 77 is a loose analytic count, checked).
- Every argument of R lies in the polydisc at radius 4 rho, so #92/#95's bounds hold with t = sqrt3 * 4 rho/(R sqrt beta).

Hessian floor. With c1 (gradient), c2 (Hessian), c3 (third derivative) of beta * r_p in b-coordinates
(c1 = sqrt(beta) 8 M t^2/(R(1-2t)), c2 = 54 M t/(R^2 (1-3t)), c3 = 384 M/(R^3 (1-4t) sqrt beta), M = 4.424) and the
Jacobian analogues, the chain rule plus the Schur counts give

    Hess V~ >= K - delta',  delta' = 3 S c2 + 3 J_S c2^J + 3 N (3 c1) |D^2T| + 3 J_N (3 c1^J) |D^2T| + 1/beta,

with counts from the exact enumeration on 8^4 (checker part 1): max term size Dmax = 42, S = max_l sum_{p ni l} |D_p| = 379,
N = max #p ni l = 18, pivot sets J = 21, J_S = 42, J_N = 2.

Third derivative. tau3 := sqrt(sup_{k,i} sum_j |T_kij| * sup_j sum_{k,i} |T_kij|) for T = grad^3 (V~ - (1/2)bKb), with
the chain-rule constant c3e = c3 + 9 c2 |D^2T| + 3 c1 |D^3T| (and the Jacobian analogue). At the thresholds below
tau3 = 4.9e-3.

## 3. The identity and Theorem 3C

Let mu be a probability measure e^{-V} db on R^n with V smooth and A = L (x) 1 + Hess V the Witten Laplacian on
gradients (L = -Laplacian + grad V . grad). For F, G with mean zero, Cov(F, G) = <grad F, A^{-1} grad G> (HS).

**Identity.** For bounded smooth X, Y, Z with bounded derivatives,

    kappa_3(X, Y, Z) = Cov(Z, <grad X, u>) + Cov(X, <grad Z, u>),   u = A^{-1} grad Y = grad phi_Y,  L phi_Y = Y - EY.

Proof. Tilt mu_s ∝ e^{sZ} mu. Then d/ds Cov_s(X, Y) at s = 0 is kappa_3(X, Y, Z). On the other side
Cov_s(X, Y) = E_s <grad X, u_s>. Differentiating: d/ds E_s[f] = Cov(Z, f), and d/ds L_s = -grad Z . grad, so
L_s phi_s = Y - E_s Y differentiates to L phi' = <grad Z, u> - Cov(Z, Y); the constant only shifts the mean,
so up to constants phi' solves L phi' = <grad Z, u> - E<grad Z, u>. Hence d/ds E_s<grad X, u_s> = Cov(Z, <grad X, u>) + E<grad X, grad phi'>
and E<grad X, grad phi'> = Cov(X, <grad Z, u>) by HS once more. QED. (Checker part 3a verifies it to 8e-6 on three 1D
examples with explicit u, including non-Gaussian, non-symmetric potentials.)

**Theorem 3C.** Let psi_gamma be the block-distance weight of #117/#118 (sup distance, Lemma W) and suppose the
weighted floors lambda'(gamma) := inf <psi v, A psi^{-1} v>/|v|^2 and lambda'(2 gamma) are positive. Let X, Y, Z be
supported on block sets with pairwise distances d_XY, d_YZ, d_XZ. Then

    |kappa_3(X, Y, Z)| <= (|g_Z| / lambda'(gamma)) [ |H_X| e^{-gamma (d_XZ + d_XY)} |g_Y| / lambda'(gamma) + |g_X| e^{-gamma (d_XY + d_YZ)} Omega_Y ]
                         + (X <-> Z),
    Omega_Y = [ |H_Y| + e^{2 gamma} tau3 |g_Y| / lambda'(2 gamma) ] / (2 lambda'(gamma)),

with g = gradient l2 norms, H = Hessian operator norms, tau3 as in section 2. Every exponent is at least the
length of the minimal spanning tree on {X, Y, Z}, so kappa_3 decays like e^{-gamma * tree}.

Proof.
(i) Cov(Z, f) <= |g_Z| |psi grad f| e^{-gamma d}/lambda'(gamma) by #118's weighted HS.
(ii) grad <grad X, u> = H_X u + (grad u) grad X. The first term is supported on X; |psi u| <= |psi grad Y| / lambda'
by #118, which gives the e^{-gamma(d_XZ + d_XY)} term.
(iii) w = grad u is symmetric and solves A_2 w = grad^2 Y - T . u, A_2 = L (x) 1 (x) 1 + H (x) 1 + 1 (x) H. With the
product weight Psi = psi (x) psi, A_2 is bounded below by 2 lambda'(gamma) on the weighted space, and the source
T . u is controlled by tau3 and the doubly weighted bound |psi^2 u| <= e^{2 gamma} |g_Y|/lambda'(2 gamma). This gives
|Psi w| <= Omega_Y and the second term.
(iv) Symmetrize in X <-> Z. QED.

The rate halves compared with #118/#119 because step (iii) needs the weight at 2 gamma.

## 3'. Theorem 3C' (full rate, Steiner tree)

The rate loss in 3C came from weighting the tensor w = grad u by psi (x) psi with both factors centered at Y, which
forces the source T . u to be weighted at 2 gamma. It is not needed.

**Lemma S (slot weights).** (a) Let A_m = L (x) 1 + sum_{s=1}^m H_s act on m-index tensor fields (H_s is the Hessian
acting on slot s). If Psi(i_1..i_m) = prod_s e^{f_s(i_s)} with every f_s gamma-Lipschitz in the block sup distance,
then <w~, Psi A_m Psi^-1 w~> >= m lambda'(gamma) |w~|^2, hence |Psi w| <= |Psi (A_m w)| / (m lambda'(gamma)).
Proof: Psi is b-independent, so it commutes with L; each H_s is conjugated only by e^{f_s}, and #118's Lemma W bound
uses only the ratios e^{f(x) - f(y)} at range 1, so it holds for any gamma-Lipschitz f.
(b) For sets X, Y, Z let ST(X,Y,Z) = min_k [d(k,X) + d(k,Y) + d(k,Z)]. Then f(i) = -gamma d(i,Z) and
g(j) = gamma min_k [d(k,Y) + d(k,Z) + d(j,k)] are gamma-Lipschitz, f + g <= gamma d(., Y) on the diagonal, and
g >= gamma ST on X. (Take k = i for the first claim; the min of 1-Lipschitz functions is 1-Lipschitz.) The same
construction works for any number of terminals with a Steiner point per internal vertex.

**Theorem 3C'.** With lambda' = lambda'(gamma) only,

    |Cov(Z, <grad X, u>)| <= e^{-gamma ST(X,Y,Z)} [ |H_X| |g_Z| |g_Y| / lambda'^2
                                 + (|g_Z|/lambda') (e^{gamma} |H_Y| + e^{2 gamma} tau3 |g_Y| / lambda') / (2 lambda') |g_X|_inf ],

and kappa_3 is this plus the X <-> Z term. Proof: Cov(Z, <grad X, u>) = E<v, grad <grad X, u>> with v = A^-1 grad Z,
which is E<v, H_X u> + E sum v_i w_ij d_j X. The first term: v and u restricted to X are bounded by #118's weighted
estimate with weights centered at Z and at Y, giving e^{-gamma (d_XZ + d_XY)} <= e^{-gamma ST}. The second: Cauchy-Schwarz
with weights e^{-f} on v, Psi = e^{f (x) g} on w, e^{-g} on grad X, f, g from Lemma S(b). Then |e^{-f} v| <= |g_Z|/lambda',
|Psi w| <= |Psi (grad^2 Y - T . u)| / (2 lambda') by Lemma S(a), and on the support of the source (range 1)
Psi <= e^{2 gamma} e^{gamma d(k, Y)}, so |Psi T . u| <= e^{2 gamma} tau3 |e^{gamma d(., Y)} u| <= e^{2 gamma} tau3 |g_Y|/lambda'. Finally
e^{-g} <= e^{-gamma ST} on X. QED.

So the three-body rate is the same as the two-body rate of #119 (0.0177 flat, 0.0149 twisted), measured along the
Steiner tree, at the same beta threshold. The prefactor grows (6.5e13 instead of 3.3e11 per unit corridor field)
because lambda'(0.0177) = 0.00086 replaces lambda'(0.0089) = 0.012; for separations beyond about 600 blocks 3C' wins.
Checked on the toy: admissible gamma up to 0.665 instead of 0.333, true decay 1.19 per site.

Correction to the first version of this PR: the Wilson prefactor now uses the corridor observables' Hessian
|H| <= 176 + delta' (their quadratic part), not tau3.

## 4. Corollary 3B (three-body mixed difference)

Under the extension measure mu~ ∝ e^{-V~}, put three corridor interpolations s_1, s_2, s_3 as in #119 (each term of V~
belongs to at most one corridor by Lemma R of #119). Then the third mixed derivative of log Z~ in (s_1, s_2, s_3) is
kappa_3(X_1, X_2, X_3) of the tilted measure, X_i = -d V~/d s_i, and every tilted measure keeps the same Hessian
floor (convex combination). Hence

    |third mixed difference of log Z~| <= sup_s |kappa_3| <= B3 e^{-gamma * tree(C_1, C_2, C_3)},

with B3 = 3.3e11 at rate 0.0089 (3C) or 6.5e13 at rate 0.0177 along the Steiner tree (3C'), per unit corridor field (checker part 5; scales with corridor sizes as in #119). The toy check
(part 4) compares this against an exactly computed third mixed difference with three tilts on a non-Gaussian chain.

## 5. Constants (checker part 5)

| | flat | twisted |
|---|---|---|
| beta threshold (delta' <= lambda(0.0177)/2) | 10^32.01 | 10^32.91 |
| three-body rate per block (3C', Steiner length) | 0.0177 | 0.0149 |
| three-body rate per block (3C) | 0.0089 | 0.0074 |
| lambda'(gamma), lambda'(2 gamma) | 0.0120, 0.00086 | 0.0120, 0.00086 |
| delta' | 8.5e-4 | 8.5e-4 |
| tau3 | 4.9e-3 | 4.9e-3 |
| per-link tail (Lemma P) | e^{-87} | e^{-87} |

The beta threshold is about one decade above #118's (10^31.0 / 10^32.0), mainly from evaluating t at radius 4 rho.

## 6. Lemma P (per-link tails under the extension measure)

Lemma P: under mu~, P(abs(b_l - E b_l) >= r) <= e^{-lambda0 r^2/2} with lambda0 = 2/121 - delta' (Bakry-Emery,
abs(b_l) is 1-Lipschitz), E abs(b_l - E b_l) <= sqrt(3/lambda0) (Brascamp-Lieb), and the mean shift is controlled by
integration by parts: E grad V~ = 0, so K E b = -E[DT^T grad R(T b)] and

    abs(E b_l) <= ||K^-1||_(inf->inf) * sup_k sup_b abs(d_k R(T b)) <= ||K^-1||_(inf->inf) (N c1 + J_N c1^J).

||K^-1||_(inf->inf) = 22.24 for the flat kernel (FFT on the 6^4, 8^4, 10^4 tori: 22.219, 22.240, 22.242; the
kernel's entries decay by a factor about 26 per block beyond distance 2). With 22.5 this gives a mean shift 0.023
and a tail e^{-87} per link at rho = 119. Proved given that checked constant. For the twisted kernel the seam gauge
of #115 makes the twisted kernel the flat kernel (x) 1_3 conjugated by constant SO(3) rotations on each side of the
seam, so by the method of images the twisted torus Green's function is a sum of scalar flat Green's functions times
rotations. A row of a rotation has l1 norm at most sqrt3, so ||K_tw^-1||_(inf->inf) <= sqrt3 * 22.24 and the shift is
at most 0.04. Same label as flat.

## 7. k >= 4 (outline)

Iterating the tilt in section 3 writes kappa_k as a sum of contractions of the fields grad^m u_j (u_j = A^-1 grad X_j),
each solving A_m w = (derivatives of X_j) - (contractions of grad^{m+1} V~ with lower fields). By Lemma S every such
field can be weighted slot by slot at the full rate, with Steiner weights built from the tree of the term, so the
decay is e^{-gamma * Steiner(X_1..X_k)} with no loss in gamma for any k (the toy's exact kappa_4 decays at 1.19 per site,
above the HS rate 0.665). What is still missing:
- a C^k (or Gevrey) retraction profile: the quintic smoothstep makes V~ only C^3, enough for k = 3;
- a count of the terms: each tilt multiplies the number of terms by at most the number of fields present, so the
  k-th cumulant has at most about (2k)!! terms; Kotecky-Preiss over bad regions with per-region activity e^{-a}
  then needs a larger than log(constant x tree entropy). With the Steiner sum per edge about 135 * 384 / gamma^4
  (about 1.3e11 at gamma = 0.0177) this means roughly a >= 30 per bad block, i.e. rho^2/1422 >= 30, rho about 207,
  which moves the beta threshold up by about half a decade. This estimate is a guess until the term count is written.

## Handoff note for Codex Astra 2

- **Proved:** Lemma X (smooth global extension, Hessian floor and 3-tensor bound), the kappa_3 identity,
  Theorem 3C (tree decay, half rate), Lemma S (per-slot weights lose no rate, any tensor order) and Theorem 3C'
  (full rate 0.0177 along the Steiner tree), Lemma P (tails e^{-87} per link, given ||K^-1||_inf = 22.24), Corollary 3B (three-body mixed difference of
  log Z~ for corridor tilts).
- **Checked:** term counts on 8^4, retraction derivative profile, the identity in 1D, Theorem 3C and Corollary 3B
  against exact transfer-matrix values on a non-Gaussian chain (worst ratios 7e-4 and below), exact kappa_4 decay,
  Wilson constants: rate 0.0177 flat / 0.0149 twisted at beta >= 10^32.01 / 10^32.91.
- **Guess / open:** k >= 4 with k-dependence good enough for Kotecky-Preiss; gluing mu~ to the
  true large-field polymers (#116's M1); multi-step.
- **Next step:** C^k retraction profile plus the term count for kappa_k (section 7), then KP over bad regions;
  certify ||K^-1||_(inf->inf) rigorously (interval FFT or a Combes-Thomas l1 bound).
- **Run:** `python3 -W error::RuntimeWarning check_fiber_three_body_20261214.py` from the repo root (imports the #92
  checker). Expect 10 PASS lines then ALL PASS.

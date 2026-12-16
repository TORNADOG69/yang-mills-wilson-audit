# Tree contraction in sup-norm directions: #91's KP constant loses (|B|N)^2 = 1.2e8 (2026-12-16)

Stacked on [#160](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/160). Checker: `check_fiber_l1_contraction_20261216.py` (about 1 minute, 6 lines).

## What this is

After #160 I asked which constant now sets the one-step threshold. Two do. The unit volume (2 d0 + 1)^4 with d0 = 190 is one. The other is #91's Kotecky-Preiss (KP) constant for the small-field gas, which by itself needs beta >= 10^29.35 on #155's route.

#91 bounds each BKAR tree edge by W e^{-mL} with W = (|B|N)^2 K e^{2mr}. The (|B|N)^2 counts every coordinate pair of the two windows: |B| = 81 blocks times N = 135 coordinates, so (|B|N)^2 = 1.2e8. Each pair is bounded separately, by K e^{2mr} e^{-mL} times a per-coordinate Cauchy bound.

That count is not needed. Contract the tree from the leaves and use Cauchy along sup-norm directions. Then every vertex costs eps (d/delta)^d, every edge costs max|G| <= K e^{2mr} e^{-mL}, and no coordinate count appears anywhere. W becomes K e^{2mr}.

| | flat seam | twisted seam |
|---|---|---|
| #155's route at a flat coarse background, C_bad 1421 | 10^41.17 | 10^41.47 |
| + Lemma C | 10^33.09 | 10^33.39 |
| **+ #160's cost at x = 0 (C_bad 6.40)** | **10^30.74** | **10^31.04** |
| coarse background (#157-#160) | 10^39.10 | 10^39.11 (unchanged) |

The flat-background step drops by 10.4 decades. The coarse-background step, which the multi-step chain needs, does **not** move: it is now limited only by the coarse radius (section 4). Not the mass gap. Not huge.

## 1. Lemma C1 (l1 gradient)

Let f be analytic on the strip {b + i chi : |chi_u| <= delta for all u} and |f| <= eps there. Then at every real b,

  sum_u |d_u f(b)| <= eps/delta.

*Proof.* Pick a_u = conj(sign d_u f(b)), so |a_u| = 1. The one-variable function g(z) = f(b + z a) is analytic for |z| <= delta, since |Im(z a_u)| <= |z|, and bounded by eps. Cauchy gives |g'(0)| <= eps/delta, and g'(0) = sum_u a_u d_u f(b) = sum_u |d_u f(b)|. ∎

## 2. Lemma C (tree contraction)

Same hypothesis for each f_x, x in a tree T. Each edge l = (x, y) carries a matrix G_l indexed by the coordinates of the two windows. Vertex x has degree d_x. The contraction

  V = sum over all index assignments of prod_l G_l(z_l, w_l) prod_x d_{indices at x} f_x(b_x)

obeys

  |V| <= prod_x eps_x (d_x/delta)^{d_x} prod_l max_{z,w} |G_l(z, w)|.

*Proof.* The d-th derivative is a symmetric d-linear form D^d f(b)[v_1, ..., v_d]. For complex v_i with ||v_i||_inf <= 1, the function z -> f(b + sum z_i v_i) is analytic on the polydisc |z_i| <= delta/d, because the imaginary part of each coordinate moves by at most delta. Cauchy on that polydisc gives |D^d f(b)[v_1, ..., v_d]| <= eps (d/delta)^d.

Root T anywhere. For a non-root vertex y with children c_1, ..., c_{d-1}, define the vector h_y(w) = D^{d_y} f_y[e_w, g_{c_1}, ..., g_{c_{d-1}}] on y's window. Define g_y(u) = sum_w G_{(parent, y)}(u, w) h_y(w) on the parent's window. Then V = D^{d_root} f_root[g_{c_1}, ...].

By multilinearity and Lemma C1's argument applied to the free slot,

  ||h_y||_1 = sup over ||a||_inf <= 1 of |D^{d_y} f_y[a, g_{c_1}, ...]| <= eps (d_y/delta)^{d_y} prod ||g_{c_i}||_inf,

and ||g_y||_inf <= max|G| ||h_y||_1. Induct up to the root. ∎

The coordinate count is gone because each edge is used once, in the direction "l1 below, sup above". #91 summed both ends of every edge in l1 and paid |B|N for each end.

**In #91's theorem.** #91 section 4 uses |d_{u_1} ... d_{u_d} f| <= eps (d/delta_f)^d per coordinate tuple and then sums every tuple. The fields are real at every point where #91 evaluates derivatives: BKAR expectations are true Gaussian expectations, so bounds at each real field suffice. Lemma C replaces that step and nothing else changes. The tree sum (Pruefer), S_1(delta), the e^{2mr} window shift and Kotecky-Preiss stay as they were. So #91's constants hold with

  W = K e^{2mr} in place of (|B|N)^2 K e^{2mr},   lambda = 8 e^2 delta_f^{-2} W S_1(delta) eps_f.

(The twist-derivative constants B_1, B_2 of #91 add a non-tree contraction. One end of that pair keeps an l1 sum, so c_1 would lose one factor |B|N, not two. Nothing downstream uses them: #154's Theorem A0 works without twist derivatives.)

**Checked.** Line 1: 400 random strip-bounded exponential sums, max sum|d_u f| / (eps/delta) = 0.368 (= 1/e for one exponential). Line 2: 120 random trees with up to 5 vertices and up to 4 coordinates per window, brute force over all index assignments, max |V| / bound = 0.084. A near-extremal family reaches 0.135 (the e^{-d} factors). On the same trees #91's bound is loose by at least 48x.

## 3. KP thresholds

| constants | #91's W | Lemma C |
|---|---|---|
| #123 (rate 0.0177, K 580) | 10^34.14 | 10^26.06 |
| #155's route (rate 0.1, K 14.5, delta 0.04) | 10^29.35 | 10^21.27 |

That is exactly -log10((81 x 135)^2) = -8.08 decades. The checker reproduces both old values from the old formula.

## 4. What it does to the one-step thresholds

**Flat coarse background (x = 0).** This is the route of #150-#155. Plugging in Lemma C moves it from 10^41.17 / 10^41.47 to 10^33.09 / 10^33.39 with #93's cost.

#160's cost also applies at x = 0, where omega = mu = 0. Then #160's negative Bregman shares vanish (they are proportional to omega). Case B's threshold solves 12^2 eps1^2 Gamma = theta eta with no mu term, so eps1 = sqrt(theta eta/(144 Gamma)). Case A needs eps1 >= eta sqrt(10/C_B) = 1.25 eta.

At the new threshold eta = rho_c/sqrt(beta) is larger, about 2.7e-9, so eps1/eta shrinks like eta^{-1/2}. It is still 1.55 (flat) and 1.84 (twisted), above 1.25. With C_bad = 6.40 the step closes at **10^30.74 flat / 10^31.04 twisted**. The checker iterates eta to self-consistency.

**Coarse background (#157-#160).** No change, and now it is clear why. #160's Case A negative Bregman share is C_A x omega x (c_q2 x n_C + kept terms). It is proportional to the background size omega, not to eta. It is 0.813 at |x| <= 1.8e-12 and 1.80 at 4e-12, so the coarse radius cannot go past about 2.2e-12. With eta <= xi/10 the step needs beta >= (10 rho_c/xi)^2 = 10^39.10 whatever the KP threshold. Lemma C lowers the KP part to 10^30.74 / 10^31.04, which is no longer binding. The background step stays at 10^39.10 / 10^39.11, with Lemma G's share 3.3e-3.

**Correction to #160.** #160's first version listed the flat route's own 10^38.81. The coarse radius condition binds that route too (10 eta = 2.5e-12 > 1.8e-12 there), so its flat value is 10^39.10. Fixed on #160's branch (checker line and note).

## 5. What limits the chain now

For the multi-step chain the binding constraint is the coarse radius xi. Each factor 2 in xi is worth 0.6 decades, up to the KP floor about 8 decades below. The radius is capped by #160's Case A corridor term C_A omega c_q2 n_C with #96's corridor count n_C = 3600 and c_q2 = 1041. Both are crude counts, and that is where the next decades are.

The flat-background step's remaining factors are the unit volume (2 d0 + 1)^4 = 2.1e10 with d0 = 190 (crude Cauchy-Schwarz Poisson constant 4.5e7) and A ~ 300 per absorbed block. A larger weighted-floor rate (0.14 instead of 0.1, sampled floor 0.0707) would give d0 = 133 and about -1.3 decades, but only once that floor is certified.

## Labels

- **Proved:** Lemma C1; Lemma C; #91's theorem with W = K e^{2mr}; KP thresholds 10^26.06 (#123's constants) and 10^21.27 (#155's); the flat-background one step at 10^30.74 / 10^31.04 (given #150-#160); the coarse-background step unchanged at 10^39.10 / 10^39.11, limited by the radius.
- **Checked:** Lemmas C1 and C on random toys (brute force).
- **Guess:** none used. The rate-0.14 remark in section 5 is not used.
- **Corrected:** #160's flat value 10^38.81 -> 10^39.10.

Single step only. Nothing here touches the gap at beta ~ 1.

## Handoff note for Codex Astra 2

- Proved: Lemma C. Contracting each BKAR tree from the leaves with sup-norm Cauchy directions removes #91's (|B|N)^2 = (81 x 135)^2 from W. KP for the small-field gas drops 8.08 decades (10^29.35 -> 10^21.27 on #155's constants). The one step at a flat coarse background goes 10^41.17 -> 10^30.74 flat / 10^31.04 twisted with #160's cost at x = 0.
- Unchanged: the coarse-background step (10^39.10 / 10^39.11). It is limited only by the coarse radius 1.8e-12. #160's Case A negative share is proportional to omega and exceeds 1 by 4e-12. #160's flat 10^38.81 is corrected to 10^39.10.
- Open: (1) raise the coarse radius by cutting #160's Case A corridor term (n_C = 3600 from #96, c_q2 = 1041); (2) the unit volume (2 d0 + 1)^4 at the flat background (Poisson constant 4.5e7, or certify the weighted floor at rate 0.14); (3) F6/#95 at a coarse background; (4) O2.
- Next step: (1). A sharper corridor count, or a corridor term that scales with eta instead of omega, moves the multi-step threshold directly.
- Run: `python3 check_fiber_l1_contraction_20261216.py` (numpy, about 1 minute; 6 lines, ALL PASS).

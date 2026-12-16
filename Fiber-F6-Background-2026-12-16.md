# F6 (the pivot-weight bound) at any coarse background (2026-12-16)

Stacked on #169. Closes item (3) of #161's open list for F6: #155's input F6 (#97's pivot-weight product bound) holds
at every coarse background, twisted or not, with #97's constant unchanged. #158 section 5 said the argument "carries
over, not rechecked". This note rechecks it line by line. Not the mass gap. Not huge.

Checker: `python3 check_fiber_f6_background_20261216.py` (numpy, scipy; about 60 s; 3 lines, all PASS).

## Status

| Item | Label |
|---|---|
| F6 at any coarse field V (any size, any twist), K = 4.7e15 per chain | **proved** |
| Pivot weight w = direction density of Sigma at V, at random V | **checked** (Monte Carlo, 3%) |
| Uniform direction of Sigma at random V (Lemma 1 of #97) | **checked** (KS test) |
| Envelope w <= 2048/sqrt(D) uniform in V | **proved**, **checked** (max ratio 0.11) |
| #95's two-sided normalization at a background | **not needed in its #95 form** (see section 3) |

## 1. Where the coarse field enters #97

The fiber measure is Haar on the fine links times delta(V_e - normalized Sigma_e) on each coarse edge, with
Sigma_e = sum over the 16 block-spin paths of the path products. In the comb gauge the tree links are 1, so

    Sigma_e = 2 P + sum_k ( I_k C_k + C_k J_k )        (#97 section 1)

is a polynomial in fine links only. The coarse link V_e appears in exactly one place: it is the point on S^3 where
the direction density of Sigma_e is evaluated. Solving the constraint for the pivot P gives the weight

    w_e(a, V) = sum over roots x > 0 of x^3 / (4 sqrt D),   a = Sigma_e - 2P,  D = (V.a)^2 - |a|^2 + 4,  x = V.a +- sqrt D.

At flat (a = 14, V = 1) this is 512, as in #92.

## 2. Every step of #97 is uniform in V (proved)

- **Lemma 1 and its Corollary.** The law of Sigma_e is invariant under left multiplication when the pivot, crossing
  links and one side's internal links are Haar. So the direction is uniform on S^3 and its density is 1 at every
  point, in particular at V_e. E[w_e] = 1 for every V_e.
- **Chain ordering.** Which variables each edge depends on is read off Sigma_e, which does not involve V.
- **Integrability (4.i).** x <= |a| + 2 <= 16 and two roots give w <= 2 * 16^3 / (4 sqrt D) = 2048/sqrt D at
  every V. D = 4 - |a_perp|^2 with a_perp the part of a orthogonal to V, so the radial integral is #97's with a
  rotated axis.
- **Bounded densities (4.ii) and the chain end (4.iii).** Both bound the sup density of Sigma_e (or of 2P + q_a + q_b)
  as a vector in R^4. That density does not involve V. The direction density at V is at most (pi^2/2) 16^4 times it,
  at every V.

So ∫ prod_{e touches B} w_e <= K^{3|B|}, K = 4.7e15, uniformly in the coarse field and in all fine links outside B.
The same holds in the covariant chart of #165/#166: Haar measure and the weights do not depend on the chart.

## 3. Why #95 is not a separate input

#161 listed "F6/#95 at a coarse background". #155's interface (F1-F6) has no #95 entry: since #123 the small-field
normalization comes from the analytic gas (polydisc F4, floors F1-F2, row sums F3), which #157-#158 already carry to a
background. #95's own sup bound is far too crude at the current route anyway: at beta = 10^33.41 and the route's
small-field radius eta = 1.18e-10, its cubic term is about 10^11 per block. So nothing in #95's form is needed at x.

## 4. Checks

1. Direction density of a + 2P (P Haar) at V, Monte Carlo on a cap of angle 0.12 with 10^7 samples, against the
   formula for w at six random (a, V): worst relative difference 3.3% (Monte Carlo noise about 1.6%).
2. Sigma_e with pivot, crossing links and one side random, for the m = 0, 1, 2 offset patterns (7, 6, 4 non-tree
   offsets), fixed far-from-flat internal side: the direction against uniform S^3 at a random V, KS p-values 0.20,
   0.03, 0.69 (4e5 samples each).
3. w sqrt(D)/2048 over 2e6 random (a, V): at most 0.11.

## Labels

- **Proved:** F6 at any coarse field with #97's constant.
- **Checked:** the density identity and the uniform direction at random V (Monte Carlo).
- **Open, unchanged:** O1 (output action in Bałaban's class), O2 (large fields across steps), O3 (the gap).

## Handoff note for Codex Astra 2

- **Proved here:** #97's pivot-weight bound holds verbatim at every coarse background, twisted or not, in the
  covariant chart too. With #157 (F1-F3), #158 (F4), #159-#169 (F5) all six inputs of #155's interface now hold at a
  coarse background.
- **Open:** O1, O2, O3 of #155. The background-step threshold is #169's 10^33.41 (p <= eta).
- **Next step:** O1, the output action. Concretely, show beta S(u*(x)) + (1/2) log det H(x) + polymer sum is
  beta' W(x) + E'(x) with E' in Lemma P's class (local, analytic on a polydisc of radius R_E, eps_w small). The
  tree-level part beta S(u*(x)) is the hard piece: in 4D its leading term is marginal, so the irrelevant remainder
  must be shown local and small on the small-field coarse region.
- **Run:** `python3 check_fiber_f6_background_20261216.py` (about 60 s).

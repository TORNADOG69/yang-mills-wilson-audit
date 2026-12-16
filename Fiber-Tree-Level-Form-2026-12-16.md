# The tree-level output action of one block-spin step: W <= Q <= 4W (2026-12-16)

Stacked on #171. A first piece of #155's O1 (what action comes out of one step). Result: at quadratic (tree) level the
output form Q is never below the coarse Wilson form W, at any number of steps, and after one step it is at most 4W. It
also shows that #155's Lemma P class "beta' W + small E" is the wrong class for O1. Not the mass gap. Not huge.

Checker: `python3 check_fiber_tree_level_form_20261216.py` (numpy, scipy; about 95 s; 5 lines, all PASS).

## Status

| Item | Label |
|---|---|
| Lemma S (block-spin Stokes): coarse curl = L (fine curvature), norm of L at most 1 | **proved** (Schur 4 x 1/4), **checked** exactly |
| Q_1 >= W, and Q_n >= W after every number n of steps | **proved** (quadratic order) |
| Lemma U (comb lift): min fiber action <= 4 W_coarse(V) for every coarse field V, any size | **proved** (exact identity, checked 4e-16) |
| Spectrum of Q_1/W is [1, 4], both ends attained | **proved** (bounds) + **checked** (ends) |
| Q_n/W top values 4, 8.09, 10.77, 11.80 at n = 1..4, so a bounded fixed point | **checked** n <= 4; bounded limit is a **guess** |
| Lemma P's hypothesis (E) fails for the tree-level part | **proved** (consequence of the spectrum) |

## 1. Setup

One step: fine field u, comb block spin x (#92: average of the 16 path products, pivot solved). Linearize. The fine
curvature is F = A u + JQ x (#158). The tree-level output form is

    Q_1(x) = min over fine fields with block spin x of |F|^2 = |T x|^2,   T = (I - A H^-1 A^T) JQ   (#158).

W(x) = |C x|^2 is the coarse Wilson form (C the coarse curl). Gauge modes are in the kernel of both. Iterating,
Q_{n+1}(x) = min of Q_n over fields with block spin x.

## 2. Lemma S (block-spin Stokes). Proved.

For a coarse plaquette (b; m, nu), use the same offset r in {0,1}^4 for its four edges. The comb segments cancel in
pairs (the end of edge (b,m)'s path is the start of edge (b+m,nu)'s), so the loop of the four r-paths is the boundary
of the 2x2 fine square at 2b + r in the (m, nu) plane. Averaging over r:

    (C x)_(b;m,nu) = (1/16) sum_r (sum of the 4 fine plaquettes of that square) = (L F)_(b;m,nu).

L has weights (1/16)(1,2,1) x (1,2,1) on the 3x3 in-plane positions, times 1 on the 2x2 transverse positions. Row sum
(1/16) x 16 x 4 = 4. Column sum: a fine plaquette lies in the in-plane window of one or two coarse plaquettes per
direction with total weight 2, and in exactly one transverse window, so (1/16) x 2 x 2 = 1/4. Schur: ||L|| <= sqrt(4 x 1/4) = 1.

**Consequence.** W(x) = |L F|^2 <= |F|^2 for every fine field with block spin x, so Q_1 >= W. By induction
(Q_n >= W on the finer lattice, then minimize), Q_n >= W for every n.

Checked (line 1): L A = 0 and L JQ = C to 2e-16 on 200 random momenta, using #158's kernels.

**What this gives the iteration.** At quadratic order every later step's action dominates Wilson's, so its fiber
Hessian P^T Q_n P dominates P^T W P = #78's H. The certified floor 0.1047 (#151) and the twisted version (#152) hold at
every step, by compression. This is F1 of #155 for all steps at tree level. The loop corrections are separate (below).

## 3. Lemma U (comb lift). Proved, nonlinear.

Lift V to B (#164): fine edge (x, i) gets V(b, i) if x_i is odd, else 1. Every fine plaquette is 1 or exactly the
coarse plaquette V_ij(b), and the nontrivial ones are the (i, j) plaquettes with x_i, x_j odd: 4 per coarse plaquette.
B has block spin V. So for every coarse field, of any size,

    min over the fiber of S  <=  S(B)  =  4 W_coarse(V),

and at quadratic order Q_1 <= 4W. Checked (line 2) on random SU(2) coarse fields, 3888 nontrivial plaquettes, worst
error 4e-16.

## 4. Numbers (checked)

- Q_1/W on 20000 random momenta: spectrum [1.006, 3.995]. At k = (0.01, 0, 0, 0) it is 1.000013, so
  Q_1 = W (1 + O(|k|^2)): the marginal (Wilson) coefficient is exactly 1 at tree level, as 4D scaling predicts. At
  (0, pi, pi, 0) the top is 4.0000. Both bounds are sharp.
- A momentum-space alias recursion (16 aliases, exact gauge projections) reproduces T^* T to 3e-15 and gives Q_n:

| n | (pi,0,0,0) | (0,pi,pi,0) top | (pi,pi,pi,pi) |
|---|---|---|---|
| 1 | 2 | 4 | 4 |
| 2 | 2.6667 | 7.1111 | 8.0903 |
| 3 | 2.9091 | 8.4628 | 10.7670 |
| 4 | 2.9767 | 8.8610 | 11.7966 |

  The axis values are 3 - 1/d_n with d_n = 1, 3, 11, 43 (d_{n+1} = 4 d_n - 1), so they converge to 3. The corner grows
  by 4.09, 2.68, 1.03. A bounded fixed point (top ratio about 12.4) is a guess from these numbers. The lower bound 1 is
  a theorem at every n. n = 5 needs a memoized recursion (the plain one runs out of memory).
- Exact quaternion action on 2^4 blocks (line 5): Newton minimizer at a random coarse field of size 1e-3 gives
  S_min / W_coarse = 3.064 (a 2^4 torus has only momenta 0 and pi), equal to the quadratic prediction to 4e-5.

## 5. What this says about O1

#155's Lemma P assumes the next action is beta' W + E with E local, analytic and small (eps_w). At tree level the output
is beta Q_1 = beta W + beta R with R = Q_1 - W between 0 and 3W, and R/W reaches 3 at lattice momenta. So on a
polydisc of radius R_E the sup of beta R is of order beta R_E^2, and Lemma P's floor loss 90 eps_w/(beta R_E^2) is of
order 1, not small. Lemma P cannot be applied to the tree-level part. This is why Bałaban carries a general quadratic
form step to step.

The right O1 class is therefore beta_n Q_n + E_n: the exact tree-level form plus small local analytic loop corrections
E_n (the 1/2 log det and polymer terms, which #157-#171 already handle at one step). Lemma S makes this class usable:
Q_n >= W keeps every floor, and Lemma P applies to E_n alone. What has to be redone for Q_n in place of W:

- F2 (weighted floor) and F3 (row sums): Q_n is not finite range. Q_1's kernel is analytic in a strip set by H's
  weighted floor, which #153 certifies at gamma 0.1 (any twist), so Q_1 decays exponentially. A proved decay rate and
  row-sum bound for Q_n uniform in n is open.
- F4, F5 at the next step with the nonlinear version of Q_n (the exact minimal action), and the upper bound Q_n <= c W
  uniform in n (checked to n = 4 only).

## Labels

- **Proved:** Lemma S; Q_n >= W for all n at quadratic order; F1 at every step at tree level; Lemma U (exact, any
  coarse field) and Q_1 <= 4W; the failure of Lemma P's hypothesis for the tree-level part.
- **Checked:** the spectrum [1, 4] and its ends; Q_n for n <= 4; the exact-action ratio on 2^4 blocks.
- **Guess:** a bounded fixed point near 12.4 W at the corner.
- **Open:** uniform decay and row sums of Q_n (F2, F3 at later steps); nonlinear Q_n (F4, F5); O2; O3.

## Handoff note for Codex Astra 2

- **Proved here:** block-spin Stokes (coarse curl = L F, ||L|| <= 1), so the tree-level output form Q_n dominates
  Wilson's after every step and the fiber floor survives all steps at tree level; comb lift gives min S <= 4 W_coarse
  for every coarse field; Lemma P cannot absorb the tree-level irrelevant part (R/W up to 3), so O1's class must be
  beta_n Q_n + small E_n.
- **Open:** a uniform-in-n upper bound and exponential decay for Q_n (numerically Q_n/W <= 11.8 at n = 4); F2-F5 for
  the Q_n action; O2, O3.
- **Next step:** decay of Q_1's kernel from #153's weighted floor (strip analyticity of H(k)^-1, then of T^* T), then an
  inductive decay bound for Q_n via the alias recursion.
- **Run:** `python3 check_fiber_tree_level_form_20261216.py` (about 95 s, numpy and scipy).

## Addendum: the n-step profile settles (checked, not proved)

Checker: `python3 check_fiber_tree_level_limit_20261216.py` (about 90 s, numpy only).

It iterates the same exact one-step recursion as above on a shifted 16^4 coarse grid (32^4 fine), moving between scales through the position-space kernel cut at |t|_inf <= 8.

| n | max Q_n/W on grid | relative change | kernel decay rate per site |
|---|---|---|---|
| 1 | 3.943 | | 1.78 |
| 2 | 7.895 | 0.50 | 1.46 |
| 3 | 10.455 | 0.245 | 1.38 |
| 4 | 11.432 | 0.086 | 1.35 |
| 5 | 11.720 | 0.025 | 1.35 |
| 6 | 11.792 | 0.006 | 1.34 |

- **Checked:** the grid matches the exact recursion at corner points to 8e-4 for n <= 4.
- **Checked:** successive changes shrink by 0.35, 0.29, 0.25. That is the rate 1/4 one expects from the first irrelevant (order k^2) direction at the Gaussian block-spin fixed point.
- **Checked:** the top of Q_n/W settles near 11.8 on this grid (the exact corner (pi,pi,pi,pi) is not a grid point; its n <= 4 values 4, 8.09, 10.77, 11.80 suggest a limit near 12).
- **Checked:** the kernel of Q_n decays like e^{-1.34 d} per site for every n <= 6, with a prefactor that stays about 30.
- **Not reported:** small k. There the absolute interpolation error divided by W ~ k^2 grows about 8x per step, and by n = 7 the grid run goes unstable. That region is covered by the proved bound Q_n >= W.
- **Guess, not proved here:** sup_n Q_n <= 12.5 W and uniform exponential decay of Q_n's kernel. This is the tree-level part of open item O1. A uniform-in-n bound of this kind is what Balaban's propagator papers (Commun. Math. Phys. 95 (1984) 17-40, and part II) are built to give for multi-step gauge-field averaging. We have not checked that their averaging matches ours, so we cite them only as the expected source, not as a proof of these constants.
- **Tried and failed:** the simple invariant set Q <= W (1 + c s^2), with s^2 = sum sin^2(k_i/2). One step maps it outside itself at k = (0,pi,pi,0) for every c in [0.5, 6]; the worst ratio is 3.0 at c = 0.5 and 2.15 at c = 6. A proof by invariant set needs a form that weights the (0,pi,pi,0)-type sectors separately.

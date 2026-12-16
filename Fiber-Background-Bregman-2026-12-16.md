# Bad-block cost at a coarse background without tiers (Bregman form), 2026-12-16

Stacked on #158 (research/fiber-background-large-field-20261216). Checker:
`check_fiber_background_bregman_20261216.py` (5 lines, about 70 s, numpy/scipy).

## 0. Summary

#158 proved F4 and F5 at a coarse background x != 0 but left the large-field cost split into tiers, and its
tier-1 rerun (10^42.65 twisted) was only conditional: #96 drops every non-witness plaquette using S_p >= 0, and at a
background S_p - S_p(u*) is not >= 0 (#158 section 4.4).

This note replaces the tier split by one exact identity. With u* the fine minimizer at the background and
phi_p = 1 - Re U_p = 1/2 |U_p - 1|^2 (quaternion form, exact),

    S(u) - S(u*) = sum_p D_p,   D_p = 1/2 |U_p - W_p|^2 + <w_p, R_p>,

where W_p = U_p(u*), w_p = W_p - 1 (|w_p| <= omega, #158 line 6) and R_p = U_p(u) - W_p - dU_p(u*)(u - u*). Nothing
linear survives (grad S(u*) = 0), so #96's decoupling runs with D_p in place of S_p. The only new terms are
<w_p, R_p>, which are second order in the deviation and carry the tiny factor omega = 1.03e-10.

Result: a bad block costs at least (1 - delta_B) times the flat cost rho_c^2/1422, with delta_B = 0.325
(corridor 0.274 + kept plaquettes 0.051). Rerunning #155's twisted route with C_bad / (1 - delta_B):

| | flat | twisted |
|---|---|---|
| flat background (#155) | 10^41.17 | 10^41.47 |
| #158 tier-1 route (conditional) | 10^42.35 | 10^42.65 |
| **this note** | **10^41.34** | **10^41.64** |

The needed coarse radius at the new threshold is 1.77e-12 <= 1.8e-12, where #158's omega was computed, so the
numbers are self-consistent.

| Piece | Label |
|---|---|
| Lemma B (Bregman identity, per plaquette and summed) | **proved** (algebra), **checked** on the exact action to 2e-10 |
| #96's split with D_p: no linear term anywhere | **proved** |
| Relative witness lemma (#93 Thm 1 relative to u*) | **proved** as a short modification of #93 (section 3); first-order constant **checked** 5.20 vs the proved 12 |
| delta_B constants (counts, c_q1, c_q2 from #157's majorants) | **proved** given #96's corridor count 3600 |
| Lemma G (gradient of the rest integral at u*_C) | **proved** with crude constants, flat and twisted (#151's RW1, carried to any twist by #152), share 2.2e-3, **given** abs grad H(u*) <= 1e3 (Cauchy **sketch**, section 5) |
| One step at 10^41.34 flat / 10^41.64 twisted | **proved** except the grad H bound, which is a sketch with a huge margin |

Not the mass gap. One renormalization step at enormous beta, now at a coarse background.

## 1. Lemma B (Bregman identity) — proved

Unit quaternions give phi_p = 1 - q_0 = 1/2 |q - 1|^2 exactly. Write q = W + dq Delta + R. Then

    phi(q) - phi(W) - <W - 1, dq Delta> = 1/2|q - W|^2 + <W - 1, q - W> - <W - 1, dq Delta> = 1/2 |q - W|^2 + <w, R>.

The subtracted term is grad phi_p(u*) . Delta. Summed over all plaquettes it is grad S(u*) . Delta = 0, since u* is a
critical point (#157). So S(u) - S(u*) = sum_p D_p exactly.

Check 1 (exact fiber action, #157's Vec, 2^4 blocks, Newton u* at a random coarse field |x| = 1e-4, moves of size
1e-3, 0.02, 0.1 on one block plus a corridor perturbation): the per-plaquette identity holds to 2e-10 relative, the sum
to 3e-12 (the Newton residual), and the B-part of the kept set's linear term vanishes to 5e-11 of its absolute sum.

## 2. #96's decoupling with D_p

Write the Gibbs weight as e^{-beta S(u*)} prod_p e^{-beta D_p} e^{-H} (H: Haar and pivot weights). Split exactly as
#96 section 4, with V_{B cup C} = beta sum D_p over terms touching only B and C, and V_rest = beta sum D_p over terms
touching a rest link, plus H. There is no linear term to localize: each D_p is a local function of its own links and
vanishes to second order at u*. (Equivalently: the linear term of any set of terms containing every plaquette that
depends on B has zero B-coefficients, and its C-part is the one hidden in V_rest. Check 1 confirms this.)

Two things change relative to the flat background.

**Numerator.** The witness plaquettes give 1/2 |U_p - W_p|^2, which the relative witness lemma (section 3) bounds below
by the flat cost. Every kept or dropped plaquette also carries <w_p, R_p> >= -omega |R_p|. Section 4 bounds the total.

**Theorem 2 at the background.** Part (b) (the Hessian bound) carries over with #157's H(x) - H0 <= c_H xi. Part (a)
used SO(3) invariance to get grad f(0) = 0. At a background the invariance is broken by O(omega), so grad log F(u*_C)
is small but not zero. Lemma G (section 5) bounds it.

## 3. Relative witness lemma

Let Y be a bad block, delta_Y the largest chord |U_l - V_l| over its fiber and pivot links (V = links of u*), and
eps_Y = max |U_p - W_p| over the plaquettes that depend on Y (179 on 8^4, #93's N(Y) included).

**Lemma W'.** If eps_Y + omega <= 1/6, then delta_Y <= 12 eps_Y + c omega delta'_Y, where delta'_Y is the largest
deviation over the links of the paths in #93's swap identity and c = 2 x 12 x (longest path).

Proof. #93's swap identity writes hol(A) hol(B)^-1 = prod_k g_k hol(p_k) g_k^-1 over 12 plaquettes, at u and at u*.
For unit quaternions, |g U g^-1 - g* W g*^-1| <= |U - W| + |g (W - 1) g^-1 - g* (W - 1) g*^-1| <= |U - W| + 2 omega |g - g*|,
and |g - g*| is at most the path length times delta'_Y. The rest of #93's Theorem 1 (root selection, which needs
the plaquettes within 1/6 of W_p and so of 1) is unchanged. ∎

With omega <= 2.3e-10, c omega < 1e-7. The extra term is absorbed with (a + b)^2 <= (1 + t) a^2 + (1 + 1/t) b^2 at
t = 1e-3: summed over bad blocks (each link in a bounded number of path sets, good blocks have delta <= eta), it moves
#93's 1422 by less than 0.2%. The cost per bad block stays beta delta_c^2/1422 in Lie units (beta delta_ch^2/576 in chord
units, delta_c the largest fiber-coordinate deviation).

Check 2 (exact action, 2^4 blocks): an LP over the block's 135 coordinates gives the exact first-order ratio:
each moved link component is at most 3.000 x the largest kept plaquette component, so the chord ratio is at most
sqrt3 x 3 = 5.20 to first order (191 moved components, pivots included; smallest singular value of the plaquette
map 0.93). Sampled nonlinear moves up to 0.06 give 1.00. So #93's 12 is about 2.3 times loose. Using the true
constant would cut 1422 to about 267 (a factor 5.3, about -0.7 decades on the threshold). That needs a nonlinear
proof of the sharper constant. **Guess**, not used here.

## 4. delta_B (the negative terms against the cost) — proved given #96's corridor count

Counts on 8^4 (check 3): 179 plaquettes depend on a block's 45 coordinates; they touch 466 outside fiber
coordinates; 312 moved-link slots. Majorant row sums (#157): c_q1(0) = 18.00, c_q2(0) = 1041, c_q2(r) = 1107, 1177,
1254, 1337, 1428, 1698, 2052 at r = 0.001 ... 0.01.

All ratios are against the cost delta_c^2/1422 of a bad block (delta_c >= eta, eta = rho_c/sqrt(beta) = 1.8e-13 at the
threshold; outside coordinates are small-field, deviation <= eta).

- **Dropped plaquettes (corridor).** All their coordinates are small-field, so sum |R_p| <= 1/2 eta^2 c_q2(0) N_C with
  #96's N_C = 3600 corridor links per bad block. Ratio 1422 x omega c_q2(0) N_C / 2 = 0.274.
- **Kept plaquettes, delta_c <= delta0 (Taylor).** sum |R_p| <= 1/2 (2 x 45 delta_c^2 + 466 eta^2) c_q2(delta0)
  <= 1/2 x 556 c_q2(delta0) delta_c^2.
- **Kept plaquettes, delta_c >= delta0 (linear).** |R_p| <= |U_p - W_p| + |dU_p(u*) Delta|. The first sums to at most
  312 delta_ch (chord), the second to at most c_q1(0) (45 delta_c + 466 eta). Against delta_ch^2/576 and delta_c^2/1422,
  with delta_ch >= (2/pi) delta_c, the ratio falls like 1/delta_c.

Balancing at delta0 = 0.003 gives 0.0510 (Taylor) and 0.0492 (linear). So delta_B = 0.274 + 0.051 = 0.325, and C_bad
scales by 1/(1 - delta_B) = 1.482.

The corridor term dominates and uses #96's crude count. Only plaquettes whose terms differ between numerator and
denominator need dropping. A finer split should give delta_B near 0.05 (the 466 count in place of 3600). Not done.

## 5. Lemma G (gradient of the rest integral at u*_C)

log F(b_C) = log ∫ e^{-V_rest} db_r. At the flat background its gradient at the center vanishes by SO(3) symmetry
(#96 Theorem 2(a)). At a background write g = grad log F(u*_C) = -E[grad_C V_rest]. The numerator then picks up
e^{g . Delta_C}, at most sqrt3 |g| rho per corridor link in b units, against rho^2/1422.

Crude route (proved steps): integration by parts gives E grad_r W = boundary flux (e^{-rho^2}-small). Taylor to second
order around u* with Brascamp-Lieb, E Delta_j^2 <= 1/(beta lambda'), gives E[a_r - a*_r] = -(Hess)^-1 (grad H(u*) +
O(c_q3/lambda')). RW1 bounds the Dirichlet inverse entrywise by e^{-gamma d}/lambda'. So

    |g| <= |grad H| + 176 kappa_D (|grad H| + c_q3/(2 lambda')) + c_q3/(2 lambda')   (a units),  divided by sqrt(beta) in b units.

Check 5, with c_q3 = 6.31e4:
- flat holonomy, #151 RW1 (gamma 0.07, lambda' = 1/155.9): kappa_D <= 3.4e11; share <= 2.2e-3. Closes.
- twisted: #152 shows the color blocks have the flat Schur sums and the flat floor at any twist, so #151's RW1
  holds there too. Same share 2.2e-3. Closes. (The old #117 twisted constants, gamma 0.01, would give 3.0.)

One input is a **sketch**: abs grad H(u*) <= 1e3 for the Haar density and pivot weights. grad H(0) = 0 at the flat
configuration by SO(3). H is analytic on #92's polydisc (radius 0.0345 per link), where the pivot Jacobian
4 sqrt(D)/x^3 has |vec a'|^2 well below 4, so D stays away from 0. Cauchy then gives abs grad H(u*) <= n (2 sup|H - H(0)|/R^2)
(|u*| + |x|), with |u*| + |x| <= 6e-8. The 1e3 bound needs only sup|H - H(0)| <= 1e7/n on the polydisc. I have not
computed that sup, so this stays a sketch. The margin is enormous.

The true g is O(omega) relative (the symmetric part cancels exactly). The crude route wastes about 1e10 through
kappa_D, but still has 2.2e-3 to spare.

## 6. Relation to #158

Sections 4.2 (tier 1), 4.3 (mixed) and 4.4 (plugging tier 1 into #96) of #158 are superseded: there are no tiers. #158's
F4, curvature map, r_conv, omega and tier-2 results stand and are used here (omega, |u*|).

## 7. Status

- **Proved:** Lemma B; #96's split with D_p; Lemma W' (modification of #93); the delta_B constants given #96's
  corridor count; Lemma G, flat and twisted, given abs grad H(u*) <= 1e3.
- **Checked:** the identity on the exact action; first-order witness constant 5.20.
- **Sketch:** the grad H bound (Cauchy on #92's polydisc, sup not computed).
- **Open:** the sharper corridor split; a nonlinear proof of the sharper witness constant.
- **Threshold:** one step at 10^41.34 flat / 10^41.64 twisted, proved except the grad H sketch. Single step only.

## Handoff note for Codex Astra 2

- Proved: S(u) - S(u*) = sum_p D_p with D_p = 1/2|U_p - W_p|^2 + <w_p, R_p>, so #96 runs at a background with no
  linear terms and no tiers. Negative terms cost delta_B = 0.325 of the flat bad-block cost (corridor 0.274 via #96's
  count 3600, kept plaquettes 0.051). Relative witness lemma = #93 Thm 1 plus a 2 omega |g - g*| term. Lemma G
  closes flat and twisted (share 2.2e-3, #151/#152 RW1).
- Open: (1) compute the polydisc sup that makes abs grad H(u*) <= 1e3 rigorous (sketch now); (2) replace #96's corridor count 3600 by the plaquettes that really differ
  (expected delta_B ~ 0.05); (3) prove the sharper witness constant (first-order LP gives 5.20 vs 12, worth about
  -0.7 decades).
- Next step: (3) looks most valuable. The LP dual is an explicit left inverse with l_inf norm 3; making #93's swap
  argument use those coefficients would give a nonlinear constant near 5.2.
- Run: `python3 check_fiber_background_bregman_20261216.py` (about 70 s; expects ALL PASS).

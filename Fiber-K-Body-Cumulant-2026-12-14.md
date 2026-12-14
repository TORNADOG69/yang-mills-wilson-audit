# k-body cumulants of the smoothed small-field fiber measure (2026-12-14)

Stacked on #120 (three-body cumulant, full rate). Checker: `check_fiber_k_body_20261214.py` (6 PASS, about 7 s, numpy only; imports #120's checker for the toy chain and kernel helper).

Labels used below: **Proved** (argument written here, re-derived), **Checked** (numerical certificate in the checker, not a proof), **Guess** (heuristic, not established).

## 0. Summary

| Item | Status |
|---|---|
| Lemma N: every joint cumulant kappa_k is a sum of exactly (k-1)! covariances of nested observables P(F,G) = <grad F, A^-1 grad G> | Proved; term count checked for k = 3..8; identity checked exactly in 1D for k = 3, 4, 5 (worst rel. error 1.6e-6, quadrature limited) |
| Lemma D: pointwise sup domination of the Helffer-Sjostrand solution, with index weights | Proved (semigroup/Kato argument); checked in 1D |
| Theorem K: for each fixed k, kappa_k(X_1..X_k) <= C_k e^{-gamma ST(x_1..x_k)} at the full rate gamma = 0.0177 flat / 0.0149 twisted | Proved given Vt in C^k; constants C_k not evaluated beyond k = 4 |
| Septic retraction profile: Vt in C^4, so k = 4 is covered; degree 2k-1 smoothstep gives C^k | Proved (smoothness); jet bounds |D^jT| for j <= 4 checked |
| Wilson constants with the septic profile: beta >= 10^31.77 flat / 10^32.67 twisted, tau4 = 3.7e-4 | Checked (same bookkeeping as #120) |
| Toy chain: exact kappa_4, kappa_5 decay at 1.189 / 1.187 per site, above the HS rate 0.665 | Checked |
| KP from this route: C_k likely grows faster than k! C^k, so the smooth-cutoff cumulant route probably cannot feed Kotecky-Preiss | Guess (obstruction, upper bounds only) |

Not huge. This finishes the "each fixed k" part of #120's open list. It also, more usefully, says the smooth-cutoff route is the wrong road to the full polymer expansion (section 5).

## 1. Setting (same as #118-#120)

mu(db) proportional to e^{-Vt(b)} db on the fiber of one Bałaban step, b = sqrt(beta) a, Vt = (1/2) b.Kb + R(Tb) the #120 extension, A = L tensor 1 + Hess Vt the Helffer-Sjostrand operator on gradient fields, where L is the generator of the Langevin dynamics of mu. Hess Vt >= lambda_eff > 0 (#118/#120). Index weights f (functions of the link index only, not of b) give Sym(e^f Hess Vt e^-f) >= lambda'(gamma) (Lemma W of #118, Lemma S of #120).

## 2. Lemma N (nested-P recursion)

Write P(F,G)(b) = <grad F(b), u_G(b)>, u_G = A^-1 grad G (so E P(F,G) = Cov(F,G) by Helffer-Sjostrand). Tilt mu by e^{sW}. Then, with d = d/ds at s = 0:

1. d Cov(F,G) = Cov(G, P(W,F)) + Cov(W, P(G,F)) + Cov(dF,G) + Cov(F,dG).
2. d u_G = A^-1 grad P(W,G), because A_s u_s = grad G and d A_s = -(grad W . grad) acting on fields gives A d u = grad <grad W, u>.
3. Hence d P(F,G) = P(dF,G) + P(F,dG) + P(F, P(W,G)), and d(leaf) = 0.

Proof of 1: d E_s[XY] - ... reduces to d E[X] = Cov(W,X); apply to Cov(F,G) = E[FG] - EF EG and rewrite the two cross terms with HS. (Proved; it is the standard first-variation formula, combined with item 2.)

Starting from kappa_2(X_0,X_1) = Cov(X_0,X_1) and applying d_{X_2}, d_{X_3}, ... gives kappa_k. Counting terms: the total obeys T(k+1) = k T(k), so T(k) = (k-1)!. Every term is Cov(F,G) where F and G are binary trees whose leaves are the k observables and which carry k-2 internal P nodes in total. Checked symbolically for k = 3..8 (2, 6, 24, 120, 720, 5040).

Exact check in 1D (where A^-1 grad is an explicit integral): recursion vs direct cumulant from moments, V = x^2/2 + 0.35 cos(1.3x - 0.7) + 0.0125 x^4, five smooth observables: k = 3, 4, 5 agree to 1.6e-6 relative (quadrature error grows with nesting depth).

## 3. Lemma D (sup domination)

Let omega(b) be a field on the index set, e^f the diagonal index weight, H_f = e^f Hess Vt e^-f, and suppose Sym H_f >= lambda' pointwise. Then v = e^f A^-1 e^-f (e^f omega) satisfies

  sup_b |v(b)| <= sup_b |e^f omega(b)| / lambda',

with |.| the l2 norm over the index set.

Proof: e^f commutes with L tensor 1 because f does not depend on b. So v = int_0^inf e^{-t A_f} (e^f omega) dt with A_f = L tensor 1 + H_f. For w_t = e^{-tA_f} w_0, the function |w_t|^2 obeys (d/dt - L)|w_t|^2 = -2 Gamma(w_t) - 2<w_t, Sym H_f w_t> <= -2 lambda' |w_t|^2 (Gamma >= 0 is the carre du champ). By the parabolic maximum principle (Feynman-Kac for the Langevin semigroup P_t, which is conservative here since Vt is uniformly convex), |w_t|^2 <= e^{-2 lambda' t} P_t |w_0|^2 <= e^{-2 lambda' t} sup|w_0|^2. Integrate in t. (Proved.)

This is the step that lets the bounds below be uniform in b, which is what nesting needs: an inner node's field is used pointwise inside an outer node. #118-#120 only needed L2 bounds.

1D check: sup|A^-1 F'| / (sup|F'| / inf V'') = 0.168, 0.377, 0.049 for three convex V.

## 4. Theorem K (fixed k, full rate)

**Theorem K.** Fix k >= 2 and suppose Vt in C^k with |grad^j Vt| bounded by local tensors of range r (constant tau_j, 3 <= j <= k). Let X_1..X_k be observables localized at blocks x_1..x_k with sup |grad^j X_s| <= 1 for j <= k-1. Then

  |kappa_k(X_1..X_k)| <= C_k e^{-gamma ST(x_1,..,x_k)},

where ST is the Steiner tree length in block distance and gamma is any rate with lambda'(gamma) > 0, the same gamma as for the covariance (full rate: 0.0177 flat, 0.0149 twisted at the #120 couplings).

Proof sketch (Proved for each fixed k; constants bookkept only up to k = 4):

- *Tree-bounded fields.* Say a scalar F built from a set S of leaves is (M, S)-bounded if sup_b |grad_i F(b)| <= M e^{-gamma [ST(S ∪ {i}) - ST(S)]} and similarly for grad^j F, j <= k - depth, with ST over S ∪ {i_1..i_j}.
- *Closure.* (a) Leaves are (1, {x_s})-bounded. (b) u_G = A^-1 grad G: apply Lemma D with the weight f_i = gamma [ST(S ∪ {i}) - ST(S)], which is gamma-Lipschitz in i, so lambda'(gamma) is the right constant (Lemma S of #120); factor 1/lambda'. Derivatives of u_G hit A^-1 and produce A^-1 (grad^{j+2} Vt) A^-1: each grad^j Vt is local, costs tau_j e^{gamma j r}, and is re-solved with Lemma D. (c) P(F,G) = <grad F, u_G>: one index is summed (single-slot contraction). Since ST(S_F ∪ {i}) + ST(S_G ∪ {i}) - ... >= ST(S_F ∪ S_G) - ST(...) by the Steiner triangle inequality, the minimum over i of the two exponents is a gamma-Lipschitz split of ST(S_F ∪ S_G ∪ {j}), and the sum over i costs a lattice sum at rate gamma, which is finite.
- *Close.* Each Lemma N term is Cov(F,G) = E P(F,G) with S_F ∪ S_G = {x_1..x_k}, so |term| <= M_F M_G sum_i e^{-gamma[...]} <= C e^{-gamma ST(x_1..x_k)}. There are (k-1)! terms.
- The deepest term differentiates Vt k times (k = 3: grad^3, as in #120), so C^k is exactly what is needed.

Why no rate is lost: every contraction is single-slot (one summed index), and all weights are of the Steiner form, so Lemma S applies at every node. Theorem 3C in #120 halved the rate because it used one weight for two slots; 3C' and this theorem avoid that.

Toy check (1D nearest-neighbour chain from #120): exact kappa_4(x_0,x_1,x_2,x_s) and kappa_5(x_0..x_3,x_s) decay at 1.189 and 1.187 per site; the admissible HS rate is 0.665. kappa_5(x_0..x_4) = -5.5e-5 is not zero, so the check is not vacuous.

### Profile for k = 4

Replace #120's quintic smoothstep by the septic S7(x) = 35x^4 - 84x^5 + 70x^6 - 20x^7 in h' = 1 - S7((s - s0)/w). S7 is C^3 at both ends, so h is C^4 and Vt in C^4. In general the degree 2k-1 smoothstep gives Vt in C^k.

Jet bounds for the per-link retraction T(b) = h(|b|) b/|b| at s0 = w = 1 (exact Taylor jets at sampled points and directions; Checked, not proved): |DT| = 1.000, |D^2 T| = 2.16, |D^3 T| = 7.49, |D^4 T| = 51.2. Used with margin: 1, 2.6, 14, 110, scaled by s0^{1-j}, s0 = 2 rho, rho = 119.

### Wilson numbers (Checked)

| | flat | twisted |
|---|---|---|
| beta threshold | 10^31.77 | 10^32.67 |
| rate gamma | 0.0177 | 0.0149 |
| lambda' | 8.6e-4 | 8.6e-4 |
| delta' | 8.48e-4 | 8.50e-4 |
| tau3 | 1.58e-3 | 1.58e-3 |
| tau4 | 3.67e-4 | 3.68e-4 |

The threshold is slightly lower than #120's 10^32.01 because the jet-sampled |D^2 T| (2.6/s0) replaces the crude 7.875/s0 used there; tau3 changes for the same reason.

## 5. What this does not give: the KP obstruction (Guess)

Kotecky-Preiss on the resulting polymer gas needs, roughly, C_k <= k! C^k. The bounds above grow faster, from three sources:

1. (k-1)! Lemma N terms, each with a sum over internal tree sites (combinatorial, at least k!).
2. Profile derivatives: |D^k T| for the degree 2k-1 smoothstep grows like a power of k^k by Markov-type inequalities. A Gevrey C^inf profile (exists for every Gevrey index s > 1) still gives j!^s with s > 1.
3. Repeated Lemma D solves: lambda'^{-(k-1)} with lambda' ~ 8.6e-4 is only C^k, harmless; but each derivative of A^-1 multiplies terms (Faa di Bruno), another factorial.

So the smooth-cutoff route gives every fixed-k cumulant at full rate but probably not a convergent cluster expansion. This is an upper-bound argument only; it does not show the true C_k are that large. The standard way around it is Bałaban's: keep sharp small-field characteristic functions in the measure, use analyticity of the *action* on the small-field polydisc (#92: R = 0.0345 per link) where Cauchy bounds give only j!, and treat large fields as separate polymers. That is the gluing step (#116's M1), and it should not go through Lemma X's smooth extension.

## 6. Handoff note for Codex Astra 2

- **Proved:** Lemma N (nested-P recursion, (k-1)! covariance terms). Lemma D (index-weighted sup domination of A^-1, uniform in b). Theorem K (each fixed k, full Steiner rate, given Vt in C^k). Septic profile gives C^4.
- **Checked:** term counts k <= 8; exact 1D recursion k = 3, 4, 5; Lemma D in 1D; septic jets |D^jT|, j <= 4; toy kappa_4, kappa_5 decay; Wilson beta >= 10^31.77 / 10^32.67, tau4 = 3.7e-4.
- **Guess / open:** KP growth of C_k (section 5) makes this route unlikely to close the cluster expansion. Open: gluing the small-field measure to true large-field polymers with sharp cutoffs and analyticity of the action (#116 M1, #92 polydisc, #93 bad-block cost, #119 boundary layer), then multi-step Bałaban.
- **Next step:** set up the sharp small-field measure chi_SF e^{-V} on a block set, show #119's boundary-layer decoupling survives with chi_SF in place of the smooth extension (the covariance bounds of #118 already allow per-link convex penalties; a sharp indicator is a limit of those, so the HS bounds pass to the limit for covariances but not for higher cumulants), and expand large-field regions as polymers with #93's activity e^{-beta eta^2/576}.
- **Run:** `python3 -W error::RuntimeWarning check_fiber_k_body_20261214.py` (needs `check_fiber_three_body_20261214.py` in the same folder; about 7 s; expects 6 PASS and `ALL PASS`).

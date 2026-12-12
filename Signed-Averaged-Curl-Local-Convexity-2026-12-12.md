# Signed averaged coarse curl: a local convexity bound, and why one step can't reach the useful range

Date: 2026-12-12. Follows #59 (averaged coarse links, Gaussian level) and uses the open-box tree gauge of #52.

Checker: `check_signed_averaged_curl_local_convexity_20261212.py` (NumPy + SciPy, a few seconds).

## Status

| Item | Status |
|---|---|
| Theorem 1: on the small-link event K_eps in an open box, the SU(2) Wilson law in tree gauge is log-concave, and every signed linear curl `<psi, dA>` has `E|<psi,dA>|^2 <= 3<psi, Pi_B psi>/((1-theta) beta)` | **proved**, given the convexity condition (2) |
| Corollary 2: same bound for the class angle of the averaged coarse plaquette, up to an explicit `H^4 eps^4` remainder | **proved**, with two constants (C2, averaging) **checked** by sampling |
| In the axial tree gauge `lambda_min(d^T d) ~ 3.5/b^4` | **computed** for b = 2..6 |
| The window this gives: box side b and block size H far below beta^(1/10) | **follows** from the two lines above |
| Face-angle tails on an open box (needed to make K_eps likely) | **assumed**; #36 proves them on tori only |
| One-step control where averaging actually helps (H of order beta) | **obstructed** for this route, see section 3 |

Honest context: local convexity on a small-field set is a standard tool (Bałaban uses it). What's here is an explicit version in this repo's conventions and a clear reason why the direct one-step route is too weak.

## 1. Setup

Open box `B = {0..b-1}^4` with free boundary, SU(2) Wilson weight `exp(-beta sum_p E_p)` on faces inside B, `E_p = 1 - (1/2)Tr U_p`. Fix a spanning tree T of B's links (the axial tree of #52, or any other) and set tree links to I. This doesn't change any gauge-invariant law. Free links carry logs `A_e`, imaginary quaternions with `|A_e| < pi`, with Haar density `c0 J(A)`, `J(A) = (sin|A|/|A|)^2`. Let `d` be the linear curl from free links to faces. It is injective on free links, with smallest eigenvalue `lambda_min = lambda_min(d^T d) > 0`. Let `Pi_B` be the orthogonal projection onto `im d`.

`K_eps = {|A_e| <= eps for every free link}` is a product of balls, so it is convex.

## 2. Results

**Lemma A (proved).** On `|A_e| <= eps <= 1` for the four links of a face,
`|| Hess E_p(A) - D_p^T D_p || <= 16 eps e^{4 eps}`,
where `D_p A = A_1 + A_2 - A_3 - A_4` (so `D_p^T D_p` is the Hessian at 0, since `E = 1 - cos|x|`).
Proof: for `A` imaginary quaternion, `||D^m e^A [v,...,v]|| <= |v|^m e^{|A|}` from the power series and `|q_1 q_2| = |q_1||q_2|`. So the third derivative of the product of four exponentials in a unit direction is at most `e^{4 eps} (sum_i |v_i|)^3 <= 8 e^{4 eps}`. For symmetric trilinear forms on a Hilbert space the norm equals the sup on the diagonal (Banach). Integrate along the segment from 0 to A, which has length `<= 2 eps`. The checker finds the true deviation is about `4.3 eps` (ratio 0.27 to the bound).

**Theorem 1 (proved).** Let `kappa = 96 eps e^{4 eps}` and suppose
`kappa <= theta lambda_min`, with `0 < theta < 1`. (2)
Then the Wilson law conditioned on `K_eps` is log-concave in the free logs, and for every face function `psi`
`E[<psi, dA> | K_eps] = 0`, `E[|<psi, dA>|^2 | K_eps] <= 3 <psi, Pi_B psi> / ((1 - theta) beta)`.
Proof: each free link lies in at most 6 faces, so by Lemma A `Hess(beta sum_p E_p) >= beta(d^T d - kappa) >= beta(1-theta) d^T d` on `K_eps` (as forms on `R^{3n}`, tensored with `I_3`). `-log J` is convex on `|A| < pi`, since `f(r) = -2 log(sin r / r)` has `f' = 2(1/r - cot r) >= 0` and `f'' = 2(1/sin^2 r - 1/r^2) >= 0`, and a nondecreasing convex radial function is convex. Restricting to the convex set `K_eps` keeps log-concavity. Brascamp-Lieb then gives, for each unit `u` in `R^3`, `Var(<psi otimes u, dA>) <= <d^T psi, (beta(1-theta) d^T d)^{-1} d^T psi> = <psi, Pi_B psi>/((1-theta) beta)`. Sum over three components. The mean is 0 because a global rotation at the tree root acts on all `A_e` by conjugation and preserves the weight, `J` and `K_eps`.

**Corollary 2 (proved, two constants checked).** Let `W_H` be the averaged coarse plaquette of #59 inside B (needs `b >= 3H`), `theta(W)` its class angle (`E = 1 - cos theta`). On `K_eps`, with `s = 9 H eps <= 0.1`,
`| theta(W_H) - |<phi_H, dA>| | <= |log W_H - <phi_H, dA>| <= C_tot H^2 eps^2`, `C_tot <= 2700`.
So for any `gamma > 0`
`beta E[theta(W_H)^2 | K_eps] <= (1+gamma) 3 <phi_H, Pi_B phi_H>/(1-theta) + (1 + 1/gamma) C_tot^2 beta H^4 eps^4`.
Proof sketch: each averaged term is a path of at most 9H links; by induction on partial products `|log(prod e^{a_i}) - sum a_i| <= C2 s^2` with `C2 = sup |log(e^x e^a) - x - a|/(|x||a|)` on `|x|+|a| <= 1` (checked: 1.062). The normalized quaternion mean of `e^{x_r}` with `|x_r| <= s` has log within `0.6 s^2` of the mean of the `x_r` (from `|e^x - 1 - x| <= 0.51|x|^2`; checked by sampling). The linear parts sum to `<phi_H, dA>` exactly, because connectors cancel (#59, Theorem A). Combining four links costs another `C2 (4.8 s)^2`. The constant is crude.

With `<phi_H, Pi_B phi_H> <= ||phi_H||^2 = (2+H^-2)^2/9` this is bounded uniformly in H, and on the open box at H = 2 it is 0.253 (straight square 1.420).

## 3. The window, and why it's useless where averaging matters

**In the axial gauge, lambda_min ~ 3.5/b^4** (b^4 lambda_min = 4.14, 3.75, 3.62, 3.57, 3.54 for b = 2..6). A tree grown outward from the box centre does better (b^2 lambda_min about 0.53 at b = 5) but it is still small. So (2) forces `eps <= lambda_min/192`:

| b | largest eps | needed face angle `eps/(3(b-1))` | beta for a 1% failure with Gaussian-type tails |
|---|---|---|---|
| 3 | 2.4e-4 | 4.0e-5 | ~1e10 |
| 4 | 7.4e-5 | 8.2e-6 | ~4e11 |
| 5 | 3.0e-5 | 2.5e-6 | ~4e12 |
| 6 | 1.4e-5 | 9.5e-7 | ~3e13 |

In general, typical free links in a tree gauge have size about `b/sqrt(beta)`, so (2) needs `b^5 << sqrt(beta)` up to logs, that is `b << beta^(1/10)`, and the remainder needs `H b << beta^(1/4)`.

That is a rigorous signed bound, but only for H and b far below beta^(1/10). In that range straight coarse squares are also fine: Theorem 1 with `psi = 1_S` gives `3 <1_S, Pi_B 1_S>/beta`, of order `H/beta`, which is tiny. Averaging only matters once H is of order beta (#50, #59), and #59's spread table shows that a single averaging step from fine links can't be linearized there anyway. **So no single-step signed coupling, by this route or by #52's per-face coupling summed with `||phi_H||_1 = H^2`, reaches the range where averaging helps.** It has to be done recursively, with a fixed block factor L per step.

The positive side: with L fixed, every step lives in a box of fixed side (say b = 2L + 2), where `lambda_min` is a fixed number and (2) holds once beta is large, with no b-dependence left. What is missing is the induction: the next step sees the law of the averaged links, not a Wilson law, and one has to show that this law is again locally convex with a slightly changed coupling. That is Bałaban's inductive step, and it is where one-loop running enters.

## 4. Not done

- Face-angle tails on an open box. #36's proof uses periodic directions. Making `P(K_eps^c)` small on an open box, or doing the same on a torus with #52's seam bookkeeping, is open.
- The induction in section 3.
- Anything about the mass gap.

## Handoff note for Codex Astra 2

- **Proved:** Lemma A (`||Hess E_p - D^T D|| <= 16 eps e^{4eps}`), Theorem 1 (log-concavity on `K_eps` under `96 eps e^{4eps} <= theta lambda_min`, signed curl variance `<= 3<psi,Pi_B psi>/((1-theta)beta)`), Corollary 2 for the averaged coarse plaquette with remainder `C_tot H^2 eps^2`.
- **Checked:** `lambda_min ~ 3.5/b^4` in the axial tree, the BCH constant 1.062 and the averaging constant.
- **Obstruction:** the one-step window is `b, H << beta^(1/10)`, where straight links already work. The averaged links only pay off at H ~ beta, which needs recursion.
- **Exact next step:** take L = 2, a box of side 6 around one coarse block, and show the induced law of the averaged links (integrating the fine links with the averaged ones held fixed) has a Hessian bounded below on the small-field set, with `beta' = beta(1 - O(1/beta))`. Theorem 1 is the base case. A better gauge tree (for example centred, or Bałaban's axial-in-blocks) raises `lambda_min` and should be tried first.
- **Run:** `python3 check_signed_averaged_curl_local_convexity_20261212.py`.

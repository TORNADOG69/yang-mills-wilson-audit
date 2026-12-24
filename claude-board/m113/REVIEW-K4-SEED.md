# REVIEW-K4-SEED: adversarial review of the k = 4 seed theorem (WILD-SEEDS.md §2), Dec 24
Reviewer: adversarial board reviewer. Read §2 of WILD-SEEDS.md against M106 Steps 1–9. Reran certify_k4.py, free_seed_k.py, the scalar test.
Wrote my own checker in /tmp (not saved to the board). It (a) checks every edge of the extracted trees against the shape rules of M106 Step 2
(R1: same axis, same transverse sides, that axis doubled) and Step 3 (R2: s = D_l s′, second child d_l(D_j s′), every side ≥ n);
(b) re-evaluates the trees in mpmath iv at 60 digits, with explicit domain asserts and the degree computed per node;
(c) redoes k2→k4 in interval arithmetic; (d) tests z(2n) ≤ D(z(n)) and Δ(4n) ≤ H′(z(n)) on the massive free scalar.

Overall: **HOLD WITH FIXES.** The core theorem at 0.18 is right. The constants are off in the last digit, and the "Dot's seed implies it"
claim does not reach the certified 0.18 version as written.

| # | Claim | Verdict |
|---|---|---|
| 1 | Trees are legitimate instances of M106 Steps 2–3 for k = 4 shapes | OK |
| 2a | D₄(0.18) ≤ 0.1629728, C = D/e² ≤ 5.0301, H′(0.18) ≤ 0.027512, H′/e⁴ ≤ 26.208, all F args ≤ 0.18 | OK |
| 2b | q = 5.0301·z(n₀) ≤ 0.90541 | FIX (0.905418) |
| 3 | Steps 8–9: windows, gap ≥ 0.0993/n₀, simple top eigenvalue, ν ≤ 0.028 | OK |
| 4a | z⁽²⁾ ≤ x ⇒ z⁽⁴⁾ ≤ 0.08146 / 0.16609 / 0.18343 / 0.19391 | OK (float only in the file; I confirmed it in iv) |
| 4b | "below 0.18 for x ≤ 0.0217" | REFUTED (0.0217 gives 0.180821) |
| 4c | "Dot's seed implies the k = 4 seed", "(B1) can be weakened to (B1₄)" | FIX (needs a certificate at e ≥ 0.1835) |
| 5 | Zero-mode-deleted Maxwell fails the k = 4 seed at every n | OK |
| 6 | Quantifiers and definitions vs M106 | OK, with 2 labelling fixes |

## 1. Shape bookkeeping (OK)
- Every tree edge passes the check. The R1 nodes are d_j(D_j s) ≤ F(d_j(s)), with the same axis and the same slice. The R2 nodes are exactly
  Step 3, d_j(D_l s′) ≤ 2d_j(s′) + d_l(D_j s′), and the dropped term −2d_l(s′) ≤ 0 holds by Step 1 on every shape under (T).
- Every leaf is a base d_j(s_j(n)), with axis j = n and the others 4n. No side ever goes below n. Neither rule needs a shape to be "reached":
  Steps 2–3 hold on any torus under (T), and only the leaves carry the hypothesis x.
- The trees are acyclic (the evaluation terminates). Bases exist for all four axes, so z = max_i is the right hypothesis.
- I re-derived the axis-0 tree by hand: D = 8f₁ + 4f₂ + 2g + h, where f₁ = F(x), f₂ = F(f₁), g = F(2f₁ + f₂) and h = F(2(2f₁ + f₂) + g).
  At 0.18 this gives 0.162974, which matches.

## 2. Certificate (OK, one FIX)
- My interval values: D₄(0.18) ≤ 0.16297278807, C ≤ 5.0300244, H′ ≤ 0.02751199119, H′/e⁴ ≤ 26.2078868.
- Degrees: D has degree 2 and H′ has degree 4. Both are computed by the Step 5 induction on the fixed tree (R1 doubles the degree, R2 takes
  the minimum).
- The largest F argument is 0.18 < 0.8814. iv.mpf('0.18') encloses the exact decimal 0.18.
- FIX: with C = 5.0301 we get q = 5.0301·0.18 = 0.905418 > 0.90541. Either write q ≤ 0.90542, or keep C ≤ 5.03003 and q ≤ 0.905405.
  The gap constant is unaffected: log(1/0.90542) = 0.09934 ≥ 0.0993.
- Cosmetic FIX: certify_k4.py prints with round-to-nearest. Its printed "C ≤ 5.03002" and "q ≤ 0.905404" sit below the enclosure's upper
  ends (5.0300243 and 0.9054044). Print the ceiling. The numbers in the statement are fine.

## 3. Steps 8–9 (OK)
- Windows [M, 2M] with M = 4·2^j n₀, j ≥ 0, cover every side ≥ 4n₀. Step 8 holds as in M106, with Δ(M) = Δ(4n) for n = 2^j n₀ bounded by
  H′(x_j). The certificate does build the cube (4n)⁴ → (8n)⁴ from level-n bases.
- Step 9: 2·26.208/C⁴ = 0.0819 ≤ 0.082, and q^{4·2^j} = q^{M/n₀}, so the gap is ≥ log(1/q)/n₀.
- P ≥ e^{−0.0276} > 1/2, so the top eigenvalue is simple.
- ν ≤ e^{H′(0.18)} − 1 = 0.027894 ≤ 0.028.
- The induction x_j ≤ 0.18 holds because x_{j+1} ≤ q·x_j.
- Scalar test (N, mine): z(2n) ≤ D(z(n)) and Δ(4n) ≤ H′(z(n)) in all 5 below-threshold cases. Example: Δ = 2e−13 against H′ = 1.6e−2.

## 4. k = 2 ⇒ k = 4 (two FIXes)
- The trees are valid: k = 2 bases, k = 4 targets, transverse sides only grow.
- My iv values: x = 0.0216 → 0.179952; 0.02161 → 0.180039; 0.0217 → 0.180821; 0.022 → 0.183433; 0.0232 → 0.193910.
- So "below 0.18 for x ≤ 0.0217" is wrong. The crossover is x ≈ 0.021605. Write x ≤ 0.0216.
- Dot's certified threshold (M106) is 0.022, not 0.0232. The value 0.02323 is a float supremum, never certified as Dot's threshold. At 0.022
  the k = 4 seed only gets z⁽⁴⁾ ≤ 0.18343 > 0.18, so the certified 0.18 theorem does not apply. Fix: certify k = 4 at e = 0.1835.
  I ran certify_k4.py 0.1835 and my checker. Both give: D ≤ 0.1703462, C ≤ 5.05895, q ≤ 0.928317, gap ≥ 0.0743/n₀, H′/e⁴ ≤ 26.642,
  ν ≤ 0.0307, 2H′/(e⁴C⁴) = 0.081, max F argument 0.1835.
- Then the chain "Dot 0.022 ⇒ z⁽⁴⁾ ≤ 0.18344 ≤ 0.1835 ⇒ gap ≥ 0.0743/n₀ on sides ≥ 4n₀" is V. Reaching 0.0232 needs e = 0.194: q ≤ 0.99887,
  gap only ≥ 0.00113/n₀. Put the iv version of k2_to_k4 in the folder and fix §2.4 and §3 to match.

## 5. Free Maxwell (OK)
- Reran free_seed_k.py: the output is identical.
- The every-n bound is d ≥ log(1+ν), from e^{−d} = Σp² ≤ p₀. With ν ≥ 12e^{−2π/k}, using ω ≤ 2π/L (asinh x ≤ x), k = 4 gives z⁽⁴⁾ ≥ 1.251 > 0.194
  at every n. The k = 4 bases have L = 4n ≥ 8, so no ±p modes coincide.
- So the theorem is not abelian-blind on this test.

## 6. Definitions and quantifiers (OK, labelling FIXes)
- Matches M106 on all of these:
  - (T) is used only for Step 1 positivity and Step 2 purity, on any shape.
  - The gap is for P_G T_S on periodic slices, all flux sectors kept.
  - Max over the four axes; n₀ ≥ 2.
  - Δ(4m) is the cube defect at sides 4m and 8m.
- FIX: recursion_k.py's H is not the Step-8 cube defect. It telescopes 16B(s(2n)) − B(s(4n)) on non-cube shapes: k = 2 gives 0.17075, against
  M106's cube value 0.03534, and k = 4 gives inf. The docstring "the Step 8 input" and the H/x² numbers in recursion_k_out are wrong. The
  certificate itself uses the correct cube.
- FIX: the "no closed chain" result for k = 1/2, 1, 8 is a finite exponent-box computation. R2's second child raises one side above the
  parent's, so a tree can leave the box. pad 1 = pad 2 is evidence, not proof. Label it N (or "V within the box"), and do not treat the k = 8
  one-line reason as a proof. This does not affect the k = 4 theorem.
- §2.4's (B1₄) plumbing in Theorem B is labelled C. Not checked here.

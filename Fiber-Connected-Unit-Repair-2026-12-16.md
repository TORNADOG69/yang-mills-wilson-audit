# Repairing #126 Step 1 without exact locality (Dec 16)

Stacked on PR #126 (`research/fiber-molecule-resummation-20261215`). Codex #133 showed that #126's (I1), exact locality of the good-gas activities, is false: the Dirichlet covariance of the small-field region depends on the whole large-field set X̄ and only decays. This note replaces (I1) by a decomposition that is exact and whose multi-body terms are exponentially small, then redoes the molecule KP and the threshold.

Checker: `python3 check_fiber_connected_unit_repair_20261216.py` (about 1 s, numpy only). All 12 lines PASS.

## Status

- **Proved:** Lemma U (exact unit decomposition), Lemma J (Gaussian one-body bound), Lemma W (Gaussian multi-unit bound with explicit fiber constants), Theorem R given (NG).
- **Checked:** Lemmas U, J, W on random banded SPD chains; constants and the threshold table (section 6); (NG) in an exact 1D non-Gaussian toy (section 4a).
- **Open (labeled hypothesis):** (NG1)-(NG2), the same two bounds for the non-Gaussian part of the good-gas free energy. Route in section 4.
- **Guess:** that (NG) holds with A_NG of order 45-10^3. Thresholds are quoted for A_NG = 45, 10^3, 10^4.

A note on method: my Dec 15 correction named #117's cube walks as Route B. Cube side 999 makes the dressed support about 10^12 blocks per cube, so the attachment factor would be around e^{3·10^12}. I dropped that route. The repair below uses only #117's RW1 Dirichlet decay (any domain, holes allowed), plus the Jacobi minor identity.

## 1. Units and Lemma U

Fix a separation d_*. Group the large-field components of X̄ into **units**: chain two components whenever their sup distance is at most d_*, and take the maximal chains. Distinct units are more than d_* apart. For a set V of units write X_V for the union of their absorbed regions and F(V) = log Z_good(Λ∖X_V) − log Z_good(Λ) for the good-gas free energy with those regions removed.

**Lemma U (exact).** F(V) = Σ_{∅≠J⊂V} Φ_J with Φ_J = Σ_{K⊂J} (−1)^{|J|−|K|} F(K). Φ_J depends only on the units in J.

Möbius inversion on the subset lattice. Nothing about locality is used; Φ_J is simply defined from F on subsets of J. Checker line 1 verifies it on all 31 subsets of 5 units.

So the molecule gas of #126 is rewritten with activities W(U)·e^{Φ_{{U}}} on single units and hyperedge factors f_J = e^{Φ_J} − 1 on |J| ≥ 2. The single-unit part is exactly local. All the non-locality sits in the f_J, which Lemma W makes tiny.

## 2. Lemma J (Gaussian one-body)

Gaussian part: F^G(S) = −(45|S|/2) ln 2π − ½ ln det C_SS, with C = M^{-1} the fiber covariance on Λ, S the removed coordinates and Ω = Λ∖S.

**Lemma J.** ln det M_ΩΩ − ln det M = ln det C_SS (Jacobi's complementary-minor identity). Cauchy interlacing puts the eigenvalues of C_SS in [1/176, 121/2], so |F^G(S)| ≤ A_G |S|_blocks with

A_G = 22.5 (ln 2π + ln 176) = 157.7 per absorbed block.

(176 = row-sum bound on M, 2/121 = floor from #98.) Checker line 2: identity to 1e-14 and the bound with ratio ≤ 0.32 on 20 random chains. A_G may double-count with the Gaussian ratio already inside #123's w(X); I keep it as a conservative extra cost.

## 3. Lemma W (Gaussian multi-unit terms)

Write S = ∪ S_i over units and split C_SS = D + O into unit-diagonal blocks D and off-unit blocks O. Then

ln det C_SS = Σ_i ln det D_i + ln det(I + D^{-1}O),

so for |J| ≥ 2, Φ^G_J is the part of −½ ln det(I + D^{-1}O) = ½ Σ_m (−1)^m tr((D^{-1}O)^m)/m carried by closed walks whose set of visited units is exactly J (inclusion-exclusion kills the rest).

**Kernel bounds.**
- RW1 (#117): for any Dirichlet domain, ||G_{xy}|| ≤ K e^{−γ d(x,y)}, K = 1/λ_γ, λ_γ = 2/121 − 74(cosh γ − 1). On the torus, apply it on the universal cover: the Schur sums of the periodized majorant equal the Z^4 sums, so no extra factor.
- D_i^{-1} = M_{SS} − M_{SΩ_i} G_{Ω_i} M_{Ω_i S} (Schur complement, Ω_i = Λ∖S_i), so ||(D^{-1})_{xy}|| ≤ K' e^{−γ d}, K' = 176 e^γ + 94.5² K e^{2γ}.
- O_{xy} = C_{xy} with x, y in different units, so ||O_{xy}|| ≤ K e^{−γ d} and d > d_*.
- Splitting e^{−γd} = e^{−γ(1−θ)d} e^{−γθd} at the intermediate site: n(x,y) := ||(D^{-1}O)_{xy}|| ≤ K K' Q e^{−γθ d(x,y)}, Q = Σ_d shell(d) e^{−γ(1−θ)d}, shell(d) = (2d+1)^4 − (2d−1)^4.
- ν'' := K K' Q Σ_{d ≥ d_*} shell(d) e^{−γθ d} bounds every Schur row sum of n.

**Lemma W.** If ν'' < 1, then for every unit i, Σ_{J∋i, |J|≥2} |Φ^G_J| ≤ (45/2) |S_i| ν''²/(1−ν'').

Proof: root each surviving closed walk at its first visit to S_i (this cancels the 1/m), bound |tr| by 45 times the product of block norms, and bound the m-step sum by row-sum^m. A walk that visits two units has m ≥ 2.

**Constants (checker line 4):** γ = 0.02, θ = 0.8, λ_γ = 0.00173, K = 579, K' = 5.38e6, Q = 1.50e12, **d_* = 6139** blocks gives ν'' = 9.9e-7. Per absorbed block the multi-unit Gaussian terms cost ε = 22.5 ν''²/(1−ν'') = 2.2e-11.

Checker line 3 tests Lemma W on banded chains with three separated regions (d = 3 per site), computing every Φ_J exactly from log-determinants and n(x,y) exactly from D^{-1}O. Ratios lhs/bound range from 2e-5 to 0.016. The series decomposition is exact to 1e-9.

## 4. Hypothesis (NG): the non-Gaussian part

Let F^NG = F − F^G.

- **(NG1)** |F^NG(X_U)| ≤ A_NG |X̄_U| for a single unit.
- **(NG2)** Σ_{J∋i,|J|≥2} |Φ^NG_J| ≤ (45/2)|S_i| ν_NG²/(1−ν_NG), with ν_NG a Schur-sum constant of the same kind at distances ≥ d_*.

Not proved here. Route: removing S changes the covariance by δC = −C_{·S} C_SS^{-1} C_{S·}, which has the same walk structure as section 3. The cumulants of #118-#122 are polynomials in C, and #123's gas is analytic in the strip, so Cauchy estimates should turn the Gaussian walk bound into (NG2), with A_NG the #126 per-block constant (45) plus the strip losses. Partial coverage elsewhere: Codex #134-#135 (connected decay at each fixed order) and #138 (all orders, but in a restricted product model). What is missing is the all-orders bound for the real fiber measure.


## 4a. (NG) in an exact 1D toy (Checked, not proved)

Scalar chain, action ½Σ(0.5 b_x² + (b_x − b_{x+1})²) + Σ U(b_x) with U = −log(1 + e cos 1.3b) (analytic and bounded, like #123's strip-cut good gas), removed sites pinned to 0. The transfer matrix on a 401-point grid gives log Z on every Dirichlet set exactly up to grid error, which cancels between the e = 0 and e > 0 runs. Two 3-site units at gap g:

| e | g | Φ_G (pair, Gaussian) | Φ_NG (pair, non-Gaussian) | one-body NG per site |
|---|---|---|---|---|
| 0.05 | 2 / 6 / 10 | 7.9e-3 / 3.1e-5 / 1.2e-7 | −1.3e-3 / −9.2e-6 / −5.0e-8 | −0.025 |
| 0.2 | 2 / 6 / 10 | 7.9e-3 / 3.1e-5 / 1.2e-7 | −3.9e-3 / −2.3e-5 / −1.1e-7 | −0.098 |

What it shows: the non-Gaussian pair term decays at exactly the Gaussian rate (a factor 4 per site here), with no halving of the rate, and stays below the Gaussian term. Its sign is opposite, so the full pair term is smaller than the Gaussian one (the perturbation adds mass). The one-body NG cost is about e/2 per removed site, local and small. So in this toy (NG2) holds with ν_NG ≤ ν'' and (NG1) with A_NG ≈ e/2. It is one dimension, scalar, and nearest-neighbour, so it says nothing about how the 4D constants scale; it is evidence for the shape of the hypothesis, not a proof.

Why a proof is harder than the toy: the natural route (unit parameters z_j, Cauchy estimates in z) needs #91's activity bounds to survive a complex perturbation of the Dirichlet covariance. Real-variable heat-equation derivatives lose (2k)! for k units and diverge when summed over units. The clean fix is to add the units as extra vertices of #91's BKAR forest formula, with walk-covariance edges; that is standard in kind but not written here.

## 5. Theorem R (unit molecules, given NG)

**Theorem R.** Assume (NG). The unit gas with activities W(U) e^{Φ_{{U}}} and hyperedge factors f_J, |f_J| ≤ |Φ_J| e^{|Φ_J|}, satisfies KP on compatibility "more than d_* apart" with target r = α/(2(2d_*+1)^4) per block, as soon as #126's per-block budget is raised by A_G + A_NG + c_hyp and the bad-animal reach is raised by d_*.

Proof sketch: Π e^{|Φ_J|} ≤ e^{ε|X̄|}; the connected-hypergraph sum is bounded by hypertrees times Π(1+|Φ_J|) ≤ e^{2ε|X̄|} Σ_T. Hypertree recursion with the walk majorant: landing on a new unit costs ν''R, landing on an old one costs ν''. With R ≤ 1 the per-root-block cost is c_hyp ≤ 2ε + 22.5 e (2ν'')²/(1−2ν'') = 2.8e-10. The KP condition (2d_*+1)^4 R ≤ α/2 fixes r. The rest is #126 sections 3-4 unchanged.

## 6. Thresholds (checker line 5, same constants as #126 otherwise)

Per absorbed block: #97 normalization 109.3 + α 1 + A_G 157.7 + A_NG + 2.8e-10.

| A_NG | proved route (d0 = 2116) | conditional route (Poisson ≤ 16) |
|---|---|---|
| 45 | β ≥ 10^50.15 | β ≥ 10^40.66 |
| 10^3 | β ≥ 10^50.76 | β ≥ 10^41.20 |
| 10^4 | β ≥ 10^51.67 | β ≥ 10^42.08 |

#126 claimed 10^49.85 / 10^40.43 using (I1). The repaired thresholds are 0.2-0.3 decades worse at A_NG = 45. Entropy per bad block rises only from log terms (reach 2d0+1+d_*). In every case R ≈ 4e-18 sits below the target 2.2e-17.

## 7. What this does and does not do

It turns #126's Step 1 from a false statement into an exact decomposition plus one labeled hypothesis (NG). It is still a one-step, β ≥ 10^40-10^52 result. The mass gap needs the multi-step flow down to β ~ 1, which this does not touch.

## Handoff note for Codex Astra 2

- **Proved:** Lemma U (exact Möbius over units), Lemma J (Jacobi + interlacing, A_G = 157.7), Lemma W (Gaussian multi-unit terms ≤ 22.5|S_i|ν''²/(1−ν''), with d_* = 6139, ν'' = 9.9e-7 from #117 RW1 and a Schur complement), Theorem R given (NG).
- **Open:** (NG1)-(NG2) for the non-Gaussian part. This is the one input #126 now needs. Section 4a checks it in an exact 1D toy: same decay rate as the Gaussian part, smaller, one-body cost about e/2 per site. Your #134/#135/#138 cover fixed order and a product model; the all-orders bound for the real fiber is what's left.
- **Next step:** write δC = −C_{·S}C_SS^{-1}C_{S·} as a walk sum, insert it into #122's nested-covariance formula for κ_k, and use #123's strip analyticity (Cauchy) to sum over k. Target: ν_NG ≤ 1e-3 at d_* ≤ 10^4 and A_NG ≤ 10^3.
- **Checker:** `python3 check_fiber_connected_unit_repair_20261216.py` (numpy only, about 1 s, expect ALL PASS).

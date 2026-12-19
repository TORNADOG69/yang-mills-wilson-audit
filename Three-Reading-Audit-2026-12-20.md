# Audit of the three-reading test C_P(t) (Dec 20)

This note audits the three-reading test from the Dec 20 spec. It proves the factorization the spec describes and states the exact hypotheses it needs. It also shows what a uniform q < 1 for C_P would require. It does not prove q < 1 and makes no mass-gap claim. Checker: `python3 check_three_reading_audit_20261220.py` (about 10 s).

## Setting and hypotheses

Fix the cutoff and the period (all statements are at finite mesh and finite period, before any limit). Let K be the positive self-adjoint transfer, normalized, with eigenvalues e^{-E_i}, and let A be the self-adjoint (Hermitian) insertion operator of the buffered slab. The registered same-ring reading is R(t) = Tr(K^{P'-t} A K^{t} A)/Tr K^{P'}, where P' is the free period after the slab span and offsets are matched, and H = P'/2 is the effective midpoint.

(H1) A is self-adjoint. In the repo this is the "real Hermitian shear slab" (#209, #227), and the bare source P_q is real and time-reflection even (#64).
(H2) H is the true midpoint of the free period, so R(H + s) = R(H − s).
(H3) t < t* <= H and t + b <= t* for every step used.

## Lemma TR (proved)

Under (H1)-(H3):

(a) R(t) = Σ_{i<=j} a_ij cosh(Δ_ij (H − t)) + const, with Δ_ij = E_j − E_i >= 0 and a_ij = 2|A_ij|² e^{−(E_i+E_j)P'/2}/Z >= 0 (a_ii carries half that). Proof: Tr(K^{P'−t}AK^tA) = Σ_ij |A_ij|² e^{−E_i(P'−t) − E_j t}, and (H1) makes the (i, j) and (j, i) coefficients equal, so each pair combines into 2e^{−(E_i+E_j)P'/2} cosh(Δ(H − t)).

(b) With x = H − t, x* = H − t*, C_P(t) = [R(t) − R(t*)]/[x² − x*²] = Σ a_ij (Δ²/2) f(Δ(x + x*)/2) f(Δ(x − x*)/2), with f(z) = sinh(z)/z. The Δ = 0 terms (the thermal plateau) drop out exactly. Proof: cosh A − cosh B = 2 sinh((A+B)/2) sinh((A−B)/2) and x² − x*² = (x + x*)(x − x*).

(c) C_P is positive and log-convex in t on t < t*. Proof: log f is convex ((log f)'' = 1/z² − 1/sinh² z > 0), the arguments are affine in t, products and positive sums of log-convex functions are log-convex.

(d) The step ratio ρ(t) = C_P(t + b)/C_P(t) is nondecreasing in t (log-convexity). For one mode it lies in [e^{−bΔ}, ((bΔ/2)/sinh(bΔ/2))²]: with c = bΔ/2, each factor f(z − c)/f(z) decreases in z (convexity of log f) from c/sinh c at z = c to e^{−c} as z → ∞. For the sum, ρ(t) lies between the smallest and largest per-mode ratios (mediant).

## What this means for the target (proved, given Lemma TR)

1. The latest admissible watchpoint has the largest ratio. So a uniform q must be checked at u = t* − b, the late end, not at early times.
2. q is controlled by the smallest transition energy that carries C-weight: ρ(t) <= ((b m/2)/sinh(b m/2))² where m = min{Δ_ij : a_ij > 0, Δ_ij > 0}. Thermally occupied pairs of nearly degenerate excited states (small Δ, weight e^{−(E_i+E_j)P'/2}) enter with the same sign, so a uniform q < 1 at late periods needs a source-calibrated bound showing their C-weight is negligible against the vacuum-to-excited pairs. This is a restatement of the gap at the D0 scale, not an easier estimate. A spectral gap of K alone does not give it unless the thermal weights are compared with the registered source.
3. The test does remove the plateau without making low energies look fast near the midpoint: each factor f is at least 1 and depends on Δ(x ± x*)/2, so a slow mode stays slow at every t.

## Where it breaks (checked counterexamples)

- Without (H1): a non-self-adjoint insertion (source and sink not adjoint to each other, for example a slab that is not time-reflection symmetric) gives sinh terms. On 60 random 6-level models with complex A, C_P <= 0 somewhere before t* in 5 of them, and a two-level model with A = [[0,1],[1,0]], sink [[0,1],[−1,0]] gives C_P < 0 everywhere.
- A one-unit error in H (H' = H − 1, t* <= H') did not break positivity or log-convexity in 60 random models; this is not proved.
- (d) holds on 200 random self-adjoint models, including near-degenerate excited pairs (Δ = 1e-3); the largest ratio seen is 0.9929, from the near-degenerate pair, as item 2 predicts.

## Status

Proved: Lemma TR (a)-(d) and items 1-3, under (H1)-(H3) at fixed cutoff and period. Checked: the counterexamples and the random-model checks. Open: the target itself (a uniform q < 1 at the ordered late watchpoints), which by item 2 needs a source-calibrated upper bound on the C-weight of small transition energies at the D0 scale. The four-corner test is audited separately.

# Audit of the four-corner (+,−,−,+) test

Setting as above, on one half [0, H] of a valid even ring with cuts at times 0 and H, K the reversible transfer, S the self-adjoint slab operator of span w. Place the same slab at α, α+k, α+m, α+k+m with signs +, −, −, +, all inside [0, H], and let Q be the signed sum of the four path observables. Put γ = H − α − k − m − w >= 0.

**Lemma FC (proved).** (a) E[Q | x_0, x_H] = (K^α [[S, K^k], K^m] K^γ)(x_0, x_H) / K^H(x_0, x_H). Proof: given the two cuts, the Markov property reduces each placement a to (K^a S K^{H−a−w})(x_0, x_H)/K^H(x_0, x_H); the signed sum is K^α(S K^{k+m} − K^k S K^m − K^m S K^k + K^{k+m} S)K^γ, and since powers of K commute this is K^α[[S, K^k], K^m]K^γ. All four placements must lie in the same half; otherwise the other half's kernel enters and the formula changes. (b) For every cut-measurable B, E[(E[Q|C])²] >= |E[QB]|²/E[B²] (Cauchy–Schwarz for the projection onto cut-measurable functions; all expectations in the same ring). (c) Assume K >= 0 (true for the Wilson transfer). The alternating sum is (1 − τ^k)(1 − τ^m) applied to one placement and the all-plus sum is (1 + τ^k)(1 + τ^m); for two such sums placed on opposite sides of a reflection cut, each spectral mode of K with eigenvalue λ contributes (1 − λ^{2k})(1 − λ^{2m}) >= 0 times a nonnegative weight, so the overlap is nonnegative.

Checked: (a) to 3e-14 by brute force over all 3^12 paths of a ring of period 12 (slab span 1, α = 0, k = 1, m = 2), (b) with a random pilot. Script: check_four_corner_audit_20261220.py.

What is not audited here: the spec's statement that the macroscopic square of the positive drop sum appears at the later center u + m + r0 + s0. That needs the definitions of r0 and s0, which are not in the repo; it is the step that would connect (b) to a lower bound, and it is open. The unknown is, as the spec says, a uniform source-normalized lower bound for |E[QB]|²/E[B²] at late physical watchpoints, which (b) only rewrites.

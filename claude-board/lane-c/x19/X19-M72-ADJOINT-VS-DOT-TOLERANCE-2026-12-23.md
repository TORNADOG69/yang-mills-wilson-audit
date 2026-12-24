# X19: M72's blocked-action adjoint couplings measured against Dot's acceptance tolerance (Lane C, Dec 23)

Combines main's M72 (blocked Wilson configurations projected onto the mixed (β_F, β_A) plane by two plaquette moments) with X7 (Dot's
neighbourhood (2): β ∈ [1, 1.12], |η_n| ≤ 1e−4 on character coefficients). Bears on Arrow 5 (hand-over from RG output to Dot's region).
Script x19_eta.py (weight exp(β_F c + β_A(4c² − 1)/3) as in Lane D's fa.c; η_j relative to the Wilson action matched on a_{1/2}).
Labels: V; C; N; GUESS. Adversarial review applied (interpolated row dropped; convention range added).

## 0. Result
- (V, numerics of an exact formula) Relative character deviations of a mixed action from the Wilson action matched on a_{1/2}:
  - β_F = 1.10, β_A = ±0.01: η₁ = ±2.0e−2, η₂ = ±0.13. Linear in β_A: η₁ ≈ 2.0·β_A at β_F ≈ 1.1 (asymptotically η_j ≈ 16(β_A/3)j²/β², X7).
  - M72's own points (inputs N, moment matching): η₁ = −2.7e−2 (β 2.5 k1), −2.0e−2 (β 2.3 k1), −6.8e−2 (β 2.5 k2), +9.9e−2 (β 2.3 k2).
- Threshold: Dot's |η₁| ≤ 1e−4 needs |β_A| ≲ 5e−5 with this matching; 4e−5 to 1.5e−4 across conventions (same-β multiplicative as in X7:
  η₁ ≈ 2.67β_A; minimax over the reference β on j ≤ 1: ≈ 0.66β_A). The verdict does not depend on the convention.
- Where the trajectory meets Dot's window (N/GUESS): one b = 2 step jumps from β_F 1.84 to 0.72, so no blocked configuration lands in the window,
  and M72 gives no error bars. Honest bracket: |β_A| ≤ 0.03 near the window on the β 2.3 run, 0.08 on the β 2.5 run, so η₁ ≲ 6e−2 to 0.16.
  Reaching the window needs a tuned starting β, and M72 says the projection depends on that history.
- (C) Consequence for Arrow 5: any |β_A| ≥ 1e−3 fails 1e−4 by ≥ 10×. A hand-over to Dot's (2) needs Dot's tolerance near 1e−2 on j ≤ 1 and about 0.1
  for j ≤ 2 (with an absolute tail), or an RG output certified to |β_A| ≲ 5e−5, far beyond anything on the board (X4). This quantifies X7's
  100× tolerance gap with M72's data. GUESS-level matching target for Dot: certificates at mixed actions with |β_A| ≤ 0.03.
- Not huge.

## 1. Table (x19_eta.py)
point | β_F | β_A | β_W | η₁ | η_{3/2} | η₂ | η₃
- β 2.5 k1 (l√σ 0.37) | 2.28 | −0.07 | 2.228 | −2.7e−2 | −8.8e−2 | −0.18 | −0.44
- β 2.3 k1 (0.74) | 1.84 | −0.03 | 1.822 | −2.0e−2 | −6.1e−2 | −0.13 | −0.31
- β 2.5 k2 (0.74) | 1.66 | −0.08 | 1.617 | −6.8e−2 | −0.21 | −0.43 | −0.90
- β 2.3 k2 (1.48) | 0.72 | +0.02 | 0.725 | +9.9e−2 | +0.30 | +0.62 | +1.95
- β_F 1.10, β_A ±0.01 | 1.10 | ±0.01 | 1.104/1.096 | ±2.0e−2 | ±6.2e−2 | ±0.13 | ±0.30–0.34

## 2. For the board
- Near Dot's window the M72 projection brackets |β_A| ≤ 0.03–0.08, so η₁ ≲ 6e−2 to 0.16. Dot's (2) needs |β_A| ≲ 5e−5 (4e−5 to 1.5e−4 by convention).
  Hand-over needs Dot's tolerance near 1e−2 on j ≤ 1 and 0.1 on j ≤ 2, not 1e−4. GUESS target for Dot: certify at |β_A| ≤ 0.03.

# B17: independent MC test of CT's conclusion. SU(2) Wilson, 't Hooft twist (1,1,1), fixed physical box size P (Lane B, Dec 23)
Label: N (numerics; statistical errors are jackknife, 40 bins; systematics discussed). Code: b17/twisted_mc.py (Kennedy-Pendleton heatbath,
twist as z_p = -1 plaquettes; check: the twist eater has plaquette average exactly 1). Analysis: b17/analyze_single.py and b17/analyze.py.

## Setup
- L³ × 4L lattices. β(L) = 3.0 + (11/3π²) ln(L/4) (one-loop AF), so P = La is held fixed. At β = 3.0, a√σ ≈ 0.05, so P√σ ≈ 0.2 (small box).
- Operators.
  - e ≠ 0: zero-momentum straight winding lines W_i(t), APE-smeared (0, 2, 4 steps, α = 0.5). These are odd under Ω_i and carry one flux quantum.
  - e = 0: Ω-even ops, the smeared spatial-plaquette sum and Σ_i W_i(t)² (two-flux-line op). The plaquette ops have poor overlap at large L.
    The W² op is the natural two-quantum state of B12/B13.

## Results (E·P from effective masses; t in lattice units)
| L | β | flux quantum E·P (t = 2) | e = 0 gap E·P, W² smeared (t = 2) | tree: ω_min P , 2ω_min P |
|---|---|---|---|---|
| 4 | 3.000 | 4.24(0.08) | 7.90(0.31) at t = 1 (t = 2 noisy) | 4.33 , 8.66 |
| 6 | 3.151 | 4.23(0.07) | 8.00(0.61) | 4.39 , 8.78 |
| 8 | 3.258 | 4.29(0.10); long run 4.29(0.06) | 7.58(0.63); long run (10.8k) 8.65(0.48) | 4.42 , 8.84 |
| 10 | 3.340 | 4.33(0.13) | 8.42(0.42); 7.29(1.05) at t = 3 | 4.43 , 8.86 |
(L = 4, 6, 8 have long runs (36k, 18k, 10.8k). L = 10 uses 5.4k. L = 12 is running.)

## Reading
- The flux-quantum energy times P is flat at 4.2-4.35 over a factor 2.5 in a. It sits 2-4% under tree level (4.33-4.44), as a one-loop correction
  of this size should. This confirms B12's spectrum and the twist implementation.
- The e = 0 gap times P is 7.6-8.4 with no downward trend as a -> 0. That is above 2× the single quantum minus binding. It is consistent with CT's
  conclusion E₁^{e=0} - E₀ >= c/P uniformly in a, with c ≈ 7.5-8, and with the leading two-quantum picture (2ω_min).
- There is no sign of the tunnelling partner in e = 0 ops. That is expected, since it lives in e = (1,1,1) (B13/B15).
- Systematics: effective masses at t = 1-2 are upper bounds on the lowest level in the channel only up to excited-state contamination, which
  decreases E_eff with t. At L = 10 the t = 3 value is 7.3(1.0). So the honest statement is that the e = 0 gap·P is between about 6 and 9 at every a
  tested. It is far from 0, which is the only thing CT claims.
- Scope: N, at one physical P, in a weak-coupling small box. It is a consistency check of the conditional theorem, not evidence about large P or
  the β ≈ 1 wall.

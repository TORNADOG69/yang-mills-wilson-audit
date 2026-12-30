# B96: bracketing the E24 test on 10^4 (N). VERDICT by the pre-fixed rule: CAN'T TELL AT THIS SIZE, with a favourable hint at one block
Lane B, 30 Dec 2026 ~20:05 UTC. Coordinator's idea (19:15): replicas started from the exact fine field are in equilibrium from sweep 1 and err only by residual correlation, fresh starts err by incomplete relaxation, so the two bracket the answer.
Setup: periodic 10^4, beta 2.0/2.2/2.4/2.5, 37 V per beta, three replicas per V (exact; from exact; fresh), 1500 constrained sweeps, smeared (APE 5 x .5) slice observables: smeared plaquette Ps, smeared 2x2 odd loop T2s and its sign S2s (vortex channel), plain plaquette P. Code brk.c, go3.sh, an3c.py, ratios.py; data runs3/, table ratios.out.
1. **The bracket closes.** In sweeps 750-1500 fresh replicas agree with the exact one in every mean (offsets <= 1e-3), and the conditional correlators from the two starts agree within errors at beta 2.0-2.4. At beta 2.5 they differ by ~3 sigma at d = 1 in the smeared channels (.027 vs .059 of C(0)), so the bracket is not fully closed there.
   Estimator note: observables must be CENTRED by their global mean before the two-replica products; uncentred, the d-independent variance was ~100x larger.
2. **Signal at d >= 2 is lost at every beta.** Conditional C(2)/C(0) is 0 within errors in all channels (2-sigma upper bounds .007-.05), so no rate per block (d >= 2, the recipe's measure) exists to compare; the full correlator is also noisy at d >= 2 and inconsistent at beta 2.5. Rule: NO VERDICT.
3. **Hint, d = 1 only (not the recipe's rate; d = 1 carries contact terms):** C(1)/C(0)

| beta | Ps full / cond | S2s (vortex) full / cond | P full / cond |
|---|---|---|---|
| 2.0 | .058 / .036 | .030 / .019 | .081 / .060 |
| 2.2 | .179 / .083 | .071 / .030 | .133 / .060 |
| 2.4 | .253 / .057 | .047 / .019 | .100 / .032 |
| 2.5 | .218 / .059 | .005 / -.003 | .082 / .034 |

The conditional part stays at 2-9% of C(0) and does not grow with beta, while the full part in the smeared channels grows 4x from 2.0 to 2.4. That is the favourable direction, at one block only, and it is not a pass.
4. Next: JOB-FOR-NEON-OR-DOT.md (16^4, 300-1000 V per beta, 50-150 core-hours). Not started.

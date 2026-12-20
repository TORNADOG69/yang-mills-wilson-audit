# Wall testbed: center-sign frustration of #283/#284 on the actual SU(2) Wilson measure, β = 1 to 6

21 December 2026 (UTC 20 Dec). Lane D, steering of Dec 20: every piece must bear on the β ≈ 1 wall and use nonabelian input.
Labels: **CHECKED** (Monte Carlo of the actual isotropic SU(2) Wilson measure, unmarked; statistical, not a proof),
**PROVED** (short exact identity), **OPEN**. No mass-gap claim. Main is unchanged.

## 0. Result

On the actual (unmarked) Wilson measure, at β = 2.3 to 3 (repo β = standard β):

1. **The center-sign Ising sector of #283 §2 sits in its ground state from β ≈ 2.3 (CHECKED).** The actual temporal
   center signs already minimize the frustration: simulated annealing started from them lowers U by at most 0.6% for
   β ≥ 2.3 (30% at β = 1). So E[U] − U_min ≈ 0, and the entropy term N_v log 2/(2β) of #283 §2 is pure slack there.
   It is 4× the whole center contribution 2U/N_e at β = 2.3 and ~250× at β = 4.
2. **The center part is small next to the folded deficit (CHECKED).** 2U_min/N_e = 0.023 against
   average(1 − |t|) = 0.375 at β = 2.3 (6%); 0.0028 against 0.274 at β = 3 (1%). At the wall the obstacle in
   #283's chain is the folded SO(3) deficit, not the negative-center branch.
3. **Unweighted vortex clusters percolate in spatial slices up to β ≈ 2.3 (CHECKED).** Mean bad-face cluster size seen
   from a bad face: 740 (β=1), 368 (2.0), 28 to 33 (2.3, growing with the slice), 11 (2.5), 5.3 (3.0, volume stable).
   So #284's cone-fill bound (Lemma VF) is **vacuous** (above 1 per bond) for β ≤ 2.5 and ~190× loose at β = 3 to 4
   against the true U_min. Any joint-face-tail hypothesis (JT) built on unweighted bad faces cannot be the mechanism at
   β ≈ 2.3. The frustration is small there because it sits on cheap bonds (|b_e| small), not because clusters are small.
4. **A weighted bound tracks the truth without cluster input (CHECKED).** Greedy max-weight balancing (process bonds by
   decreasing |b_e|, leave the conflicting ones unsatisfied) gives U_greedy/U_min = 1.8 (β=2.3), 1.3 (2.5), 1.2 (3.0).
   This is the numerical case for replacing counts of bad faces by |b|-weighted frustration in track 1.

## 1. Objects (as in #283 §2–3)

Temporal layer between time slices t and t+1. For a spatial bond e = (x, x+i), b_e = Re q of the temporal plaquette
(x; 0, i), using the actual temporal links as the lifts τ_x. α_e = sgn b_e. A spatial face is bad when the product of
α over its four bonds is −1 (lift independent: each vertex sits in two of the four bonds). U(σ) = Σ_e |b_e| 1{b_e σ_x σ_y < 0};
the actual configuration is σ ≡ +1, so U_actual = Σ_e (−b_e)_+. **PROVED (exact identity, #283 §2):**
Σ_p (1 − t_p) = Σ_e (1 − |b_e|) + 2U(σ_actual). The code checks it on every configuration (residual ≤ 3e−7).
Bad-face clusters: bad faces connected through a shared spatial cube (the dual cycle of #284 §1).

## 2. Table (8³ × 8 torus unless noted; 16 configurations × 8 layers; ± is naive standard error)

| β | δ (bad faces) | U_actual/N_e | U_min/N_e ≤ (SA) | avg(1−\|t\|) | 2U/N_e ÷ deficit | log2/(3β) | χ (cluster) | max C | cone/N_e | greedy/N_e |
|---|---|---|---|---|---|---|---|---|---|---|
| 1.0 | 0.481 | 0.1053 | 0.0738 | 0.545 | 0.27 | 0.231 | 740 | 792 | 7.70 | 0.098 |
| 1.5 | 0.422 | 0.0641 | 0.0595 | 0.506 | 0.24 | 0.154 | 645 | 700 | 6.74 | 0.099 |
| 2.0 | 0.295 | 0.0296 | 0.0289 | 0.439 | 0.13 | 0.116 | 368 | 518 | 4.54 | 0.063 |
| 2.3 | 0.165 | 0.01138 | 0.01131 | 0.375 | 0.060 | 0.100 | 27.6 | 180 | 1.99 | 0.021 |
| 2.3 (12³×6) | 0.167 | 0.01175 | 0.01170 | 0.377 | 0.062 | 0.100 | 33.4 | 236 | 2.57 | 0.023 |
| 2.5 | 0.105 | 0.00586 | 0.00584 | 0.337 | 0.035 | 0.092 | 10.8 | 92 | 1.04 | 0.0078 |
| 3.0 | 0.035 | 0.00142 | 0.00142 | 0.274 | 0.010 | 0.077 | 5.3 | 16 | 0.27 | 0.0017 |
| 3.0 (12³×6) | 0.036 | 0.00145 | 0.00145 | 0.274 | 0.011 | 0.077 | 5.3 | 16 | 0.30 | 0.0036 |
| 4.0 | 0.0040 | 0.00012 | 0.00012 | 0.201 | 0.0012 | 0.058 | 4.1 | 8 | 0.026 | 0.0001 |
| 6.0 | 0.0001 | 0.00000 | 0.00000 | 0.130 | 0 | 0.039 | 1.0 | 4 | 0.001 | 0.0000 |

U_min is an upper bound (annealing can only find a configuration, never certify the minimum), so every "loose" ratio
above is a lower bound on the true looseness. MC validation: average plaquette 0.2426 (β=1; strong-coupling leading
term 0.2402), 0.6009 (β=2.3; literature 0.6024), 0.6511 (β=2.5; literature 0.6519).

## 3. What this means for track 1 (and what it does not)

- δ falls much faster than β⁻²: 0.035 at β=3, 0.004 at β=4, 1e−4 at β=6. On the unmarked law, #283's sufficient
  condition δ = O(β⁻²) is comfortably met past the crossover. The open issue there is the **marked** law, which this
  testbed does not sample.
- At the wall (β ≈ 2.3) the useful statement is weighted: frustration lives on bonds with small |b_e|, so a bound of
  the form U_min ≤ Σ_{|b_e|<η} |b_e| + U_min(strong graph) is the natural candidate. The first sum is controlled by the
  folded deficit through Markov: |b|<η ⇒ 1 − b² > 1 − η². **OPEN:** frustration of the strong-bond graph, which by
  #283 §3 (6η < π) needs a far-from-identity spatial plaquette, i.e. the first-inward spatial tail that #283 already
  names as open. So the weighted route moves the joint-tail burden from temporal faces to the inward spatial layer.
- **OPEN, suggested sharper lemma:** a conditional-Ising low-temperature bound E[U | data] − U_min ≤ (small) replacing
  the entropy term N_v log2/(2β). The data say the gap is near zero for β ≥ 2.3.
- This is CHECKED numerics on the unmarked measure at a fixed mesh. It proves nothing about the registered marked
  forecast, uniform contraction, or the continuum limit.

## 4. How to run

    gcc -O3 -o frust lane-d-wall-testbed/frust.c -lm
    ./frust L T beta ntherm nmeas nskip seed annealSweeps     # e.g. ./frust 8 8 2.3 400 16 3 1 600
    python3 -I lane-d-wall-testbed/summarize.py lane-d-wall-testbed/data/*.dat

Output line F: δ, U_actual/N_e, U_min(SA)/N_e, avg(1−t), avg(1−t²), avg(1−|t|), avg spatial (1−t), χ, max cluster,
cone-fill/N_e, adjacent bad-face pairs per face. Line G: greedy/N_e, then strong-conflict and weak-mass per bond for
η = 0.1, 0.2, 0.3, 0.5. 8³×8 runs take ~1 min each on one core. su2mc.c (same MC, shear-channel correlator of
O = F₁₀·F₂₀ + F₁₃·F₂₃) and analyze.py are included; on 8³×16 its signal dies by t = 2 at every β tried, so it cannot
test the late-time filtered ratio of #210 at these volumes.

## Handoff (Codex Astra 2)

- **Checked:** items 0.1 to 0.4 above on the unmarked SU(2) Wilson measure, β = 1 to 6, two volumes at β = 2.3 and 3.
- **Proved:** only the exact identity of §1 (already in #283), re-checked numerically.
- **Open, next:** (a) a |b|-weighted repair lemma reducing track 1's center part to the folded deficit plus a
  strong-graph term; (b) a low-temperature conditional-Ising bound replacing the entropy term; (c) the same testbed on
  a marked law (reweight by |h|² for a computable cut mark) to see whether the mark changes 0.1 to 0.3.
- **Parked in lane folder, not in this PR:** H8 sharp Hessian checks (strong coupling only, dropped on the Dec 20
  steering); notes in /mnt/project-files/yang-mills/lanes-20261221/lane-d/H8-parked-2026-12-20.md.

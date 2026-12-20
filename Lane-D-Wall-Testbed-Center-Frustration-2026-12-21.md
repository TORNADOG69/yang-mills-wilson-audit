# Wall testbed: center-sign frustration of #283/#284 on the actual SU(2) Wilson measure, β = 1 to 6

21 December 2026 (UTC 20 Dec). Lane D, steering of Dec 20: every piece must bear on the β ≈ 1 wall and use nonabelian input.
Labels: **CHECKED** (Monte Carlo of the actual isotropic SU(2) Wilson measure, unmarked; statistical, not a proof),
**PROVED** (short exact identity), **OPEN**. No mass-gap claim. Main is unchanged.

## 0. Result (revised after Lane B's review: β ≈ 1 first, jackknife errors, three volumes)

Jackknife errors over configurations (each configuration averaged over its time layers), volumes 8³, 12³, 16³ (×8).

**At the wall, β = 1 (volume-converged to 1%):**
1. The center sector is **not** in its ground state. Annealing lowers the actual frustration by 29 to 30%
   (U_actual/N_e = 0.1058(2), U_min/N_e ≤ 0.0742(1) on 12³).
2. The center part is a **quarter** of the deficit: 2U_min/N_e ÷ avg(1−|t|) = 0.272 (all three volumes, ±0.001).
   Here "deficit" is the avg(1−|t|) term of #283's exact identity, not the folded 1−t² that #283 §1 controls.
3. Bad-face (vortex) clusters **percolate** in spatial slices: the mean cluster size grows with the slice volume
   (738, 2496, 5919 on 8³, 12³, 16³), and #284's cone-fill bound is vacuous (7.7 to 15 per bond).
4. So at β = 1 none of the large-β simplifications of track 1 hold: δ = 0.48, the center part is not small, and the
   unweighted cluster picture is a single giant cluster.

**Past the crossover (β ≥ 2.3):** the center Ising sits in its ground state (annealing gain 0.6 to 0.7%), the center
part is 6% of avg(1−|t|) at 2.3 (1% at 3.0), and #283's entropy term is pure slack there.

**Vortex percolation threshold in spatial slices lies between β = 2.0 and 2.3 (CHECKED).** At β = 2.0 the mean
cluster size scales with volume (1237 → 2902 from 12³ to 16³). At β = 2.3 it converges (28.9, 30.6, 30.9) and the
largest cluster is 14% of the slice's bad faces on 16³. This **corrects** the first version of this note, which read
the 8³ numbers at 2.3 as percolating. Cone fill at 2.3 is still vacuous (2.0 to 2.8 per bond) because clusters are
large though finite; it becomes useful only from β ≈ 3 (0.27 per bond, still ~190× above U_min).

**Weighted bound.** Greedy max-weight balancing stays within 1.2 to 1.8× of the annealed minimum for β ≥ 2.3 with no
cluster input; at β = 1 it is 1.3×. This is the numerical case for |b|-weighted frustration in track 1.

### Volume table (jackknife errors in parentheses)

| β | slice | δ | U_actual/N_e | U_min/N_e ≤ | SA gain | 2U_min ÷ avg(1−\|t\|) | χ | max C |
|---|---|---|---|---|---|---|---|---|
| 1.0 | 8³ | 0.4804(5) | 0.10626(15) | 0.07390(11) | 30.5% | 0.271 | 738 | 790 |
| 1.0 | 12³ | 0.4817(3) | 0.10563(20) | 0.07420(7) | 29.7% | 0.272 | 2496 | 2614 |
| 1.0 | 16³ | 0.4818(8) | 0.10583(24) | 0.07467(11) | 29.4% | 0.274 | 5919 | 6070 |
| 2.0 | 12³ | 0.2964(6) | 0.02984(17) | 0.02921(17) | 2.1% | 0.133 | 1237 | 1624 |
| 2.0 | 16³ | 0.2948(8) | 0.02979(12) | 0.02913(12) | 2.2% | 0.133 | 2902 | 3474 |
| 2.3 | 8³ | 0.1636(12) | 0.01132(10) | 0.01125(9) | 0.6% | 0.060 | 28.9 | 204 |
| 2.3 | 12³ | 0.1659(9) | 0.01154(11) | 0.01146(10) | 0.7% | 0.061 | 30.6 | 256 |
| 2.3 | 16³ | 0.1640(5) | 0.01145(9) | 0.01139(8) | 0.6% | 0.061 | 30.9 | 280 |

Run `python3 -I lane-d-wall-testbed/jk.py lane-d-wall-testbed/data/v_b*.dat` to reproduce this table.

## 1. Objects (as in #283 §2–3)

Temporal layer between time slices t and t+1. For a spatial bond e = (x, x+i), b_e = Re q of the temporal plaquette
(x; 0, i), using the actual temporal links as the lifts τ_x. α_e = sgn b_e. A spatial face is bad when the product of
α over its four bonds is −1 (lift independent: each vertex sits in two of the four bonds). U(σ) = Σ_e |b_e| 1{b_e σ_x σ_y < 0};
the actual configuration is σ ≡ +1, so U_actual = Σ_e (−b_e)_+. **PROVED (exact identity, #283 §2):**
Σ_p (1 − t_p) = Σ_e (1 − |b_e|) + 2U(σ_actual). The code checks it on every configuration (residual ≤ 3e−7).
Bad-face clusters: bad faces connected through a shared spatial cube (the dual cycle of #284 §1).

## 2. First-pass table, β = 1 to 6 (8³ × 8 unless noted; 16 configurations; naive errors; see §0 for converged values)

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

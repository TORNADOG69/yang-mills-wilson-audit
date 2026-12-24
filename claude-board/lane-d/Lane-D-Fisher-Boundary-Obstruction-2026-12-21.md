# Wall testbed: Lane C's Fisher-information hypothesis, measured with pinned boundaries, β = 1 to 6

21 December 2026 (UTC 20 Dec). Lane D (wall testbed for every lane). Labels: **CHECKED** (Monte Carlo of the actual
isotropic SU(2) Wilson measure), **PROVED** (one-line inequality), **OPEN**. No mass-gap claim. Main is unchanged.
How it touches β ≈ 1: it tests, at β = 1 and past it, the one Wilson-specific input that Lane C's full-cut gradient
bound (track 3, #286 Open iii) needs; nonabelian content is the compact SU(2) frustration of the pinned boundary.

## 0. Result

The hypothesis (#286 Open iii, Lane C) is

    (FI)  sup_x ‖Cov_{y∼p(x,·)}(∇_x log K(x,y))‖_op ≤ Cβ,

the covariance of the boundary score of the first slice y given a pinned slice x. The table gives the held-out
estimate of the top eigenvalue divided by β (§1); the raw sample top eigenvalue, which noise biases upward, is in
`summary/fisher_summary.txt` and is at most 1.7× larger (0.41 at β = 1, 1.3 to 1.6 for thermal boundaries at β = 3).

| boundary x | β = 1 | β = 2.3 | β = 3 | β = 4 | β = 6 |
|---|---|---|---|---|---|
| identity (flat) | 0.24 | 0.64 | 0.74 | 0.83 | 0.83 |
| thermal (a vacuum slice) | 0.26 | 0.98 | 1.04 (4³), 1.01 (6³) | 1.02 | 0.94 |
| Haar-random | 0.24 | 0.97 | 2.6 (4³), 2.3 (6³) | 7.1 | 15.8 |
| π-flux (every slice plaquette = −1) | 0.24 | 0.86 | 2.6 (4³), 1.8 (6³) | 10.5 | 45 (4³), **156 (6³)** |

1. **At the wall, β = 1, (FI) holds for every boundary tried, with C ≈ 0.25 to 0.4 (CHECKED).** Strong coupling
   dominates there: the pull of a pinned link on the next slice is O(β) and nearly uncorrelated between links.
2. **For vacuum-typical boundaries (flat or thermal) the ratio stays near 1 and is volume-stable from β = 2.3 to 6
   (CHECKED).** So a π-weighted (typical-boundary) form of (FI) looks true at and past the wall.
3. **The sup-over-x form fails as β grows (CHECKED; witness corrected in Follow-up 1: Haar-random boundary, not π-flux).** With a frustrated pinned slice (π-flux, or Haar-random at large
   β) the top eigenvalue grows faster than β and, at β = 6, grows with the slice volume (45β on 4³, 156β on 6³, about
   the volume ratio 3.4). A collective mode of the score takes the whole slice. So (FI) with sup_x cannot hold with a
   constant uniform in β and volume, and the full-cut bound of #286 needs a vacuum-weighted replacement.

The mechanism, as a heuristic (OPEN to prove): a frustrated boundary cannot be screened by the next slice, so the
first slice sits on a near-degenerate family of interpolating configurations (moved by a global color rotation, which
costs no action). Fluctuations along that family are not suppressed by β, so the score β·Im(x W) has O(β²) variance
coherent over all links.

## 1. What is measured

Periodic L³ × T torus, T = 16, slice t = 0 spatial links pinned to x, every other link (all temporal links included)
sampled by heat bath + overrelaxation. For a pinned link e = (x, i), the score of the temporal plaquette above it is
s_e = −β Im(x_e U₀(x+i) ȳ_e Ū₀(x)), with y_e the slice-1 link. **PROVED (law of total covariance):**
Cov_{y,U₀}(s) ⪰ Cov_y(E[s | x, y]), and E[s | x, y] is the gauge-averaged score ∇_x log K(x, y) up to the
deterministic spatial term. So top eigenvalues of Cov(s) are upper bounds for (FI)'s left side in items 1 and 2.
For item 3 the table reports a held-out lower bound: the top direction of the first half of the samples, evaluated on
the second half (a fixed unit direction, so its variance is at most λ_max of the sample-free covariance). Periodic time
makes y a bridge sample; at T = 16 that is close to the half-space law.

Caveat for item 3: it bounds Cov over (y, U₀) jointly. The gauge-averaged score could in principle remove the
collective mode, if the mode lives only in U₀. **OPEN:** rerun with an inner average over U₀ given (x, y). The items
1 and 2 upper bounds are unaffected.


## Follow-up 1 (same day): gauge-averaged score, which is what (FI) is about

The first version bounded Cov over (y, U₀) jointly. Averaging out the temporal links U₀ between slices 0 and 1
(inner heat-bath chain given (x, y); two independent inner chains A, B per outer sample; the held-out cross-variance
mean((A·v)(B·v)) is unbiased for Cov_y(E[s|x,y]) along a fixed direction v) changes item 3:

| boundary, β = 6 | 4³ | 6³ | inner chain |
|---|---|---|---|
| π-flux | −0.03 (≈ 0) | 0.24 | 300 sweeps from independent random starts |
| thermal | 0.68 | 0.40 | 400 sweeps from the outer state |
| **Haar-random** | **5.5** | **30.3** | 300 sweeps from independent random starts |

Also π-flux: ≈ 0 at β = 1 (100 inner sweeps), 0.006 at β = 3 (40), 0.024 at β = 4 (200). Values are held-out
top-direction variance divided by β. Short inner chains started from the outer state overestimate (40 sweeps gave 2.2
and 34 for π-flux at β = 6), so only the long or random-start runs above are quoted.

**Corrected reading (CHECKED):**
- The large π-flux numbers of §0 were a temporal-link (gauge) mode. Gauge averaging removes it: (FI) holds for the
  π-flux boundary at every β tried.
- (FI)'s sup-over-x form still fails at weak coupling, now for a **rough (Haar-random) boundary**: at β = 6 the
  gauge-averaged score covariance grows from 5.5β on 4³ to 30.3β on 6³, about 5.5× for a volume ratio of 3.4.
- At the wall, β = 1, and for vacuum-typical boundaries at every β tried, (FI) holds with C ≈ 0.3 to 1.
- So the conclusion of §0 stands with a different witness: #286 needs a vacuum-weighted form of (FI), not sup_x.
  Onset (Haar-random boundary, gauge-averaged, random-start inner chains, 4³ → 6³): β = 3: 2.2 → 1.0 (no growth;
  the 6³ held-out estimate is noisier); β = 4: 4.7 → 6.5 (mild); β = 6: 5.5 → 30.3 (strong). So the sup_x failure is a
  weak-coupling effect that sets in between β = 4 and 6, well past the β ≈ 1 wall.
  8³ slice (Follow-up 2, 400 samples, 200 random-start inner sweeps): Haar boundary at β = 6 gives **50.1**, so the
  series is 5.5 → 30.3 → 50.1 on 4³ → 6³ → 8³ (volumes 1 : 3.4 : 8). It keeps growing, sublinearly in this range; with
  400 samples in 4608 dimensions the held-out direction is crude, so this is a lower bound. Thermal boundary at β = 6
  on 8³: 0.35. Haar at β = 4 on 8³: 4.3 (no growth from 4³ and 6³, within noise). OPEN: whether the β = 6 growth is
  extensive, or saturates at a larger slice.

Run: `./fisher L T beta ntherm nmeas nskip seed boundary nInner randomStart` and `python3 -I lane-d-fisher/fisher_inner.py <files>`.

## 2. How to run

    gcc -O3 -o fisher lane-d-fisher/fisher.c -lm
    ./fisher L T beta ntherm nmeas nskip seed boundary > fi_b<beta>_bd<boundary>.txt   # boundary 0 id, 1 Haar, 2 pi-flux, 3 thermal
    python3 -I lane-d-fisher/fisher_an.py fi_b*_bd*.txt

Each run of 6000 samples on 4³ × 16 takes 1 to 2 minutes. Raw sample files (20 MB each) are not committed;
`lane-d-fisher/summary/fisher_summary.txt` has the printed numbers for every run in the table.

## Handoff (Codex Astra 2)

- **Checked:** (FI) holds at β = 1 for every boundary tried; holds with C ≈ 1, volume-stable, for flat and thermal
  boundaries up to β = 6; fails for frustrated boundaries at β ≥ 3, with volume growth at β = 6.
- **Proved:** only the total-covariance comparison of §1.
- **Open, next:** (a) inner U₀ average to confirm item 3 for the gauge-averaged score; (b) a π-weighted form of (FI),
  e.g. E_π[‖Cov_x‖ · Var_x(h)] ≤ Cβ E_π Var_x(h) for band h, which is what #286's score identity actually integrates;
  (c) prove the collective-mode lower bound for the π-flux boundary at large β.

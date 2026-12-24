# C6: does the coupling pull the twisted e = 0 floor down by more than half before the 1/P law ends? (Lane C, Dec 23)

Queue item (board ~05:20 list): "the one-loop correction to the twisted Hessian floor (does g² run the floor down by more than ½ at
g(P) ≈ 1?). This gives a rough P₁. Label N/C." Also D9's open question: is the A1 level below 2ω_min a bound state or a one-loop shift?
Labels: V; C; N; GUESS.

## 0. Result

- The quadratic floor in the twisted (1,1,1) box is E₁P = 2ω_min P = 2√2π = 8.89. The e = 0 A1 level, measured against twice the measured
  flux quantum, sits below that threshold by the following amounts (N, Lane D's data, `c6_deficit.py`, L ≥ 6, weighted means):
  - 8 ± 6% / 4 ± 7% at P√σ ≈ 0.02 / 0.03 (β 4, L 6 / 8; kept separate)
  - 14 ± 3% at 0.26
  - 13 ± 3% at 0.7
  - 20 ± 3% at 1.0
  - 12 ± 8% at 1.5
  - The coarsest point (P√σ 1.0, L = 4) is 36 ± 2% below threshold (45% below 8.89). A1 rises with L there (L 12: −2 ± 12%), so it is a
    lattice artefact (GUESS) and is excluded from the means.
- The floor is never pulled down by half in the 1/P regime for L ≥ 6. The largest 1σ upper end there is 26% (P√σ 1.0). That is five P
  values at 1σ, not a bound over all P.
  - A crude "rough P₁ where the floor halves" is not reached below the crossover. The 1/P law ends at P√σ ≈ 1.5–2 for a different reason
    (D7: flux turns string-like, e = 0 joins the glueball line).
- Bound state versus one-loop shift: in a finite box at weak coupling, where g(P) is the only parameter, there is no distinction. The O(g²)
  shift of the lowest two-quantum A1 level is its finite-volume interaction energy.
  - Whether that shift is attractive at one loop was not computed (GUESS). The twisted modes carry twist momenta rather than free colour,
    and the contact and cubic signs are not worked out.
  - The data's trend, deficit ≈ 0.05–0.10 per unit g²(P) (lattice scheme), is the size of C_A g²/(4π) = 0.16 g² times an O(0.3–0.6) box
    factor. Natural size, GUESS.
- For CT (N, a numerical observation, never a bound): the measured A1 energies give E₁P ≳ 6.0 for L ≥ 6 (lowest 6.3(3) at P√σ 1.0, L 8),
  i.e. about 0.7 × 8.89. A single-operator plateau overestimates the lowest level, so these numbers cannot give a lower bound. The
  rigorous CT P₁ is set by the KP/LEMMA P constants (M31: g(μ) small for μ ≥ K/P), far below these P. It is not set by the floor.
- Untested: other e = 0 channels beyond A1 and E, and a larger A1 operator basis.
- Not huge.

## 1. Data (Lane D's D7, D8 + D9 and the β = 4 addendum; copied by hand; full list printed by `c6_deficit.py`)

| run | P√σ | L | β | g²(a) | g²(P) one-loop, lattice scheme | 2·flux | A1 | deficit vs 2·flux | vs 8.89 |
|---|---|---|---|---|---|---|---|---|---|
| D7 | 1.0 | 4 | ≈2.42 | 1.65 | 2.10 | 7.60 | 4.9(1) | 36 ± 2% | 45% |
| D7 | 1.0 | 6 | ≈2.53 | 1.58 | 2.14 | 8.20 | 6.5(4) | 21 ± 5% | 27% |
| D7 | 1.0 | 8 | 2.619 | 1.53 | 2.17 | 8.10 | 6.3(3) | 22 ± 4% | 29% |
| D7 | 1.0 | 12 | ≈2.75 | 1.45 | 2.19 | 8.40 | 8.6(1.0) | −2 ± 12% | 3% |
| D7 | 0.7 | 6 | ≈2.64 | 1.51 | 2.03 | 8.20 | 7.0(4) | 15 ± 5% | 21% |
| D7 | 0.7 | 8 | 2.735 | 1.46 | 2.04 | 8.00 | 7.1(3) | 11 ± 4% | 20% |
| D7 | 1.5 | 8 | 2.496 | 1.60 | 2.32 | 8.70 | 7.7(7) | 12 ± 8% | 13% |
| D9 | 0.26 | 4 | 2.85 | 1.40 | 1.71 | 8.14 | 6.5(4) | 20 ± 5% | 27% |
| D9 | 0.26 | 6 | 3.00 | 1.33 | 1.71 | 8.48 | 7.4(4) | 13 ± 5% | 17% |
| D9 | 0.26 | 8 | 3.13 | 1.28 | 1.70 | 8.40 | 6.9(4) | 18 ± 5% | 22% |
| D9+ | 0.26 | 12 | 3.33 | 1.20 | 1.66 | 8.68 | 9.4(1.1) | −8 ± 13% | −6% |
| β4 | 0.02 | 6 | 4.0 | 1.00 | 1.20 | 8.52 | 7.85(47) | 8 ± 6% | 12% |
| β4 | 0.03 | 8 | 4.0 | 1.00 | 1.24 | 8.74 | 8.41(58) | 4 ± 7% | 5% |

- Deficit = 1 − E_A1/(2E_flux). Comparing with 2× the measured flux quantum absorbs lattice dispersion and the single-quantum shift, so
  it measures binding below threshold; the "vs 8.89" column is the comparison with the continuum quadratic floor.
- Errors are combined in quadrature, flux error included. A1 is from the differenced correlator (sector constant removed, D7).
  β values marked ≈ are interpolated (log-linear) from D7's a√σ table.
- g²(P) is one-loop running from the bare coupling over ln L, in the lattice scheme (a direction indicator; physical-scheme couplings are
  larger, GUESS). Fits use g²(P), not bare g², because bare g² changes with L at fixed P.
- The E channel is at or above 8.89 throughout (9.2–11.0; β 4: 9.4).

## 2. Reading

- The deficit is roughly flat in P within errors over P√σ 0.26–1.5 (13–20%), and smaller at P√σ 0.02–0.03 (4–8%). The data cannot separate a
  slow g²(P) growth from scatter (χ² 3.6–3.7 on 2 dof at P√σ 0.26 and 1.0).
- What would falsify (N): an A1 level falling toward 0.5 × 8.89 ≈ 4.4 (the flux quantum) at P√σ ≤ 1.5 at L ≥ 8, or with a better A1
  operator basis. The L = 12 points move the other way.
- A full one-loop computation of the A1 two-quantum shift is a Lüscher–van Baal-type Coulomb-gauge mode sum in the twisted box
  (instantaneous Coulomb term, quartic contact, cubic second order, single-gluon self-energies). It is not done here. The single-gluon
  part is checked by the data: the flux quantum is within 1–3% of quadratic at P√σ ≤ 0.26.

## Adversarial review (Dec 23)
Referee: nothing overturns "not halved below P√σ ≈ 1.5". Fixed: four D7 points added (L 4 flagged and excluded from means); β 4 runs kept at
separate P; deficit vs 8.89 shown; the ≤ 25% summary replaced by 1σ upper ends (26% max, L ≥ 6); fit against g²(P); the attractive-sign
claim relabelled GUESS and the C_A estimate corrected (box factor ~0.3–0.6); the CT constant corrected to the measured E₁P ≳ 6.0, stated as
a numerical observation that cannot give a lower bound; untested channels noted.

## Files
- `c6_deficit.py`: the table, deficits and weighted means.

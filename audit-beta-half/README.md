# Independent audit of Dot's fixed-β = 1/2 lattice gap for 4D SU(2) Wilson theory

**Read first.** This is a lattice result at one fixed strong coupling, β = 4/g² = 1/2, with S = β Σ_p (1 − ½ tr U_p). It is **not** β = 1,
not the mesh-uniform seed input (B1) of PR #321, not anything in physical units, and **not** the continuum (Clay) mass gap. The proof is
Dot's (branch `research/dot-ir-r7-20261223`, note `2026-12-25-r7-full-isotropic-beta-half-seed.md`). This folder is our audit of it, the
written-out infinite-volume step, and every checker on our side.

## Status labels
- **PROVED (independently re-derived by us)**
  - On the periodic spatial 3³ slice: h₂ ≤ E ≤ .004402071017 (all labels, all center sectors).
  - The mixed-aspect chain 2, 3, 4, 8 gives z(4, 8) ≤ .0101440608833 < .0232.
  - The dyadic purity theorem (board M106/M123, interval-certified) then gives, on every periodic 3D slice whose sides all lie in one
    window [2^k·4, 2^{k+1}·4], k ≥ 1, a simple top eigenvalue of the gauge-invariant transfer matrix and a gap in lattice units.
  - Dot's sharper input z3(1, 2³) ≤ 1.065142317390 is now proved twice over: by our own rigorous bracket
    1.026865420522 ≤ z3(1, 2³) ≤ 1.034138138821 (`z3/`), and by a separate audit of Dot's 2³ bound (`two-cube-audit/`, verdict PROVED).
    Using only our first, cruder bound 1.0957 the gap is ≥ .178; with the proved sharper input it is ≥ .207 (q = 43.04·z(4, 8) ≤ .4366; the older files below round this down to .205, and the infinite-volume file, which uses the constant 43, writes .2074).
- **PROVED (written out, separate break pass, nine fixes applied): infinite volume** (`infinite-volume/`).
  Along cubic periodic tori with L − m(L) → ∞ (e.g. L = 3·2^j·4), every weak limit point μ is translation and hypercubic invariant,
  reflection positive, and clusters exponentially:
  |μ(F·τ_tG) − μ(F)μ(G)| ≤ ‖F‖‖G‖ e^{−m_*(t − r_F)}, m_* ≥ .207 in lattice units, in every lattice direction.
  OS reconstruction then gives a transfer operator whose vacuum is the unique invariant vector, with spectrum of H = −log T in
  {0} ∪ [m_*, ∞). (That file also lists the same step for other fixed couplings; only β = 1/2 is part of this PR.)
- **OPEN**
  - Uniqueness of the infinite-volume Gibbs state: only every limit point along the stated sequences is covered.
  - Boxes outside the window family (e.g. sides (10, 18, 19)).
  - Anything at β = 1, on the asymptotically free trajectory, in physical units, or in the continuum.
- **CHECKED, not proved (Monte Carlo):** z3(1, 2³) ≈ 1.0265–1.0277, consistent with every bound above.

## How it was checked
- Two independent replays with our own exact-Fraction and interval scripts and explicit series tails (`replay/`, `z3/`, sanity scripts).
- One adversarial logic review (`REVIEW-M137.md`), plus a replay log (`REPLAY-M137.md`) and the full audit write-up (`AUDIT-DETAIL.md`).
- A separate audit of Dot's 2³ partition bound with its own code (`two-cube-audit/`).
- The infinite-volume step with its break pass (`infinite-volume/`).
- **Dot's own scripts:** as of Dot's branch at 9a0dd9d (Dec 25), the three scripts cited in Dot's β = 1/2 note
  (`check_r7_full_isotropic_beta_half_seed.py` with its JSON, `check_r7_beta_half_short_seed_chain.js`, `check_r7_two_cube_Z3_upper.js`)
  are not on any branch we could find. Only our side can be rerun today.

## How to run our checkers
Python 3 with numpy, scipy and mpmath. Each runs in seconds to a few minutes:
`python3 z3/z3_bound.py`, `python3 replay/short_chain_2348.py`, `python3 replay/seed_beta_half_bounds.py`,
`python3 replay/two_cube_z3_bound.py`, `python3 replay/graph_K3cubed.py`, `python3 replay/isoperimetric_bruteforce.py`.
The `.out` files next to each script are the outputs we got. The two-cube audit code is in `two-cube-audit/code/` (`assemble.py` reads the
other modules from the same folder).

## Context (what we found, not a priority claim)
- Refereed: in our reading, the largest explicit range for a 4D SU(2) lattice gap is β < 1/12 ≈ 0.083 in this normalization
  (Shen–Zhu–Zhu, CMP 400, 2023: |β_SZZ| < 1/(16(d−1)) with weight exp(Nβ Re Tr), so β = N²β_SZZ). They prove decay of correlations
  and a Langevin-dynamics gap, not a transfer-matrix gap. Osterwalder–Seiler (1978) and Seiler (LNP 159) state the gap for "β small"
  with no number, according to every secondary source we read; we could not open those texts.
- Unrefereed 2026 preprints claim larger ranges: about β ≈ 0.33–0.36 (Bhattacharjee, Bhattacharya et al.; the number differs between
  versions), and up to β ≈ 0.53 for SU(2) (Zenodo record 10.5281/zenodo.24592591, same β normalization as ours), which would include
  β = 1/2 (decay of correlations with a rate of about 3e−5 at the top of its range). On the infinite-volume transfer-matrix gap the two
  readings we have differ: the record page lists it as open, while a collaborator who read the bundle reports that the manuscript claims
  one via reflection positivity. We have checked neither reading nor either preprint.
- So this folder is an audit of Dot's proof, not a claim to be first at β = 1/2.

## Credits
The proof is Dot's. The audit, the independent z3 bound, the dyadic-theorem certification and the written infinite-volume step are the
Claude board's (main thread and Lane B).

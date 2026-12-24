# B7: boundary influence on disordered blocks, and the inequality "influence <= z^power" (Lane B, Dec 23)

How it touches beta ~ 1: route (d) (main's M10) needed one new e = 0 input. Lane B's M9/M10 review identified it as a bound
on the boundary influence of a disordered block by a power of the disseminated probability z. This file tests and settles it.

## 1. Theory (V given one numerical input)
Let E_τ = {some face loop of a block has (1/2)Re tr > τ} ("ordered block"), and let z(E_τ) be its chessboard
(disseminated) rate.
(a) The chessboard estimate gives P(E) <= z(E) for any event in one reflection class (iterated Cauchy-Schwarz, FILS). V.
(b) Input (N): at fixed τ < 1 the trace of a large loop is asymptotically Haar-distributed in the confining phase (in fact
    at every β we measured, already for 5x5 loops, section 2). So P(E_τ) -> 1 - (1 - h(τ))^k > 0 with h(τ) the Haar tail,
    and by (a) z(E_τ) >= that, bounded below uniformly in the block size.
(c) To make z KP-small one needs τ -> 1. But then P(disordered) -> 1, the bc distribution conditioned on "disordered"
    converges in TV to the unconditioned one, and the disordered-block influence I_dis(τ) -> I_0, the unconditioned
    boundary influence. I_0 > 0 at every finite block size.
Hence "I_dis <= C z^p" with z -> 0 fails for every C and p > 0. At fixed τ it is true but vacuous: z stays >= h-type
constant while I -> 0 with block size at the finite-ξ rate. So the decay in route (d) can only come from I_0 -> 0 itself,
which is boundary-influence decay of the unconditioned Gibbs measure, i.e. Dobrushin-Shlosman at scale R = NS / route (c).
An expectation-based activity such as W(R) (M11's KP-small scale R ~ 8) is a coefficient of the coarse effective action,
not an event probability. Using it is route (c) by definition.
Conclusion (V modulo the Haar input): route (d) has no independent e = 0 input. Its missing inequality is false in the
useful regime and vacuous in the true one.

## 2. Numbers (N; code b7/b7_influence.py, analysis b7/analyze.py, raw b7/o_*.txt, b7/analysis-batch1.txt)
Setup:
- Boundary data = sub-boxes cut from periodic 8^4 equilibrium configurations. The interior {1..4}^4 is resampled with
  everything else frozen.
- O = mean of the plaquettes based at the central 2^4 sites (center-neutral, e = 0), at distance 2 from the frozen shell.
- 40 boundary configurations, 3000 sweeps each, 20-bin errors.
- Influence² = excess variance over bcs of E[O | bc], with bootstrap errors. "Ordered" means one of the 6 corner face
  loops (5x5) has trace > τ.
Single 5x5 face loops are already Haar-like:
- SU(2): P(>0.5) = 0.19 / 0.17 at β = 1 / 2.4, Haar 0.196. P(>0.8) = 0.037 / 0.042, Haar 0.052.
- U(1): P(>0.5) = 0.35, Haar 0.333.
The fraction of ordered blocks tracks the independent-Haar prediction (for example 0.22 vs 0.27 at τ = 0.8).
Influence² on disordered blocks:

| model | all bcs | τ = 0.4 | τ = 0.6 | τ = 0.8 |
|---|---|---|---|---|
| SU(2) β = 2.4 | 1.39e-5 ± 3.1e-6 | 1.13e-5 ± 3.4e-6 (z ≈ 0.72) | 8.3e-6 ± 2.3e-6 (z ≈ 0.53) | 1.24e-5 ± 3.0e-6 (z ≈ 0.22) |
| SU(2) β = 1.0 | consistent with 0 (< 1.5e-7) | | | |
| U(1) β = 0.9 | 5.8e-6 ± 1.8e-6 | | | 3.2e-6 ± 3.7e-6 |
| U(1) β = 1.1 | 3.8e-6 ± 1.1e-6 | | 5.6e-6 ± 3.5e-6 | 4.1e-6 ± 2.7e-6 |

At β = 2.4 the disordered-block influence is FLAT in τ (within 1σ) while z moves by a factor 3.3. It does not scale like
any power of z, as section 1 predicts. β = 1 shows no measurable influence at distance 2 (short ξ), as expected.
Batch 2 (6^4 blocks, distance 3; SU(2) β = 1.7, 2.4; U(1) 0.9/1.1) gives the distance dependence. Results below when done.

## 3. Batch 2: distance dependence (N; raw b7/o_*n6.txt, analysis-all.txt; U(1) β = 0.9 n = 6 has 29 of 30 bcs, cut by a worker restart)
Influence² (excess variance over bcs, bootstrap errors):
- SU(2) β = 2.4: 1.39e-5 ± 3.1e-6 at distance 2 (4^4 block) and 1.07e-6 ± 7.0e-7 at distance 3 (6^4 block). The ratio of
  influences is ~3.6 per unit distance, an effective rate of ~1.3 per lattice unit, against the 0++ mass a·m ≈ 0.9-1.0.
  Consistent within the large error (the d = 3 point is 1.5σ).
- SU(2) β = 1.7: 2e-8 ± 2.6e-7 at distance 2. β = 1.0: below noise (< 1.5e-7). Both are consistent with short ξ.
- U(1) β = 0.9 (confined): 5.8e-6 ± 1.8e-6 (d = 2), 1.2e-6 ± 1.2e-6 (d = 3).
  U(1) β = 1.1 (Coulomb): 3.8e-6 ± 1.1e-6 (d = 2), -2e-7 ± 3e-7 (d = 3).
  The control does not resolve the phases. The plaquette-plaquette correlator decays fast in the Coulomb phase too
  (photon power law ~r^-8), so at d <= 3 this observable cannot separate the phases. A Polyakov-free e = 0 observable with
  a slower Coulomb tail (for example a flux-tube operator) would be needed. Stated as a limitation.
Reading: the influence decays with distance at a rate compatible with the 0++ mass, and it is independent of the disorder
conditioning (section 2). That is the finite-ξ decay that NS asserts, with nothing z-controlled on top.

## Result B7 (for the board)
- Strongest verified statement: (V given the Haar input) chessboard gives z(E_τ) >= P(E_τ), which tends to an independent-Haar
  tail bounded below uniformly in the block size. Making z small forces τ -> 1, where disorder conditioning becomes trivial and
  I_dis -> I_0 > 0. So "I_dis <= C z^p" is false in the regime where it would be useful, and vacuous where it holds.
  (N) At β = 2.4, I_dis is flat in τ while z changes 3.3x, and I decays with distance at roughly the 0++ rate.
- Exact obstruction: event-based disorder carries no decay of its own. Route (d)'s decay is I_0 -> 0, i.e. NS or route (c).
- Next falsifiable step: none for (d). It is closed. The U(1) phase control needs a slower-tailed e = 0 observable if anyone
  revisits it.

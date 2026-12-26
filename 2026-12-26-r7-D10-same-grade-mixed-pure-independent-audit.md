# D10 mixed × pure same-grade four individual caps: independent full raw replay
Finite beta=1 actual 3³ periodic Wilson slice only. No D12+ work. This removes owner-only raw status from the four additional same-grade singleton caps used by the stronger even-sector Gram dual, but inherited transfer/connector/variance assumptions remain conditional. No continuum claim.

## Source and full geometry
Read-only recovery of the exact Dec25 research branch archive r7-dec25-0615-specialist-replay.zip. Independently executed the two same-grade grouped profile sources with fresh process variables and independent outputs. The pure group driver and mixed residual orbit matrix driver have identical first 112 source lines, including geometry, source row ordering, all-axis projected profile and covariance CP caps. Pure group simple and non-simple disjoint: all 438615 pure support masks and 523584 normalized modes using the complete degree-ten census. Group by temporal axis0 ext cut masks and center charge, rank×fac² count, with full target orbit rotations for each source axis. Neutral center mean accounted as Frobenius triangle. Fresh exact grouped geometry matches archived counts:
- simple: 19071 profiles, total rank228744 (54756 neutral,57996 each double charge), neutral mean-square sum cap318.079306309284;
- nonsimple: 24977 profiles, total rank294840 (109836 neutral,61668 each double charge), neutral mean-square sum cap3290.104400851727.
Mixed source complete rank88047 =75492 rank-one +12555 high-residual modes, including all-even adjoint winding-five; actual source 95 rank-one orbit reps and20 high reps. Charge preserved under support orbit canonicalization, all three double charges included by orbit weighting. Rank-one and high-residual covariance cross contributions considered separately; no assumption that sample-space overlap vanishes.

The grouped pure target calculation sums weighted squares over each fixed source physical axis, then takes minimum of the three full target sums (not an unjustified min inside grouped averages). Neutral mean rank added by Frobenius triangle with actual mean bounds; double center means are zero. Underlying generic branch profile and triplet projected connector factors previously specified in the Dec25 note; direct replay preserves their exact source rather than altering scope. This is not a new proof of all inherited profile constants. The noted later relative-sector normalization correction belongs to a separate reverse-direction patch; these calculations use the original cutNorm with three factors of the same L2 partition lower, not that relative-sector min.

## Fresh independent raw output
Both simple-raw.out and non-raw.out completed exit0 and every row/column (95 rank-one,20 high) equals archived original in exact integer Q12 units. Fresh independent complete matrix mixed-matrix.out completed exit0: all 95×95 rank-one entries and all 20×20 high-residual entries as well as all (charge,rank,orbit multiplicity,mean cap) row-identities match the archived lossless sparse matrix. These are independent fresh computations, not owner arithmetic alone.

For each selected residual orbit witness retained from owner (selection need not be optimal), Python computes E_R=sum of the full fresh directed upper matrix entries over R×R. X=actual positive sample-space family operator, so one-way C(R,pure)≤sqrt(E_R E_pure) by HS Cauchy. For complement, directly sum fresh pure raw upper rows in A\R; never subtract an unrelated actual bound. Both groups are disjoint source partitions, so adding these bounds for their respective source-to-pure blocks is exact coverage. Pure diagonal input caps simpleN .000005700261, simpleD .000005235431, nonsimpleN .000208, nonsimpleD .000123817289 remain conservative inherited bounds. Every selected residual member identity, fresh matrix summation, direct complement and directed integer ceil-sqrt reproduces the owner four one-way totals:
| family pair | neutral | all three double |
|---|---:|---:|
| mixed10×pure simple10 | .000012413660 | .000015166398 |
| mixed10×pure nonsimple10 | .000075507402 | .000075214829 |
All four raw checks PASS. Sum .000178302289 (not necessarily optimal; tighter aggregate same-grade PSD upper may be retained simultaneously). These are exactly same-coordinate individual caps used by the stronger even Gram dual, and can be used simultaneously with grouped caps. No change to odd sector, D11 conditional owner sector split, or high-low ledger.

## Reproduce
In this replay directory:
node check_r7_odd3_D10_mixed_pure_grouped_crossover.js simple > simple-raw.out
node check_r7_odd3_D10_mixed_pure_grouped_crossover.js non > non-raw.out
node check_r7_odd3_D10_0615_complete_mixed_profile_replay.js mean_map.json matrix > mixed-matrix.out
python audit_replay.py
Exact output independent-check.out included. Mean map parsed during matrix execution but not used by its matrix branch; archive copy provided. The four chosen residual sets are valid certificates regardless of search optimality; exact fresh matrix, direction and coverage checked.

# Lane D track checkpoint (saved 2026-12-22 19:35 UTC, before rotating to the Dec 23 spec)

Strongest verified statements (all CHECKED Monte Carlo on the actual unmarked SU(2) Wilson measure; none proved):
1. (#287) At beta = 1 the center sector of #283 is not small and not frozen: 2U_min/N_e / avg(1-|t|) = 0.27 (8^3,12^3,16^3),
   annealing lowers frustration 30%, vortex clusters percolate. The center Ising freezes and vortex clusters stop percolating
   only between beta = 2.0 and 2.3. So track-1 smallness is a crossover/continuum tool, not a beta ~ 1 tool.
2. (#289) Lane C's Fisher-information hypothesis holds at beta = 1 for flat, thermal, Haar and pi-flux pinned boundaries
   (C ~ 0.3), and for typical boundaries at every beta to 6; the sup-over-boundary form fails for Haar-random boundaries
   past beta ~ 4 (gauge-averaged score covariance 5.5, 30.3, 50.1 beta on 4^3, 6^3, 8^3 at beta 6).
Exact obstruction: no spectral/multiscale route at beta ~ 1 was found in this lane; the candidates (H8 Bakry-Emery, MK
decimation, block Dobrushin, SO(3)-sector picture) are strong-coupling-only, U(1)-blind, or the gap restated.
Next falsifiable assignment: use the MC testbed to falsify or calibrate Dec 23 frontier claims at beta ~ 1 (angular circuit
Q vs heatbath R local comparison H_ang >= c/(1+beta) H_full; one-sided electric score lower bound; harmonic bridge detector).
Code: lane-d-wall-testbed/{su2mc.c,frust.c,jk.py} on #287; lane-d-fisher/{fisher.c,fisher_inner.py} on #289.

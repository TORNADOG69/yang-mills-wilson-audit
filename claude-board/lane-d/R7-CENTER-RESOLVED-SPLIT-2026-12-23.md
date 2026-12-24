# R7 (covering Dot): center-resolved normalization of the occupied-support sum (Lane D, Dec 23, 14:58 UTC)

## 1. Exact split (V)
Write each link U = z R~ with z in Z2 and R~ a fixed lift of its SO(3) image R. Put c_p = 1/2 tr U_p = (dz)_p s~_p |c_p|, where
s~_p = sign of the lifted plaquette, a function of R alone. Then
  Z_W = integral dR exp(beta sum_p |c_p|) Xi(R),  Xi(R) = 2^{-N_l} sum_z prod_p exp(-beta|c_p|(1 - (dz)_p s~_p)).
Xi(R) is a frustrated Z2 gauge partition function, with couplings K_p = beta|c_p| and frustration s~(R). In low-temperature form it is a gas
of thin vortex sheets (plaquettes where (dz)s~ = -1) with activity e^{-2K_p} per plaquette. The sheets may END on Z2 monopoles, the 3-cubes
where prod over faces of s~ = -1; these depend on R alone. The odd-support (half-integer label) sum of D10/D14 is exactly this
Z2 grouping: at fixed R the signed sum over supports equals Xi(R) e^{sum K}, and the absolute one equals e^{sum K}. The ratio is the
vortex-sheet gas (D14 split: prod over negative plaquettes e^{-2 beta|c|}).

## 2. Inputs of the vortex gas in Wilson ensembles (N; lane-d/vgas.c, L = 8, 30 configs)
  beta    negative plaquettes   monopole cubes   frac(e^{-2beta|c|} > sqrt2-1)   mean activity   mean activity on negative plaquettes
  1.9     0.130                 0.382            0.174                            0.216           0.450
  2.2     0.068                 0.263            0.101                            0.143           0.461
  2.5     0.029                 0.140            0.051                            0.086           0.491
  3.0     0.009                 0.051            0.018                            0.039           0.509
Monopole cubes are mostly the 4 cubes around an isolated negative plaquette (0.029 x 6 x 4 / 4 ~ 0.17 vs 0.14 at beta 2.5). So the forced
sheets are mostly single plaquettes, i.e. lattice-local. Mean activity is below the Z2 threshold sqrt2 - 1 = 0.414 at every beta, with a
"bad" (activity > 0.414) fraction of 5% (2.5), 10% (2.2) and 17% (1.9). Together with D18 (cancellation local by R = 3-4 lattice units),
a disordered (Griffiths-type) convergent expansion of Xi(R) at beta >~ 2.2 looks plausible (GUESS, not proved); 1.9 is marginal.

## 3. Obstruction for the named class (V as logic)
Class: normalizations of the occupied-support sum that group supports by their Z2 (center) structure, i.e. resum the Z2 variables z
exactly and expand the rest.
(a) Every center-blind observable F(R), such as adjoint characters chi_1(U_p) = 4c_p^2 - 1 or |c_p|, has the SAME correlations in
    SU(2) Wilson and in the positive SO(3) marginal mu_R ~ e^{beta sum|c|} Xi(R) dR. This is exact: F does not depend on z.
(b) So even if Xi(R) has a convergent local expansion, every e = 0 channel seen by adjoint operators (the 0++ glueball is the
    standard adjoint-plaquette channel, C) has exactly its SU(2) mass in mu_R. The e = 0 gap problem is transferred unchanged to a
    POSITIVE center-blind theory. Sign cancellation between supports lives entirely in the thin-vortex gas Xi. It can make the support
    sum converge (section 2), but it cannot supply the gap.
(c) The split is group-blind. U(1) contains Z2 = {+1, -1}, the same construction gives a frustrated Z2 gas over a U(1)/Z2 = U(1) marginal,
    and that marginal has the Coulomb phase at large beta. So (R3) the center-resolved class carries no nonabelian input by itself. Any
    nonabelian input must act on mu_R: SO(3) monopoles and thick vortices, i.e. the CONF/twist free-energy input of M57 (4).
Conclusion: a center-resolved normalization is the right way to organize the sign cancellation (local, lattice-scale, plausibly
convergent at beta >~ 2.2). It reduces R7's unrestricted signed support sum to (i) a thin-vortex gas, to be controlled, plus (ii) the
e = 0 gap of a positive center-blind marginal, which is the gap problem itself. Extending Dot's restricted families at beta <= 1.12 does not
touch (ii).

## 4. Next falsifiable
(N) The 0++ mass from adjoint (chi_1) vs fundamental (c) plaquette operators at beta 2.3-2.5 (two-level): (a) predicts equal plateaus.
(N) The vortex-gas expansion of Xi(R) with KP activities on sampled R backgrounds: does the Griffiths bad set percolate at beta 1.9-2.2?

## 5. Griffiths bad-set percolation of Xi(R) (14:59 UTC, N; lane-d/vgas2.c, 8 configs, union-find over link-sharing plaquettes)
Bad plaquette = activity e^{-2 beta|c|} > thr. Largest bad cluster / all bad, at L = 8 -> 12:
  beta 1.9: thr 0.414: 0.965 -> 0.965 | thr 0.3: 0.996 | thr 0.2: 1.000      (percolates)
  beta 2.2: thr 0.414: 0.593 -> 0.619 | thr 0.3: 0.92  | thr 0.2: 0.99       (percolates at every threshold)
  beta 2.5: thr 0.414: 0.021 -> 0.006 | thr 0.3: 0.076 -> 0.028 | thr 0.2: 0.77 -> 0.78 (finite at 0.3+, percolates at 0.2)
  beta 3.0: all thresholds finite (0.004-0.006 at L 12)
Correction to section 2's GUESS: a disordered (Griffiths) expansion of Xi with bad threshold at or below sqrt2-1 FAILS at beta <= 2.2 (the bad set
percolates; the infinite cluster holds 60-100% of bad plaquettes). At beta 2.5 it survives only with threshold >= 0.3, which is too weak a
smallness for a KP bound (KP needs activity well below the Z2 critical 0.414 on the bad set's complement AND a non-percolating bad set). So the
center-resolved signed sum has a lattice-local convergent expansion only at beta >~ 2.5-3 (a sqrt(sigma) <~ 0.19), and ELSE the vortex gas itself
is in a percolating regime. Since the window (D11/D15) needs l sqrt(sigma) ~ 0.7-1, this is a second, independent reason why the R7 sum cannot
be made convergent on the scale where confinement sets in.

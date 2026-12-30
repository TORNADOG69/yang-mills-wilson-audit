# D48: how fast a whole-boundary change is forgotten inside a 4D SU(2) box, beta 1 to 2.4 (Lane D, 30 Dec 2026). Label N only
# (Monte Carlo evidence); nothing proved. For main's M206 (gauge-invariant DS/Olivieri needs GSM uniformly over boundaries on a
# cube of side ~8-10). Code lane-d/d48/box.c (from D42's bx.c), run.sh / run2.sh (resumable), an48.py, an48.out, raw/, raw2/.

## Setup
Box {1..8}^4 with every non-interior link FIXED (as D42). Heat bath + 2 overrelaxation per step, 500 steps thermalization, 20,000
steps per chunk, 20 batches (first 2 dropped), 4 independent seeds per (beta, boundary). Observable: mean Re U_p (= tr/2) over the
all-internal plaquettes in each depth bin (depth = distance of the plaquette centre to the fixed layer, in lattice units 1 to 4).
Boundaries: cold (all 1); coldG = cold after a random gauge transformation at every non-interior site (an exact symmetry of the box
law, so it must equal cold: PURE-GAUGE CONTROL); hot (Haar per link); vortex (a Dirac sheet of -1 links forcing a centre vortex
through the box, as D42); naflux pi/2 (nonabelian flux, a different generator per direction); flux pi (every outer plaquette -1).
Errors: batch means; checked against the spread of the 4 seeds (agree within ~1.5x; the seed spread is quoted where it matters).

## Results (N)
1. Control: coldG = cold at every beta and depth within errors (largest |z| 2.1 among 28 entries). M207's pitfall does not arise for
   these gauge-invariant bin averages.
2. beta = 1: at depth 1 the boundaries differ by up to .020 (flux pi vs cold); at depth 1.5 by <= .00017; from depth 2 on nothing is
   resolved (<= 1e-4). Forgetting rate > 9 per lattice unit near the wall (as D42).
3. Rates of |<P>_bc - <P>_cold| vs depth (fit over depths >= 1.5 with z > 4), per lattice unit:
   beta 1.5: 3.4 (hot), 3.5 (naflux), 3.3 (flux pi), from depths 1.5-2 only (zero beyond).
   beta 2.0: 1.61, 1.61, 1.66 (depths 1.5-3; at depth 3 the hot-cold difference is .00246 +- .00022 by seeds, at 4 consistent with 0).
   beta 2.4: 1.17, 1.20, 1.27 (depths 1.5-4). At the box centre (depth 4) the hot-cold difference is still .0051 +- .0003 (seeds):
   the decay flattens there (.0058 at 3.5, .0051 at 4); part of that is the other five faces (see part 2 below).
   These rates sit close to the lightest glueball mass in lattice units at these couplings (C, from memory: a m(0++) ~ 1 at 2.4;
   Lane C's X86 slice gives ~1.05), as expected if the boundary is forgotten through the lightest channel.
4. Vortex boundary: at beta 2.0 its effect decays (-.0021, -.0008, -.0005, -.0001 at depths 1, 2, 2.5, 3); at beta 2.4 it does NOT:
   -.0020 at depth 1 and -.0029 +- .0003 at depth 4. A forced vortex sheet crosses every depth, so its bin-averaged effect is
   topological, the same plateau Lane B found (B86/B88). It is the twisted flux sector, which M191/B87 set aside (Gibbs weight
   e^{-18} to e^{-35}), not a failure of mixing within a sector.

## What this says for M206 (N, with guesses marked)
- Within the untwisted sector, for the boundaries tried, a whole-boundary change is forgotten at a rate close to the glueball mass:
  > 9 (beta 1), ~3.4 (1.5), ~1.6 (2.0), ~1.2 (2.4) per lattice unit. Against the threshold log 3 ~ 1.10 that M206 takes from D42,
  this rate stays above it up to about beta 2.4 and is marginal there (GUESS: it crosses near beta ~ 2.4-2.5, where a m(0++) ~ 1).
  So a side 8-10 GSM certificate is not ruled out by these data on [1.1, 2.3], and becomes marginal at 2.4.
- Caveats: (i) these are LOWER bounds on the sup over boundaries and over local observables (bin averages, six boundaries); a worse
  boundary or a localized observable could decay more slowly; (ii) whole-boundary change, not one boundary link; DS-type criteria
  need the per-link influence summed over the boundary, which has the same rate but a prefactor ~ area; (iii) side 8 only (part 2
  checks the centre flattening at sides 10, 12); (iv) the vortex plateau shows that uniformity must be restricted to a flux sector.

## Part 2 results (N; an48b.out, an48c.out, raw2/, raw3/; soft wall in raw/)
- Sides 10, 12 at beta 2.4 (hot and naflux vs cold, 4 seeds): local rate 1.3 at depth 2-2.5, falling to ~0.6 at depth 4-5; centre offset
  .0051 / .0035 / .0018 at sides 8 / 10 / 12. So at 2.4 there is a slow tail below log 3, not only the five-other-faces effect.
- Side 12 at beta 2.0: hot - cold = .0041, .0018, .0004, 0 at depths 2.5, 3, 3.5, 4+ (rate ~2.3 there): no slow tail.
- Side 12 at beta 2.2: .0065, .0019, .0008 at depths 3, 4, 5 (rate ~1.2 then ~0.9): the slow tail starts between 2.0 and 2.2.
- Lane F's F16 soft wall boundary (all +1, checkerboard signs on boundary links crossing x1 = c | c+1), side 8: on bin-averaged
  plaquettes it is gone by depth 2 at beta 1.5, by 3.5 at 2.0, and slow at 2.4 (-.0028, -.0020, -.0018, -.0012 at depths 2-3.5).
  F16's transport-metric influence is much larger (it is plaquette-blind); these bin averages are only lower bounds.
- Reading (N): a uniform-boundary GSM at side 8-10 with rate above log 3 is plausible in these observables up to beta ~ 2.0-2.2 and fails
  from ~2.2-2.4, in line with F16's "closed in practice from 2.2". The vortex sheet effect at 2.4 is a flux-sector plateau (B88).
Status: finished at these sizes; no review pass yet (pure-gauge control and seed spreads are the checks). Next if reopened: per-plaquette
(not bin-averaged) influence near the soft wall, and side 14-16 at 2.2-2.4 to fit the tail.

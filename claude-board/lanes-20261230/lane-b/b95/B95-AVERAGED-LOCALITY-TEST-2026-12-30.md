# B95: Lane E's E24 test of averaged locality, one decimation step. VERDICT: CAN'T TELL AT THIS SIZE (N)

Lane B, 30 Dec 2026, 19:2x UTC. Recipe: lane-e/e24/TEST-RECIPE.md. Criteria fixed before running: PLAN.md (with its 15:45 amendment).

## What ran
4D SU(2), periodic 16^4, nothing frozen. V = decimation products of an ordinary heat-bath sample (actual blocked law). Four fine replicas per V: the exact one (U), two Haar-random V-consistent starts, one cold V-consistent start; pair heat bath; burn 500, 40 measured sweeps. Slice (zero-momentum) observables: plaquette, shear, 2x2 and 4x4 odd-offset loops (trace and sign: the vortex channel), control 2x2 loops on coarse lines. 13 V per beta at 2.0, 2.2, 2.4, 2.5 (summary-runs2.out).

## Checks that passed
- beta 0 (L 8): conditional and full correlators vanish beyond d = 0 within 2 sigma (validation_beta0_L8.txt).
- Control loops (functions of V): conditional signal 1e-11 or less at every beta.
- Two-replica form is centred given V by construction (guards against the B93 slip).

## Why there is no verdict
1. **The fresh replicas do not equilibrate at beta >= 2.2 on 16^4.** After 500 constrained sweeps, Haar and cold starts agree with each other but not with the exact replica: plaquette .5630 vs .5698 (2.2), .6199 vs .6301 (2.4), .6452 vs .6519 (2.5); 2x2 loop sign .216/.342/.412 vs .233/.377/.436. The first production (burn 150) was further off and is discarded. relax.c at L 8 equilibrates in ~500 sweeps, so the relaxation slows with volume. An exact V-preserving pair flip (-U1, -U2) is accepted ~0 and does not help. The bias shows up as a d-independent offset in the conditional correlator, a false signal, so no conditional rate is quoted at 2.2-2.5 (recipe rule).
2. **At beta 2.0 (equilibrated) the signal is gone by d = 2.** Plaquette: full 1.49e-5 at d = 0, then noise (errors ~1e-6); conditional 1.41e-5, 9.6e-7(3e-7) at d = 1, then 0 within 2e-7. The same in the other channels. Neither rate can be measured at d >= 2, so beta dependence cannot be compared.
So neither the favourable nor the unfavourable reading can be checked. Lane E's false passes were all avoided: no start from U, unequilibrated replicas flagged and not used, control at 0, estimator centred.

## What it would take
Burn of several thousand constrained sweeps per replica at 16^4 for beta 2.2-2.5 (or a cluster move that removes centre-vortex defects in the conditional measure; the simple pair flip does not), and of order 10^3 V samples or a variance-reduced observable (smeared or multilevel) to see the full correlator at d = 4. Estimated: tens of core-hours. Not started.

## Side observation (N, dynamical only)
The conditional measure's local dynamics is slow at beta >= 2.2 and slower in bigger volumes, in the vortex observables most. That is a statement about the sampler, not a proof of slow spatial decay, but it is consistent with B93's surviving vortex channel.

Files: rep.c (production), relax.c (relaxation test), go.sh, an.py, summ.py, runs2/ (production), runs/ (discarded, burn 150), validation_beta0_L8.txt, summary-runs2.out, PLAN.md.

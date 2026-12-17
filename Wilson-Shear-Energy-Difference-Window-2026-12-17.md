# Exact energy-difference window for the interacting Wilson shear test

17 December 2026. Finite isotropic 4D SU(2) Wilson transfer, with conditional consequences for the cutoff-first #64 test. This is a relative reduction, not a mass-gap estimate. The positive gauge-invariant transfer is standard; see [Osterwalder–Seiler](https://doi.org/10.1016/0003-4916(78)90039-8) and [Lüscher](https://bib-pubdb1.desy.de/record/396349).

## Place the insertion symmetrically inside a fixed slab

Use compatible meshes as in #131. Write 2L for the physical time period and 4 for the fixed slab width in physical units. Put the bare shear smear with center 2 inside that slab and call its signed transfer kernel X. Its spacetime support, including the finite link stencil, is strictly inside the slab on fine meshes; the optional reflection-covariant caps of #131 also satisfy this. The kernel includes the ordinary Wilson weights throughout the slab, with the usual half spatial-boundary weights. Gauge invariance at the boundaries puts the operator on the physical transfer space. Time reflection about the slab midpoint leaves the integral insertion invariant, so X=X*. The finite-volume transfer is normalized by its largest eigenvalue and written exp(-aH) per lattice step; physical energies E_r of H are nonnegative. The common normalization of the signed kernel cancels in ratios.

For even separation parameter n=2j in #64, translate the midpoint of the reflected insertions to the time cut as in #131. Then the positive-half insertion starts at j, its midpoint is 2+j, and its half kernel is

    N_j = exp(-j H) X exp(-(D-j) H),       D=L-4.

The original Wilson two-cut identity gives the reflected covariance ||N_j||_HS^2/Z, with Z independent of j. Using identical Riemann weights for each translated insertion gives the registered ratio ||N_j||_HS^2/||N_0||_HS^2. No new conditioning or change in the gauge measure is used here.

## Exact positive weight and a uniform bound independent of the period

In a physical energy basis, self-adjointness of X permits interchange of r,s in half of the double sum. Thus

    ||N_j||_HS^2
      = sum_(r,s) |X_rs|^2 exp[-D(E_r+E_s)]
                            cosh[(D-2j)(E_r-E_s)].

This is the usual finite-period transfer spectral sum, applied to the smeared signed kernel instead of an instantaneous observable. Define mu from the normalized j=0 weights on d=|E_r-E_s|. It is a probability measure when the separated baseline is nonzero. The exact ratio is

    R_(a,L)(2j) = integral cosh((D-2j)d)/cosh(Dd) d mu(d).

For D>=2j and d>=0, the multiplier is exp(-2jd) times
(1+exp[-2(D-2j)d])/(1+exp[-2Dd]); the second factor lies in [1,2]. In particular, for every E>0,

    exp(-2j E) mu([0,E]) <= R_(a,L)(2j)
                      <= mu([0,E]) + 2 exp(-2j E).

All constants are independent of cutoff and period. The left side includes exactly degenerate transitions. The probability in this bound is the squared relative baseline norm of the matrix entries in the energy-difference window. Neither the partition function nor an estimate on the absolute size of X is needed.

## Ordered-limit criterion and what would still need proof

If for some E>0 the ordered limit superior (mesh first at fixed sufficiently late extracted period, then period) of mu([0,E]) is zero, then R(2j)<=2 exp(-2j E). This gives the sufficient #64 exponent and hence the conditional selected-theory bound m>=E/2. Conversely, an exponential bound on an unbounded even subsequence at rate M forces that same ordered limit superior to vanish for every E<M. This does not assert that mu has a unique infinite-volume limit and never swaps the two limits.

In particular, a lower energy bound on all states in a nontrivial spatial center sector is not by itself a solution: a center-neutral shear kernel can connect two states in that sector with equal or nearby energy. As in [de Forcrand–von Smekal](https://arxiv.org/abs/hep-lat/0107018), center-sector *partition* weights have a standard twisted formulation. The weight here is a different, insertion-weighted spectral measure. An actual estimate must control its near-diagonal part relative to the separated bare baseline, not merely count flux states or bound individual energies.

## Minimal order-of-limits counterexample to an inference

This is a three-state transfer diagnostic, not a Wilson counterexample. Energies are 0,1,1 and spatial reflection signs are +,+,-. Take the real symmetric odd insertion X with the only unordered nonzero entries X_02=a^4 and X_12=1. It has identically zero vacuum and thermal mean, all nonvacuum energies are at least 1, and its norm stays bounded. In the normalized baseline the zero energy-difference mass is

    mu({0}) = 2 exp(-2D) /
              [a^8(1+exp(-2D)) + 2 exp(-2D)].

It goes to 1 if cutoff is removed first at fixed D, but to 0 if D goes to infinity first. A lower bound on the bare baseline of order a^8 does not prevent this failure. This example shows why a fixed-cutoff thermal suppression estimate or an energy gap by itself will not control the normalized ordered Wilson test without insertion-relative input.

The companion checker uses rational transfer eigenvalues and verifies the symmetrization, the uniform comparison, and the three-state weights. The unresolved problem is to actually make the interacting Wilson near-diagonal weight vanish below a positive physical E. No evidence that it does so is asserted here.

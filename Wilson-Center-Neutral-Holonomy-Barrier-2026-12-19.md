# The flat holonomy barrier survives center projection

19 December 2026. Exact finite-lattice follow-up to [#211](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/211), addressing whether removing center-odd winding sectors is enough to rescue a pointwise contraction route to the [#64 shear target](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64). It is not a spectral or continuum obstruction.

## Center-even kernel

Use the shifted isotropic SU(2) Wilson action of #211, normalized Haar, a spatial torus of side L >= 4, and k >= 1 temporal steps. Let G = (Z/2)^3 act on a spatial slice by multiplying links crossing one fixed seam per spatial direction by the central element -I. The projector onto the invariant subspace is the average over G. Simultaneously twisting every time slice preserves each spatial plaquette and cancels the two seam factors in every affected temporal plaquette, so the gauge-projected transfer commutes with G. Its restriction to invariant functions is represented on the quotient by the orbit-averaged kernel B(U,V) = (1/8) sum_g K_k(U,gV), with pushforward Haar as reference measure. By commutation, it is symmetric and invariant in each endpoint separately. Contractible local plaquette polynomials, including the bare shear, are center-invariant. The positive normalized ground state is center-invariant by simplicity and symmetry at fixed lattice.

Let U have every link equal to I. Fix Q in su(2) with exp(pi Q) = -I and unit angular speed, and take V with all direction-1 links equal to exp(pi Q/(2L)) and every other spatial link I. Both endpoints are exactly flat. For every g, the direction-1 winding loop of gV has trace zero; this distinguishes its center orbit from that of U even after site gauge transformations. Define

    E(L,k) = k L^3 [1 - cos(pi/(2 k L))].

Then for fixed L,k,

    lim_(beta -> infinity) beta^(-1) log [B(U,U) B(V,V) / (B(U,V) B(V,U))] = 2 E(L,k).

This gives an explicit lower bound on the leading slope of the full projective diameter, not an assertion that the chosen pair attains that diameter.

## Exact action minimum

Gauge-transform the open slab to temporal gauge starting with the identity transformation at time 0, as in #211. The transformed final endpoint is gauge-equivalent to gV. Its every direction-1 winding loop still has distance pi/2 from I, by conjugacy and the trace-zero condition. For each transverse row let theta_i, i=1,...,kL, enumerate the angular distances of its temporal increments of direction-1 links. Product and path triangle inequalities give sum_i theta_i >= pi/2. Indeed the product of final row links has angle at most the sum of those links' individual angles, each of which is bounded by the sum of the corresponding temporal increments from identity.

Scale all theta_i down proportionally so their sum is pi/2. This cannot increase the action since 1-cos(theta) is increasing on [0,pi]. The scaled angles all lie in [0,pi/2], where 1-cos is convex, so Jensen gives row cost at least kL [1-cos(pi/(2kL))]. All L^2 rows are disjoint and the remaining action is nonnegative. Thus the full unweighted action (without beta) is at least E(L,k) for every twist. For the identity twist, take every temporal and transverse link I, and every direction-1 link on time slice t equal to exp(t pi Q/(2kL)). All spatial plaquettes remain identity, and exactly k L^3 temporal plaquettes have angle pi/(2kL). This attains the lower bound. For either diagonal the untwisted constant spatial path gives minimum zero. The same off-diagonal minimum applies in reverse by symmetry.

For each twist the integration space at fixed L,k is compact with full-support product Haar and continuous action. The logarithmic rate of its integral is the negative minimum: the full integral is at most exp(-beta times minimum), and any open neighborhood where the action is within epsilon of the minimum gives a positive-measure lower bound. A finite positive-weight average selects the smallest action minimum. These four rates yield the cross ratio above. Positive multiplicative endpoint rescaling, including the ground-state transform, cancels in this ratio.

## Finite-beta bound and scope

In each diagonal keep the identity term of the average and use the Haar boxes of #211 with radius delta = 1/(16kL). There are fewer than 4kL^3 integrated links and each ball has Haar probability at least delta^3/12. The constant path is flat; all perturbed plaquettes cost at most 8 beta delta^2 each, for a diagonal action cost at most (3/16) beta L/k. Set A = log(12(16kL)^3). Each diagonal is at least (1/8) exp[-(3/16) beta L/k - 4kL^3 A]. Each off-diagonal term is at most exp[-beta E(L,k)]; using 1-cos(x) >= 2x^2/pi^2 gives E(L,k) >= L/(2k). Thus the quotient projective diameter obeys

    Delta(B) >= (5/8) beta L/k - 8 k L^3 A - 2 log 8.

The finite-beta constants can be checked directly: 48/16^2 = 3/16 and 2(1/2 - 3/16) = 5/8. The exact minimizing path is an analytic upper certificate, not a numerical fit. For fixed k or large kL, 2E(L,k) is asymptotic to (pi^2/4) L/k. This is a slope in the fixed-lattice beta limit; one cannot interchange it with L=P/a and k=b/a. In particular the Haar-volume term above does not allow an inference in that physical scaling. The result rules out center projection alone as a fix for worst-case short-block projective contraction; it does not show that these endpoints carry meaningful normalized shear weight. The missing estimate is a ground-state-weighted comparison for the center-even signed shear at fixed physical separations, rather than pointwise control over all flat boundary orbits.

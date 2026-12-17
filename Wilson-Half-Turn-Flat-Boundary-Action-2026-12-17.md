# A flat-holonomy obstruction to pointwise half-turn contraction

17 December 2026. This is an exact finite-slab calculation in the **actual** isotropic 4D SU(2) Wilson action. It rules out a uniform worst-boundary shortcut for the rotation-deficit estimate of #200, not a bound after averaging typical cuts, and not a statement about the mass gap.

## Boundary data with zero spatial curvature

Take an M³ cubic spatial torus and an open time slab of m lattice steps. Let R be the half-turn about axis 1. Fix an imaginary unit I in SU(2)'s quaternion model and let U be the constant commuting link field with U_1=U_2=exp(I pi/(2M)), U_3=1. Thus the two fundamental holonomies H_1,H_2 are both I. The upper endpoint R U has H_1=I,H_2=-I. All spatial plaquettes in either boundary are the identity. The holonomy of the loop that winds once in axis 1 and then once in axis 2 is -1 for U and +1 for R U, regardless of the choice of starting site. Calling S the Wilson action without beta, let S_min(M,m) be the least action with these endpoints. With two identical endpoints (U,U) the least action is exactly zero.

## A volume-improved exact slab bound

Use the bi-invariant angular metric d(U,V)=acos(Re(U^-1 V)) on SU(2). The two-winding loop at a fixed spatial root is related to its top-time translate by conjugated factors from 2Mm temporal plaquettes along the world sheet. This follows by transporting each spatial edge by vertical links in one step and using the telescoping product triangle inequality, then repeating through m steps. Temporal parallel transport cannot change the central endpoint products -1 and +1. Hence the sum of the 2Mm plaquette angles is at least pi.

For angles in [0,pi] whose sum is at least pi, the sum of 1-cos(angle) is at least k(1-cos(pi/k)), where k is their number. Reduce angles monotonically until the sum is pi. At that sum, replacing any pair by its average does not increase the action, by the cosine addition identity and nonnegativity of cos((x+y)/2). Repeatedly averaging the largest and smallest converges to equality. Sum the resulting bound over all M³ spatial roots. Each temporal plaquette in direction 1 or 2 occurs in exactly M of the world sheets, because varying the starting coordinate along one full winding does not change that strip. Therefore

    2 M³ m [1-cos(pi/(2Mm))] <= S_min(M,m)
                              <= M³ m [1-cos(pi/(Mm))].

For the upper bound use temporal links 1 and linearly interpolate the axis-2 constant link phase from pi/(2M) to -pi/(2M) with axis 1 unchanged. Spatial plaquettes remain 1. Only the M³m direction-2 temporal plaquettes contribute, each at angle pi/(Mm). A simpler lower bound via 1-cos(x)>=2x²/pi² is M/m. The volume factor comes from the exact multiplicity of the translated loops, not treating them as independent.

## Sharp large-depth action at fixed spatial side

In fact, at fixed M,

    lim_(m->infinity) m S_min(M,m) = pi² M/2.

Here is the metric argument, with its order of limits explicit. Fix temporal gauge on the open slab, allowing the upper spatial endpoint to move in its gauge orbit. Consecutive spatial fields then have temporal action given by the sum of 1-cos of their linkwise angular distances. Along minimizers with S=O(1/m), the maximum link step is O(m^-1/2), so replacing this part of m S by the quadratic interpolated path energy changes it by O(1/m). Constant-speed linkwise geodesic interpolation in rescaled time [0,1] has bounded H¹ energy in the finite product SU(2) manifold (embed each factor as the unit round S³). Compactness gives a uniformly convergent subsequence and weak H¹ lower semicontinuity; the upper endpoint stays in its compact orbit. Every spatial plaquette at every grid time approaches identity uniformly because its nonnegative individual action is at most O(1/m), including endpoints which are flat. The interpolated steps also approach zero uniformly. Thus the limiting path lies in flat connections, and its kinetic energy is a lower bound for liminf m S_min.

Flat connections on the periodic lattice, modulo periodic gauge, are commuting triples of based holonomies up to simultaneous conjugation. This follows by constructing a parallel frame on the spatial universal cover; its three deck transformations are the holonomies. On the regular locus (some holonomy noncentral), write their angles as theta in an open patch of the torus (R/2pi Z)^3 modulo the simultaneous sign involution. A local representative has constant links exp(I theta_i/M) in direction i. At an H¹ path in the regular locus the representatives and gauges can be chosen smoothly as local functions of the spatial fields: use the parallel frame, pick the axis of a noncentral holonomy on a chart, and take local roots. The constant Abelian tangent I dot(theta_i)/M is orthogonal to all gauge tangents X_x-Ad_(U_i) X_(x+i) in the product metric. Indeed pairing against I removes the adjoint action, and the sum of each periodic difference is zero. The squared norm of that horizontal tangent is M * sum_i dot(theta_i)^2, so any flat path has length at least sqrt(M) times its holonomy path length on regular intervals.

If the path avoids all-central triples, lift it through the regular double cover of the angle torus. Its endpoints are (pi/2,pi/2,0) and either (pi/2,-pi/2,0) or its negative, modulo periods. Either choice has flat torus distance pi. If it hits an all-central triple, consider the initial and final regular pieces up to the first and from the last such hit. Their angle lengths total at least 2 * pi/sqrt(2), by distance to the set of triples of angles in {0,pi}. Hence all flat paths have kinetic energy at least M pi²/2 by Cauchy–Schwarz. The explicit linear interpolation gives the matching upper limit. This proof holds at fixed M, not for joint space/time/mesh limits.

## Consequence for the half-turn quotient

Write K_m for the Wilson slab kernel from fixed spatial endpoints with temporal links integrated. Finite product Haar has full support and the action is continuous on compact configuration space, so beta^-1 log K_m tends to minus the minimum action up to endpoint-independent normalization; identical boundary spatial terms also cancel. Consequently

    lim_(beta->infinity) beta^-1 log [K_m(U,R U)/K_m(U,U)]
      = -S_min(M,m) < 0

at fixed M,m. The normalized odd/even boundary score (K-K_R)/(K+K_R) therefore tends to one at this flat cut. A uniformly good contraction on **every** small-curvature boundary is not available by that route. This is an endpoint holonomy obstruction to a worst-case kernel estimate. It says nothing about the probability of this cut under the Wilson two-cut law or its normalized shear weight. The missing estimate must use typical-boundary or relative spectral information.

The companion checker verifies the 2Mm strip size and the exact translated-plaquette multiplicities, and records numerical action brackets; the inequalities and large-depth constant are analytic.

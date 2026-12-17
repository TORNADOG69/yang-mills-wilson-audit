# Logarithmic holonomy scales and a harmonic curvature law for periodic SU(2) Wilson

Tornado guy | 2026-12-17 | Research draft following #203

This is a **fixed finite periodic lattice, β→∞** statement for the original
Wilson weight. No Gaussian replacement of the action is made before taking
the limit. Let the four integer side lengths be L₁,L₂,L₃,L₄≥2 (one may take
all spatial sides M≥4), V=∏L_i, and use normalized Haar per link. Use the
tree gauge and four based coordinate holonomies h_i of #203, with gauge
frame fixed at the root. Let r be the largest norm of their imaginary
quaternion parts. Put `F_β(p)=√β log U_p`, identifying the Lie algebra of
unit quaternions with R³ and choosing the principal logarithm away from
the measure-zero exceptional cut.

The following conclusions concern the periodic trace:

1. `Z/(β^(-(9V-3)/2) log β)` tends to a finite strictly positive constant.
   The logarithmic scale `-log r/log β` converges to uniform on (0,1/4).
   Equivalently the holonomies draw from an entire logarithmic interval of
   scales, not just one β^-1/4 neighborhood after rescaling.
2. The joint limit of scaled plaquette curvature and the logarithmic
   scale factors across those two parts. In the stated gauge the curvature
   is the sum of an independent ordinary standard Gaussian in the subspace
   of exact two-cochains (the image of the linear lattice curl) and a random
   constant-in-space-time harmonic Gaussian. To specify the latter, draw
   u uniform on the color sphere S² and a direction v uniform on real
   projective three-space (the antipodal quotient of uniform S³). Conditional
   on u,v the harmonic field, in orthonormal harmonic coordinates, is
   standard Gaussian on `(v ∧ R⁴) ⊗ u^perp`, of dimension six. Haar reflections
   or color gauge rotations do not change this description.
3. For the representative quadratic shear made from based principal
   plaquette logarithms, the space-time average
   `A_ij = (1/V)∑_x ∑_μ F_β,iμ(x)·F_β,jμ(x)` for i≠j
   has limiting variance at least 2/V². The harmonic part alone has
   variance exactly 2/V². This operator is a diagnostic; we do not
   identify it with the separated, smeared normalized bare #64
   observable on a cutoff-removal trajectory.

## 1. Refined Laplace calculation at the logarithmic singularity

The periodic #203 comparison gives an exact Haar change of variables
from tree-gauged links to four holonomies h_i and extra v_e: the latter
are independent Haar after right multiplication by the appropriate
word in h. There are p=3V−3 of them. The sixteen choices of central
signs for the four holonomies are equivalent by multiplying links by
flat Z/2 cochains. These sign changes leave plaquette holonomies
unchanged, preserve link Haar, and can be taken to be identity on the
spanning tree by a vertex coboundary. Therefore it suffices to work
where each h_i is near +1 and multiply the integral by sixteen.
Outside any small fixed joint central region the contribution is
O(β^(-(9V-3)/2)), with no logarithm, by the largest-vector estimate
of #203 (and if an extra v_e is far from identity the cost is
exponential). In the central region the part r≤β^-1/4 also has that
bound. These estimates apply to bounded tests, including those of
the logarithmic scale.

Partition by the index j of the largest imaginary norm, ignoring
ties of Haar measure zero. In the central charts write
```
x_j = r u,
x_i = r a_i u + β^-1/2 r^-1 b_i  (i ≠ j),
a_j=1, b_j=0, b_i ∈ u^perp;
v_e = Exp(β^-1/2 z_e).
```
Let δ=β^-1/2/r², and set t=-log r/log β. In the leading range
0<t<1/4, at each fixed t both r and δ tend to zero, and the
largest-vector bounds become `a_i²+δ²|b_i|²≤1` (for i≠j).
The Jacobian of x_j is r²dr dΩ(u); for each i≠j the longitudinal
factor is r and the transverse factor is (β^-1/2/r)². The product
gives `β^-3 dr/r`, and dr/r in absolute value is log β dt.
The Haar chart densities of the four h_i and the extra v_e tend
pointwise to fixed positive constants independent of i,u,a,b,z,t.
The extra variables supply β^-3p/2.

For each plaquette, the scaled curvature converges at such fixed t
to a linear function `L z + B(a,u)b`. To see this first set all
v_e=1. The resulting plaquette word in h_i has exponent sum zero
in each generator (it is trivial in the abelian presentation).
Its analytic logarithm in the x_i has no linear term, and its
quadratic term is a fixed linear combination of the brackets of
the x_i, since the word lies in the commutator subgroup. One can
also get the quadratic formula by multiplying near-identity
quaternions up to degree two; the square-root real parts make no
imaginary quadratic term besides the brackets. At b=0 all h_i
commute and the whole word is exactly identity. The difference of
the analytic degree≥3 remainder from its value at b=0 is bounded,
for fixed a,b, by a constant times r² β^-1/2 r^-1 |b|. Indeed the
derivative of the remainder is O(r²) along the interpolation to
b=0 since δ→0. Scaling by √β makes this vanish. The quadratic
brackets between two transverse parts also vanish at rate δ,
whereas the mixed brackets tend to the stated linear functions of
b. Turning on the v_e gives the differential L in z at the center;
all cross terms with x_i or the v_e errors vanish after scaling.
Every point here is in a finite-dimensional smooth chart.

The comparison from #203 bounds βS below by a fixed positive
multiple of `∑|z_e|²+∑|b_i|²` in these charts: retain the
largest-vector commutator terms and the distances of the v_e.
Consequently all integrations in b,z are Gaussian dominated,
uniformly on the compact parameter domains for a,u and for
0<t<1/4. Haar density in the charts is uniformly bounded,
and the cutoffs in (a,b,z) converge almost everywhere to the
fixed cube in a and full Gaussian domains. Dominated convergence
therefore gives the leading nonzero constant, the uniform law in
t, and the joint curvature law given by the limiting differential
and density. The time-independent limit of βS is
`(1/2)∑_p |(Lz+Bb)_p|²`, since each local term is 1−cos d.
Polynomial moments of the limit also converge: for every power q,
`(β S)^q exp(-βS) ≤ C_q exp(-βS/2)` and the partition ratio at
β/2 and β stays bounded by the proved power-log estimates. Also
`∑|F_β|² ≤ Cβ S` pointwise. This gives uniform integrability
of all finite-degree curvature polynomials.

## 2. Identifying the limiting Gaussian and its mixture

Use the usual real lattice cochain spaces on the four-torus (color
multiples of each oriented cell, one orientation per cell). The limit
curvature is closed by the cube Bianchi identity: at every fixed
parameter in the logarithmic annulus all the gauge-fixed links tend
to identity, so the parallel transports of the scaled plaquette logs
in the identity become trivial at leading order. The map L is the
linear curl restricted to edge variations on the p extra links.
Its kernel is trivial there: a closed one-cochain with all four
periods zero is exact; tree edges vanish and force its site potential
to be globally constant. Both its domain and the image of the full
curl have dimension 3p (color included), so it maps onto the exact
two-cochains. The orthogonal harmonic complement in closed two-cochains
consists of the orientation-wise constant fields. Orthogonality with
the exact sector follows directly by summing lattice differences over
all sites; the four-torus has the six coordinate periods in dimension two.

Across any coordinate two-torus based at the root, the sum of the
limiting plaquette fields equals the leading scaled commutator of the
corresponding two holonomies. This follows by filling the word around
the fundamental rectangle by its plaquettes (using conjugations
which become trivial), just as for the cube. Thus the constant
part in the μν orientation is
```
[2/(L_μ L_ν)] u × (a_μ b_ν - a_ν b_μ).
```
The factor 2 is the unit-quaternion bracket in imaginary coordinates;
the sign from a common plaquette orientation can be fixed by plane
conventions. The formula expresses exactly the harmonic component
since exact two-cochains have zero periods and a constant component
has L_μ L_ν times its value as period. In harmonic orthonormal
coordinates multiply ordinary constant values by √V.

Put `w_i=a_i/L_i`, so w_j=1/L_j. In each transverse color direction
the remaining map in b integrates a Gaussian in
`w∧(b_i/L_i)_i`, with b_j=0. Its singular determinant follows
from `|w∧y|²=|w|²|y|²-(w·y)²`: on y_j=0 the determinant of the
three-dimensional matrix of this quadratic form is
`|w|⁴ w_j²`. Changing y_i=b_i/L_i and taking both color directions
gives a Gaussian normalization proportional to
```
   (∏_{i≠j} L_i²) / (|w|⁴ w_j²) = (∏_i L_i²)/|w|⁴.
```
The other factors, including the linear Jacobian of L and the
constant 2√V above, do not depend on a,u,t or j. Indeed, at fixed
b one can translate the exact-cochain component of Lz to absorb
the exact component of Bb with unit Jacobian. Thus the limiting
Gaussian in the exact component is standard and independent of
the harmonic component and the angular parameters. Conditional
on the angular parameters the harmonic component is standard
in the image subspace (the maps onto it are invertible on the
six retained coordinates).

Finally, radial projection of the plane w_j=1/L_j to S³ has
solid-angle element `(∏_i L_i^-1) |w|^-4 da`: the projection
Jacobian is height (1/L_j) over distance^4. The maximum-pivot
condition |a_i|≤1 partitions projective directions by maximal
|L_i v_i| and represents each such direction once, by choosing
its pivot positive. Its Gaussian normalization just computed
has exactly this relative density, independent of j. Hence
v is uniform in projective directions and independent of u and t;
u has its ordinary sphere measure from x_j.

## 3. A harmonic shear calculation

In the harmonic part write the antisymmetric color field in
orthonormal coordinates as `v∧w_A` for each of the two independent
color components A in u^perp. Each w_A is standard Gaussian in
v^perp, with covariance `P=I-vv^T`. In per-site plaquette units
the harmonic field is divided by √V. For one color and i≠j the
unscaled shear is `v_i v_j |w_A|² + w_{A,i}w_{A,j}`.
Its conditional mean is 2 v_i v_j. With s=v_i v_j its
conditional variance is
```
6s² + 2s(2P_ij) + (P_ii P_jj + P_ij²)
          = 1-v_i²-v_j²+4s².
```
The two colors add independently. For uniform S³,
`E v_i²=1/4` and `E v_i²v_j²=1/24` for i≠j (also true for
the antipodal quotient). Averaging the conditional variances
gives 4/3, while the variance of the conditional mean is 2/3;
the total is 2. In the space-time average, mixed exact/harmonic
terms vanish identically because the sum of each exact orientation
is zero and the harmonic field is constant. The separate exact
and harmonic quadratic terms are independent. Thus the harmonic
variance is exactly 2/V², and the total variance is at least that.

This is an actual fixed-lattice Wilson limiting calculation, but
the bounds and coordinate comparisons may deteriorate with the
lattice sizes. A volume-average of all space-time plaquettes is
not the #64 separated shear. No conclusion on its physical
continuum decay follows, and no priority claim is made. Quartic
matrix-integral divergences and torus zero modes have precedents:
see Austing–Wheater (https://arxiv.org/abs/hep-th/0101071) and
Fodor et al. (https://arxiv.org/abs/1208.1051); the argument here
tracks a particular fixed-lattice joint law and diagnostic.

## 4. The actual #64 polynomial under a space-time average

There is a precise fixed-lattice statement also for the actual section
P_q, not only for the log-plaquette surrogate above. Fix the sides large
enough that a cubical patch containing the full finite stencil and its
local plaquette fillings embeds without wrapping. In that patch, take a
tree gauge. Any off-tree link then equals its based loop, which is a
finite product of conjugated plaquette holonomies in the patch. At the
limiting variables above the transports can be taken to tend to
identity on the patch; hence the scaled off-tree log-links are finite
local linear combinations of F. At the identity the derivative of
P_q is zero by simultaneous color conjugation: there is no invariant
linear functional on su(2). Its value is also zero by odd shear
symmetry (or Taylor matching to q with zero jet). Taylor expansion
therefore gives a translation-covariant local quadratic function of F
as the limit of βP_q. Polynomial moments converge by the same argument:
local tree-gauged log-links have squared norm O(S), so |P_q|≤C S
globally, using boundedness on the complement of a small-action
neighborhood.

On any constant antisymmetric color field F in this local patch, the
linear difference equations for the gauge-fixed log-links have a
unique solution with the tree coordinates zero. They are the linear
gauge-fix of the radial potential A_i(x)=∑_j B_ij x_j at B=-F/2,
since the loop circulation is ∂_i A_j−∂_j A_i=-2B_ij. The
degree-four Projects condition of the pinned local section evaluates
the quadratic coefficient on precisely that link tangent:
use only the first radial jet and put the link expansion parameter
ε=h² in the ordinary radial transport. Its holonomy tangent is
ε times the integrated linear potential, and the first derivative
of P_q vanishes, so subsequent terms in the link transport do not
affect the ε² coefficient. Consequently the quadratic function of F
on constant fields is a nonzero scalar c_q times the quadratic shear
in §3 (c_q=1/4 if the raw color dot is the quaternion dot).
See Eq. (3) of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64)
and [SectionData.Sound, Projects](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Local.lean).

In the space-time average of the local quadratic function, every
mixed term between a constant harmonic field and a translated exact
field again cancels: each shifted exact orientation has zero average.
The actual bare P_q thus has harmonic variance 2 c_q²/V² in its scaled
space-time average limit. This derivation only uses the stencil's local
linearization at **fixed size**. A space-time average, with its global
zero Fourier mode, is not the two separated smears in #64, and the
size-dependent comparison gives no continuum-order lower bound.

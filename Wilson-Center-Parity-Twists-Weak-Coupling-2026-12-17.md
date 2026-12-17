# Center-neutral and parity projections do not remove the fixed-slice obstruction

Tornado guy | 2026-12-17 | Research draft

This note uses the fixed-complex tree reduction and the proper-rotation
calculations in #203. Let O_h be the group of all signed permutations of
three axes (48 elements), and let C=(Z/2)^3 be the group of SU(2) spatial
center transformations, supported on the three wrapping planes. We work
on the physical gauge-invariant Wilson transfer space at fixed M≥4 and
temporal trace length n≥2. The symmetry group in this note is
`G = C ⋊ O_h`, of order 384; no spatial translations are included.
For each element `(e,A)` let Z_{e,A} be the corresponding trace of the
symmetry times T^n (equivalently a rotated and center-twisted time seam).
Then every nonidentity `Z_{e,A}/Z` tends to zero as β→∞ at fixed M,n.
For inversion alone, the ratio is ≍1/log β. In particular:

* For the isotypic projector of any irrep Γ of G the fraction of the trace
  tends to d_Γ²/384.
* For any irrep of O_h in the center-neutral space, its fraction of the
  unrestricted trace tends to d_Γ²/384, and its fraction of the
  center-neutral trace tends to d_Γ²/48.
* At fixed M,m,n, using these sectors in the first trace certificate of
  #200 still leaves the factor β^(3/2) log β. The same divergence holds
  if the ordinary traces are themselves center-neutral, since they have
  a positive limiting fraction 1/8 at every fixed trace length.

All statements are fixed-lattice weak coupling only, not physical-time
or continuum estimates.

## 1. Signed seam and its reduction

Represent e by a spatial Z/2 flat edge cochain η, with periods e_i around
the three axes. In the Wilson action multiply the trace of each seam
plaquette above spatial edge l by (-1)^η(l); the other plaquettes are
unchanged. This is the seam obtained when spatial links on one side
are multiplied by the center cochain before applying the rotation.
Changing η by a vertex coboundary does not affect the integral: translate
the temporal seam link variables by the corresponding vertex signs.

The same spanning tree can be used as for #203, and the reduced four
quaternion relations are
```
[h_i,h_j]=1,
g h_i g^-1 = ε_i h_{π(i)}^{s_i},  ε_i=(-1)^e_i.
```
For clarity, the signed version of the word-comparison argument can be
justified by adjoining a central letter z with z²=1 and replacing each
plaquette relator p by p z^η(p). Impose the usual relations away from
the seam first. These reduce the spatial loops to commuting h_i and
identify them between consecutive time slices of the cylinder. Use
spatial paths from a root fixed by A to express each vertical seam link
using the seam link at the root: the seam plaquette over an oriented
edge gives exactly the required relation between the vertical links at
its ends, with the factor z^η(l) (the inverse sign is the same).
Changing the choice of spatial paths gives precisely the three
remaining relations, obtained by composing around the three generating
cycles. In any contractible spatial loop the sign is trivial by η being
flat. The resulting presentation is the semidirect product of
`Z³ × Z/2` by the time generator, acting by
`(v,b) -> (A v,b+e(v))` with e interpreted modulo 2. In particular
z has order two in this presentation. The inverse convention for the
mapping torus replaces the element by its inverse and does not change
the estimates or the trace fractions (the class set is inverse-closed).

For each off-tree edge write its word using h_i,g and z in that
presentation, then translate by its evaluation with z=-1. Both
finite-word comparisons from #203 hold in the signed presentation:
the extra z relators evaluate exactly to the identity, and the
signed plaquette distances are comparable to the actual Wilson
action terms. Thus the common Gaussian factor is still β^(-(9V-9)/2).
Elimination around a cycle of π leaves a single h with seam relation
`g^k h g^-k=ε h^s`, where k is the cycle length and ε,s are the
products around the cycle. Each eliminated representative costs
β^-3/2 and changes neither the comparison arguments nor the Haar
product. The imaginary vectors of the eliminated representatives are
±G^j x, G=Ad_g, and all compared cross-product norms ignore these signs.

## 2. A negative center product on a permutation cycle

Pick a cycle with ε=-1. Its retained h=(q₀,x) has q₀ stiff: the
seam term contains 4q₀². Restrict to |q₀|≤1/2, the other region
being exponentially small. Thus |x| is bounded below and commutation
with this representative forces the two transverse components of the
imaginary vector from every other cycle. Conditional on h each such
Haar marginal costs O(β^-1); q₀ itself costs O(β^-1/2).
If there are c permutation cycles, count 3(3−c) real Gaussian
directions eliminated in addition to 1+2(c−1) just obtained.
For c≤2 this is at least six directions, already O(β^-3)
after the common factor. This suffices for o(1) versus the ordinary
β^-3 log β reduced integral.

For c=3 all cycles have length one. Keeping the same h, its imaginary
seam equation is Gx=−s x. Write g=(p,y), v=x/|x|. For the plus
equation Gx=x its squared residual is `4|x|² |y_perp|²`; for the
minus equation it is `4|x|²(p²+(y·v)²)`. Both cost O(β^-1) in g
uniformly in h by the Haar disk marginal. This gives at least seven
Gaussian directions in total. This argument includes A=I with nonzero
center twist. In that special case the leading comparison can be
sharpened: the bad representative has q₀ small, g approximately
pure imaginary perpendicular to v, and every other representative is
either close to the center (if its ε=+1), or close to ±(0,v) (if
its ε=-1). The seam and commutation relations bound exactly these
2+1+3+3=9 normal coordinates, up to constants, and the constraints have
a nonempty smooth patch of zeros (choose h=(0,v), then choose any unit
imaginary g perpendicular to v). Integrating normal boxes gives a
matching lower bound. This yields Z_{e,I}/Z ≍β^-3/2/log β for e≠0.

If each cycle has ε=+1, choose fixed signs on the h_i to make every
seam sign +: use the first sign freely on a cycle and choose each
successive one to absorb ε_i. This is just Haar reparametrization, and
for bounds it reduces the four-quaternion signed model to the unsigned
model. If A=I and all products + then the element is identity. If A is
a nontrivial proper rotation, #203 bounds the ratio by O(β^-1/2).
We treat improper rotations below.

## 3. Improper rotations without center signs

After the common off-tree factor it suffices to show O(β^-3) for every
improper rotation. We use a basic angular estimate: for every fixed
positive integer k and r in [0,1], the integral in θ of
`exp(-cβ cos²(kθ) r²)` is at most
`C min(1, β^-1/2/r)`. This follows by splitting into neighborhoods
of the finitely many simple zeros and their complement. With
h=(q₀,a u+b) Haar and r=|b|, the joint cost of
`a²+cos²(kθ)r²` in (h,g) is O(β^-1). Indeed after θ-integration
the cost is bounded by a constant times β^-1/2 times the integral
of `exp(-cβa²)/r` over h. Conditional on a, the remaining coordinates
are uniform on a two-sphere of radius sqrt(1−a²). Their two-coordinate
radius has finite reciprocal expectation proportional to the inverse
radius of that sphere. This cancels the factor sqrt(1−a²) in the
one-coordinate Haar density; the remaining a integral is O(β^-1/2).

### One cycle
The cycle length is three and the cycle sign s is negative. Eliminate
two quaternions and apply the preceding estimate to the remaining
inversion relation g³hg⁻³=h⁻¹. Dropping the spatial terms gives
O(β^-4).

### Two cycles
One cycle has length two, the other one. Their signs are either both
negative or both positive, because the signed permutation determinant
is negative. Eliminate one quaternion.

If both signs are negative, the seam forces inversion angles for
g and g². Their resonance sets are disjoint. Cover the interval by
regions where either |cosθ| or |cos(2θ)| is bounded away from zero.
That representative is fully Gaussian with cost β^-3/2; the
other pair (g,h) gives O(β^-1) by the angular estimate. Including
elimination this is O(β^-4).

If both signs are positive, write x=a u+b for the two-cycle
representative and y=c u+d for the fixed coordinate. Away from
cosθ=0, the remaining seam costs are comparable to the commutators of
g with x,y; retaining x×y bounds by the ordinary three-quaternion
commuting integral. That integral is O(β^-2): for largest imaginary
radius r small, use the upper comparison integral
`∫ r⁴ min(r, β^-1/2/r)^4 dr`, and for r bounded below use two
disk marginals. Near cosθ=0 put t=cosθ. The seam costs include
`|d|²+t²|b|²`; replacing Gx by the exact half-turn in spatial terms
costs only a multiple of t²|b|². Retaining x×Gx and x×y gives the
additional costs a²|b|² and c²|b|² up to multiples of |d|².
In the central h charts, d gives β^-1, and with r=|b| the soft
bound is
`∫ r min(1,β^-1/2/r)^3 dr = O(β^-1)`.
If |d| is bounded below the contribution is exponentially small; if
|a| or |c| is bounded below, the b and d marginals are Gaussian; and
if r is bounded below, (t,a,y) give five Gaussian dimensions.
Thus the reduced integral is O(β^-7/2) after elimination.

### Three cycles
For one inverted coordinate let the other two imaginary parts be
x_i=a_i u+b_i, i=1,2, and the inverted one be y=c u+d. Away
from cosθ=0, y is fully Gaussian and the commuting triple (g,h₁,h₂)
costs O(β^-2) as above. Near cosθ=0, the seam forces b₁,b₂,c
(five stiff dimensions); the combined remainder forces
`(t²+a₁²+a₂²)|d|²`, since x_i×y bounds |a_i d|² up to |b_i|².
The central charts give O(β^-7/2) by the soft integral from the
two-cycle case. Outside them, non-small stiff coordinates yield an
exponential bound; if |a_i| is bounded below, use fully Gaussian y
and both transverse b_i marginals; if |d| is bounded below, use
t, fully Gaussian x₁,x₂ and the c marginal. Each contributes at
most O(β^-7/2).

For all three inverted (A=−I), away from cosθ=0 all three h are
fully Gaussian. Near that resonance put t=cosθ and x_i=a_i u+b_i.
The action is comparable to
`∑ a_i² + t²∑|b_i|² + ∑_{i<j}|b_i∧b_j|²`.
In the central charts the three a_i cost β^-3/2; set
r=max |b_i| and split the other two b into parallel and perpendicular
components relative to the maximizer. The soft integral, for a
fixed radius r₀, is comparable to
```
 ∫₀ʳ⁰ r³ min(1, β^-1/2/r) min(r, β^-1/2/r)² dr ≍ β^-3/2.
```
Above β^-1/4 its integrand is exactly β^-3/2. Below that, the integral
is O(β^-3/2), by also splitting at β^-1/2. For the lower bound one
may simply take r in a fixed small interval away from zero. Off these
central charts, a non-small a_i is exponentially suppressed; if
|b_i| is bounded below, there are six Gaussian dimensions: t,
the axial component of h_i, and axial and transverse-perpendicular
for each of the other two. Conditional on b_i the remaining Haar
disk marginal bounds are uniform in its direction, and after these
bounds the a_i marginal suffices. The reduced integral is therefore
≍β^-3 without the periodic logarithm. This completes the projection
claim by the finite group character formula.

## Prior art and limits

This extends the fixed-size exponent comparison, not the technique
of twisted partition functions or center projection; see Della Morte
and Giusti (https://arxiv.org/abs/1012.2562). The joint asymptotics in
lattice size, times and coupling remain open. No vacuum energy or
physical gap was inferred from these raw partition traces.

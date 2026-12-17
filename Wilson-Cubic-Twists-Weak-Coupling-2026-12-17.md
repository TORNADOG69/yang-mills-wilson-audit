# All proper cubic rotations at fixed Wilson lattice size

Tornado guy | 2026-12-17 | Research draft; fixed lattice only

This adds the other proper cubic rotations to the half-turn calculation in
`Wilson-Half-Turn-Weak-Coupling-2026-12-17.md`. For any fixed M≥4 and n≥2 let
Z_A be the SU(2) Wilson partition function on the spatial cubic torus with the
time seam rotated by A in the proper cubic rotation group O (24 elements).
Write Z=Z_identity and let V=M³n. Then, as β→∞ with M,n fixed:
 
| Rotation class | Size | Z_A/Z up to positive constant factors |
| --- | ---: | --- |
| identity | 1 | 1 |
| half-turn about a coordinate axis | 3 | β^-1/2 |
| half-turn about opposite edges | 6 | β^-1/2 |
| quarter-turn about a coordinate axis | 6 | β^-1 |
| one-third-turn about a body diagonal | 8 | β^-1 |

In particular for any irreducible representation Γ with dimension d_Γ,
`Tr(P_Γ T^n)/Tr(T^n) = d_Γ²/24 + O(β^-1/2)`
at fixed sizes. The representation formula is finite-group character
projection: `P_Γ=(d_Γ/24)∑_A conj(χ_Γ(A)) U(A)`; for identity the weight
is d_Γ²/24. Thus replacing the T1⊕T2 sectors in the fixed-slice trace
certificate by any fixed nonempty sum of proper cubic irreducible sectors
does not remove the fixed-lattice divergence. This says nothing about time
extents growing with β or about a shear-weighted certificate.

## Common reduction

Use the spanning-tree and finite-word argument in the companion note.
All rotations are signed permutations; an origin fixed by A and four
edge-disjoint generator cycles exist with the same choice of tree. The
common off-tree Gaussian factor is β^(-(9V-9)/2). The remaining action,
up to size-dependent positive constants, is the sum of squares of the
imaginary cross products of each pair h₁,h₂,h₃ and the squared distances
of each seam relation `g h_i g^-1 = h_{π(i)}^{s_i}`.

The reductions below also eliminate some of the four free Haar
generators. Setting a variable h_j to a prescribed word W in the remaining
ones produces a Haar error coordinate h_j W^-1. For a successive chain
of eliminations, use the seam relations to replace later variables by the
composed word in the retained ones. In either direction the effect of the
substitution on a fixed relation is bounded by a constant times the sum of
the error distances, by bi-invariance. This pointwise comparison covers
the whole group; no gauge volume or Jacobian is omitted. Every eliminated
quaternion gives β^-3/2. Once a relation has been eliminated, all remaining
commutation relations are still included with the substituted words.

Use g=cosθ+u sinθ, θ∈[0,π], and denote its action on imaginary vectors by
G=Ad_g, i.e. rotation by φ=2θ around u. For x=a u+b, the angle-dependent
vectors have
```
|(G^j-I)x|² = 4 sin²(jθ)|b|²,
|(G^j+I)x|² = 4(a²+cos²(jθ)|b|²).
```
Haar and Gaussian marginal estimates are as in the companion note. In
particular a purely imaginary two-coordinate projection of Haar S³ is
uniform on the disk.

## Half-turn about opposite edges

Choose A:(x,y,z)↦(y,x,-z). Eliminate h₂=Ad_g h₁. Let x=a u+b be the
imaginary part of h₁ and y=c u+d that of h₃. The remaining seam terms are
`sin²(2θ)|b|² + c² + cos²θ |d|²`, up to constants. The remaining spatial
terms are the three cross products among x, Gx, y. Away from cosθ=0
the full y gives β^-3/2 and the b marginal integrated against Haar g
gives O(β^-1), since |sin(2θ)| is bounded below by a constant times
sinθ there. Including the eliminated variable this is O(β^-4).

Near cosθ=0 put t=cosθ and G₀=Ad_(u), i.e. G₀b=−b. Since
`|(G−G₀)b| ≤ C|t||b|` and the seam already controls t²|b|²,
we may replace G by G₀ in the spatial terms with two-sided comparison.
Then x×G₀x controls a²|b|²; x×y and G₀x×y control
a²|d|² and |b∧d|², up to terms bounded by c². Conversely all spatial
terms are bounded by a constant times this combination and c². So the
remaining comparison action is exactly of the same type as in the
coordinate half-turn:
```
c² + (t²+a²)(|b|²+|d|²) + |b∧d|².
```
In the central chart the single stiff coordinate c gives β^-1/2 and
the (t,a,b,d) integral gives β^-3/2 log β by the companion proof. If
|c| is not small there is exponential suppression; if |a| is not small,
b is a two-coordinate Gaussian and y is fully Gaussian (O(β^-5/2));
if |b| is not small, t and a cost β^-1 (a conditional on b is not needed:
the a-only marginal suffices after bounding the d perpendicular integral
uniformly in b), while c and d_perp cost β^-1. If |d| is not small,
condition on d to obtain the two-coordinate (a,b_perp) cost β^-1, plus
t and then c using one-coordinate marginals. Thus both non-small
transverse regions are O(β^-2); no central-chart density used there.
With the eliminated variable the reduced integral is ≍β^-7/2 log β.

## A central integral shared by the order-three and order-four cases

Near an angle θ₀ with sin(2θ₀)≠0, suppose a seam forces a
two-dimensional transverse vector b to be small except at resonance,
and its rotated copy must commute with it. Take r=|b|. In both cases the
soft action is comparable near the resonance to
`r²(s²+a²)+r⁴`, where s=θ−θ₀ and a is an imaginary longitudinal
coordinate. The resonance is simple, and away from θ=0,π the Haar
θ-density is bounded above and below. Central Haar charts thus yield
```
 ∫₀ʳ⁰ r exp(-cβr⁴) min(1,β^-1/2/r)^2 dr ≍ β^-1 log β.
```
For the lower bound integrate from β^-1/2 to β^-1/4. The portions below
and above this interval are O(β^-1); above it this follows by changing
variables βr⁴ and integrating the exponential divided by its argument.
If r is bounded below there is exponential suppression, and if |a|
is bounded below the two-coordinate marginal for b costs O(β^-1).
The position of a matters in applying this estimate to the actual
remaining Haar variables, detailed below.

## One-third-turn about a body diagonal

Take h₂=Ad_g h₁ and h₃=Ad_g² h₁ from the seam and eliminate both. The
remaining relation forces `(G³-I)x`, and the three commuting relations
are among x,Gx,G²x. Away from θ₀=π/3,2π/3 the function |sin(3θ)| is
bounded below by a positive constant times sinθ, even near the two
endpoints. The projected b Gaussian integrated against Haar g thus
gives O(β^-1). Near either resonance, sin(2θ) stays bounded away from
zero. In x×Gx the axial magnitude is |sin(2θ)|r², and the transverse
part has magnitude |a| |Gb-b|. This gives the lower comparison with
`r²(s²+a²)+r⁴`; expanding all three cross products also gives the
upper comparison. The central estimate above applies; outside the
central chart, either r is bounded below or |a| is, as treated there.
Therefore the reduced integral including the two eliminated variables
is ≍β^-4 log β.

## Quarter-turn about a coordinate axis

Take h₃=Ad_g h₂, with h₂ mapped to h₃ and h₃ mapped to h₂^-1.
Eliminate h₃. Write x=a u+b for h₁ and y=c u+d for h₂. The remaining
seam terms are `sin²θ |b|² + c² + cos²(2θ)|d|²`. Away from the
resonances θ₀=π/4,3π/4, y is fully Gaussian, while the b Gaussian
averaged in θ is O(β^-1); including h₃ this is O(β^-4).

Near either resonance, y×Gy forces |d|⁴ by its axial component
(sin(2θ) stays bounded away from zero), and x×y forces a²|d|² up to
a multiple of c²|b|². The seam forces (θ−θ₀)²|d|², and the quadratic
stiff variables b,c. Conversely, expanding the cross products among
x,y,Gy bounds them by the same combination. Thus the soft action is
`r²(s²+a²)+r⁴` with r=|d|, and the three stiff dimensions give β^-3/2
in the central chart. Outside that chart, one of |b|, |c| or r bounded
below gives exponential suppression. If |a| is bounded below, y is
fully Gaussian and b is a two-coordinate Gaussian, giving O(β^-5/2).
The remaining integral is therefore ≍β^-5/2 log β before the eliminated
h₃, hence ≍β^-4 log β after it.

All statements use the actual product-Haar Wilson weight on a fixed finite
complex. None of these comparison constants has been shown uniform when
the lattice is refined. Independent review of these comparisons is still
needed before making a public novelty claim.

# Fixed-lattice weak-coupling obstruction for the SU(2) Wilson half-turn certificate

Tornado guy | 2026-12-17 | Research draft; no claim about the continuum mass gap

Consider the four-dimensional SU(2) Wilson partition function with product normalized Haar measure and weight exp(-βS), with S the sum over plaquettes of 1 - Re tr(U_p)/2. The spatial lattice is the periodic cube with side M≥4 and the time extent is n≥2. Let Z(M,n;β) use the ordinary periodic seam and Z_R(M,n;β) use the proper cubic half-turn R(x,y,z)=(x,-y,-z) at the seam (including reversal of oriented links). These are the actual Wilson partition functions, not a Gaussian model. Write V=M³n. As β→∞ with M,n fixed,
```
Z   ≍ β^(-(9V-3)/2) log β,
Z_R ≍ β^(-(9V-2)/2) log β.
```
Here ≍ means two-sided comparison by positive constants independent of β, not an asymptotic equivalence with an evaluated prefactor. The constants may depend on the size and seam.

In particular Z_R/Z ≍ β^(-1/2), so the fraction of the trace in the T1⊕T2 cubic sectors tends to 3/4, using the half-turn character identity. For fixed M and temporal extents m,n≥2, the first certificate in draft #200 has right-hand side
```
Q = [Z(M,n;β) - Z_R(M,n;β)] Z(M,m;β) / [4 Z(M,m+n;β)]
  ≍ β^(3/2) log β.
```
Thus fixed slice counts cannot make this certificate nontrivial in the weak-coupling limit, even at fixed spatial lattice size. This is not an estimate when M, m or n grows with β, not a bound on the normalized bare shear, and not a statement about existence or nonexistence of a gap. Any overall normalization of the transfer step cancels in these ratios.

## 1. An exact fixed-complex comparison to four Haar variables

Use the spatial cubic cell complex and its time mapping torus. There are 4V positive oriented links (one representative for each unoriented edge), including links through the seam. Choose a site fixed by R. At that site use the three spatial coordinate cycles at time zero and the vertical cycle; the four loops have no other vertex in common. Deleting a closing edge from each gives an acyclic subgraph, which extends to a spanning tree. Gauging the tree to identity is exactly measure-preserving in the remaining links: recursively change the tree edge variables into vertex frames with identity frame at the root, and left/right translate every off-tree link by those frames. Haar invariance gives product Haar in these new variables; the Wilson action is independent of the frames. The four closing edges are four free Haar variables, written h₁,h₂,h₃,g (or their inverses if required by the orientations).

The based fundamental group of the 2-skeleton is the mapping-torus group of the spatial torus. One can see this by attaching the plaquettes in the vertical cylinder to identify the top generators with the bottom ones via the gluing map; horizontal plaquettes give the spatial commuting relations. Attaching cells of dimension ≥3 does not change the fundamental group. Its four-generator presentation has three relators [hᵢ,hⱼ] and three g hᵢ g⁻¹ hᵢ⁻ˢⁱ, where s=(1,1,1) or (1,-1,-1). With the inverse convention for vertical orientation the same presentation applies since R⁻¹=R.

For each of the other 3V-3 off-tree links choose a fixed word w_e in those four generators representing the based loop for that link. Let v_e=U_e w_e⁻¹ after tree gauge. Conditional right translation shows that these are still independent Haar variables jointly with the four generators. With bi-invariant geodesic distance d on the unit quaternions, the full action is comparable, pointwise globally, to
```
sum_e d(v_e,1)^2 + sum_a d(r_a,1)^2
```
where r_a are the six four-generator relators. For the first comparison, each v_e word and each r_a word is in the normal closure of the gauged plaquette words. Write each as a fixed finite product of conjugates of those words or their inverses. Use the triangle inequality, conjugation invariance and Cauchy–Schwarz. For the reverse comparison, substitute U_e=v_e w_e in each gauged plaquette. The distance to the resulting word after setting v_e=1 is bounded by the sum of the v_e distances over occurrences including inverses. The resulting four-generator word is a fixed finite product of conjugates of the six standard relators and their inverses. Finally each Wilson plaquette term 1−cos d is comparable to d² on [0,π]. This argument gives constants depending on the fixed presentations, with no uniformity in lattice size assumed.

Integration of each v_e with exp(-cβd(v_e,1)^2) gives ≍β^-3/2, by the positive smooth Haar density in a neighborhood of identity and an exponential tail. Therefore it suffices to calculate the reduced four-Haar-variable integral, with any fixed positive rescaling of β; the common factor is β^(-(9V-9)/2).

## 2. Periodic reduced integral

Write a quaternion as (q₀,x), x∈R³, and note the chordal identity |hk−kh|=2|x_h × x_k|. Chordal and geodesic distances are comparable globally. The reduced action is comparable to the sum of squares of the six cross products of the imaginary parts. Partition by which imaginary vector has largest norm r, and write it as ru with |u|=1. Write each of the other three as a_j u+b_j. The action is comparable on this sector to r²∑|b_j|²: the three largest-vector terms give the lower bound, and every other cross product is bounded in magnitude by Cr times the sum of the two associated transverse lengths.

For r≤r₀ with fixed small r₀, Haar in the imaginary coordinates has bounded positive density on each central sheet. Integrate the polar measure r²dr for the largest vector, longitudinal lengths of order r, and transverse Gaussian disks. Upper bound with |a_j|, |b_j|≤r; lower bound with both ≤r/4 to stay in the chosen sector. This gives, up to constants,
```
 ∫₀ʳ⁰ r^5 min(r, β^-1/2/r)^6 dr ≍ β^-3 log β.
```
Split at r=β^-1/4: the inner portion is of order β^-3; the outer integrand is β^-3/r. For r≥r₀ project each remaining Haar quaternion onto the two transverse coordinates. The marginal is uniform on the unit disk (projection of uniform S³ to two coordinates), giving O(β^-1) for each, uniformly in u and r≥r₀. The complement contributes only O(β^-3).

## 3. Half-turn reduced integral

Write g=cos θ+u sin θ, with 0≤θ≤π, and x_i=a_i u+b_i for h_i. Haar for g is a constant times sin²θ dθ times uniform u. Conjugation rotates the perpendicular plane through 2θ and leaves u fixed. Comparing chordal distances to the three seam relations and to the three spatial commuting relations gives the action, up to constants,
```
sin²θ |b₁|² + a₂² + a₃² + cos²θ (|b₂|²+|b₃|²)
 + ∑_{i<j}|x_i × x_j|².
```
Indeed the squared norms of Ad_g x₁−x₁ and Ad_g x_j+x_j (j=2,3) are respectively 4 sin²θ|b₁|² and 4(a_j²+cos²θ|b_j|²). On |cosθ|≥c for any fixed 0<c<1, all components of x₂,x₃ are Gaussian at cost O(β^-3) for the pair. The b₁ marginal costs at most C min(1,β^-1/sin²θ), and its integral against sin²θ dθ is O(β^-1). This part is O(β^-4).

Near the equator put t=cosθ, where g has bounded positive density dt. There the action above is uniformly comparable to
```
|b₁|² + a₂² + a₃² + Q,
Q = (a₁²+t²)(|b₂|²+|b₃|²) + |b₂∧b₃|².
```
For the lower comparison the axial component of x₂×x₃ gives the wedge, and the transverse component of x₁×x_j controls |a₁ b_j|² up to a multiple of |a_j b₁|², itself bounded by |b₁|². The reverse comparison follows by expanding all cross products and bounding factors of imaginary coordinates by 1.

First restrict all h_i to small imaginary parts, where Haar density is bounded above and below on both central sheets. Four stiff coordinates (b₁,a₂,a₃) give the factor β^-2. In the remaining six coordinates partition by r=max(|b₂|,|b₃|). For example write b₂=r u' and b₃=v u'+w u'⊥, with |v|,|w|≤r; angle and radial area for b₂ and the length for v give r² dr. The action Q is comparable to r²(a₁²+t²+w²). The ranges of a₁,t can be fixed intervals independent of r. Upper bound with enclosing boxes; for a lower bound shrink the stiff and (a₁,t) boxes by fixed factors and take |v|,|w|≤r/4 and r up to a fixed small radius. The reduced comparison integral is
```
 ∫₀ʳ⁰ r² min(1, β^-1/2/r)^2 min(r, β^-1/2/r) dr.
```
The ranges r<β^-1/2, β^-1/2≤r<β^-1/4, and β^-1/4≤r≤r₀ respectively contribute O(β^-2), ≍β^-3/2 and ≍β^-3/2 log β. This proves a total central contribution ≍β^-7/2 log β.

To cover noncentral h_i without invoking a uniform imaginary-coordinate chart, partition their complement by one of the coordinates being larger than a small fixed constant in magnitude. If one of b₁,a₂,a₃ is large, the contribution is exponentially small. If |a₁| is large, both x₂ and x₃ have full Gaussian cost O(β^-3), and the b₁ disk projection gives O(β^-1). If |b₂| is large (the b₃ case is symmetric), use independent Gaussian costs for t (one dimension), x₁ (three), a₂ (one), and the pair (a₃, b₃·(b₂/|b₂|)⊥) (two); the wedge forces the last perpendicular coordinate. Condition on b₂ for the pair of h₃ coordinates; their orthogonal two-coordinate marginal is uniform on the disk for every direction. No density for b₂ is needed: after that estimate the a₂ marginal alone gives its factor. A one-coordinate marginal is bounded, and full imaginary Gaussian cost is O(β^-3/2) by the smooth central charts and exponential tail. This gives O(β^-7/2) on the remaining regions. The exponents claimed in the statement follow after multiplying by the common off-tree factor.

## Scope and comparison

The periodic logarithm arises at the commuting zero modes where all four holonomies become central; the reduced quartic integral is at the known four-matrix SU(2) borderline (Austing and Wheater, https://arxiv.org/abs/hep-th/0101071). The distinct half-turn exponent above uses the inversion relations and is needed for this certificate. Symmetry-projected traces are standard; see Della Morte and Giusti, https://arxiv.org/abs/1012.2562. This draft does not claim novelty for the individual techniques. The finite-size comparison constants have not been made cutoff-uniform. In particular the result does not exclude an estimate at increasing physical time or a cancellation using the shear insertion itself.

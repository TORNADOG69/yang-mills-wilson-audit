# Anchored local equivalence and topological support obstruction

Status: deterministic conditional theorem and independent audit, following #291 and #292. No continuum flux suppression or mass gap is proved.

## Local determinant comparison and its geometric limitation

For two positive covariant adjoint graph Laplacians Δ1,Δ2 of dimension D with spectra [γ,b], suppose the connections are locally gauge conjugate on each graph ball of radius R. Closed-walk expansion gives Tr Δ1^k=Tr Δ2^k for k<R. Expand log Δ_i=log b−sum_{k≥1}(I−Δ_i/b)^k/k; hence

    |logdet Δ1−logdet Δ2|≤2D sum_{k≥R}(1−γ/b)^k/k.

For γ≥c/log(1/a) and R of order a^-1 this tail is superpolynomial in a. But on irreducible anchor-good fields, exact local equivalence cannot identify distinct global topological classes: on connected overlaps, the comparison of chart gauge maps is covariantly constant. Two nontrivial small-angle plaquette holonomies with distinct axes have trivial common centralizer in SO(3). An overlap containing such an anchor forces the comparison map to be identity, and the chart isomorphisms glue.

## Quantitative approximate gluing

Use SO(3) bi-invariant angle distance. Suppose the chart gauge identifications intertwine all local edge transports within ε. Assume each edge belongs to a chart and every pair overlap in use is connected with paths of length at most ℓ from each overlap vertex to a complete thermal anchor contained in the overlap. At an anchor, principal SU(2) lifts P=p0+p,Q=q0+q have |p×q|²≥c/β² and |p|²+|q|²≤R0/β. Take β large enough that these principal lifts are uniformly small. The relation

    |gPg^-1−P|²+|gQg^-1−Q|² = 4(|Im g×p|²+|Im g×q|²) ≥ c'β^-1 |Im g|²

holds for any unit quaternion lift g of a comparison map. The last inequality follows from the smallest eigenvalue of (|p|²+|q|²)I−pp^T−qq^T, bounded below by |p×q|²/(|p|²+|q|²). Small-angle lifts avoid the sign ambiguity when measuring commutator distances. Thus chart overlap mismatch at the anchor is ≤C sqrt(β) ε: comparison maps are covariantly constant up to 2ε per edge, and telescoping each four-edge anchor loop gives commutator defect ≤8ε. Parallel transport to any vertex of the overlap adds at most 2ℓ ε. We obtain

    sup_overlap dist(k_x,I) ≤ C(sqrt(β)+ℓ) ε.

Select one chart gauge at each vertex. On an edge use a chart containing both endpoints and compare with the two selected maps using their overlaps. The selected global map intertwines every edge transport with error δ≤C(sqrt(β)+ℓ) ε. This is an additive path-length estimate, not a claim about global all-link smoothness.

## Admissible lattice w2 stability

For SO(3) connections with every plaquette angle ≤α<π/3, take arbitrary SU(2) lifts of the links and compare their plaquette products to the canonical positive principal SU(2) lifts. Their signs form a Z2 2-cocycle: in the elementary cube Bianchi identity the product of six conjugated principal lifts cannot equal −I, because each has SU(2) angle ≤α/2 and 3α<π. Changing link lifts changes the signs by a coboundary. Their class w2 is preserved by global SO(3) gauge change (lift the gauge maps at vertices). If two admissible fields have uniform edge discrepancies δ<(π−α)/8 after global gauge, interpolate by edge geodesics. Throughout interpolation each plaquette SO(3) angle is ≤α+4δ<π, so the positive principal lift is continuous; each lifted plaquette sign is constant. Endpoints both admissible imply their cohomology classes coincide. Consequently a distinct admissible w2 class requires approximate local chart error at least c/(sqrt(β)+ℓ) under the stated anchor and overlap geometry.

## Defect-support obstruction

If the preceding comparison holds off a compact cubical defect neighborhood D in a closed four-torus, the classes agree upon restriction to its complement. Alexander-Lefschetz duality over Z2 identifies H²(T⁴,T⁴D) with H₂(D), compatibly with the map into ambient cohomology. If every connected component of D lies in an ambient contractible ball, inclusion H₂(D)→H₂(T⁴) is zero and the long exact pair sequence shows H²(T⁴)→H²(T⁴D) injective. Therefore deleting isolated local bad clusters cannot erase a difference of GLOBAL admissible classes. More generally some two-coordinate projection of an ambient nontrivial dual class in H₂(D) must have odd degree and cover its two-torus. If D is covered by bad coarse boxes of lattice side r on a torus of side n, each projects area O(r²), requiring at least c(n/r)^2 bad boxes.

The joint marked deficit bounds can suppress large connected rough clusters in the actual measure via deterministic set estimates and lattice-animal counting, but do not prove all-field admissibility, canonical extension of a raw rough-field class, or that the cost of chart failure is an additive Wilson action. The theorem is conditional on admissible endpoint classes and the overlap assumptions. It identifies why local determinant/gauge estimates alone cannot compare global sector free energies, not a result about normalized twisted partition ratios or the registered physical shear.

# Exterior-touch tree cavities and two-mouth handles: convergent decorated smooth gas
December 23, 2026. Extends the audited tile-free cavity/handle smooth polymer library at β≤1.12. Covers actual connected arbitrary-depth exterior cavities including longitudinally changing shapes and selected two-mouth handles. Exact smooth all-label spectral coefficients, topology genus gain and rooted 3D animal entropy. No assertion for arbitrary exterior-connected holes with many contacts or branch-rich lattice supports; no continuum gap.

## 1. Precise geometric certificate and area/Euler identities

Start with an actual smooth connected genus-zero closed cubical outer tube from the hole-free variable-cross-section family in the prior tile-free note, embedded in three coordinate directions in 4D, with longitudinal length L≥400 before decoration. Its base solid consists of consecutive hole-free rooted transverse polyomino slices; retain only a genuine cubical 3-ball with smooth orientable boundary (this is a sufficient subclass of genus-zero smooth boundary tubes; any invalid shape/transition omitted). All lattice embeddings regular, no periodic self-identifications. Long rectangular prisms are allowed examples.

Remove finitely many disjoint clusters of unit 3-cells from inside this base solid. Each cavity cluster has n≥1 cells, face-adjacency graph a tree, geometrically a regular cubical 3-ball (exclude extra edge/vertex pinches or nonmanifold boundary). Its intersection with the original exterior boundary is exactly k disjoint closed unit-plaquette disks ('mouths'), with k=1 or2. No extra contacts along boundary raw links or vertices outside those mouth disks. For k=2 require n≥2; mouths pairwise disjoint, and for distinct clusters all mouth disks disjoint. Cavity interiors and nonmouth boundary raw links stay disjoint from other clusters. Require actual resulting solid's boundary to be smooth connected orientable cubical surface; exclude any problematic geometric overlap or pinch. These are actual sufficient geometry conditions; the entropy count will safely overcount invalid rooted animal placements. The one-mouth cavity can be arbitrarily deep and branch inside the tube, need not be longitudinal prism. The two-mouth cavity is an exterior-connected tunnel; unlike a detached cavity rod, it makes a true handle. Example: in a long rectangular prism with cross-section 2×3, remove two cells across the width at a longitudinal interior slice and the middle height. The two opposite exterior mouth faces are disjoint; no top/bottom/end contact; actual smooth genus-one tunnel. Length≥400 is harmless.

A tree of n cubes has exactly n−1 internal face adjacencies, so its boundary area is 6n−2(n−1)=4n+2. Replacing k exterior base mouth faces by the cavity boundary excluding those mouths gives EXACT change
ΔF=4n+2−2k.
For Euler: a base sphere with k disjoint disks removed has Euler χ−k. Cavity ball boundary is a sphere, minus the k mouth disks has Euler 2−k. Glue along k boundary circles, each χ=0. Hence total χ change 2−2k, genus increment k−1. Disjoint decorations add these changes. Thus if h is number of two-mouth cavities and F0 base exterior area, final support S is actual smooth connected surface with
F=F0+Σ_single 4n+Σ_double(4n−2), genus h.
No detached cavity pressure appears here: the inner walls are glued into the same connected surface through mouth boundaries.

## 2. Exact all-label activity and 3D rooted animal count

For a smooth orientable closed support S as above, Haar orthogonality gives common irrep and exact actual normalized coefficient
w(S)=Σ_{d≥2} d^{2−2h}∏_{p∈S} r_{d−1}(β_p).
All β≤1.12, let ρ=.267 be certified strict upper r1. For F≥6, this gives 0≤w(S)≤5ρ^F·4^{-h} by d^{-2h}≤4^{-h}, r_{d−1}≤ρ^{d−1}, and geometric dimension-squared tail. Thus the topology's genus cost is an actual factor in the integrated character coefficient, not heuristic.

Root any cavity at one of its mouths, selecting a deterministic canonical mouth for two-mouth clusters. The first removed cube is determined by that base face and the base solid's inward side. Count every connected n-cell animal rooted at this cube in the 3D coordinate lattice, overcounting cycles and invalid shape contacts; no arbitrary translation factor remains. Deterministic rooted spanning tree DFS with directional child slots gives injection into bit strings with root six slots and each other node five (exclude direction back to parent), total 5n+1 slots and exactly n−1 occupied child bits. Reconstruct the direction tree from preorder masks; its visited cells recover the animal. Hence number≤binom(5n+1,n−1)≤t^{−(n−1)}(1+t)^{5n+1} at t=1/4, namely (5/16)(3125/256)^n. This bound is valid regardless of n and placement; actual allowed tree adjacency/ball geometry only reduces it.

For any reference spectral upper r<1 with x=(3125/256)r⁴<1, the sum of weighted cavity possibilities rooted at a specified base face is bounded by
W1=(5/16) x/(1−x) for single mouths (n≥1),
W2=(5/16) x²/[(1−x)·4r²] for double mouths (n≥2),
where W2 includes actual per-handle genus factor 1/4 and area change 4n−2. For each base plaquette, choose no rooted cavity or at most one cavity of either type; canonical root assignment injects any actual disjoint-decoration certificate into such choices. Ignoring incompatible or overlapping choices overcounts. Therefore for a fixed base tube, sum over all valid decorations of r^F·4^{-h} is ≤ [r(1+W1+W2)]^F0. This includes unrestricted numbers and depths of one-mouth branching cavities and two-mouth tunnels, but deliberately not k≥3 or clusters with cycles in the cell adjacency graph, because their area increment can be smaller.

At r=.294=147/500, exact rational calculations:
x≈.0912009533, W1≈.0313603959, W2≈.00827229975,
r_eff=r(1+W1+W2)≈.3056520125 < .306=153/500.
The inequality is rational cross multiplication (all terminating inputs). Prior universal rooted hole-free perimeter count yields S(.306)=[t/(1−t)^2−t]/36 with t=9(.306)^2, <.923<.93. Thus decorations increase effective base area fugacity but stay subcritical for all-size rooted transverse shapes through the LOW crossover. This is the key use of genus penalty and exact cavity area, not the earlier disconnected cavity pressure cancellation.

## 3. Tile-free normalized linked convergence jointly with earlier smooth families

Take the previous tile-free polymer families: arbitrary-position unit-prism rods of length≥1 in one fixed axis/plane, arbitrary-size hole-free closed variable tubes length≥100, and fixed-cross-section smooth perforated prisms length≥100. Add the above decorated tubes length≥400, count each distinct support once (certificates overcount estimates). Compatibility is disjoint RAW LINK sets, so face-support Haar coefficient factorization across connected components is exact. All actual coefficients positive in these smooth closed families. No reference tiling. The partition sum over compatible families is exactly a restricted all-label occupied-support expansion, and the connected logarithm its linked subseries, not the full Wilson partition.

Choose Kotecky-Preiss/tree recursion a(S)=.08 F and retain exponential area tilt .005 F in linked terms. Total activity inflation exp(.085 F) satisfies ρ exp(.085)<.292 (e^.085<1.09, .267·1.09<.292). Previous rod/variable/perforated raw-link rooted bound using inflated r≤.3 still applies:
R_rods<.03, R_variable<.001, R_perforated<.001 per raw link.
For decorated family, fix rooted base slice sequence and decoration certificate modulo translation. At most 12 coordinate choices (longitudinal axis and transverse plane). Number translations putting a prescribed raw link into final surface≤E_final=2 F_final, since smooth closed incidence. Actual inflated activity ≤5 (.292)^F 4^{-h}. Absorb factor F by slack: F (.292)^F ≤147 (.294)^F, since ratio .292/.294=146/147, F t^F≤1/(1−t). Thus raw-link rooted inflated sum over added decorated family:
R_decorated ≤ 120·147 Σ_{L≥400} Σ_{base shape sequence, decorations} (.294)^F 4^{-h}
≤ 17640 Σ_{L≥400} [.93]^L
=17640·.93^400/(1−.93)<.001.
The intermediate bound uses §2 independent rooted attachment choices to turn it into r_eff^{F0}, then prior analytic all-size hole-free per-slice perimeter sum (drop actual base transition/cap faces, safe). The last expression approximately 6.24e−8; compare rationally or use .93^10<.5, so .93^400<2^(-40) and 17640/.07·2^(-40)<.001. This bound is on actual support certificate sum; no assumptions about how root link falls on a deep cavity rather than base, because translations counted by final total area.

Combined inflated rooted sum <.033 for every raw link in any finite regular embedding. Every admitted smooth closed polymer has E=2F links. Therefore for each polymer S,
Σ_{S' incompatible S} |w(S')| exp(a(S')+.005F(S')) ≤ .033·2F(S)=.066F(S)<.08F(S)=a(S).
Self-contained Kruskal connected graph tree bound + rooted exponential recursion from previous notes gives absolute connected log convergence with retained exp(.005 total cluster area) factor, nonzero normalized partition and uniform rooted cluster bound <.033. All volume/size counts overcount infinite lattice placements and actual topologies, so no fixed volume restriction. The decorated surfaces interact genuinely via hard-core raw-link exclusion with each other and previous rods/handles, rather than being assumed independent. This is a normalized linked sum of connected exterior-touch surfaces, not disconnected cavity pressure or arbitrary all-support entropy.

## 4. Elementary marked derivative

For β∈[1,1.12], logarithmic derivative of r_{d−1}≤d. On actual smooth connected genus-h support with up to two distinct elementary coupling marks, absolute coefficient derivative ≤Σ d^{4−2h}ρ^{(d−1)F}≤25ρ^F·4^{-h}, F≥6 (dimension-four geometric tail at d≥2). Thus using the activity majorant 5ρ^F4^{-h}, marked factor ≤5 per derivative (two-mark support also bounded by25 times majorant for safety). The same applies to previous smooth families. Linked product derivative adds at most 25 A² times cluster majorant for total area A. Connected raw-link overlap and each surface E=2F give lattice anchor distance ≤3A between marked plaquettes. Retained exp(.005A) tilt absorbs A² using A²≤640000 exp(.0025 A), yielding restricted log mixed derivative exponential bound
|∂_p∂_q log Z_restricted| ≤25·640000·.033 exp(−d_lattice(p,q)/1200).
Root cluster must contain a chosen raw edge of p. This is genuine normalized connected elementary response on the restricted library, not registered-source relative norm or full Wilson covariance.

## 5. Limitations and next directions

The former hole transfer obstruction arises from arbitrary hole occupancy; detached closed cavities are normalized in a separate rod sector while constant perforated through-prisms use cap area. This new theorem adds connected exterior-touch cavities with genuine area/Euler charging and no fixed cavity size limit, including two-mouth handles. It still restricts cavities to tree-adjacency 3-balls with at most two disjoint exterior mouths, disjoint decorations, and base long hole-free tube geometry. Cavity animals with many internal face cycles may have much smaller area per cell, and k≥3 mouths can reduce area too fast for the present simple charge (even genus factor not automatically sufficient at low β); arbitrary hole merging/pinches and raw-link branch surfaces require a different decomposition. The full isotropic occupied support entropy, source-normalization/leakage and continuum gap remain unresolved. No PR.

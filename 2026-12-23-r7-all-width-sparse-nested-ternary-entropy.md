# All-width spatially sparse nested ternary entropy under actual normalization

## Scope and result
At beta=28/25 on nondegenerate even periodic SU(2) lattice, fix winding x-y base plane, even Lx≥2048, Ly≥64, other even periods≥6. Allow every ternary height h(x,y)∈{0,1,2} with no checkerboard at thresholds0,1, subject ONLY to N2=#height2 cells≤.035F0 (F0=Lx Ly). No bands, no restrictions to uniform high-component raising, arbitrary spatial nesting. Sum actual normalized isolated smooth component weights over all such profiles and common irrep labels <.999^F0. Symmetric variant with ≤.035F0 height0 by reflection. This is not full ternary density range or arbitrary multilevel.

## Local majorant
Use general multilevel cap positivity and exact cavity D_out=8F0+4P+B+J. Q loop count as local isolated thresholds, all positive addback. Define uniform base vertex all 4 incident heights equal; E_uniform base edges both endpoints uniform. General nearest-group fourth moment gains .223/.270/.292 according to selected endpoint degree≥4/5/6. Select vertical forest via conflict independent sets on each interval, with all isolated conflict-graph nodes chosen and best parity among others ≥half selected weight. For ternary, a length-one raw stack has no interval conflicts: along any adjacent base edge both adjacent heights within its two levels, so p is wall or has horizontal C leg. Straight length1 gain .223, turn .270. For length2 stack local n0,n1,n2 counts of incident heights:
- n1=2: middle has degree6 (all 4 horizontal and two vertical directions); no potential equal-extreme adjacent cell pair, both intervals isolated, gain .584.
- n1=1: middle degree5, both interval edge gain .270; one interval potential conflict (one extreme repeated twice), other isolated, total ≥.405.
- n1=0 binary-like straight (n0=n2=2): both interval edge gains .223, both potential conflict, total ≥.223.
- n1=0 turn (one/three high): preferred majority endpoint interval degree5 gain .270 and isolated (opposite extreme occurs once), other degree4 gain .223 half, total ≥.3815.
These are local potential-conflict lower bounds, not needing actual neighbor extrema. Let G=sum above gains over base boundary vertices. Uniform horizontal full chains/cycles choose greater direction ≥E_uniform/2, restore .223 each, total .1115 E_uniform with cyclic trace loss ≤2e-5 max(Lx,Ly) if periods≥64. Omitted row center-flip proof and cyclic kernel trace exact in preceding forest theorem. Thus fundamental normalized component bound
 t^F0 a^P z0^(B+J−Q) exp(−G−.1115 E_uniform+2e−5 max(Lx,Ly)),
with t=r z0^8,a=r z0^4. All counts local spans2 or3 rows (or perimeter1 row). This bound holds any smooth ternary profile without density restriction.

## Density tilt and exact Finner strip
Multiply local weight by exp(−.6 N2). Later remove tilt for target density at cost ≤exp(.021 F0). Use four consecutive row strips, generalized Finner as before: factor whose ordered row span ell is 1,2,3 included wholly inside strip with exponent4/(5−ell), so ∏_strips f_s^(1/4) recovers exactly full tilted weight. Product measure on independent ternary row strings, repeated ordinary Hölder four factors per row. All counting normalization 3^F0 cancels. Then full height sum of tilted local weights ≤t^F0 Z_strip^(Ly/4), no Ly divisibility required.

Column states encode 4 ternary digits (81 values). Pair (u,v) admissible if every adjacent two rows avoids checkerboard at both thresholds. Transition (u,v)→(v,w); base weights:
- Px same-row horizontal TV, all rows span1; Py adjacent-row TV, exponent4/3.
- B+Jy−Q interior cell rows j=1,2 exponent2 (B local height range, Q cap count max(0,min neighbor−center)+max(0,center−max neighbor); Jy vertical-outside excess from y-oriented edges with both endpoint extrema in strip).
- Jx x-oriented base-edge outside excess at row boundaries j=1,2,3 exponent4/3.
- EuX uniform x-oriented edges same j exponent4/3; EuY y-oriented edges j=1,2 exponent2.
- G local stack type at row boundaries j=1,2,3 exponent4/3.
- N2 all four center cells span1.
All have fixed support spans as claimed (vertex extrema two rows, y-edge needs3, x-edge needs2); exact same counters as geometry theorem. Indicator checkerboard internal adjacent rows.

Exact rational constants enclose t<.9054, a<.4912, a^(4/3)<.3876, z0^(4/3)<1.2263,z0²<1.3580; exp gain factors e^(-.1115*4/3)<.8619,e^(-.223)<.8002; e^(-.223*4/3)<.7429,e^(-.270*4/3)<.6977,e^(-.405*4/3)<.5828,e^(-.584*4/3)<.4591,e^(-.3815*4/3)<.6014; tilt e^-.6<.5489. Transfer 3885 states/196917 transitions, all weights exactly rounded UP to 1e-6 grid. Numerical positive integer vector discovery followed by all safe-integer Collatz row comparisons certifies λ≤1.35. Wrapped trace≤3885*1.35^Lx.

Remove tilt and cyclic loss via exp(.021+2e−5/64)<1.02123 per base (exact rational exp upper). Then per-base fundamental upper ≤.9054*1.02123*(3885*1.35^Lx)^(1/(4Lx)) <.998 for Lx≥2048 (exact checker). Common label factor (1−(14/75)^F0)^−1 absorbed into .999^F0. Checker check_r7_all_width_sparse_nested_ternary_entropy.js PASS.

## Limitation
For un-tilted all-density ternary, current local potential-conflict Finner majorant fails; stronger actual-conflict local potentials give periodic width4 numerical pressure below1, but rigorous open-strip Finner width4 above1. This proof handles arbitrary spatial placement of sparse upper cells, not full density. No signed-source or continuum gap.
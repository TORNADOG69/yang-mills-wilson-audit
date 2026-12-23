# Geometry-sensitive actual-normalized smooth surface entropy: planar bumps and multilevel towers

At uniform Wilson β=28/25=1.12, set r=r_2=I2/I1 (dimension2)≈.26642425 and z0=2I1/β≈1.16521298. Use actual spectator deletion add-back theorem (prior note): for connected orientable smooth closed surface C with F faces and D=N_link(C), R=P\D, its specified isolated character-component contribution of any common irrep dimension n≥2 to normalized full partition is
  A(C,n) = n^{χ(C)} r_n^F Z_R/Z_full
          ≤ n^{χ(C)} r_n^F Z_C^-1 z0^{|D\C|}.
This is an actual untruncated exterior Wilson partition ratio, not a pressure majorant. Surface orientation ensures scalar coefficient positive. The result below sums this actual normalized component contribution over a particular explicit roughened torus family; no source mark or arbitrary component sum is asserted.

## 1. Wrapped base and independent towers
Take nondegenerate even periodic lattice with each period≥6. Base C0 is full coordinate1–2 wrapped planar torus at fixed x3=x4=0; area F0=L1 L2≥36, χ=0, |D0\C0|=8F0 exactly (each of 2F0 links has four transverse plaquettes, all distinct because each such plaquette touches plane in just that one link). Select base plaquettes with both base coordinates even. There are F0/4 candidates; they are vertex-disjoint on the wrapped even plane. At each candidate independently choose height h=0,1,...,L3−2. For h>0 replace its base square by four vertical walls of a 1×1×h elementary cube tower in +axis3 direction and top square. It adds4h faces, keeps all original planar raw links (base perimeter), and preserves embedded orientable closed manifold genus1 (replace an embedded disk by another disk, no adjacent selected plaquettes or shared vertices; towers at distinct base vertices disjoint regardless of height). L3−2 avoids meeting periodic base from above; using infinite heights only as an upper bound on finite choice sum. Different towers' D neighborhoods may overlap, but geometry below controls union.

## 2. Exact incidence difference for one tower and safe many-tower bound
A tower of height h≥1 contributes at most 29h−4 NEW exterior plaquettes in D_h\C_h relative to D0\C0. Count:
- 8h plaquettes in z–w planes adjacent to its four vertical z-links per level (two w signs);
- 8h w-normal plaquettes adjacent to the four horizontal perimeter links at each positive height;
- 4h exterior xy squares adjacent to perimeter at each positive height, plus h−1 interior horizontal squares at intermediate heights (top inner square belongs to C_h), total5h−1;
- 8(h−1) outward vertical plaquettes adjacent to vertical links at levels≥1 (the analogous eight at base level already in D0 by base plane links);
- 4 exterior vertical squares above top;
- the removed base square itself.
Total 29h−4. Lost old outside plaquettes are four elementary first-side walls now in C_h, giving net increment29h−8 (for nonwrapping sufficiently separated levels; the upper count new remains valid if boundary-periodic coincidences decrease). For h=1 new25, lost4, net21. Checker check_r7_cavity_weighted_planar_bumps.js independently enumerates raw-link incidence on period8 lattice; check_r7_cavity_weighted_planar_towers.js period12 h1..6 confirms all counts. General count uses only local incidence as above.

For multiple vertex-disjoint towers, original raw links retained and new links union of individual tower links. Any p in new outside neighborhood not in base outside either lies in a deleted baseface (counted as new by its corresponding single tower) or is outside and incident to a new tower link. It cannot be an added side/top face of a different tower because those remain in C. Thus new exterior set contained in union of each individually towered exterior new set. Ignore removed old exterior faces and overlaps, yielding safe |D\C|≤8F0+Σ_{h_i>0}(29h_i−4). No assumption that D neighborhoods independent.

## 3. Actual normalized entropy bound at beta1.12
Since every towered C has χ=0 and Z_C≥1, fundamental contribution
 A(C,2)≤ (r z0^8)^F0 ∏_{h_i>0} r^{4h_i} z0^{29h_i−4}.
Let t=r z0^8≈.90534949, w=r^4 z0^29≈.42466758<1. Sum independently over candidate heights (ignore positive-height cap), obtain
 Σ_C A(C,2) ≤ [t (1+z0^-4 w/(1−w))^(1/4)]^F0 < .985^F0.
Exact rational positive-Bessel series checker check_r7_cavity_weighted_planar_towers.js verifies after fourth power, using lower/upper directed r,z0 as appropriate. Diagnostic base .98487328.
For all nontrivial common irrep dimensions n≥2, termwise I_{n+1}/I_n ≤β/[2(n+1)]≤14/75, so ∑_{n≥2}r_n^F ≤r^F/(1−(14/75)^F)≤r^F/(1−(14/75)^F0). F0≥36 absorbs this factor into .986^F0 by exact checker inequality (985/986)^36 <1−(14/75)^36. Hence
  Σ_{towered C} Σ_{n≥2} A(C,n) < .986^F0
with actual normalized exterior factor, all labels on these smooth surfaces. Since all C share base raw links, two such components could not simultaneously appear as disjoint occupied components, though actual positivity and upper sum do not require this observation.

## 4. Comparison and limitation
Single-layer h∈{0,1}: exact geometric penalty yields bound [t(1+r^4 z0^25)^(1/4)]^F0≈.953510<.954^F0. Uniform worst-case z0^8 per FACE bound would instead give [t(1+t^4)^(1/4)]^F0≈1.02947^F0>1, so it cannot pay even independent one-layer detour entropy. Geometry-dependent incidence is essential. Arbitrary height fluctuations in this family are controlled by geometric series w<1, but lateral meandering, adjacent base sites, overhangs, interacting bumps or branched/mixed surfaces can have different D correction and much larger shape entropy. Other smooth surfaces and marked correlation decay remain unresolved. No continuum claim.
# Isolated four-path degree10 scalar Gram inflation, Dec24 11:49 UTC
Status NEW finite β=1 exact geometry/covariance envelope replay PASS; independent audit requested. This isolates only the 5760 product rows, avoids blanket 4/3 inflation. No additional Haar fourth basis mode claimed here.

## 1. Exact inflation identity
Four internally disjoint paths between two junctions (one direct edge and three length3 detours) have all fundamental labels, Haar invariant space dimension4. Three scalar products P_i pair direct path with one detour and other two detours; Haar Gram diag1 off1/4, eigen1.5,.75,.75; orthonormalize span3 by G^{-1/2}. For all4×6 product row frame Z (weight root r1^5), shared-path recoupled companion F=Κ Z−D with κ≤1, lower correction D; on four-path index subset I, K=1,D=0 exactly. Applying G^{-1/2} only triple rows on each four-path support gives sample covariance B B* = F F*+F_I(G^{-1}−I)F_I* ≤ F F*+(1/3)Z_I Z_I* in PSD order (G^{-1}−I max eigen1/3). Therefore HS(BB*) ≤HS(FF*)+(1/3)HS(Z_I Z_I*) per center sector. No assumption about covariance orthogonality of rows. Need bound actual subset only; separate missing fourth Haar channel handled elsewhere.

## 2. Actual local covariance on scalar subset
Every row is product χ_A χ_B of simple4 and simple6 with **edge-disjoint** loops, exactly two common vertices. Use actual β1 Wilson conditional single-loop bounds (previous audited full/arm table), A elementary P or winding W, B neutral or charged:
- Conditional full A raw second Eχ_A² ≤1.434 if P from centered g mean≤.211 and second≤1, c0≤.4804, giving1+2(.4804)(.211)+.4804²<1.434; if winding full≤1.042. These also give unconditional raw second V_A.
- Eχ_B²≤V_B=1.351 neutral (private noncoplaquette edges≥2),1.042 charged (≥4). Thus row centered variance ≤V=V_A V_B by conditioning A full, B entirely outside.
- If selected A full private from another row support, conditional mean Eχ_A abs≤.6914 P (.4804+.211) or .376 W. For A private arm3 select all except one edge, bounds ≤.9014 P (.4804+.421) or .570 W. Product row conditional mean L²² ≤m_A² V_B because B entirely outside selected A.
- For any nonempty independent no-coplaquette mask of B edges (disjoint from A by geometry), conditional B holonomy mean abs≤2r1(4)^m (fundamental Fourier contraction), so row conditional mean L²² ≤4(.658048)^(2m) V_A.
For any two rows, center-sector mismatch gives exact zero covariance. Same sector initial squared covariance bound V_i V_j. If one selected full/arm A or independent B mask is private from whole other row, bound M_i V_j using covariance of conditional mean; if both have private selected masks with no elementary plaquette meeting both, conditional outside joint law factorizes, squared covariance bound M_i M_j. This is exact conditional independence of local selected sets only, not large-distance mixing. Min all available masks and bounds. Discard masks M≥V as useless.

## 3. Exact geometry and subframe result
Checker `check_r7_degree10_fourpath_scalar_subframe.js` enumerates all simple4 and6, keeps rows edge-disjoint with 2 common vertices (5760), same center mismatch zero. Candidate masks: A full and each of4 arms; all nonempty subsets of6 B edges retaining independent coplaquette condition. For every pair same center, test mutual privacy and pair compatibility by exact192-bit masks. Enumerate six cubic orbits under translations/signed coordinate permutations; use representative all-column row sum then orbit weight. Fixed scale10^18 outward positive arithmetic. Exact counts and row sums:
 - 768 rows W4/H6, single charge, row sum176.778690;
 - 384 W4/R6 single, same;
 - 768 P4/R6 neutral, row sum1347.434845;
 - 1536 P4/C6 single, row sum200.840395;
 - 768 P4/C6 single second orbit, row sum203.782809;
 - 1536 P4/H6 neutral, row sum1335.136844.
Neutral count2304, single total3456 (1152 each axis), double0. Weighted covariance HS² at r1^20:
 E_I,neutral<.000001262 (replay .000001261248319),
 E_I,single total<.000000274 (replay .000000273310688), per axis <.000000274/3 by cubic symmetry.
Thus independent four-path inflation addition in sample HS neutral ≤(1/3)√.000001262<.000375, each single≤(1/3)√(.000000274/3)<.000101, double0. Much smaller than blanket4/3 full-frame inflation. This completes isolated span3 inflation within stated local covariance caps; missing fourth channel not included.


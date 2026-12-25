# Odd 3^3, beta=1, degree nine: complete category accounting, family self, and lower simple cross bounds

Status: finite Wilson conditional numerical certificate only. Earlier independent exact audits covered census, simple D9 profile proof (including the nonmonotone cup/cap), F45 scalar, F36 neutral and double scalar, I45, I36 one-vertex, and three-winding single sector. New sources below are author exact; independent review pending. No continuum claim.

Let E_A=Tr(C_A^2) and C_AB=sum of weighted squared covariance matrix entries between restricted families A,B, one-way, with weights r1^(dA+dB) for pure fundamental modes (actual r2/r3 for lifted links). Wilson center separates the three single-charge sectors and the triple charge sector. All degree-nine modes have nonzero center charge, so centered covariance equals raw product expectation. All labels listed as F, I, or theta are Haar normalized invariant modes. Product support sets may overcount if decomposable in multiple ways; for the numerical upper certificate one uses a canonical complete basis within each support, then bounds that selected subfamily by the larger raw listed set. Do not claim overlapping raw lists are orthogonal or sum their counts as exact basis dimensions.

Exact census: 122850 labelled supports, 138510 invariant modes across 23 categories. A complete chosen accounting (not raw enumeration count): 65088 simple + 20088 F45 scalar + 5832 I45 + 21384 F36 scalar + 5832 I36 one-vertex + 1458 I36 two-vertex extras + 5301 three winding + 10044 shared-path theta + 2592 bridge + 864 adj winding + 27 pure spin3 = 138510. All neutral degree-nine contributions absent by parity.

Family upper table, all charges included; units 1e-12. Columns family, single-charge sum E_A, triple-charge sum E_A, C3, C5 (monotone), C7 (monotone). Zero lower-cross entry means not directly computed, use PSD Cauchy; columns C5 and C7 do not cover lower mixed products. E and C columns are upper bounds, not values:
```json
[
 [
  "simple",
  26136125,
  7069143,
  57046114,
  56151659,
  42254395
 ],
 [
  "F45",
  20422998,
  0,
  42952108,
  29691961,
  13169369
 ],
 [
  "I45",
  2007051,
  0,
  4159577,
  19701109,
  8303568
 ],
 [
  "F36n",
  7988162,
  0,
  18117296,
  19396473,
  9021666
 ],
 [
  "F36d",
  313707,
  1081118,
  1836138,
  60924229,
  25556483
 ],
 [
  "I36n",
  2560267,
  0,
  394561,
  6521774,
  2819345
 ],
 [
  "I36d",
  46160,
  7638396,
  3232720,
  2735801,
  1102500
 ],
 [
  "I36two",
  1331041,
  0,
  1018408,
  3595147,
  1489513
 ],
 [
  "tripleW",
  559278,
  2338880,
  295618,
  0,
  0
 ],
 [
  "Theta",
  3297988,
  0,
  37546712,
  23408282,
  11092684
 ],
 [
  "bridge",
  1152207,
  0,
  239890,
  3908000,
  1720804
 ],
 [
  "adjW",
  607734,
  0,
  180164,
  0,
  0
 ],
 [
  "spin3",
  1,
  0,
  9,
  0,
  0
 ]
]
```

For a family with summed E over the three equal single sectors, C_AB <= sqrt(E_A E_B) by the Hilbert-Schmidt product inequality. Thus total D9 self E <= (sum_A sqrt(E_A_single))^2+(sum_A sqrt(E_A_triple))^2 <= .000540030151 with upward directed roots. Sum diagonal family upper values .000084550256 is NOT a whole-D9 bound. Direct one-way total C3 <= .000167019315. Generic minima and lower mixed crossings remain to assemble.

## Latest new exact sources

* check_r7_odd3_D9_theta_shared_path_actual_profiles_refined.js: shared contiguous common path, all 10044 rows. In normalized tensor notation theta=(2 chi(A)chi(B)-chi(D))/sqrt3 = (2/sqrt3) trace with triplet projector on shared fundamental pair. Along shared time edges fuse to external n=2, no scalar channel. When partner is spatial, through-W connector conjugate to (2 chi(B)I-B^+-1)/sqrt3 in the appropriate orientation, norm <=sqrt3 (the notation B^+-1 means B or its inverse, not subtraction). When the partner is temporal neutral, exactly two temporal legs run back and forward, with one pair of cups/caps. Their unprojected norm product is 2. A triplet projection at either cup removes a singlet fraction 1/4; from J^*J=2I and J^*Swap J=I, J^*P_triplet J=3I/2. If both cups projected, multiplying the overall 2/sqrt3 gives sqrt3; one projected gives coefficient 2. Geometry checks actual shared temporal path count. Older unrefined conservative source check_r7_odd3_D9_theta_shared_path_actual_profiles.js remains safe (self .000007460709, C3 .000052134918) if refined proof needs revision.
* check_r7_odd3_D9_adjoint_bridge_W3_P4.js: bridge necessarily spatial in output time. The normalized trivalent invariant is 4/sqrt3 a dot Ad(U)b for quaternion vectors of W3 and P4. A spatial connector has matrix norm <=2/sqrt3, temporal mark has cup factor <=2. Same-W/probe singlet is annihilated by the traceless connector. Exact 864 rows per output charge.
* check_r7_odd3_D9_adjoint_winding_products_spin3.js: W x adjoint chi, parallel path external n=2 fused exactly, perpendicular spatial insertion norm <=3. Same-anchor W^2=1+chi_adj. Shared-vertex extra invariant 2 sqrt2 a dot u, u=2 b0 b, Haar normalized and represented by traceless M=i sqrt2 u dot sigma with norm <=sqrt2. 702 scalar plus162 imaginary. Pure n3 winding separate actual weights r3^3, static spin3.
* check_r7_odd3_D9_W_H6_two_vertex_recoupled.js: neutral H6, 486 supports, shared-two vertices at cups of one anomalous temporal interval and no through leg. Three additional IF/FI/II invariant rows per support, 1458 total. For identical straight probe the IF/FI insertion allows only adjoint channel outside or inside; II permits singlet-adjoint, adjoint-singlet, adjoint-adjoint, but no singlet-singlet at the recoupled insertion. This is J^*(2Swap-I)J=0 and singlet partial trace zero. Other probes use actual four-external profiles.
* check_r7_odd3_D9_three_winding_triple_charge_all.js: Fix Wx as time, Wy and Wz spatial and transverse center bits 1 and 2; 729 supports and 1647 invariant modes. At common triple vertex basis consists scalar product, three pairwise imag times remaining scalar, and normalized epsilon of three quaternion vectors. Through-W matrix norms 4,4/sqrt3,4/sqrt6 respectively. When both spatial winding marks in same slice, the composite bit 3 forbids leading-leading paths without shifts. Use actual relative sector spectra and L2/HS transfer caps; all terms upward.
* check_r7_odd3_D9_F45_lower_and_mono9_centered_cross.js: moving both D5 and lower probe, exact connector word A^-1 p B q^-1; parity XOR, one D5 fixed by orbit108, actual 65 noedge marks, centered transfer-sector expansion. C5=.000029691961, C7=.000013169369, C9mono=.000005437562.
* check_r7_odd3_D9_I45_lower_mono9_cross.js: exact two moving external profiles, extra temporal pair or spatial M with norm <=2/sqrt3 for each one-vertex row. C5=.000019701109,C7=.000008303568,C9mono=.000003421371.
* check_r7_odd3_D9_F36_C5_overlap_singlet_adjoint.js and check_r7_odd3_D3_D5_overlap_difference_multiplicity.js: W3/probe D5 overlap major (shared length 2) gives singlet plaquette multiplicity4; minor length1 yields straight rectangle6 multiplicity2. Exact F=1/2 chi_diff+sqrt3/2 Theta8. Disjoint, singlet centered, and triplet external terms combined; C5=.000019396473.
* check_r7_odd3_D9_F36_C7_overlap_singlet_adjoint.js and check_r7_odd3_D3_D7_overlap_difference_multiplicity.js: major diff H6 594 modes multiplicity<=6. Minor simple8 4941 multiplicity<=4, nonsimple8 810 shared-vertex 4+4 multiplicity<=2; chi(PQ)=(F+sqrt3 I)/2. Inherit audited neutral 44 scalar/angular x D6 and D6 simple x simple8 cross caps from specialist. Direct theta10 fused triplet profile. Full C7=.000009021666.
* check_r7_odd3_D9_I36neutral_lower_cross.js: same exact one-vertex neutral H6 geometry as earlier I36 source, moving probe profiles of d=5,7,9 (counts 108,1512,15156 per charge). Apply per-cut external fused bounds and prior recoupled cup factor; C5=.000006521774, C7=.000002819345,C9mono=.000001150628.
* check_r7_odd3_D9_I36double_lower_cross.js: output axis as time, choose either transverse winding mark and length-6 double monotone profile. Exactly 864 noedge scalar candidate rows and 108 one-vertex imaginary rows per axis choice. Use scalar bound 2 and traceless imaginary matrix norm <=2/sqrt3, exact profile distances. I36 double single C5=.000002735801,C7=.000001102500,C9mono=.000000440922. Scalar F36d outputs at .000060924229/.000025556483/.000010583463 are valid but worse than PSD minima.

## Remaining
Full joint D9 Gram cross-family matrix (and D7 mixed crosses) not yet certified below target. Naive PSD sums substantially exceed current budget once all D8/higher-degree terms are included. The finite seed is not proved; no physical/continuum result. Further targets are a projection-aware cross-family Gram or improved finite seed recurrence, not more claims from diagonal family self only.


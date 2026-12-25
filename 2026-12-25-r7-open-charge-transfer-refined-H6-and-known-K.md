# Actual open-charge transfer compression improves the finite neutral six-loop frame

**Status:** new analytic derivation and exact outward integer author replays PASS; independent review requested. All statements concern the actual finite β=1 Wilson Gibbs measure on a periodic spatial 4^3 torus (using the already checked archive-free 2D/3D short-thermal-trace bounds). Not a complete isotropic finite seed, and not a continuum result.

## 1. Charged transfer norm without global density supremum

In the 2D spatial 4x4 reference model used by the existing actual endpoint-vector proofs, let M be the product of normalized plaquette weights, z_s=integral M, u=sqrt(M/z_s), and psi the normalized physical Perron ground state of the positive transfer. The normalization λ0 obeys λ0>=z_s>=1. Use the prior checked values ||M||2<5.775, ||psi-u||<.0242281 (square .00058700082961 > .000587), r(physical excited spectrum)<.0145, and h2<.000824, h3<.00001195, h4<.000000174.

Let H_uv be the endpoint-covariant matrix-valued Haar subspace, with the normalized matrix scalar product Tr(A*B)/2. The operator K_{uv} is the independent-link kinetic convolution restricted to H_uv; its spectral labels and evaluation diagonal bounds are those of the prior open-sector forest proof. Define
    R_uv = sqrt(M) K_uv sqrt(M)/λ0.
For a positive spectral tail K_>= of K_uv, let its matrix kernel (as an operator on the matrix fiber, using the normalized Hilbert metric) be k(x,y). It is self-adjoint, so ||k(x,y)||HS^2=||k(y,x)||HS^2 and integral_y ||k(x,y)||HS^2=diag K_>=^2(x). Consequently,
    ||sqrt(M) K_>= sqrt(M)||HS^2
    = integral M(x)M(y) ||k(x,y)||HS^2 dxdy
    <= integral M(x)^2 diag K_>=^2(x) dx
    <= ||M||2^2 sup_x diag K_>=^2(x)
by 2M(x)M(y)<=M(x)^2+M(y)^2 and kernel symmetry. This step is also valid for infinite tail via HS convergence of partial sums; it does not assume translation invariance of the evaluation diagonal or bound M by its supremum.

For distinct distance-two endpoints, degree2 is exactly the two elementary shortest path transporters D_gamma of unit Haar norm (unique intertwiner per forest label); their normalized M Gram is diagonal1 with offdiag <=r1+1e-6 (diagonal endpoints differ by a plaquette) or offdiag=0 (collinear opposite endpoint paths differ in odd winding parity). Thus low block op<=r1^2(1+r1+eps) using λ0>=z_s. The previously checked remaining D>=4 squared evaluation diagonal <=.000154415 gives
    ||R_uv|| <= r1^2(1+r1+eps)+5.775 sqrt(.000154415)
              <.143317050 <.144.
For adjacent endpoints, degree1 is the direct path, degree3 is exactly two plaquette detours and one reverse winding path. The detours differ by a rectangle, winding cross terms vanish, and all offdiag M-Gram entries are <=r1+eps. Add low blocks separately (PSD sum triangle); the old D>=5 squared evaluation diagonal <=.000116270 gives
    ||R_uv|| <= r1+r1^3(1+2(r1+eps))+5.775 sqrt(.000116270)
              <.322987281 <.324.
All r1 upper=.2402 and eps=1e-6. These bounds are in the actual open covariant spatial transfer, not the singlet excited operator.

For a width-one two-crossing loop G, with endpoint transporters D_alpha (far) and D_beta (near) having the same ordered spatial endpoints, multiplication V_alpha:f -> f D_alpha is an isometry from physical gauge singlets to H_uv. In temporal gauge the normalized one-step insertion is exactly
    B_G = 2 V_beta* R_uv V_alpha,
because chi_1(U)=Tr U and the matrix inner product carries 1/2. Indeed the two temporal links convert the open endpoints into their shared covariant kernel; integration of the temporal gauge variables can be absorbed into the far slice for invariant input/output. This is the same temporal-gauge formula used for B_G u in the prior open-label proof, now as an operator on arbitrary invariant f. Therefore ||B_G||<=2||R_uv||. Since the projection Q_psi is contractive, the cost of replacing u by psi in an endpoint vector is now <=2||R_uv||||psi-u||, not 2||psi-u||. This also holds for B_G* by exchanging alpha,beta.

## 2. Exact degree4 open band and revised endpoint vectors

For distance-two endpoints, the previous exact label census has 12 degree4 labels with sum chord penalty12; DFS independently enumerates exactly 12 simple four-edge paths. Since there are 12 distinct forest path labels with unique transporter invariant, there are no leftover degree4 label modes. For each such gamma and alpha of length2, charge mismatch gives exactly zero reference overlap. A same-winding gamma shares at most one edge with alpha: if it shares the first or last edge, it cancels at the path endpoint; otherwise it cannot pass alpha's internal vertex (the two distances are odd, so a 4-step path visiting it would need one adjacent direct step). Thus the resulting neutral loop is an elementary plaquette (area1) or a contractible planar rectangle (area2). Nonzero winding difference is at most length6 and cannot be even in a nonzero winding coordinate. Contractible overlaps are bounded by normalized open-patch means r1^area+eps, eps=1e-6 justified by the existing complement tree argument.

For beta with the same winding, gamma-beta is likewise a plaquette or rectangle. The previously checked centered Q_psi vectors have ||Q_psi chi_P u||<.956, ||Q_psi chi_R u||<1.01. Exact DFS histograms in check_r7_open_charge_transfer_endpoint.js give the degree4 vector correction <=.003445598 for shared alpha=beta (including straight collinear length2), <=.001982396 for skew. The remaining D>=6 squared evaluation diagonal is bounded by
   sum_{d=6,8,10,12} N_d r1^(2d) + (.000130637/4)(.121/.131)^14,
where N_d=(280,2868,36208,408380) are the prior exact forest penalties. This is <.000021440868. Hence tail endpoint norm <=2||M||2 sqrt(diag tail)<.053481449.

Use ||Q_psi(2u)||<=2||psi-u|| and the previous exact D2 and D1/D3 path coefficients. For shared alpha=beta the old leading D2 term <=2||psi-u|| r1^2+r1^2(r1+eps)*.956 (the latter is zero for straight collinear); skew <=r1^2*.956+2||psi-u|| r1^2(r1+eps). Add degree4, remaining tail, and the new open-sector replacement errors. For adjacent endpoints retain prior D>=5 tail .125 and exact low terms (two winding-compatible detours), merely replace the final error. Outward checks give:
   shared: .079916243 (<.081; old .212),
   skew: .118237396 (<.119; old .252),
   chair far-length1: .373805375 (<.378; old .410),
   chair far-length3: .157459707 (<.161; old .194).
For elementary L4 temporal plaquette use separately proved temporal score endpoint cap .109636 (not the uncentered mark).

## 3. Improved actual H6 means

For a distance-two endpoint pair, the reference scalar mean <u,B_Gu> equals the sum over open path coefficients times paired endpoint trace means, including z_s/λ0<=1. Degree2 contribution for straight rectangle <=2r1^2, for shared diagonal chair <=2r1^2(1+(r1+eps)^2), for skew <=4r1^2(r1+eps). Explicit D4 histograms from section 2 bound that part by 2r1^4 sum (r1^k+eps)(r1^l+eps) for area flags k,l. For D>=6, the scalar bilinear (not pointwise) bound is 2||M||2^2 r1^6 since ||K_tail||<=r1^6 and z_s,λ0>=1.

Write u=c psi+q with c>=0, ||q||<=delta=||psi-u||, 1-c^2<=delta^2. For possibly non-Hermitian B_G both projected endpoint norms are bounded by e=.081 or .119. Expand <u,B_Gu>: absolute difference from <psi,B_Gpsi> <=2delta e +2delta^2||B_G||. The finite trace adds <=2||R_uv||(h3+h4) with three blank transfer steps. Exact mean caps: planar six .134048514<.135, chair .139937987<.140, skew .074720604<.075. In particular sum over all 384 planar,768 chair,256 skew actual squared means <=384(.135)^2+768(.140)^2+256(.075)^2=23.4912<23.6 (old 42.61). These improve actual mean tensor inputs for scalar S10 and D12 F66/F68, not assumed independent.

## 4. Actual covariance and operator bounds

Use the same audited neutral six-loop transfer decomposition: assign rectangle/chair to the axis with matched two-step paths, 96 such loops per time bond. Same-bond op cap5.298 remains unchanged. For adjacent bonds use endpoint frame HS cap 96(.081)^2 plus thermal 96*16(h2+h3^2) entry remainder; opposite bonds two opposite blank terms <=2r times endpoint frame plus same thermal remainder. Assign 256 skew to one fixed axis, 64 per bond. Same-bond skew row exact replay with new endpoint caps .119 and prior private singleton covariance envelope gives <5.126 (old6.745); use 64(.119)^2 for endpoint maps. Sum three rectangle/chair assigned-axis covariance operators and the skew operator (PSD frame sum) yields actual unweighted neutral H6 op<40.616 (exact 40.6151307008), old71.12. Single-charge unchanged <7.136.

Additional exact translation-orbit covariance re-evaluation: 192 L4=3 free translation orbits, H6=22 free translation orbits (6 planar,12 chair,4 skew), each size64. For every orbit representative and all 64 translations of each second orbit, use updated two-width-one and width-zero/one transfer formulas exactly as previously proved, on every eligible temporal axis. Min with actual count-specific private-mask bound: choose singleton/own adjacent pair components from exclusive supports, with no cross coplaquette conflict and at most one plaquette relating a pair. Conditional mean product bounds via audited unweighted L^{2p} singleton and own-pair tensor envelope; mixed Holder uses integer orders i,j<=11 satisfying s/i+p/j<=1. Raw variance via independent selected adjoint links and actual L^{2p}. For single-sided mask M disjoint other support, use 2 att(M) sqrt(V_other), and paired compatible masks 4 att(M_A) att(M_B); exact rational min. (The all-cube translation trace/Schur diagnostics are not needed here.) Sum squared entry bounds using complete free-translation count, then multiply r1^12 or r1^10 as appropriate (weights are two kinetic loop degrees). Exact resulting physical weighted HS² caps:
 - H6 nonplanar self <.000314680 (old .00108),
 - H6 planar self <.000076317 (old .00016),
 - L4 x nonplanar6 <.000224656 (old .0004351).
Keep old independently checked one-way P/N cross .0000369 and L/P cross .0000591 when direct new coarse bounds are weaker. Thus full H6 self E <.000464797 and L/H one-way C<.000283756. No subtraction of old upper caps. Includes all neutral simple six support types, not higher-spin or multi-component labels.

## 5. Known K fresh exact six-component aggregation

Rebuild the previous actual six-component K guard (L,H,T8,R,F,S, prior audited frame definitions). Substitute H E/.eta40.616 r_hi^6, LH cross, keep every other direct bound unchanged; use generic minima where they improve. R=A L+Q-D H retains the actual sparse incidence proof, so its E and eta automatically improve. Cross-block op via min(sqrt(C),sqrt(eta_i eta_j),[min(eta_i p_ji,eta_j p_ij)]^(1/4),(p_ij p_ji)^(1/6)) from previously reviewed PSD trace inequalities. The new (2,4,4) Schatten mixed triple and exact Collatz row bounds are used, no uncertified power iteration. Report outward caps:
 - Neutral K E<.008953724, eta<.034875098, T3<.000145282871 (old .010478/.041997219/.000241448908);
 - Single K per sector E<.000954425520, eta<.015750261, T3<.000010074882;
 - Neutral R E<.000413241, eta<.005689374, LR C<.000777878, HR C<.000325321.
All values concern the same known K, not a full omitted tail or continuum gap.

## Replay manifest (standalone exact source; no raw external data)
- check_r7_open_charge_transfer_endpoint.js: open path coverage, endpoint, open-charge operator bounds.
- check_r7_degree6_mean_open_charge_refined.js: same proof plus scalar mean cap.
- check_r7_neutral_skew_open_charge_replay.js: new skew same-bond row.
- check_r7_degree6_open_charge_refined_operator.js: whole H6 operator.
- check_r7_low_cross_transfer_refined.js: exact translation orbit self/direct covariance and strict cap assertions.
- check_r7_known_K_open_charge_refined_cube.js: entire K exact outward candidate, incorporating earlier audited constants.

Independent reviewer should separately verify open-sector compression, matrix-kernel HS symmetrization, degree4 path normalization and cancellation, exact mean insertion correction, all local transfer scope and checker coverage. If any new ingredient fails, retain old verified bounds. No complete finite seed has been established.

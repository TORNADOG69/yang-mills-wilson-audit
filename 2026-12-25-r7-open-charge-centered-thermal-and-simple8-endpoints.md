# Open-charge centered thermal remainder and higher thin loop endpoints
**Status:** finite actual Wilson author exact replay; open-charge basic compression independently analytically rederived, new substitutions peer requested. No finite whole seed or continuum result.

## Centered thermal
By the open-charge transfer compression, any width-one two-crossing marked loop B has ||B||<=2||R_uv||. Vacuum centering B'=B-<psi,Bpsi>R (R norm1) gives ||B'||<=2||B||<=4||R_uv||. Use strict d1=1.296, d2=.576. For d3,4 see below. A width-zero centered multiplication mark keeps norm<=4 and other kinds of insertions keep norm<=4. For two marks with separated supports and blank lengths p,q, the all-excited term Tr(Q R^p B'_1 Q R^q B'_2) is bounded by ||B'_1|| ||B'_2|| h_{p+q} by the same prior Schatten proof; finite mean-product likewise <=||B'_1|| ||B'_2|| h_{4-w1} h_{4-w2}. The previously used factor16 in those terms is replaced by the product of the individual centered insertion norms. Vacuum mixed terms are unchanged. This does not claim improved same-bond raw-product norm.

Thus in the old H6 operator proof the matched/shared and skew distinct-bond thermal entry factor becomes .576^2, and in mixed width-zero/one row comparisons product 4*individual centered norm. New strict skew same-bond local/alternate-axis absolute row <4.351. Rebuild exact previous neutral H6 disjoint type sum with same-bond chair5.298 and tightened thermal factors; raw eta<26.207 (26.206517234). Re-evaluate all free translation orbit covariance rows: nonplanar6 self <.000299840, planar6 self <.000075965, elementary4/nonplanar6 cross <.000200741. Keeping old P/N and L/P cross caps, total H6 E<.000449605; L/H one-way cross <.000259841. K six-block rebuild with no subtraction: neutral E<.008825737, eta<.031740717,T3<.000124927209; R E<.000408523, eta<.005393400; LR C<.000773258, HR C<.000306511. Single-charge unchanged.

## Thin degree8/10 endpoints
For d3 endpoint displacement (2,1) in 4x4 plane, degree3 is exactly six shortest paths, two winding classes with three paths each. Reference low Gram op<=3 within a class because each transporter has pointwise unit matrix norm and opposite center charge cross exactly zero. For d4=(2,2), degree4 exactly 24 shortest paths, four winding classes of six, low Gram op<=6. The previously checked discarded endpoint norm bounds .06362 for d3 (D>=5) and .02470 for d4 (D>=6) are 2||M||2 times sqrt of the pointwise K-tail squared diagonal, thus open-transfer tail HS bounds are at most half these by the symmetric-density inequality. Hence ||R_uv||<=3r1^3+.06362/2<.074 (d3) and <=6r1^4+.02470/2<.033 (d4). Centered mark norms<=.296 and .132 respectively.

For thin degree8 and degree10, sum projected endpoint path lengths6 and8 respectively. Repeat exact low path parity projection from check_r7_simple10_thin_open_endpoint_caps.js, including the already verified new D4 band (12 forest paths) at d2. Use exact same audited comb parity factor and private 2D mask raw trace squared. For d1 retained D1,D3, d2 D2,D4, d3 shortest D3, d4 shortest D4. Tail endpoint norms .10446 d1 (prior improved forest), .053482 d2 (new D>=6), .06362 d3, .02470 d4. Add the new replacement-error 2||R_uv||*.0242281, not generic2*.0242281. Exact finite enumeration with both endpoint paths chosen independently among simple paths of specified length (overcount safe) gives strict caps (indexed by far path length):
D8: d1 {1:.379,3:.249,5:.130}, d2 {2:.156,4:.093}, d3 {3:.093}.
D10: d1 {1:.373,3:.238,5:.172,7:.124}, d2 {2:.148,4:.102,6:.075}, d3 {3:.096,5:.081}, d4 {4:.035}.
Only width1, two temporal crossings. Other marks remain old bounds; neither operator nor endpoint claim for arbitrary repeated-label loops.

Exact reuse of the previous full simple8 self rebuild with only new endpoint caps (no thermal change) already yields total charge-class E units 10^-12 [87229253,81692305,3838606] (single and double summed across 3 axes), neutral .000087229253 vs .000155196914. Updated thermal full replay in companion script.

Source files (standalone):
- check_r7_neutral_skew_open_charge_thermal.js
- check_r7_degree6_open_charge_thermal_operator.js
- check_r7_low_cross_open_charge_thermal.js
- check_r7_known_K_open_charge_thermal_cube.js
- check_r7_simple8_10_open_charge_endpoint_caps.js
- check_r7_simple8_open_charge_rebuild.js
- check_r7_simple8_open_charge_thermal_rebuild.js
- check_r7_simple8_low_open_charge_grouped_cross.js
- check_r7_simple8_10_open_charge_translation_op.js

## Completed exact replays and final K
Full thermal simple8 self exact author output units1e-12 [80135717,74913554,3838606] (neutral, total single, total double). Use per-sector E caps .000080135717/.000024971185/.000001279536. Translation momentum trace with improved temporal covariance gives simple8 eta (per-sector) .006003064/.003781661/.000656417. An alternate weighted cubic orbit Schur row replay gives .006404218/.003517662/.000671833; take min separately. The direct simple8 low grouped checker gives neutral/single elementary4 C .000454279010/.000041868623, H6 C .000262237415/.000046581117; use generic min and actual same sectors. Simple10 translation op .003037649/.002324337/.001185605; neutral prior .002757945 weighted Schur remains tighter. Exact source same as listed above plus check_r7_simple8_open_charge_weighted_schur.js.

Final K six-component exact author arithmetic (same actual disjoint partition, all pairwise caps recomputed): neutral E<.008160843, eta<.026322077, T3<.000106379532; each single E<.000850683006, eta<.014208999,T3<.000008026452. check_r7_known_K_open_charge_final_cube.js. No claim of full seed. The preceding basic open-charge HS compression, endpoint/means, H6 thermal centered-norm and earlier H6 K exact guards have independently passed analytical/replay review; the new T8/D10 extension remains pending independent review as of this writing. Retain strongest verified prior fallback if any new T8 step fails.

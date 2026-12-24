# Improved simple-loop covariance guards from independently audited neighbor dual L22 moments
Dec24 13:49 UTC. Actual finite β=1 periodic 4³ spatial Wilson law, no full seed or continuum gap. The neighbor-field radial dual theorem, including actual marginal singleton L22 <.576 for n1 and <.275 for n2, passed exact independent fixed-point replay. The numerical applications below are exact author replays, independent review requested.

Use unchanged corrected split P_A/P_B/C incidence moments (previously independently checked geometry where stated) and exact outward guard. In the previous staple22 proof replace R(m)=.597^(2 min(m,11)) .658048^(2 max(m−11,0)) by .576^(2 min(m,11)) .658048^(2 max(m−11,0)). Replace V(k)=1+3 .287^k by 1+3 .275^k for k≤22. This is solely unconditional projected mean-square/variance via Hölder on each side; no pointwise conditional field change. Unknown kept split maximizes R(t)R(K−t) over feasible integer t, as before. The float LP proposes coefficients only; all grid inequalities and weighted sums are exact outward integers. A constant fallback remains valid if an LP proposal fails. Raw canonical moment count and symmetry are unchanged.

Use same corrected translation inverse t→−t, bipartite matching geometry, and exact amplitude table in new translation-momentum replays. For θ12 weights2/5, .576²≤.597² and .275²≤.597⁵, every side has ≤11 factors, so uniform scalar effective .597 is valid for unconditional projected mean-square, not pointwise.

Exact result log:
{"group":"split_12x12_moments","total":"320021159","sector":{"0":"71261410","1":"51440058","2":"51440058","3":"29666109","4":"51440058","5":"29666109","6":"29666109","7":"5441251"},"nfail":0}
{"group":"split_12x14_moments","total":"218500773","sector":{"0":"39850616","1":"33151471","2":"33151471","3":"23719957","4":"33151471","5":"23719957","6":"23719957","7":"8035878"},"nfail":0}
{"group":"split_14x14_moments","total":"225096648","sector":{"0":"33970303","1":"31227671","2":"31227671","3":"27084734","4":"31227671","5":"27084734","6":"27084734","7":"16189135"},"nfail":0}
{"group":"split_8x16_moments","total":"83261579","sector":{"0":"26469647","1":"16415042","2":"16415042","3":"2515603","4":"16415042","5":"2515603","6":"2515603"},"nfail":0}
{"group":"split_10x16_moments","total":"114291739","sector":{"0":"24129837","1":"19465835","2":"19465835","3":"10588134","4":"19465835","5":"10588134","6":"10588134"},"nfail":0}
{"group":"split_12x16_moments","total":"148711318","sector":{"0":"23669328","1":"21657993","2":"21657993","3":"17350414","4":"21657993","5":"17350414","6":"17350414","7":"8016775"},"nfail":0}
{"group":"split_14x16_moments","total":"177838495","sector":{"0":"23502854","1":"23386563","2":"23386563","3":"22259427","4":"23386563","5":"22259427","6":"22259427","7":"17397677"},"nfail":0}
{"group":"split_16x16_moments","total":"194679672","sector":{"0":"22651270","1":"24058154","2":"24058154","3":"24998621","4":"24058154","5":"24998621","6":"24998621","7":"24858080"},"nfail":0}
{"group":"d18_neutral_18x18_moments","total":"16532904","sector":{"0":"16532904"},"nfail":1}
{"group":"d18_neutral_12x18_moments","total":"16016149","sector":{"0":"16016149"},"nfail":0}
{"group":"d18_neutral_14x18_moments","total":"16766098","sector":{"0":"16766098"},"nfail":0}
{"group":"d18_neutral_16x18_moments","total":"17467454","sector":{"0":"17467454"},"nfail":0}
All listed sector/total values are units 10^-12. Each single and double sector is listed by individual center bitmask. D18 full neutral self one LP fallback constant guarded, no unsatisfied inequalities. Other D18 charged sectors remain incomplete.

Translation momentum η per individual sector, exact author's numerical caps:
L12 .003655623224/.002805255530/.002010607508/.000885064425;
L14 .001904798373/.001730820466/.001543473858/.001186062362;
L16 .001176992827/.001183350052/.001180339052/.001163118112;
theta12 .002967456121/.001319946288/.000312069171.
Do not add previously larger estimates. Complete L12/14/16 counts unchanged. Exact checkers check_r7_split_pc_dual576_cutting_guard.js and check_r7_dual576_translation_momentum_op.js/check_r7_dual576_theta12_momentum_op.js.

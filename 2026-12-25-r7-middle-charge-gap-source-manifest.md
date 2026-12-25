# Public-safe replay package

All files listed below are author-exact; previously audited inputs distinguished in the proof. New independent review still pending. The optional LP optimizer proposes integer-grid polynomial coefficients only; replay verifies exact inequalities (can reuse saved exact certificates). No repo writes. No continuum claim.

- 2026-12-25-r7-middle-charge-and-gap-budget-proof.md
- check_closed_memory_charge_mod8.cpp, charge_W9.txt, open_W9_counts.txt
- check_halfpath_bivariate_moments.cpp, check_halfpath_bivariate_lp.py, halfpath_D22_moments.json, halfpath_D24_moments.json, halfpath_D26_moments.json, D22_bivariate_LP_certificate.json, D24_bivariate_LP_certificate.json, D26_bivariate_LP_certificate.json
- check_halfpath_open_moments.cpp, check_halfpath_open_lp.py, open_halfpath_26_moments.json, open_halfpath_26_certificate.json
- check_middle_charge_W9_entropy.js, charge_W9_entropy_results.json
- check_middle_joint_vertex_edge_layercake.js, joint_layercake_results.json
- check_middle_row_budget_gap.js, row_budget_gap_results.json
- check_nb_top_endpoint_budget.js, nb_top_endpoints.json
- check_middle_top_endpoint_gap.js, top_endpoint_gap_results.json, check_middle_top_endpoint_gap_D26.js, top_endpoint_gap_D26_results.json
- check_middle_hafnian_gap.js, hafnian_gap_results.json
- 3cube/check_3cube_simple_cycles_low.cpp, 3cube/simple_low_counts.txt
- 3cube/check_3cube_closed_memory_charge.cpp, 3cube/charge_W9_3cube.txt, 3cube/open_W9_3cube.txt
- 3cube/check_3cube_conflict_coloring.py, 3cube/color5.json, 3cube/color6.json
- 3cube/check_3cube_gap_counts.js, 3cube/gap_counts.json, 3cube/check_3cube_simple_tail.py, 3cube/simple_tail_results.json
- 3cube/check_3cube_low_simple_cov.cpp, 3cube/low_cov_hist_7.txt, 3cube/low_cov_log_7.txt

C++ examples: g++ -O3 -std=c++17 SOURCE.cpp -o checker; closed memory args 9 54 (4³), 9 27 (3³); bivariate moments K=11,12,13; open moments K=13; 3³ simple cycle count 12; 3³ low covariance 7. Nodes/Python scripts run locally. Pair orbit hist recomputation and covariance arithmetic described in proof. D28 bivariate raw is still running; not included in this package.

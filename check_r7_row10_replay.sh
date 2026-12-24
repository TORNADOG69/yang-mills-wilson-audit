#!/usr/bin/env bash
# Finite 4^3 beta1 SU(2) row10 V10, not a mass-gap proof.
set -euo pipefail
cd "$(dirname "$0")"
node r7_row10_count_pair_gen.js
node r7_row10_connector_variance_gen.js
g++ -O3 -std=c++17 r7_row10_connector_variance.cxx -o /tmp/r7_row10_connector_variance
/tmp/r7_row10_connector_variance > /tmp/r7_row10_connector_variance.out
node r7_row10_connector_variance_rates.js
for stem in r7_row10_connector_sector_guard r7_row10_translation_op_joint_optimized r7_row10_orbits r7_row10_joint_high_overlap r7_row10_independent_count_incidence; do
  g++ -O3 -std=c++17 "$stem.cxx" -o "/tmp/$stem"
done
/tmp/r7_row10_connector_sector_guard 1 10 > /tmp/r7_row10_connector_sector_guard.out
/tmp/r7_row10_translation_op_joint_optimized > /tmp/r7_row10_translation_op_joint_optimized.json
/tmp/r7_row10_orbits > /tmp/r7_row10_orbits.json
node r7_row10_K4_K6_cross.js > /tmp/r7_row10_K4_K6_cross.out
node r7_row10_Krest_S10_cross.js > /tmp/r7_row10_Krest_S10_cross.out
node check_r7_row10_final_guards.js
/tmp/r7_row10_joint_high_overlap 7 10 > /tmp/r7_row10_joint_high_overlap.out
/tmp/r7_row10_joint_high_overlap 5 6 > /tmp/r7_row10_joint_mid_overlap.out
/tmp/r7_row10_independent_count_incidence 1 10 > /tmp/r7_row10_independent_count_incidence.out
# Clear stale outputs of optional classes.
/tmp/r7_row10_joint_high_overlap 3 3 > /tmp/r7_row10_joint_low_overlap.out
: > /tmp/r7_row10_joint_early_overlap.out
if [[ "${1:-}" == "all" ]]; then
  /tmp/r7_row10_joint_high_overlap 4 4 >> /tmp/r7_row10_joint_low_overlap.out
  /tmp/r7_row10_joint_high_overlap 1 2 > /tmp/r7_row10_joint_early_overlap.out
fi
node check_r7_row10_joint_overlap_guards.js
# Disjoint insertion family: dumbbell only (V10 theta overlaps prior T12 core).
for stem in r7_row10_dumbbell_sector_guard r7_row10_dumbbell_joint_overlap r7_row10_dumbbell_translation_op r7_row10_dumbbell_count_incidence; do
  g++ -O3 -std=c++17 "$stem.cxx" -o "/tmp/$stem"
done
/tmp/r7_row10_dumbbell_sector_guard 1 10 > /tmp/r7_row10_dumbbell_sector_guard.out
/tmp/r7_row10_dumbbell_joint_overlap 5 10 > /tmp/r7_row10_dumbbell_joint_high.out
/tmp/r7_row10_dumbbell_joint_overlap 3 4 > /tmp/r7_row10_dumbbell_joint_middle.out
: > /tmp/r7_row10_dumbbell_joint_low.out
/tmp/r7_row10_dumbbell_translation_op > /tmp/r7_row10_dumbbell_translation_op.json
/tmp/r7_row10_dumbbell_count_incidence 1 10 > /tmp/r7_row10_dumbbell_count_incidence.out
node check_r7_row10_dumbbell_guards.js

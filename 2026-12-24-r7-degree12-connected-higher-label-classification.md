# Exact connected degree12 higher-label exhaustion and six residual mixed triple-basic4 topologies
24 Dec 2026 14:11 UTC. Candidate exact finite classification, author replay PASS. No continuum or numerical mass-gap claim. Root row10 lane complementary.

Use the earlier independently audited closed nonbacktracking cable-walk characterization: admissible invariant spin labels n satisfy even incident sum and max label≤sum others. Pair fundamental strands at vertices without same-edge pair (invariant epsilon contraction vanishes on same symmetrized edge); globally produces seam-NB cyclic walks. For connected support, merge walks at any common vertex by one of two pair switches preserving distinct incident edge pairs; at least one valid because both original pairs have distinct edges. Thus every connected label admits a single seam-NB closed walk of total degree12, conversely such walk gives valid local pairings. For mixed/higher labels at least one repeated edge, retain those walks only. Translate a support vertex to0 so all such translation orbits rooted in enumeration. Exact DFS from vertex0, length12, no immediate inverse including closing seam, torus distance pruning, encode repeated labels into 4-bit nibbles. Translation orbit dedup over every support vertex translated to0, verify all in rooted set; orbit size64/stabilizer with stabilizer=number support vertices / distinct rooted translations. Compute invariant dimension via exact SU2 Clebsch-Gordan integer fusion multiplicity at every vertex; highest n and parity by edge labels. Checker replay: rooted repeated-edge walks1,245,870, rooted distinct mixed labels358,205.

Classification tests in order:
1. All support vertices degree2 ⇒ simple high-label cycle.
2. Exactly ten odd edges and n_max=2 ⇒ row10 (ten fund + one adjoint), separate SO3 lane.
3. n_max≤2; find simple cycle length4 or6 inside support containing every doubled edge, remove once on it, and verify remaining edges distinct, connected degree2 cycle of complementary length8/6 ⇒ exact top union of 4+8 or6+6 simple pairs. This includes previously audited single shared path and extra shared-path topologies. No pure simple pair double count: intercept higher spin simple and row10 first. Mixed pair top k2/3/4 counts match prior pair lists with dedup.
4. n_max2, odd8, even two edges contiguous length2 path with middle outside odd support; odd graph two simple4 components and path endpoint in each ⇒ previously audited path2 adjoint barbell.
5. Enumerate all simple4 cycles inside support; test multiset union of three (allow repeats) equals full label vector including each n. Remaining labels all pass. No unclassified mixed label in exact replay.

Exact translation orbit totals supports/modes:
- high-simple 2800/2800 (240 spin3 simple4,2560 spin2 simple6)
- row10 1,883,520/1,998,720
- pair-top (k≥2 after row10) 367,680/379,200; k2 300,480/312,000, k3 63,360/63,360, k4 3,840/3,840
- adjoint path2 barbell 80,640/80,640
- mixed triple-four residual 32,000/49,280 (506 translation orbits).
Total connected mixed supports2,366,640. Pure fundamental labels, disconnected mixed, larger degrees excluded. Row10 counts reported to SO3; all other known classes previously treated by root/team.

Six exact triple-four residual collapsed topologies (suppress matching degree2 serial holonomy paths; each path u:v:n:L):
T1 0:1:1:3|0:1:2:3|0:1:3:1,3840 unique modes (two branch vertices (1,2,3)).
T2 0:0:1:4|0:0:2:4,5760 supports×2 (fundamental loop and adjoint loop share one junction).
T3 0:1:1:2|0:2:1:3|0:2:2:1|1:2:1:3|1:2:2:1,11520 supports×2 (two (1,1,2) trivalent nodes, mixed valence4 (1,1,2,2)).
T4 0:1:1:3|0:1:1:3|0:1:1:3|0:1:3:1,1920 unique modes (three fund paths label1 and common label3 edge, endpoint (1,1,1,3)).
T5 0:1:1:2|0:2:1:2|0:3:2:1|1:2:1:2|1:3:2:1|2:3:2:1,1280 unique modes (adjoint star to center spin1 trivalent, fund triangle among other vertices).
T6 0:1:1:1|0:2:1:3|0:2:2:1|1:3:1:3|1:3:2:1|2:3:1:1,7680 unique modes (two (1,1,2) pairs connected by two fund paths, each pair parallel adjoint/fund).

Collapsed topology canonical code obtained by all permutations of branch vertex indices, fixed path n,L, sorting unordered endpoint labels. Classification checker check_r7_degree12_connected_higher_label_classification.js author replay PASS. Summary output 2026-12-24-r7-degree12-connected-higher-label-classification-output.json; 506 translation reps (actual weighted label vectors, center charge, multiplicity, topology) saved in r7-d12-triple-four-translation-reps-1.json through -4.json. Independent replay requested. Need actual raw variance/operator/cross for residual classes (next).

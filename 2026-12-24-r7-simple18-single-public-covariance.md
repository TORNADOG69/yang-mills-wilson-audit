# Finite β=1 SU(2): complete fundamental simple degree-18 single-charge covariance

**Scope.** Actual spatial Wilson measure on the periodic 4³ lattice at β=1. Fundamental simple cycles of length18 with exactly one odd center winding direction. This is one finite covariance family and its same-charge lower-degree mixed blocks. It is not a complete finite transfer seed, an infinite-volume theorem, or a continuum mass-gap proof.

## 1. Complete canonical geometry
A simple cycle is a closed direction word of length18 with distinct visited vertices before closure. Normalize axis labels and signs by first occurrence. Require lexicographically minimal normalized word among cyclic starts and reversed traversal; reject any prefix whose available normalized suffix/reversed segment is already strictly smaller, since unseen directions cannot reverse that lex order. At a completed normalized word, the stabilizer counts exact equal cyclic/reverse words, with unused-axis factor for the full signed-permutation group. There are64 translations and48 signed axis permutations; orbit size is3072/(stabilizer·unused-axis factor), checked integer. Center winding parity is the signed displacement modulo8: exactly one coordinate4 and the remaining coordinates0. Prefix pruning uses minimum steps to any allowed residue, a necessary constraint only. Deterministically partitioning possible normalized six-direction prefixes yields104 canonical-possible prefixes (necessary filter, may contain empty prefixes); all were enumerated, no orbit duplication. Leaf comparisons skip only candidates already known strictly larger; original and accelerated checkers agree byte-for-byte on complete lengths12 and14 across each target charge cardinality.

Complete result:5,884,964 canonical representatives, 11,223,887 normalized closure candidates, 18,063,912,960 physical simple cycles across charges1,2,4 (6,021,304,320 each). For each charge maximum singleton independent mask size k has histogram:
k6=18,176; k7=43,250,176; k8=1,258,882,048; k9=2,992,349,696; k10=1,519,602,688; k11=201,415,680; k12=5,772,544; k13=13,312.
Mask independence means no plaquette meets two selected edges; exact graph maximum independent set branching with isolated vertices removed. All three charge sectors are related by cube axis permutations.

## 2. Raw incidence and exact overlap moments
For each charge and mask size k, use typed edge atoms selected/full support (three direction types each), and translation-relative displacement in Z4³. The raw arrays first[t], second[(t·6+u)·64+d] are exact orbit-weighted first and ordered second counts, summed over signed permutations; N is48 times physical count in the group. Relative anchoring/translation yields denominator3072² for mixed pair moments. Raw arrays add linearly across partition prefixes; all raw groups were combined before computing quadratic mixed moments, so cross-prefix pairs are included. The supplied merged raw group data have24 groups and exact integer entries. Independent consistency conditions: sum(first)=N(18+k), sum(second)=N(18+k)²; row marginal=first[t](18+k); diagonal at same relative anchor=first[t]; reverse transpose uses inverse displacement; selected/full same-edge entry equals selected first. Group hist and global count match header.

For a pair of independent masks with supports A,B, p=selected A intersect support B; q=selected B intersect support A; c=distinct co-plaquette contacts of selected masks. Typed incidence convolution gives exact moments of 1,p,q,c,p²,pq,pc,q²,qc,c² for each same-charge pair of k,l groups. Different center charges are orthogonal exactly under the center-invariant Wilson measure. Lower simple degree4,6,8,10,12,14,16 matching charge families regenerate by the same canonical target checker; degree4 is the 48 winding loops (16 each charge), no neutral elementary plaquettes.

## 3. Actual averaged covariance caps and exact guard
Use the independently verified actual unweighted staple moment bounds in the count-specific marginal guard. For m selected independent singleton links, Hölder on any j chosen factors and deterministic remaining factors bounds the squared conditional mean product by R(m); minimize the exact rational options. For variance use V(k)=1+3 times the analogous adjoint product moment bound, from χ_1²=1+χ_2. These are actual unconditional marginal L² estimates, not pointwise exterior estimates.

Private counts a=k−p,b=l−q. Compatible mutually private union keeps at least K=max(a,b,a+b−c,0) by retaining either whole side or deleting one endpoint per cross conflict. For a joint compatible mask conditional covariance is zero, and total covariance equals covariance of conditional means. By Cauchy, squared covariance ≤16 max_{max(0,K−b)≤t≤min(a,K)} R(t)R(K−t). One-sided private caps 4V(l)R(a),4V(k)R(b), and raw variance-product V(k)V(l) also hold; take their minimum g(p,q,c). No assumption of global mixing, vacuum dominance or independent exterior staples.

For each exact finite integer grid, propose a quadratic polynomial majorant of g by float LP, then round coefficients upward at scale10^12, add exact maximal grid violation to constant, verify every grid point with integer arithmetic. Exact moment polynomial evaluation divided by3072² gives bound; weight by r1^(L+18), r1≤1201/5000=.2402. Float proposal never establishes a result; fallback constant max g is valid and exact. Direct mixed numbers below are one-way squared HS cross; add twice only in full off-diagonal Gram.

## 4. Certified numerical table
Units10^-12, total over three single charges / each charge:
- 18×18 self:56,453,276 /18,817,759.
- 4×18:6,652,155 /2,217,385.
- 6×18:16,826,099 /5,608,700.
- 8×18:29,222,043 /9,740,681.
- 10×18:37,869,261 /12,623,087.
- 12×18:45,110,145 /15,036,715.
- 14×18:51,605,235 /17,201,745.
- 16×18:57,468,847 /19,156,283.
All coefficient grids exact. Last16×18 used one float-proposal fallback to exact constant max; other nfail0. Minor total vs3×sector outward rounding is intentional.

## 5. Reproducibility
Run `node check_r7_simple18_single_public_replay.js [directory] [--self-only]` with merged header/group parts, exact moment/certificate/meta files, count-specific guard source and targeted canonical raw generator in directory (or data subdirectory). This verifies raw group integer invariants, recomputes exact split moments from merged groups (lower matching-charge geometry regenerated unless self-only), verifies saved integer polynomial at every grid point, and recomputes final weighted totals without rerunning float LP. Full raw enumeration can independently be regenerated by `node check_r7_simple18_targeted_prefix_raw_leaf_pruned.js 1 PREFIX` on each entry of canonical manifest; add raw first/second groups before products. Prefix manifest generation and necessary canonical filter checkers are included for independent geometry replay. Runtime of full raw enumeration substantial; merged raw data and exact guards support practical replay.

This family is disjoint from neutral, double-charge and triple-charge simple18. No inference about omitted higher-degree/non-simple supports or continuum theory.

**Independent replay.** Separate peer audit passed all24 merged raw group integer/hist invariants and independent BigInt self moment computation (192 buckets, exact agreement), exhaustive saved coefficient grid and self total. Mixed independent replay in progress; all mixed author exact guards passed. This verifies retained high raw arrays and complete metadata, not a fresh enumeration of all18.06 billion physical cycles.

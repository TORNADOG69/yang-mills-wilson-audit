# Triple adjoint joint insertion via exact conditional sphere graph moment recursion

## General identity
For old unrestricted fundamental multigraph H, consider any set I of adjoint edges whose union has node set W. Condition all old perfect matchings at nodes outside W. Removing all inside pairings at W leaves a perfect matching of distinct stubs connected by outside paths, plus fixed closed loops. Group each old path by endpoint nodes i,j∈W; let b_ij count paths with different endpoints. Paths with both endpoints at the same node give a self-loop factor q_i·q_i=1. Restoring the inside sums, with the sphere denominator at each node, is exactly up to external constant the independent S³ integral
  M(b) = ∫ prod_{i<j}(q_i·q_j)^{b_ij} prod_i dq_i.
To see this, write a separate coordinate index for every conditioned path and sum it after contracting at inside vertices. Each path between i,j contributes sum_a q_i^a q_j^a. Sphere moment denominator and pairing sum are exactly the Haar S³ moments; any path returning to i gives norm1. There is no need to enumerate enlarged inside matchings.

Inserted adjoint char on edge i,j equals 4(q_i·q_j)^2−1. Hence exact conditional ratio with all edges I inserted is
  Λ(b,I) = [Σ_{B⊂I} (−1)^{|I|−|B|} 4^{|B|} M(b+2 1_B)] / M(b).
Outside classes b have nonnegative integer entries, row sums ≤ old degrees d_i, d_i−sum_j b_ij even. Every M(b)>0 on these classes (even cross degree, positive Wick pairings). Closed-loop weights and M(b) give positive averaging of conditional ratios in original J(H+adj I)/J_H. Thus taking finite maximum of exact Λ(b,I) proves a rigorous multiple-adjoint inequality for arbitrary unrestricted old multigraph with those degrees, independently of external paths. In particular previous pair checker is a special case. This method completely avoids brute mixed symmetric cable enumeration and works for any bounded number selected nodes.

## Exact moment recursion
For graph b with n nodes, choose any node u, degree d_u even. Let list of incident neighbor labels contain b_uv distinct stubs with label v. For each perfect matching pair the stubs at u. Pair to same neighbor contributes norm1; pair to distinct neighbors v,w increments existing b_vw by one. Remove u and all its incident edges. Then
  M_n(b)=1/[4·6···(d_u+2)] Σ_{local matchings} M_{n−1}(updated b).
Zero if odd degree. Base empty edges or one node M=1. This follows exactly from the S³ coordinate moment formula; each pairing count carries no sign. Implementation groups identical neighbor labels, recursion picks one canonical first remaining stub then for each possible neighbor class multiplies by count of available partner stubs in that class. Thus avoids deletion-by-value bug and enumerates precisely the number of distinguishable pairings. Rational BigInt arithmetic, memoized by n and edge multiplicities.

## Exact triple values
For all 18 types needed by the ten numerically surviving k6 LP exception configurations, checker check_r7_triple_adjoint_outside_wick_classes.js independently enumerates every outside cross-count class, uses exact rational moment sums, and confirms:
- degrees 4,4,4,4 edges [[0,1],[1,2],[2,3]]: 138 classes, Λ=65/28, attaining b=2,1,1,1,1,2
- degrees 4,4,4,6 edges [[0,1],[1,2],[2,3]]: 185 classes, Λ=65/28, attaining b=2,1,1,1,1,2
- degrees 6,4,4,6 edges [[0,1],[1,2],[2,3]]: 270 classes, Λ=5203/2000, attaining b=2,1,3,1,1,2
- degrees 4,4,4 edges [[0,1],[0,2],[1,2]]: 15 classes, Λ=29/10, attaining b=2,2,2
- degrees 4,2,4,4 edges [[0,1],[1,2],[2,3]]: 69 classes, Λ=3/2, attaining b=1,0,1,1,0,3
- degrees 4,4,2,6 edges [[0,1],[1,2],[2,3]]: 87 classes, Λ=3/2, attaining b=1,0,3,1,2,1
- degrees 4,4,2 edges [[0,1],[0,2],[1,2]]: 9 classes, Λ=9/4, attaining b=3,1,1
- degrees 2,4,4,4 edges [[0,1],[0,2],[0,3]]: 69 classes, Λ=65/48, attaining b=0,1,1,2,2,1
- degrees 2,4,6,6 edges [[0,1],[0,2],[0,3]]: 121 classes, Λ=74/45, attaining b=1,0,1,2,1,4
- degrees 2,4,4,6 edges [[0,1],[0,2],[0,3]]: 87 classes, Λ=25/16, attaining b=1,1,0,0,3,3
- degrees 2,6,6,6 edges [[0,1],[0,2],[0,3]]: 178 classes, Λ=772/425, attaining b=0,1,1,3,3,2
- degrees 4,4,4,4 edges [[0,1],[0,2],[0,3]]: 138 classes, Λ=127/56, attaining b=1,1,2,2,1,1
- degrees 4,6,4,6 edges [[0,1],[1,2],[2,3]]: 270 classes, Λ=571/200, attaining b=2,1,1,1,3,2
- degrees 6,4,4 edges [[0,1],[0,2],[1,2]]: 18 classes, Λ=27/8, attaining b=3,3,1
- degrees 4,4,6,6 edges [[0,1],[0,2],[0,3]]: 270 classes, Λ=1073/400, attaining b=1,1,2,2,1,3
- degrees 4,4,4,6 edges [[0,1],[0,2],[0,3]]: 185 classes, Λ=199/80, attaining b=1,1,2,1,2,2
- degrees 6,4,6,6 edges [[0,1],[1,2],[2,3]]: 415 classes, Λ=923/290, attaining b=2,2,2,1,1,3
- degrees 4,6,6,6 edges [[0,1],[0,2],[0,3]]: 415 classes, Λ=2128/725, attaining b=1,1,2,3,2,2
All values exact rational. Inserting any three adjoints with a path/star/triangle motif and one of listed ordered degree types therefore satisfies corresponding joint subset inequality Σ_{B⊂T,B⊃I}R_B≤Λ Σ_{B⊂T,B∩I=∅}R_B after doubling all edges T\I. Node relabeling allowed; preserve motif type.

## Scope
Using only first five of these triple values (path and triangle, no star), simultaneous numerical LP on previous ten k6 exceptions gave local per-occupied-face factors below .999 on 9, one dense figure-eight mask3537407 remained 1.0003964. The remaining star/path λ types above give additional constraints designed to close that case. No final six-corner uniform exact certificate yet; need replay LP duals and all orbit cases. No full support sum/continuum claim.
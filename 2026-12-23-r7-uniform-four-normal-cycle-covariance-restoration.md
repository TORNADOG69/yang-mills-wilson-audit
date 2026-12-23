# Uniform four-normal conditional cycle covariance (sharper .260 group gain)

Same exact conditional K2,2 normal-link law at uniform endpoint as preceding Bochner note. Four variables U_i∈S³ with edge couplings W(ReTr(U_i A_ij U_j^-1)/2), normalized central Wilson W. Simultaneous left Haar invariant. Define real 4×4 orthogonal transport O_ij from right multiplication of edge unit quaternion in relative matrix, O_ji=O_ij^T. The block adjacency A on 4 vertices with blocks O_ij (zero otherwise) is symmetric op norm≤2. Along paths transport is ordered composition, consistent with central convolution (which commutes left/right translations).

For two vertices cyclic distance d=1 or2, integrate other cycle vertices: normalized relative pair density is W_d(gQ1) W_(4−d)(gQ2)/Z for appropriate twists Q, W_j central convolution power. Z differs from1 by ≤δ4<.021 as before, uniformly twists. Under common left Haar averaging of one endpoint, covariance block times4 equals expectation of relative orthogonal transport matrix, and under a single twisted W_j its expectation is r^j O_path by Schur/fundamental mean. To bound remainder when product of two path kernels, decompose each into trivial1, odd center part (n even), and even nontrivial part (n odd≥3). Relative matrix entries odd under g→−g, so even products vanish. Thus leading one-path terms are exactly r^d O_pathA+r^(4−d) O_pathB; cross remainder comprises odd×even-nontrivial of two kernels. Its operator norm ≤product L² norms summed, since relative transport orthogonal op norm1, independent Haar CS.

Use r<.267, τ=14/75, r_n≤r τ^(n−2). For full tail n≥n0 under convolution power m,
 ||tail||_2 ≤ (r τ^(n0−2))^m [Σ_{j≥0}(n0+j)² τ^(2mj)]^{1/2}.
This bounds odd part using n0=2, even nontrivial using n0=3 (overcount other parity safe). Exact checker gives edge d1 remainder unnormalized <.0061 (odd1 even3 + even1 odd3), opposite d2 <.0022 (twice odd2 even2). Divide by Z≥.979.

Off-diagonal leading polynomial on the cycle:
 A: direct one-step transports;
 A²−2I: two nonbacktracking paths to opposite vertices (diagonal two backtracks removed);
 A³−3A: unique three-step nonbacktracking path to adjacent vertex (three backtracking paths contribute direct transport).
Therefore entire block covariance C (scaled by4) equals
 C = I + Z^-1 [r A+r²(A²−2I)+r³(A³−3A)] + E,
where diagonal exact I (Haar marginals) and op norm error ≤(2*.0061+.0022)/.979 by block row sum (covariance symmetric). Spectral polynomial f(λ)=rλ+r²(λ²−2)+r³(λ³−3λ) increasing on real line: derivative quadratic with positive leading and discriminant 4r⁴(9r²−2)<0. On [-2,2] min at−2, f≥−2r+2r²−2r³≥−.4295 at r≤.267. Hence λ_min(C)≥1−(.4295+.0144)/.979>.5465. For sum B=Σ orthogonal R_i U_i in group, each scalar coordinate coefficient vector has Σ_i |c_i|²=4, covariance C/4. Summing 4 output coords gives E|B|²≥4 λ_min(C)>2.186. Since log z0(β b)/b²>.119 on b≤4, group log restoration >.119*2.186>.260. Uniform over original frozen fields; average law as previous proof.

All row comparisons rational checker check_r7_uniform_four_normal_cycle_covariance_constants.js. This replaces uniform group .253 by .260, but does not itself close full ternary entropy.
# Simultaneous thick SU(2) gauge gluing and global link-energy density on the marked cuts

20 December 2026. Actual lattice gauge geometry; follow-up to the coarse-gauge notes and #265. This is an existence estimate for gauge frames and a marked spatial-cut tail consequence, not a Haar-preserving deformation or mass gap.

## 1. Deterministic bounded-overlap gluing

Consider any finite d-dimensional rectangular lattice or torus, with a regular bounded-overlap atlas of boxes of linear size comparable to m≥4. On a torus require periods sufficiently larger than m so each box is an embedded contractible patch. Let g_i(x) be local SU(2) gauges, and choose any constant left rotations k_i to align them if desired; write u_i=k_i g_i. Use a partition of unity φ_i≥0, Σ_iφ_i=1, |φ_i(x)−φ_i(y)|≤C/m on nearest-neighbor bonds. Choose supports inside boxes with one-bond inset, so all frames with positive weight at either endpoint of any bond exist at BOTH endpoints. A stride-comparable-to-m grid with overlapping inset bump/hat functions normalized by their sum gives these conditions, with uniformly bounded active union per bond. No simultaneous pointwise closeness is imposed.

Identify SU(2) with unit quaternions in R⁴. For each atlas index pick an independent auxiliary quaternion a_i uniform on the Euclidean ball of radius 1/2. Define

F_x=Σ_i φ_i(x)u_i(x),    A_x=Σ_i φ_i(x)a_i u_i(x),    g(x)=P_(A_x)(F_x),

where P_A(F) is the intersection of S³ with the ray starting at A through F, for |A|≤1/2, |F|≤1, F≠A. P fixes all sphere points. Almost every auxiliary choice defines g at all finitely many vertices. Right multiplication by any unit quaternion commutes with projection provided both A and F are right multiplied; this is the covariance used to compare gauges across a bond. The auxiliary random choice proves deterministic existence of a frame, not a transformation of Wilson measure.

We prove the following precise gluing inequality. Use chordal metric (uniformly comparable to group-angle metric). On a bond e=(x,y), with original U_e, let I_e be all indices active at either endpoint and define

E_e²=Σ_{i∈I_e}|u_i(x)U_e−u_i(y)|²,   H_e²=Σ_{i,j∈I_e}|u_i(y)−u_j(y)|².

Then E_aux |g(x)U_e−g(y)|² ≤ C(E_e²+m^−2 H_e²). Summing and choosing a deterministic auxiliary sample proves

**Σ_edges |g(x)U_e−g(y)|² ≤ C Σ_i E_i + C m^−2 Σ_overlaps Σ_x |u_i(x)−u_j(x)|².**       (1)

Here E_i is the local squared link energy of g_i, and all overlap terms are charged only boundedly many times.

## 2. Proof of (1), including intersecting ramps

Put r=|F−A| and n=(F−A)/r. The ray intersection is P=F+τ n with τ≥0. Since |A|≤1/2, the exit normal satisfies P·n≥sqrt(3)/2. Implicit differentiation of |P|=1, or explicit solution of the ray quadratic, yields

|D_F P|≤C/r,   |D_A P|≤C(1−|F|²)/r.          (2)

Indeed changing A with F fixed affects only n, costing τ/r; τ≤C(1−|F|²) since the exit transversality is bounded away from zero and the ray starts inside the radius-half ball. These estimates hold throughout the closed unit ball away from F=A. Crucially the center derivative vanishes when F lies on the sphere, where projection fixes F.

If some local transported bond error in I_e exceeds a fixed c0>0, the trivial output distance≤2 pays its squared error. Otherwise interpolate linearly between (F_x U_e,A_x U_e) and (F_y,A_y), denoting the interpolates F_s,A_s, s∈[0,1]. They stay in their required balls. By bounded overlap at each s there is an index with combined weight (1−s)φ_i(x)+sφ_i(y)≥c. In A_s the coefficient of the independent random a_i is right multiplication by the quaternion

(1−s)φ_i(x)u_i(x)U_e+sφ_i(y)u_i(y).

Its norm is ≥c' because the two transported unit frames differ by at most c0. Conditional on all other a_j, the law of A_s is uniform in a 4-ball of radius≥c'', so E_aux|F_s−A_s|^−2≤C uniformly. The singularity is integrable in dimension four. One can also exclude singular segments almost surely: F_s−A_s is affine with bounded slope, and an ε-net plus the uniform four-dimensional small ball bound costs O(ε³) for encountering a zero. Thus the fundamental theorem of calculus on the segment is legitimate almost surely.

To estimate derivatives subtract a common endpoint frame in the partition-weight difference term (the weights sum to one). This gives |F_s'|≤C(E_e+H_e/m), and |A_s'|≤C(E_e+1/m) by |a_i|≤1/2. Convex-combination variance of the endpoint unit frames, transported to the same vertex, gives 1−|F_s|²≤C(E_e²+H_e²). Since both are uniformly bounded from bounded overlap, (2) gives |dP_(A_s)(F_s)/ds|≤C(E_e+H_e/m)/|F_s−A_s|. Apply Cauchy–Schwarz in s and the uniform inverse-square estimate to get the bond inequality. Finite summation proves (1), with no disjoint-ramp or junction assumption.

## 3. Local comb gauges and the coarse loop term

There is a simple deterministic local bound on a box of size m: some tree-comb gauge has E_i≤C m² Σ_(p in box) d_p. For clarity, choose a uniformly random root vertex r and transport each x from r along coordinate order. On a bond of direction j, compare the two comb paths by commuting that bond past each later coordinate segment. Its tree-gauge link is a product of conjugated elementary plaquette holonomies in at most C m elementary swaps. Bi-invariant triangle and Cauchy–Schwarz give squared link angle ≤C m Σ_{swapped faces} d_p. For a fixed face of orientation j,k with k>j, the random-root expected number of such paths using it is O(m): x_k has O(m) choices, all coordinates beyond k can vary with x but their root coordinates must equal the face coordinates (probability inverse of that count); earlier coordinates and the j coordinate are fixed by the face. Remaining root coordinates only affect whether a swap occurs. Summing over faces and choosing a root gives the bound. This requires local contractibility and no winding cycles inside the box.

On any rectangular overlap with side lengths comparable to m, write h=g_i g_j^−1. The transported edge relation implies |h(x)−h(y)|≤angle(U_e^{g_i})+angle(U_e^{g_j}). Grid Poincare and selection of a constant c_ij from the values of h give Σ_overlap |h−c_ij|²≤C m²(E_i+E_j) (give reversed orientation inverse constant). Thus the synchronized overlap term in (1) obeys

Σ_overlap |k_i g_i−k_j g_j|² ≤ C m²(E_i+E_j)+C m^d |k_i c_ij k_j^−1−I|².

Choose k_i along a coarse spanning tree to make its edge residuals zero. On other edges the remaining residuals are the coarse loop products Ω_ij up to conjugation. Bounded overlap in (1) yields a global bound C Σ_i E_i+C m^(d−2) Σ_non-tree |Ω_ij−I|². This explicitly exhibits the remaining winding/coarse curvature cost. No actual Wilson estimate of these loop products is claimed. Pure flat toron configuration has all local box energies zero yet nontrivial winding; its global energy cannot generally be zero.

## 4. Crude global small-density gauge on actual marked cuts

Even WITHOUT loop synchronization or a rectangular pair-overlap Poincare estimate, the term H_e² is bounded by a constant because the frames are unit quaternions and overlaps bounded. Thus on every embedded regular cover of a d-dimensional periodic lattice with N vertices, (1) plus comb energies gives

min_g Σ_edges angle(U_e^g,I)² ≤ C[m² Σ_spatial_faces d_p + N/m²].       (3)

No assumption of every cell being good, nor of pointwise caps. The minimum exists by compactness. This is an existence bound, not a gauge-fixing Jacobian estimate or a law comparison. For the two original spatial cuts of #265 take d=3, physical dimensions fixed, m of order β^(1/4) as long as the atlas fits those lattice dimensions. On the event that total cut deficits satisfy βΣd≤vM (M the face-slot count on both cuts, v>3/2 fixed), (3) on each cut produces a single gauge with averaged squared-link angles ≤C_v β^−1/2. By #265 (3), the full squared marked forecast weight outside this event divided by the fixed-period separated anchor D0 is at most (R_k/D0) exp[−M(v−3/2−(3/2)log(2v/3))], under the stated same-ring registered Schatten anchor. The bound is actual joint on BOTH spatial cuts. It does not pay temporal faces or change the mesh/period order.

An alternative cellwise consequence: on the 3D spatial cuts call a box bad if its face average βd exceeds fixed v>3/2. From k prescribed bad cells a bounded-overlap coloring selects at least k/C face-disjoint cells, whose union has large deterministic deficit sum; #265 bounds their joint marked probability by C_P exp(−c m³ k). Counting bounded-degree connected animals and roots gives largest bad-cluster size O(log(N/m³)/m³) plus constants with suitable high marked probability. In the regime β comparable to log(1/a), m=β^γ with 1/3<γ<1/2 even a union bound over all boxes yields no bad box in the fixed-period cutoff limit (with the registered anchor). We do not require such a choice for the optimized global estimate (3). This concerns only spatial-cut geometry, not pinned spacetime interior boxes.

## 5. Why this is not the physical gap

The averaged gauge-link angle estimate β^−1/2 is much coarser than the natural per-link variance scale β^−1, and rescaling by powers of a can still diverge. It allows nontrivial smooth holonomy and accumulated curvature. The gauge may depend on the entire field and auxiliary parameters; it is neither a Haar-preserving transport map nor an assumption that physical seam gluing is cheap. No actual source-specific lower overlap or signed response follows. The non-tree synchronized bound precisely identifies the additional coarse information, and #265 controls rough deficit tails but does not control those coarse loop products or their registered shear weighting. Uniform late-time contraction remains open.

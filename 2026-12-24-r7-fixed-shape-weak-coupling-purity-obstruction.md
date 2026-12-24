# Actual SU(2) Wilson fixed-shape weak-coupling purity obstruction
Dec 24, 2026. **PROVED finite-lattice asymptotic, constants dependent on fixed shape.** This is an actual Wilson-action obstruction to trying to achieve B1 by taking arbitrarily small terminal coupling while leaving a fixed coarse torus shape. It does not refute a trajectory on which the number of coarse cells grows, a fixed-physical-box continuum comparison, or the mass gap conjecture. Independent audit requested.

## Theorem
Let T be a fixed 4-dimensional rectangular periodic lattice, each integer side ≥2, V=number of sites, one positively oriented link in each coordinate direction per site, normalized Haar SU(2) per link. Write Wilson action A(U)=Σ_p (1−(1/2)ReTr U_p), one plaquette per coordinate plane per site, and Z_T(g)=∫exp(−g^(−2)A(U))dU, g>0 (Bałaban printed g, Wilson β=g^(−2)). There are positive constants c_T,C_T and g_T>0, dependent on T, such that for 0<g<g_T,
c_T g^(9V−3) log(1/g) ≤ Z_T(g) ≤ C_T g^(9V−3) log(1/g).
Consequently, for fixed transverse torus with a side of length n doubled to 2n,
d_i(n;g)=2log Z_{T_n}(g)−log Z_{T_{2n}}(g)=3 log(1/g)+log log(1/g)+O_shape(1)→+∞.
Equivalently d=(3/2)log β+log log β+O_shape(1) as β→∞. This holds for untwisted periodic tori; no twisted-sector claim.

## 1. Gauge tree and exact global residual coordinates
Use the ordinary maximal-tree gauge: choose spanning tree containing no wrapping links (the nonwrap rectangular graph is connected). Gauge fixing each tree link to identity preserves the gauge-invariant integral exactly with normalized Haar; prove via integrating the root-fixed site gauge variables by successive leaf Haar transformations. Remaining E−(V−1)=3V+1 independent links are rooted loop holonomies, and tree-fixed coordinates are Haar product. Choose one wrap link of each of the four axes; denote its positive rooted loop holonomy H_i. Because the tree is nonwrap, this loop represents one copy of the corresponding fundamental generator of π1 of the torus.

For each other non-tree link e introduce independent residual W_e: for nonwrapping e set W_e=U_e; for wrapping e of axis i set W_e=U_e H_i^(−1). There are (3V+1)−4=3V−3 residuals. This is a triangular bijection in group coordinates (fixed H_i, multiply each remaining link by a fixed right factor), so conditional and joint Haar measures stay product. The tree links are identity and have no residual. The template field at all W_e=1 is identity on nonwrap links and H_i on every axis-i wrap link.

Define
R(U)=Σ_e ||W_e−I||_HS² + Σ_{i<j}||H_i H_j H_i^(−1) H_j^(−1)−I||_HS².
There exist finite positive constants b_T,B_T with b_T R≤A≤B_T R for every U in this gauge, not just a small-field neighborhood.

Lower: each rooted loop W_e is nullhomotopic in the torus 2-skeleton, because its nonwrap loop has zero winding, or its wrapping loop has the same winding as H_i. Each commutator of fundamental H_i,H_j is nullhomotopic since π1(T^4)=Z^4. Thus each of these finitely many fixed loop words, viewed in the lattice graph modulo oriented plaquette 2-cell relations, is a finite product of conjugates of plaquette boundary words and inverses (van Kampen theorem, or a discrete elementary path deformation). At any gauge field, the norm of the product minus identity is at most the sum of the norms of these plaquette holonomies minus identity by unitary telescoping; conjugation/inversion preserves this norm. Squaring and summing over the finitely many loop words yields R≤C_T Σ_p ||U_p−I||²=4 C_T A. Repeated plaquettes count with finite multiplicities depending only on T.

Upper: each actual link differs from its template by norm ||W_e−I|| (chosen H_i and tree links agree exactly). Unit norm telescoping on the four factors of any plaquette controls actual U_p minus template U_p by sum of four residual norms. Template plaquettes are identity unless both coordinate wraps are crossed, in which case they are H_i H_j H_i^(−1) H_j^(−1) or orientation/conjugation variants; the norm difference from identity is included in R. Square and sum over finitely many plaquettes to obtain A≤B_T R. This includes side 2, where parallel graph edges are distinct positively oriented geometric links. The plaquette 2-skeleton still presents the torus fundamental group.

By the two-sided action comparison and independent Haar coordinates, it suffices to estimate the factorized model with c R in place of A, where c>0 fixed. Each residual Haar integral ∫exp(−c||W−I||²/g²)dW is bounded between positive constant multiples of g³ as g→0 (smooth local chart at identity, compact outside a neighborhood). Product over 3V−3 residuals gives g^(9V−9).

## 2. Exact order of the commuting-holonomy factor
Use unit quaternion H_i=(u_{i,0},u_i), u_i∈R³, |u_i|≤1. Since multiplication by a unitary preserves the Hilbert–Schmidt norm,
||[H_i,H_j]−I||_HS²=||H_i H_j−H_j H_i||_HS²=8 |u_i×u_j|².
The pushforward Haar measure for u_i on the unit ball has density C(1−|u_i|²)^(−1/2) under Lebesgue measure (sum of the two signs of the scalar coordinate). Its projection onto any 2-dimensional plane is uniform probability on the unit disk: integrate the remaining coordinate against (1−r²−z²)^(−1/2) over |z|<sqrt(1−r²), integral π independent of the projected radius.

Set I_c(g)=∫ ∏_{i=1}^4 dμ(u_i) exp(−c g^(−2) Σ_{i<j}|u_i×u_j|²). Claim I_c(g) bounded between constants times g^6 log(1/g).
Upper: sum over four choices of which vector has maximal radius R, condition on it and its direction, take axis parallel to this vector. Ignore nonnegative cross-products among the three other vectors. Each contributes ∫_{|u|≤R}dμ(u) exp(−c R² |u_perp|²/g²). For R≤1/2 the density is bounded, axial interval length ≤2R, and transverse disk Gaussian integral ≤C min(R²,g²/R²), so the contribution is ≤C min(R³,g²/R). For R≥1/2, drop |u|≤R, use the uniform 2D marginal and bound ≤C g²/R²≤C' g². The selected vector's radial law is CR²(1−R²)^(−1/2)dR. Integrating the product of the three bounds:
0≤R≤sqrt(g): ∫ C R² R^9 dR = O(g^6);
sqrt(g)≤R≤1/2: ∫ C R² (g²/R)^3 dR = O(g^6 log(1/g));
R≥1/2: O(g^6) times finite radial mass. This proves upper for sufficiently small g (say g<1/16).
Lower: pick u1 with radius R∈[2sqrt(g),1/4], and direction arbitrary. For u2,u3,u4 restrict their components parallel to u1 in [−R/4,R/4] and perpendicular to disk radius g/(4R). All lie in ball radius ≤R; Haar density bounded below by positive constant. Every pairwise cross-product has norm ≤C g: e.g. between two other vectors ≤2(R/4)(g/(4R))+(g/(4R))²≤C g since R²≥4g. Thus Boltzmann exponent on this domain ≥−C_c. Conditional volume per other vector ≥c R(g/R)²=c g²/R. The radial density of u1 ≥c R². Integrate: I_c(g)≥c' g^6 ∫_{2sqrt(g)}^{1/4} dR/R ≥c''g^6 log(1/g) for sufficiently small g. No singular chart issue at R→0 or R→1.
Combining with residual factors yields Z_T(g) ≍_T g^(9V−9) × g^6 log(1/g)=g^(9V−3)log(1/g). All constants may depend strongly on shape. For normalized character Wilson weight w=e^{β cos}/c0(β) or e^{−β(1−cos)} divided by its constant, the volume-specific normalization cancels in d_i because plaquette number proportional to V, so result unchanged.

## 3. Implication and limitation
The multiplicative vacuum factor from the extensive exponent 9V cancels in same-row purity, but the common four-holonomy factor does NOT: the remaining logarithmic divergence of the actual normalized purity defect is caused by commuting flat moduli, including their singular central corner. This provides a concrete nonuniformity check for any proposed Bałaban fixed-terminal-shape approximation at arbitrarily small terminal g. Making all corrections small at fixed coarse volume does not make a small B1 defect; even pure Wilson reference has divergent d. A continuum physical seed could still arise at fixed nonzero terminal coupling and much larger coarse dimensions, or a different effective action with a genuine zero-mode mechanism, but this theorem does not control shape dependence. It is not the earlier artificial hidden-neutral-chain example, not a fixed physical n(a) theorem, and not a proof against the mass gap. No new external writes.

**Independent review:** Independent analytic audit PASS: tree residual comparison and SU2 quaternion integral produce g^(9V−3)log1/g, fixed shape only.


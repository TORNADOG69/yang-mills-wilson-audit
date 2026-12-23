# Direct SU(2) adjoint corner surgery: adjacent raw edges now allowed

## Result
On an even, nondegenerate four-dimensional cubic lattice, for a fixed normalized Wilson character expansion term with F fundamental (dimension 2) faces, A adjoint (dimension 3) faces and all other faces trivial, assume at most TWO adjoint faces meet each raw vertex. They may share raw links. Then uniformly beta_p≤2.5,
  |term| ≤ .996^F .879^A.
For vertex-disjoint adjoint faces, sharpen .879 to .217. No support or label sum, connected source covariance, cutoff continuation or continuum claim.

We use the exact direct Frobenius vertex norm from the preceding note: J(H)=∫∏corner chi_n(g_i g_j^-1)∏dg_i ≥0; graph Finner of local invariant tensor labels gives |term|≤∏face(n r_n)∏v sqrt(J_v). For an all-fundamental even corner graph H, J_H=2^{-c}Q_H, c=|E(H)|, Q_H=Z4(H)(2/3)^n4(1/3)^n6, and root's enumeration gives Q_H²≤(98/25)^c. Link center parity demands all fundamental incidences even; adjoint corners therefore occupy absent edges of the even H. At a spoke with one adjoint cable and no fundamentals, the original spin tensor has no singlet, hence J=0. At most two adjoint corners at a vertex leaves only the three cases examined below.

## 1. Exact one-adjoint surgery via direct character difference
Take new adjoint corner e=uv, old fundamental degrees 2m,2n at its endpoints, initially 0≤m,n≤2. Let D_e be insertion of two additional parallel fundamental edges, possibly parallel to an already present edge. Since chi_3=chi_2²−1, J(H+adj_e)=J(H+D_e)-J_H. Evaluate pure fundamental multigraph moments with S³ denominators ∏_i 2^{d_i/2}(d_i/2+1)!, weighted pairing circuits 4^L. For each existing matching, insert the two new strands at u,v by local pair surgery. They pair at both ends (one choice, extra circuit factor4), at exactly one end (2m+2n choices, factor1), or at neither end (4mn choices, chosen old pair at each end). In the last case their reconnection merges two distinct circuits, factor1/4, or if the old chosen pairs lie in the same circuit, averages split/no split, factor(4+1)/2=5/2. Let p be the probability of the latter event under old matchings weighted by 4^L, choosing one old pair at each endpoint uniformly. The sphere denominators and character factors give
  J(H+D_e)/J_H = [4+2m+2n+mn+9mn p]/[(m+2)(n+2)] = 1+9mn p/[(m+2)(n+2)].
Hence
  J(H+adj_e)/J_H = 9mn p/[(m+2)(n+2)].
This formula remains valid when m or n vanishes: J(H+D_e)=J_H, adjoint insertion vanishes (p term interpreted as zero). Also valid with any old even fundamental *multigraph*, including already doubled edges. No cable projection or forbidden-pair condition, because D_e is unrestricted pure fundamental; exact subtraction implements the traceless adjoint character.

## 2. Uniform weighted same-circuit estimate
Hold all old vertex pairings except those at u fixed, including the selected old pair at v. Cutting every pairing connection at u leaves a fixed matching of the 2m stubs via background paths (plus closed circuits). The marked pair at v either belongs to an unaffected closed circuit (p=0) or lies on one of these paths. With any u matching the background paths and u pairs assemble into cycles. A cycle of l distinct background paths has 2^(l−1)(l−1)! matching arrangements; with loop weight4 this induces the Ewens cycle partition law parameter2. Equivalently for m=1,2,3 (all that is needed here), enumerate directly:
- m1 marked cycle size1;
- m2: split weight16, merged two possibilities weight4 each, average marked size4/3;
- m3: three singleton total weight64, one pair+singleton total weight96 (mark's average size5/3), triple total weight32, mean marked size5/3.
A uniform selected u pair belongs to the marked circuit with probability its size divided by m. Thus for m=1,2,3, p≤(m+2)/(3m). Applying either endpoint bound yields exact simple envelope
  J(H+adj_e)/J_H ≤ L(m,n):=3 min(m,n)/(2+min(m,n)).
This remains valid for arbitrary unrestricted pure-fundamental multigraph, including an earlier D_f insertion raising one endpoint m to3; conditioning was on ordinary unrestricted pairings. No assertion for the constrained symmetric cable pair law.

## 3. Two adjoint corners, even when sharing a spoke
For two distinct edges e,f,
  J(H+adj_e+adj_f) = J(H+D_e+D_f)−J(H+D_e)−J(H+D_f)+J_H.
All single adjoint integrals nonnegative (Frobenius norm), or by the positive surgery identity. Therefore J(H+D_f)≥J_H, and
  J(H+adj_e+adj_f)/J_H ≤ (1+L_e)L'_f,
where L_e=L(m_e,n_e), L'_f evaluated after D_e (increase each endpoint half-degree by one). Take the minimum over two orders. If e,f have disjoint endpoints, L'_f=L_f. If adjacent, shared half-degree increases by one, other endpoint unchanged. Under two distinct absent-edge insertions, all initial half-degrees involved ≤2; hence both L≤1.5. The coarse ratio is ≤3.75. This is enough with exact pure-graph slack despite adjacency.

If shared spoke u starts with degree zero, only two adjoints meet there and directly Schur orthogonality gives ∫chi_3(g_u g_v^-1)chi_3(g_u g_w^-1)dg_u = chi_3(g_v g_w^-1)/3. Thus ratio ≤L(m_v,m_w)/3, even if effective edge vw overlays a fundamental edge. If one adjoint-only leaf has zero old degree the whole integral vanishes.

For completeness a separate exact disjoint-endpoint signed reconnection check: if both e and f double insertions choose old pairs on all four endpoints, cut the four selected old connections, leaving eight ports 0,...,7 and a background perfect matching R of these. In each group of four ports let O original two connections and T the mean of two crossed matchings. Subtraction of the single-edge identity leaves (T_e−1/4)(T_f−1/4) acting on the 4^circuit count. Enumerating all 105 R gives relative values 0 (45 cases), 9/16 (24 cases), 81/16 (36 cases). This independently bounds the joint ratio by product 9m_e n_e/den_e * 9m_f n_f/den_f. The simpler sequential p refinement above gives stronger numerical slack here and also handles shared spokes.

## 4. Exact table comparisons on all old fundamental graph orbits
Use scale's already independently verified CSV 2026-12-23-r7-even-vertex-graph-orbit-exact-data.csv (560 records, mask,c,Z4,n4,n6, lexicographic edge masks of K_{2,2,2,2}). For each record consider every absent edge and every unordered pair of distinct absent edges, skipping zero cases. Let M be the rational ratio upper bound from §2 or §3. Verify
 B := Q_H² M²/(98/25)^c
 < .382 (one edge; 5668 comparisons), <1.4 (two edges disjoint;16233), <2.4 (two edges shared endpoint with old degree positive;12326), <.03 (shared endpoint old degree zero;2194).
All can be checked by exact integer cross multiplication. Numerical diagnostic maxima .3818064691 (mask7733247,c21), 1.3958803450 (mask7863679,c20), 2.3862904319 (mask7733247,c21), .02951340192 (mask4101,c3), respectively. No approximate floating-point result is used for the bounds.

Checker companion below replays exact comparisons using CSV as string. These comparisons rely on the prior exact checked fundamental table; no new independent calculation of Z4 is claimed.

Since sqrt(J_v)=2^{-c_v/2} Q_H^{1/2}(J_v/J_H)^{1/2}≤2^{-c_v/2}(98/25)^{c_v/4} B_v^{1/4}, and sum c_v=4F, number of adjoint corner incidences=4A, obtain
  |term|≤[(.508/2)(98/25)]^F (3*.189)^A ∏_v B_v^{1/4}.
For vertices with k=1 or2 adjoint corners use B_v≤(sqrt(2.4))^k (single edge much stronger). Therefore per face adjoint factor .567 sqrt(2.4)<.879 (squaring exact); fundamental .99568<.996. If adjoints are vertex-disjoint, use B_v<.382 directly, giving .567*.382=.216594<.217. This extends previous edge-disjoint cable theorem into genuine shared-link corner configurations (at most two per raw vertex), at weaker numerical factor. It does not prove any all-label or support entropy summability.

## Checker
See companion check_r7_direct_adjoint_two_corner.js in notes. The exact row counts and every bound can be rerun from the orbit CSV independently. Next: three or more adjacent adjoint corners permit interactions among all cable constraints; simple repeat subtraction requires additional mixed positivity and controlled ratios. No continuum claim.
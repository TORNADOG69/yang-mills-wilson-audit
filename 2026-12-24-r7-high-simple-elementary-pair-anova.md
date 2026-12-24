# Conditional independent-mask ANOVA: elementary pair Q44 versus high simple loops

Status: new exact mathematical inequality and arithmetic by author; independent audit requested. All actual Wilson at beta=1 on 4^3 spatial torus. Optional staple-moment sharpened numbers are CONDITIONAL on separate SO3 22nd-moment result. No finite seed or continuum proof.

## 1. Conditional ANOVA and the high loop
Fix a simple high loop H and a feasible independent singleton mask S of k edges, no plaquette contains two. Conditional on outside S, its links are independent shifted central SU(2) vMF with parameter κ≤4. Let P_J be tensor ANOVA component indexed J⊂S (conditional means on S\J, conditional mean-zero projection on J). These are mutually orthogonal global L² projections, by fiberwise orthogonality. For χ_H centered, j=0 includes subtraction of its global mean, hence can only decrease squared norm. Each selected edge in fundamental trace occurs once. Expand each link as quaternion mean M_i plus fluctuation, selecting fluctuation exactly at J; the ANOVA term is precisely this multilinear expansion. Write a_i=||M_i||_op²=r1(κ_i)²≤ρ², ρ=.658048. Since X_i=U_i−M_i satisfies E X_i*X_i=E X_i X_i*=(1−a_i)I, conditional integration of successive squared Hilbert–Schmidt matrix factors gives
||P_J χ_H||²≤4 E[∏_{i∉J}a_i ∏_{i∈J}(1−a_i)].
Indeed |Tr M|²≤2||M||HS², trace dimension2 multiplies scalar product by2, and all unselected matrices are unitary. Thus sum over |J|=j ≤4 E F_j(a). On cube [0,ρ²]^k the multi-affine polynomial F_j attains its maximum at a_i∈{0,ρ²}; for z zero entries (z≤j), F_j=binom(k−z,j−z) ρ^{2(k−j)}(1−ρ²)^{j−z}. This is exactly what checker uses, including k=3.

## 2. Low frame decomposition and coefficients
Let P denote all192 elementary plaquette chars g_A=χ_A−c0, c0=2r1(1)≤.4804. Their raw unweighted linear Gram operator ≤1.517+192·.004808²<1.522 (audited actual centered P operator plus mean-vector norm). Low Q44 consists of every unordered distinct elementary pair, feature q_AB=r1^4 centered(g_A g_B); no winding pairs in this statement. Its sample-frame operator ≤sqrt(E_Q)≤.00258 using audited E_Q≤.00000665. This is raw centered scalar residual before any theta recoupling/linear incidence, not the entire degree8 pair frame. The orthogonal projection P_J cannot increase its operator. Because S independent, each P face meets at most one of its selected edges. Therefore each q row has projections only |J|≤2.

For conditional vMF at κ, directional quaternion covariance operator≤1/4. The transverse eigenvalue r1(κ)/κ≤1/4 from Bessel series ratio I2/I1=(κ/2) weighted mean of 1/(m+2). Longitudinal eigenvalue r' obeys r'=1−3r/κ−r²; starts r'=1/4−κ²/32+O(κ⁴). At any positive κ with r'=1/4, r''=−(3/κ+2r)/4+3r/κ²≤−r/2<0, preventing upward crossing. Thus Var of any fundamental trace linear in one selected link ≤1.

For fixed singleton J={e}, distinct-constituent row (one plaquette A meets e and B does not) projects to (χ_A−E_eχ_A)·E_{S\e} g_B. Conditional factorization gives for fixed A, any coefficient vector t_B, squared norm ≤E[(Σ_B t_B g_B)²]≤1.522||t||², since Var_eχ_A≤1 and conditional mean is contraction. At most4 A touch e. Thus projected frame operator for these rows at most4·1.522·r1^8. For each q row there are at most2 distinct singleton contributions in summing cross with H. Cauchy rowwise costs factor2. Rows where both P faces meet same e instead have exactly one singleton contribution; at most choose(4,2)=6 of these rows for e. Their projected norm² ≤4.621 r1^8 by §3. Disjoint row classes at this order add exactly after sum over e. Hence order1 squared cross vector norm ≤η1Σ_{|J|=1}||P_J χ_H||², η1=(8·1.522+6·4.621)r1^8.
For |J|=2 each row contributes to at most one pair {e,f}, must have one plaquette touching e and other f. Their projections factor into independent conditional centered chars, each conditional variance≤1. At most16 pairs (4 per edge) implies trace/op ≤16 r1^8 for group. Thus order2 coefficient η2=16r1^8. Order0 coefficient η0=.00258 (whole Q sample op, projection contraction). Sum cross vectors over orders by triangle, then square; each high weighted feature r1^(L/2) gives
C(Q44,H) ≤ r1^L [Σ_{j=0}² sqrt(η_j·4 E F_j)]².
Sum over high loop representatives/hist k. Count one-way HS² only; do not count twice unless adding off-diagonal Gram. By center charge only neutral high loops contribute. For leading P4 alone, |J|≤1 so direct combined projection yields C(P4,H)≤r1^(L+4)·1.522·4 E(F0+F1) (the centered raw P4 Gram≤1.522 and projection to full order≤1 is norm contraction). These may or may not improve existing direct P4 entries; take min.

## 3. Uniform same-edge pair norm
Conditional q∈S³ vMF, axis x=q0, transverse y∈R³. Define z=(2q,1), g_A=u_tilde·z with ||u_tilde||²=1+c0². Product coefficient symmetric tensor sym(u_tilde⊗v_tilde) has Frobenius norm ≤1+c0². The centered tensor feature zz^T covariance decomposes under transverse SO3 into scalar, vector, traceless symmetric sectors. Put m_j=E x^j. m1=r1, m2=(1+3r2)/4, m3=(r1+r3)/2, m4=(12m2+5r4−1)/16 from SU2 character polynomials. Constant scalar direction vanishes. Remaining scalar block (orthonormal tensor basis) is
[64/3(m4−m2²),16 sqrt(2/3)(m3−m1m2); same,8(m2−m1²)].
Vector block repeated three times is [32/3(m2−m4),16/3(m1−m3); same,8/3(1−m2)]. Transverse traceless block scalar eigenvalue 32/15(1−2m2+m4). Exact interval checker check_r7_same_link_pair_variance.js uses κ/2 in [0,2] partition of step .001, Bessel reduced F_n(x)=Σ x^(2m)/(m!(m+n+1)!), positive exact rational terms m≤20 and high tail ratio<.01. Bounds r_n=x^n F_n/F_0 by endpoint numerator and denominator. All 2000 intervals satisfy 2×2 PSD comparison with cap3.05, checking determinant with rational squared offdiagonal, and traceless cap. Max diagonals <1.765,2.000001,1.853,2,1.334. Therefore covariance operator≤3.05 and Var(g_Ag_B)≤3.05(1+.4804²)²<4.621 across all directions/exteriors. This bounds same-edge projected norm by conditional variance; no assumption of independent constituent faces.

## 4. Exact neutral hist and output (no new staple moments)
Checker check_r7_high_simple_elementary_pair_anova.js includes exact k hist from prior audited split16 and mixed degree8/10/12/14 ×16 M0 moment counts (N_A N_B), and degree18 full neutral diagonal M0 newly computed author exact. Integer upper arithmetic and exact square roots, r1≤.2402. Units10^-12 upward Q44/P4:
L8 626729986/995534381 (not a gain).
L10 212327589/328749438 (not necessarily a gain).
L12 79631297/116868297.
L14 30980160/43227791.
L16 12402621/16508374.
L18 full neutral 5020275/6392031.
Q44 raw residual bounds to be inserted in actual low feature recoupling, not directly substituted for total K cross. A priori improvement over generic sqrt(E_Q E16neutral)≈.00001487 is modest; L18 neutral better. 

## 5. Conditional sharpening using actual 22nd staple moment
Assume separate audited/accepted actual marginal estimate E[r1(κ)^22]≤.597^22 for every spatial link. This is NOT a pointwise replacement of ρ. For j=0 immediate Jensen/Hölder. For j=1 k≥4 or j=2 k≥6, F_j(a) is Schur-concave on [0,ρ²]^k: fixing pair sum, coefficient of a_i a_l is P_rest(j)−2P_rest(j−1)+P_rest(j−2), exact failure-number probability of remaining links. For j1 this is ≥0 since remaining odds w=(1−a)/a≥1.309, and n=k−2≥2; for j2 factor ∏a of rest and polynomial e2(w)−2e1(w)+1≥0 (n≥4; derivative in any w≥3·1.309−2>0, minimum at all w=1.309 and n=4 positive). Boundaries a=0 follow by continuity. Equalizing pair entries therefore increases F_j, giving F_j(a)≤bin(k,j) ā^(k−j)(1−ā)^j. Let m=k−j≤11. By Jensen and moment monotonicity E ā^m≤.597^(2m). Function g(x)=x(1−x^(1/m))^j is increasing and concave on [0,ρ^(2m)] for j≤2 (direct second derivative, for j2 concavity when x^(1/m)≤(m+1)/(m+2); increasing for ā≤m/(m+j)). Hence E F_j ≤bin(k,j)(.597²)^m(1−.597²)^j. For other k,m keep pointwise cap. This proof only integrates high-loop unconditional ANOVA norms, never applies marginal moment in a weighted expectation with arbitrary low row.
Exact conditional checker check_r7_high_simple_elementary_pair_anova_moment22.js Q44/P4 units10^-12:
L8 483384222/834007034;
L10 136672182/187381691;
L12 43344690/54433010;
L14 12839111/16464076;
L16 4252750/5156884;
L18 full neutral 1429734/1640850.
No new high charged sector claim (cross identically zero with this elementary-only frame). No arbitrary tail or continuum claim.

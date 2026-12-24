# Actual β=1 same-bond neutral chair/rectangle covariance operator bound (Dec 24 10:34 UTC)
Status: proposed new finite-volume conditional theorem using previously certified 3D constants; exact Bessel/forest replay PASS. Independent audit requested. Does not use continuum assumptions, does not close finite purity seed or continuum gap.

## 1. Exact geometric representation and parity grouping
On 4^3 spatial torus β=1, choose one of three axes as temporal transfer. A temporal bond joins 2D 4×4 slices. At each spatial slice vertex v, select two distinct outgoing spatial edges e,f (four total choices ⇒ six unordered pairs). They define two elementary temporal plaquettes sharing the temporal edge at v. Their symmetric-difference loop H_ef has six edges: if spatial edges opposite collinear, planar 1×2 rectangle; if perpendicular, bent chair. The union over 16 vertices, all 4 bonds and all 3 temporal axes gives 384 distinct planar rectangles and 768 distinct chairs; each such neutral simple degree6 loop occurs exactly once because its two-face decomposition is unique and their common edge fixes time. Skew6 loops (256) are not included.
Split vertices into black and white colors of 2D bipartite torus. For a fixed color, orient every spatial edge toward the opposite color, so all 48 pairs at 8 selected vertices use outgoing oriented edges consistently (each edge occurs in exactly one star; each star contains six pairs). Temporal gauge on one bond removes time links, and oriented temporal increments A_e=X_e Y_e^-1 based at the selected vertex transform by common conjugation. Thus H_ef=χ_1(A_e A_f^-1), where orientation chosen to match boundary (trace symmetric under inversion). For A=(a0,a) unit quaternion, define u(A)=(a0−c,a), c=r1(1). Exact identity
 H_ef−2c² = Q_ef+L_ef,
 Q_ef=2 u(A_e)·u(A_f), L_ef=2c(u_0(A_e)+u_0(A_f)).
These are real gauge-invariant functions. For fixed parity, star pair products are convolutions in independently oriented spatial link coordinates; no opposite-end transport ambiguity. Mixed parity Gram handled later by PSD stacking, not by asserting mixed convolution diagonality.

## 2. Noncentral one-link Fourier moments
Normalized κβ(g)=e^{β a0}/Zβ. Kinetic Fourier multiplier on spin n/2 label is r_n(β)=I_{n+1}(β)/I1(β) times identity. Let J_j be infinitesimal SU(2) in quaternion unit direction, anti-Hermitian eigenvalues i m where m=−n,−n+2,...,n. ||J_j||=n. Left derivative L_j κ=−β a_j κ. Symmetrizing L_iL_j κ gives β² a_i a_j κ−β a0 δ_ij κ, because derivative of imaginary coordinate has symmetric part a0 δ_ij. Dividing each Fourier transform by r_n, at β=1 the first centered scalar multiplier is s_n=n+q_n−q0 (q_n=I_{n+2}/I_{n+1}), imaginary multipliers are J_j up to sign; a0 uncentered multiplier c_n'=n+q_n. The second moment multiplier B_00 equals s_n²−n+q'_n (κ derivative twice and centered subtraction); B_0j norm n|s_n−1| by ∂β(κ a_j)=κ(a0−q0)a_j and ∂β of ±r_n J_j/β. B_jk is sym(J_jJ_k)+c_n' δ_jk times sign conventions (diagonal sign fixed by negative J_j² and positive a0 term). Therefore
 A(n):=(Σ_i||first multiplier_i||²)^.5 ≤sqrt(s_n²+3n²).
 B(n):=(Σ_ij||second multiplier_ij||²)^.5 ≤sqrt[(s_n²−n+q'_n)²+6 n²(s_n−1)²+3 d_n²+6 o_n²],
 d_n=max(|c_n'−n²|,|c_n'−m_min²|), o_n=(n²−m_min²)/2, m_min=n mod2. Offdiag bound follows by rotating axes 45°: sym(J_jJ_k)=(J_+²−J_-²)/2; both squared generators have spectrum in [−n²,−m_min²]. q'_n=1−(2n+3)q_n−q_n² at β=1.
Exact outward bounds A(n),B(n) for n0..6:
 A=[0,1.963,3.943,5.931,7.923,9.917,11.913];
 B=[.472,.340,7.684,20.369,41.274,67.792,102.162].
Checker uses rational Bessel series intervals with factorial remainder, verifies squared upper bounds. For all n, A(n)≤2n (0≤s_n≤n). For n≥2, B(n)≤5n²: using 0<q_n,q'_n<1, 0≤s_n≤n, |s_n²−n+q'_n|≤n², n|s_n−1|≤n², d_n≤n²+n+1≤1.75 n² at n≥2, and o_n≤n²/2; sum squared coefficient ≤1+6+3(1.75)^2+1.5<25. For n1 use explicit bound .340, n0 .472. Thus universal B(n)≤.472+5n² (n≥0).
For fixed parity group, convolution insertion of pair observable Q or product Q_i Q_j acts labelwise, with gauge projection on invariant subspace. Product gauge-invariant under simultaneous conjugation at stars, so consistent with R_G=M½ K_G M½. Operator norm bounds via the full tensor representation multiplier remain valid after gauge projection, irrespective invariant multiplicity. Define q=√M ψ; vacuum expectation of such insertion is Σ_label π_label times normalized multiplier matrix element, π_label=λ_label||P_label q||²/λ0. This probability distribution is invariant under translations/rotations of slice. The earlier exact bounds π_nonzero≤.01336, π_D≤52(.2402)^D, D even, n_e≤D/3 (triangle) are the only vacuum dynamics input.

## 3. Quadratic pair Gram vacuum op via exact star enumeration
Within one color each edge belongs to a unique star. For pair row i=(e,f), let a_e=A(n_e), b_e=B(n_e), p_i=a_e a_f, W=Σ_all pairs p_i. Product Q_i Q_j label multiplier operator:
 same pair ≤4 b_e b_f via Cauchy over coordinate indices;
 share e with j=(e,g): ≤4 b_e a_f a_g;
 disjoint edges ≤4 p_i p_j.
Proof: use tensor operator product norms, then Cauchy in coordinate-index sums; applies also if spin orientation signs differ within chosen trace combination, but no opposite-end link orientation here.
Let g,h be remaining two edges of star. Absolute row sum ≤4 b0²+4[max(0,b_e b_f−b0²)+(b_e a_f+b_f a_e)(a_g+a_h)+p_i(W−p_i−(a_e+a_f)(a_g+a_h))], with b0=.472. Subtracted p_i and share terms leave exactly disjoint pairs. For fixed label, sum this correction over straight-pair rows or corner-pair rows; divide by orbit size16 or32. Because π_{label|D} translation/rotation invariant, expected row correction for any row of that orbit ≤maximum such averaged row over admissible degree D labelings. This step bounds absolute row in expected vacuum Gram, not averaging covariance signs.
Exact enumeration on 4×4 2D lattice uses each admissible label represented by seam nonbacktracking closed walks (invariant epsilon pairings never within same edge); sums of walk label multisets, nibble BigInt code, dedup. Filter n_e≤floor(D/3), include all D4..12 with no need to test actual invariant multiplicity; overcount safe. Checker `check_r7_temporal_chair_frame.js` gives label counts [24,128,996,5408,33784]. Averaged row correction maxima, straight/corner:
 D4<7.425 /4.622;
 D6<9.244 /9.244;
 D8<150.270 /80.506;
 D10<153.305 /114.585;
 D12<826.039 /426.017.
All arithmetic exact 10^-3 A,B caps, integer row products and rational comparisons. No sampling.
For D≥14, crude universal correction averaged row bound ≤1.298 D²+.477540 D⁴. Proof: At selected star v let T_v=Σ incident n_e, Σ_v T_v=D, and T_v≤D/2 since the four distinct opposite-color neighbor vertices each require total other edge labels ≥ connecting n_e by gauge triangle; those other edges disjoint. Thus Σ T_v²≤D²/2, Σ T_v⁴≤D⁴/8. Each star degree≤4, so S=Σ_pairs n_e n_f ≤(3/8)Σ T_v²≤3D²/16. Also Σ n_e²≤D²/3.
Diagonal summed excess divided by minimum orbit16 ≤[20 b0 Σ_pairs(n_e²+n_f²)+100 Σ_pairs n_e² n_f²]/16 ≤.590 D²+.219727D⁴ using pair degree3 and S².
Share summed correction ≤16 Σ_e (.472+5n_e²)(T_v−n_e)^2 /16 ≤.708 D²+.117188D⁴: Σ_e(T_v−n_e)^2≤3Σ_v T_v², and Σ_e n_e²(T_v−n_e)^2≤(3/16)Σ_v T_v⁴ ≤3D⁴/128, since x=n_e(T_v−n_e)≤T_v²/4 and Σ_e x≤3T_v²/4.
Disjoint summed correction ≤4(Σ_pairs a_e a_f)^2/16≤.140625D⁴. Sum rounded coefficients .477540 (individual rounded values sum .477540 exact).
Geometric positive series Σ_{D≥14 even}52(.2402)^D D²<.000023455; D⁴<.004712300. Actual vacuum row op therefore
 4(.472)^2 +.01336(9.244)+52(.2402)^8(150.270)+52(.2402)^10(153.305)+52(.2402)^12(826.039)+1.298(.000023455)+.477540(.004712300)<1.11019.
Low D4/6 used total π_nonzero, overcount high allowed. 
Finite actual same-bond Gram equals Tr(B_{Q_iQ_j}R³)/Tr R⁴. Since |u|≤1+c, |Q_i|≤2(1+c)^2, normalized kernel insertion norm ≤sup|Q_iQ_j| (positive transfer domination). Thermal absolute row ≤48[2(1+.2402)^2]^2 h3 <.011129, h3<.0000245 (old safe value). Divide denominator≥1, subtract actual means (PSD). Thus ||Cov(Q)||op<1.12132.

## 4. Linear incidence and full frame
L_ef=2c(u0_e+u0_f)=(c)(g_e+g_f), g=χ−2c. Incidence map N rows pairs, columns edges, row degree2/column degree3 ⇒ ||N||²≤6. Earlier independently checked same-bond score covariance op .942630 implies Cov(L) op ≤(.2402)^2·6·.942630<.326317. For same parity, centered Q+L feature vectors in L²μ satisfy Gram op ≤(√1.12132+√.326317)^2<2.658. Stack two parity feature maps, possibly correlated; norm squared of concatenated frame ≤sum of their op² (Cauchy across components). Hence all 96 planar rectangle/chair features on one fixed temporal bond have actual covariance operator norm <5.316. This does not claim independent parity groups and uses no spatial global Gibbs density bound. It is a same-bond result, not whole-axis frame or L8 cross yet.

Independent analytical and exact enumeration replay PASS; frame op<5.316, stronger reviewer value 5.298. Finite scoped frame only.


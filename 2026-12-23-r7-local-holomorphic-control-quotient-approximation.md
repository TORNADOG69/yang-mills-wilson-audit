# Local holomorphic Wilson conditional quotient: exact analytic representative and polynomial control approximation

Status: positive quantitative local theorem for fixed finite active block and finite-degree source on complexified raw link strip; analytic control representatives approximate exact local conditional mean, with explicit factorial/reciprocal/PW error. Complementary high-degree obstruction 2026-12-23-r7-analytic-conditional-control-quotient-obstruction.md. No uniform physical-collar, actual Cheb witness norm, actual #64 source projection or continuum gap claim. No repo writes.

## 1. Exact holomorphic local conditional mean and strip phase budget

Take actual finite nondegenerate Wilson SU(2) raw law, normalized fundamental trace convention. Active block I consists of L raw links, finite. Let N_I be number of plaquettes touching I (≤6L). Conditional law on I at real exterior y has density proportional exp x(u,y), where
 x=β Σ_{p:p∩I≠∅} [1+ tr(U_p)/2].
On real SU2 this is the same Wilson action weight up to constant, x∈[0,K], K=2β N_I. Exterior-only plaquettes cancel in conditional denominator. Source p polynomial in raw matrix entries/conjugates on finite support; enlarge support to include all incident plaquette links (finite local). Holomorphic extension to SL2(C) replaces conjugate entries by transpose-inverse entries (valid SU2; inverse adjugate polynomial det1), normalized real trace by tr/2 (SU2 tr real, SL2 trace inverse equals trace). Thus x holomorphic polynomial in group entries/inverse, real on SU2.

Complex tube strip 𝒮_σ permits each link z=g exp(iX), g∈SU2, X∈su2, ||X||_op≤σ, polar form. Then ||z||,||z^-1||≤e^σ; difference to unitary polar part g (or inverse)≤e^σ−1. Plaquette product differs from product of real polar parts by telescoping ≤(e^σ−1)Σ_{j=0}^3 e^(jσ)=e^(4σ)−1 in operator norm; same bound normalized trace. This covers active complex links too. Set
 D_phase=β N_I(e^(4σ)−1), K_σ=β N_I(1+e^(4σ)).
At complex exterior strip and real active u, compare with exterior polar real y0: |x(u,y)−x(u,y0)|≤D_phase, hence imaginary part ≤D_phase and real part between −D_phase and K+D_phase. Require D_phase≤1/4 (σ≤(1/4)ln(1+1/[4βN_I]) for βN>0). This scales σ~1/(βN_I), explicitly NOT uniform for macroscopic active block. At β=0 any finite strip works. For complex active too, |x|≤K_σ.

Define local conditional partition and numerator
 Z(y)=∫_I e^{x(u,y)}du, N_p(y)=∫_I p(u,y)e^x du.
Finite compact active integration yields holomorphic functions of exterior strip. Sector bound
 Re Z≥e^(−D_phase) cos D_phase=:z_*>0,
 ∫|e^x|/|Z|≤sec D_phase.
Therefore h(y)=N_p/Z exact conditional representative holomorphic on exterior strip, support only exterior links originally in p or neighboring faces in P_I; removes all active variables. Norm
 **||h||_σ ≤ sec(D_phase) ||p||_σ.**
Small phase sec≈1+O(D_phase²). If p supported in local block and analytic rather than necessarily polynomial, exact h itself can be used as local analytic source representative: for any observed cut outside I, tower gives E[p|cut]=E[h|cut]. For two half-arc source covariance, choose I entirely inside that arc and p, h supported there plus its cut boundary, reflected counterpart likewise; conditioning two arcs independent preserves exact mixed covariance by this replacement. This is an exact local norm comparison with modest factor, NOT guaranteed shrink (h may as large as p). For arbitrary global conditional-null representative same support/strip, lower bound ≥cos(D_phase)||h||_σ by conditional integral inequality, so quotient scale tied to genuinely small h, not raw source sup alone.

## 2. Quantitative polynomial controls approximate the analytic representative

For fixed polynomial p, let d be its TOTAL degree in active group entries/inverses (outer degrees finite but unrestricted for bound). Put M=e^(K_σ), t_m=M K_σ^(m+1)/(m+1)!, u_m=K_σ^m/m!. Use truncated exponentials w_m(x)=Σ_{j=0}^m x^j/j!, v_m(x)=Σ_{j=0}^m (−x)^j/j!. Uniform full strip errors ≤t_m, absolute |w_m|,|v_m|≤M, derivative identity v_m'+v_m=(−x)^m/m!, abs≤u_m. Set
 Z_m=∫ w_m du, N_m=∫ p w_m du,
 H_m=w_m(Z_m p−N_m).
These are finite polynomials (Haar integrals of quaternion monomials); H_m Haar-centered EXACTLY for every complex exterior. |Z_m−Z|≤t_m, |N_m−N_p|≤t_m||p||_σ, |Z_m|≤M. Choose m large so t_m≤z_*/2; then Re Z_m≥ζ=z_*/2>0.

Use geometric reciprocal polynomial R_ℓ(z)=B^-1 Σ_{j=0}^ℓ (1−z/B)^j with real/rational B≥M²/ζ and ≥1. At z=Z_m(y),
 |1−z/B|² ≤1−2ζ/B+M²/B² ≤1−ζ/B, ρ=(1−ζ/B)^1/2<1.
Thus |R−1/Z_m|≤ρ^(ℓ+1)/ζ, |R|≤2/ζ, and |R−1/Z|≤[ρ^(ℓ+1)+t_m/z_*]/ζ. This avoids any unsupported positivity of complex Taylor partition; only real-part lower from explicit error. For real outer fields, shifted x≥0 gives real positive Z_m automatically as well.

Let φ_m=Δ_I^-1 H_m on Haar-centered active product SU2, Δ_I sum orthonormal left-invariant Casimir. Exact finite polynomial inverse: active TOTAL degree D_m≤d+4m since incident plaquette trace total active degree≤4, Z_m,N_m exterior only; each product PW label has Σ n_e≤D_m, eigenvalue −Σ_e n_e(n_e+2), nonconstant inverse finite, preserves degree. Can implement rational polynomial of Δ_I on finite eigenvalue set (known integers). At every fixed complex y, complex coefficient H_m Haar-centered, energy estimate
 ||∇φ_m||_{L²(Haar)}≤||H_m||_2/√3≤2 M²||p||_σ/√3.
Here H_m sup≤2 M²||p||_σ, true on full strip (Z_m,N_m integrals over real active).

Complex evaluation: normalized matrix-coefficient basis √d_n π_n(z), ||π_n(g exp(iX))||op≤e^(nσ) by SU2 symmetric-power representation, HS≤√d_n e^(nσ). For product active band Σ n_e≤D_m, evaluation norm squared ≤ e^(2σD_m) Σ_{all n_e≤D_m}∏ d_{n_e}² ≤e^(2σD_m)(D_m+1)^(3L). Overcount only polynomial per fixed L. Left derivatives stay same representation band. Hence vector gradient evaluated at arbitrary complex active strip obeys
 **||∇φ_m||_σ ≤ [2 M²/√3] e^(σD_m)(D_m+1)^(3L/2) ||p||_σ.**
No unjustified Haar inverse sup bound; use actual finite band. Direct plaquette derivative each component≤e^(4σ) (unit generator norm1; inverse derivative same), ≤6 per link, so ||∇x||_σ≤G=6β√(3L)e^(4σ).

Take polynomial vector field V_{e,j}=R_ℓ(Z_m) v_m(x) D_{e,j}φ_m, and actual weighted divergence control
 C_{m,ℓ}=Σ_{e,j}[D_{e,j}V_{e,j}+(D_{e,j}x)V_{e,j}]
 =R_ℓ(Z_m)[v_m H_m +(v_m'+v_m)〈∇x,∇φ_m〉].
Z_m independent active links, derivatives of scalar v_m handled by formula. Dot complex bilinear bounded by Euclidean norms. This is EXACT polynomial in active/exterior entries. Conditional mean zero for EVERY real exterior by integrating D_{e,j}(e^x V) on compact Haar; outer complex also valid same identity, though actual probability used only real. Thus if observed cut excludes active I, C conditional-zero. No approximation in null property.

## 3. Explicit analytic error bound and quotient characterization

Write H=e^x(Z p−N_p), a0=e^(−x)/Z; then a0 H=p−h exactly, full complex strip. Uniform estimates
 ||H_m−H||_σ≤4 M t_m ||p||_σ,
 ||a0||∞≤M/z_*,
 ||R(Z_m)v_m−a0||∞≤2t_m/ζ +(M/ζ)(ρ^(ℓ+1)+t_m/z_*).
First by expand differences of w,Z,N (each integral error charge ||p||), second by phase lower, third reciprocal+Taylor bounds. Combining explicit divergence and PW gradient,
 **||C_{m,ℓ}−(p−h)||_σ ≤ E_{m,ℓ} ||p||_σ**, where
 E_{m,ℓ}=
 2M² [2t_m/ζ +(M/ζ)(ρ^(ℓ+1)+t_m/z_*)]
 +4M² t_m/z_*
 +(2/ζ) u_m G (2 M²/√3) e^(σD_m)(D_m+1)^(3L/2).
All constants explicit fixed β,I,d,σ; t_m,u_m factorial tails, D_m=d+4m, so as m→∞ last term→0 despite exponential strip eval and polynomial band dimensions (L fixed). Then ℓ→∞ with ρ<1. For desired ε choose finite m,ℓ by evaluating displayed bounds. Active and outer polynomial degree cost grows O(d+m+4mℓ) total (safe overcount: H_m total≤d+8m, v_m adds4m, R(Z_m) adds≤4mℓ, derivative drift adds4, so ≤d+12m+4mℓ+4); all finite support same incident union. No exponential-in-volume strip partition assumption, but Kσ and ζ depend fixed block, reciprocal may require huge ℓ.

Therefore p−C_{m,ℓ} is exact conditional-equivalent POLYNOMIAL representative with analytic strip error to h arbitrarily small. For inf over polynomial weighted-divergence controls supported inside this block,
 **cos(D_phase)||h||_outer,σ ≤ inf_C ||p−C||_full,σ ≤ ||h||_outer,σ.**
Upper by approximation just proved; lower by complex conditional identity and sector average bound (conditional null extends by real-active Haar integration even complex outer). This local quotient characterization is meaningful: one may replace p by exact analytic h directly if RG allows holomorphic local source, or use polynomial controls with explicit approximation if actual witness requires polynomial moments. Weighted support norm gets only fixed enlargement to union of incident links and original p, not source-count automatically. No assertion norm shrinks if h not small.

At β high with aligned conditional staples one may choose larger analyticity sectors by sharper local analysis, but proof here uses small σ~1/(βN_I). No uniform physical-collar extension: if I grows like a^-4, both σ and cost degrade; high degrees may force poor strip approximation for actual Cheb recurrence. Does not solve actual mixed-source l1 growth.

## 4. Fixed finite exterior support: upgrade SMALL REAL L² mean to smaller inner-strip analytic norm

Suppose exact h depends on B fixed exterior raw links (finite boundary plus original p outer support), and M1=||h||_σ ≤ sec(D_phase)||p||_σ. Let M0=sup real exterior |h|≤M1. Cauchy along any single group geodesic complexified gives real directional derivative ≤C M1/σ (take circle radius σ/2); hence simultaneous B-link real product metric Lipschitz≤C sqrt(B) M1/σ. On compact SU2^B, Haar ball of small radius r has volume≥c_B r^(3B), uniformly center. Actual marginal density of those B links vs Haar ≥m_B=exp(−2β N_B) with N_B number incident plaquettes (fixed finite, ≤6B), by frozen-complement density range and averaging. At point attaining real max M0, choose radius r=c min(1, σ M0/(sqrt(B) M1)) small enough that |h|≥M0/2. For σ≤1 and B≥1, second factor≤1. Therefore
 ||h||²_{μ}≥c_B m_B M0² (σ M0/(sqrt(B)M1))^(3B),
so
 **M0 ≤ C_{B,β} (sqrt(B) M1/σ)^(3B/(2+3B)) ||h||_μ^(2/(2+3B)).**
Constants may depend on fixed B,β; this is only useful when actual conditional mean small relative to source scale. Then analytic inner strip interpolation: for desired outer complex tuple z_i=g_i exp(iX_i), ||X_i||≤s<σ, define one complex parameter F(z)=h(g_i exp(z X_i/s)) simultaneously. For real z all group points in SU2; for Im z=s desired point (take z=i s), and throughout |Im z|≤σ each polar part unitary and exponent norm≤σ (commuting same generator). Sup real line≤M0, strip boundary≤M1. Hadamard three-lines on upper half-strip gives
 **||h||_s ≤ M0^(1−s/σ) M1^(s/σ).**
Apply to each complex tuple; bounded analytic strip (periodic in real direction not required) ensures theorem. Thus fixed-support small actual L² h implies small analytic quotient on strictly inner strip, with explicit Hölder exponent 2(1−s/σ)/(2+3B) and bounded local constants. For growing whole cut B→∞ exponent→0 and marginal density lower tiny, so does NOT repair global L²→analytic mismatch; our high-character actual Wilson obstruction remains relevant. This lemma is local and conditional on h small, not a proof the Cheb witness source's local conditional mean is small. It identifies an exact sufficient extra source-local estimate rather than relying on spectral calculus alone.

## 5. Scope for actual Cheb/RG source

Single-cut Cheb source S_m is sum of fixed registered temporal translates inside half arc. Weighted-divergence quotient optimizes representative; finite block elimination by h can shrink support and preserves covariance exactly. The above theorem quantifies analytic approximation/cost on a fixed block and shows how genuine local mean cancellation could transfer to analytic marked norm. However S_m has growing temporal support and actual near-field forecast depends on many cut variables, so applying this blockwise requires new linked/local cancellation estimates (control cumulative support/strip loss or show local h small relative same source scale). Neither spectral norm of conditional forecast nor M37 generic Cauchy premise proves those. Actual P_q coefficients, source-specific strip representative and uniform high-frequency filter suppression remain open. No full continuum gap; no repo writes.

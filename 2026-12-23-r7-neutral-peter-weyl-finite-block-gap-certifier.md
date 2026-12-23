# Gauge-neutral finite conditional PW spectral certifier with smooth high/low IMS
Actual finite full-Wilson conditional block heatbath, all touching plaquettes retained. Alternative to raw Haar-cell chain. This is a rigorous finite certifier framework, not a numerical gap pass at target β_B. Gauge-neutral restriction possible for global gauge-invariant source decay, with fixed interior gauge subgroup only.

## 1. Haar transform and gauge-neutral subspace
Fix finite active union Ω, exterior τ, conditional density w_τ normalized positive on product Haar. Weighted block heatbath H_μ=Σ_B ω_B(I−E_B), blocks B⊂Ω cover all links, ω_B>0. Unitarly transform f→ψ=√w_τ f to Haar L², ground g=√w_τ of norm1. E_B becomes T_B:
(T_Bψ)(u_B,o)=φ_B(u_B;o)∫ φ_B(v_B;o)ψ(v_B,o)dv_B,
φ_B=√[w_τ(u_B,o)/Z_B(o)], Z_B=∫w_τ over B. Real positive, fiber norm1, rank-one fiber projection. Actual φ_B obtained from all incident plaquette action (outside-only cancels), smooth analytic in active and outside link entries on compact real SU2. H=Σ ω_B (I−T_B), H g=0, selfadjoint positive.

For gauge-neutral local certificate, use subgroup of site gauge transformations at vertices whose incident links all lie in Ω (interior sites), fixing exterior τ. Both μ and block conditional projections equivariant, g invariant. Restriction of any global gauge-invariant function to fixed τ is invariant under this subgroup, so local H_Q inequality on this neutral subspace suffices for global projector counting restricted to gauge-invariant sector (all global D_B commute gauge). Do NOT impose gauge invariance at boundary vertices with fixed exterior links unless stabilizer specifically allowed; subgroup above fixed independent τ. PW spin projections commute all site gauges (left/right action preserves irreps); neutral finite matrix via invariant intertwiners at interior vertices only, or explicit Haar averaging. Nonconstant null vectors absent since all active links covered as before.

## 2. High-spin projection bound from analytic fiber
Let Q_e(D) spectral projection onto SU2 link spin label n>D (n highest weight, Laplacian eigen n(n+2)) in Haar variables, all others unchanged. For e∈B, fiber Cauchy gives
||Q_e(D) T_B||op ≤ sup_o ||Q_eφ_B(·;o)||_{L²(B)} =η_{B,e}(D).
Uniform Sobolev estimate: any m≥1,
||Q_e φ_B||₂≤[(D+1)(D+3)]^{-m} ||(-Δ_e)^m φ_B||₂.
Active derivative denominator Z_B independent of u_e; derivative of sqrt conditional Boltzmann weight = polynomial of β times bounded derivatives of incident plaquette action (≤6 faces per link), multiplied by φ_B. Thus ||(-Δ_e)^m φ_B||₂≤C_m(1+β)^{2m} uniformly all o,τ, by Leibniz and ∥φ_B∥₂=1. Gives explicit arbitrarily high polynomial tail (or analytic exponential via complex chart if desired, not needed). Ground g high tails similarly because derivatives of √w relative itself, same bound per link; union bound τ_D=||(I−Π_all≤D)g||≤√|Ω| η_g(D). Uniform finite Ω, β fixed.

Set b=max |B|, c_min=min_e Σ_{B∋e}ω_B, W=Σ_B ω_B |B|. If ψ in high joint sector (at least one link spin>D), Σ_e||Q_e ψ||²≥||ψ||². For any ζ>0, since Q_eψ=Q_e(I−T_B)ψ+Q_e T_Bψ,
c_min||ψ||² ≤Σ_B ω_B Σ_{e∈B}||Q_eψ||²
≤(1+ζ)b〈ψ,Hψ〉+(1+1/ζ)W η(D)²||ψ||².
Thus high-sector energy gap bound
h_hi(D)=[c_min−(1+1/ζ)W η(D)²]/[(1+ζ)b].
Choose D large, ζ small to approach c_min/b. This is NOT direct eigenvalue lower of H (high sector not invariant), need smooth IMS next. Weighted coverage c_min matters; if weights vanish near corner as n^-4 this threshold tiny (distance-to-boundary tent preferred). For full single-link unweighted, asymptotic high threshold near1.

## 3. Smooth spin cutoff, finite-band commutator
For joint PW label vector j=(n_e), let m(j)=max_e n_e. Choose θ smooth Lipschitz [0,π/2] with θ(s)=0 for s≤1, π/2 for s≥2. χ0(j)=cosθ(m(j)/D), χ1=sinθ(...), real commuting selfadjoint, χ0²+χ1²=I. χ0 supported low all labels≤2D (finite), χ1 vanishes all≤D, both preserve interior gauge invariance. We do NOT assume hard truncation off-diagonal H small.

For fixed B, approximate fiber kernel
K_B(u_B,v_B,o;τ)=φ_B(u_B;o)φ_B(v_B;o)
uniformly on compact product by finite Peter-Weyl polynomial T_B^K in u_B,v_B,o (with finite max highest weight K). Uniform exterior τ via including τ variables in approximation by product representation polynomials, or finite exterior grid with continuity; τ treated scalar coefficients for operator. Stone-Weierstrass yields arbitrary ρ, explicit Fourier derivative tails/interval quadrature for certification. Uniform sup kernel error ≤ρ implies op ≤ρ (fiber integral with probability Haar, direct integral outside). Hermitian symmetry can enforce by average kernel with transpose conjugate. T_B^K has finite label SHIFT bandwidth: active input/output labels ≤K due finite kernel; outside multiplication by finite PW degree≤K shifts label by at most K via SU2 tensor fusion. Thus T_B^K=Σ_{δ∈[-K,K]^{|Ω|}} A_δ, A_δ=Σ_j Π_{j+δ} T_B^K Π_j (omit negative labels). Inputs/outputs orthogonal for fixed δ, so ||A_δ||≤||T_B^K||≤1+ρ. Smooth cutoff values at j,j+δ differ ≤C K/D (max-spin Lipschitz). Therefore
||[χ_i,T_B]|| ≤2ρ + (2K+1)^|Ω| C K(1+ρ)/D.
Huge but finite; choose ρ first to arbitrary tolerance, K finite, then D sufficiently large. Weighted sum over B gives ||[χ_i,H]||≤Σ ω_B bound. Gauge-commuting approximation not necessary for upper commutator norm; actual T_B and χ preserve gauge. Could gauge-average finite approximation if desired, does not enlarge approximation error and keeps finite labels.

IMS exact: Σ_i〈χ_iψ,Hχ_iψ〉−〈ψ,Hψ〉=Σ_i〈χ_iψ,[H,χ_i]ψ〉 (quadratic form real). Thus absolute≤Σ_i||[H,χ_i]|| ||ψ||² =epsilon_IMS. This is controlled smooth IMS, not direct claim hard PW cut has small offdiag.

## 4. Finite low neutral matrix and ground-tail loss
Let L=Π_{all labels≤2D}, finite dimensional interior-neutral subspace. Compute actual H_L=LHL (Haar matrix of fiber kernels) in neutral PW basis, and g_L=L g, norm≥√(1−τ_D²). Suppose finite certified γ_low on subspace in L orthogonal g_L (normalize g_L; use exact/interval ground vector). For ψ neutral and ⟂g,
x=χ0ψ ∈L, |〈x,g_L〉|=|〈ψ,χ0 g〉|≤||(χ0−I)g||·||ψ||≤τ_D||ψ||.
Write x=y+α ĝ_L, y⊥g_L, |α|≤τ_D/||g_L||·||ψ||. Actual H g=0, so ||H ĝ_L||=||H(g_L−g)||/||g_L||≤||H||τ_D/||g_L||. Therefore
〈x,Hx〉≥γ_low ||x||² − [γ_low τ_D²/||g_L||²+2||H||τ_D²/||g_L||]||ψ||²
(up to conservative factor 1/||g_L||², using ||y||≤||x||≤||ψ||). Positive α² ground energy dropped. This avoids falsely treating projected ground as exact null eigenvector. If using approximate numerical g_L direction, certify vector error and adjust overlap similarly, or interval formulate low complement matrix.

For χ1ψ high use §2. Since ||χ0ψ||²+||χ1ψ||²=||ψ||², IMS yields
**gap_neutral(H) ≥ min(γ_low,h_hi(D)) − epsilon_IMS − epsilon_ground.**
All errors explicitly controllable by finite K,D, derivative bounds. This certifies actual finite conditional gap if finite low matrix lower passes threshold. It can also certify full local gap by not projecting to neutral. No proof at β_B from high threshold alone: low matrix may contain small physical eigenvalues.

## 5. Uniform exterior grid and finite numerical certification
For neighboring exterior τ,τ' in cells of chord diam h, action log variation ≤a=Cβ|∂Ω|h for full conditional density and ≤Cβ|∂B|h local fibers. Normalized square-root densities g differ in L² ≤e^a−1, each φ_B differs uniformly in outside fiber L² likewise, so ||T_B^τ−T_B^{τ'}||≤2 sup||φ−φ'|| (rank-one unit projectors). Thus H norm continuity explicit; ground direction changes ≤C(e^a−1), neutral subspace fixed (interior group independent τ). Can certify finite low complement at grid points and transfer via operator difference and ground change error, or use full gap certificate at grid and transfer directly: same unitary Haar Hilbert space, for ψ⊥g_τ', component along g_τ ≤||g_τ−g_τ'||, so gap≥γ_grid(1−dist²)−||Hτ'−Hτ||. This avoids low-matrix comparison ambiguity. Finite matrix entries are compact integrals of known smooth functions φ_B kernel with positive denominators (uniform nonzero lower) and PW matrix coefficients/intertwiner basis. Rigorous interval quadrature or exact character expansion with tails, then certified Hermitian PSD lower on approximate-ground complement. High/IMS errors chosen below desired margin. Weighted cluster threshold from finite projector counting can combine, but product sine weights corner bottleneck (see local finite-size note addendum). No numerical full patch lower verified here.

## 6. Actual finite high-β toy spectral scale
Two adjacent parallel μ active links sharing one plaquette, other transverse passive links identity. Each has five remaining parallel private neighbor μ links; neighbor sets disjoint (opposite transverse bipartite sites), choose their staples unit pentagon sum0 separately. Actual conditional joint law exactly ∝exp(β Re(U V^-1)). Two singleton heatbath projections conditional expectation convolution r_n=I_{n+1}/I_1. On span of matching matrix coefficients f_n(U),f_n(V), H eigenvalues 1±r_n (constants separated); subspace orthogonal to both one-variable spaces H=2. Thus exact gap 1−r1, attained also on simultaneous-conjugation-neutral class characters χ1(U)+χ1(V). This is actual adverse exterior for tiny active pair, not generic patch upper/lower or full gauge group fixing additional links. Rational Bessel series (sum k=0…β+100 for integer β, bound tail by first omitted/geometric ratio) gives gap intervals:
β=10: [0.145814691676,0.145814691677]
β=20: [0.074012251417,0.074012251418]
β=50: [0.029846918424,0.029846918425]
β=100: [0.014962119991,0.014962119992].
Demonstrates high-spin threshold near1 doesn't determine actual low gap; neutral low mode of order1/β must be certified accurately. Uniform two-link worst-boundary lower from positive cross ratio of single shared plaquette is only crude O(e^-2β) absent additional argument. No cluster γ_n pass at target β_B.

Toy interval reproducibility: for integer β=2x (x rational allowed), I_n(β)=Σ_{k≥0} x^{n+2k}/[k!(n+k)!]. Sum through N=β+100 exactly as BigInt rationals using recurrence t_{k+1}/t_k=x²/[(k+1)(n+k+1)]. Upper bound add t_{N+1}/(1−x²/[(N+2)(n+N+2)]), since subsequent ratios decrease. Interval divide I2/I1 with positive denominator, subtract from1, round outward 10^-12. Also β=2 gap [0.566872573277,0.566872573278], β=4 [0.341952732640,0.341952732641]. For arbitrary exterior of same adjacent pair, conditional density ∝e^{β Re(UV^-1)} times arbitrary positive onsite factors from other staples; edge cross-ratio D≤e^{4β} gives maximal corr≤tanhβ and two-projection gap≥1−tanhβ=2/(e^{2β}+1). This is a rigorous UNIFORM finite conditional pair lower, albeit vastly too small at high β, with the adverse centered pair upper 1−r1 above. Sites have no interior-only gauge transformations when all other incident links fixed; neutral simultaneous conjugation is optional extra symmetry of chosen exterior, not claiming open-link trace globally gauge invariant without passive closure. A closed plaquette using passive identity path realizes that restriction. Independent-link mask conditional gap exactly1 regardless β, but such mask alone does not control collective full update. No weighted large-cluster threshold passed.

## 7. Actual good-exterior high-β two-link lower (nontrivial uniform scale toy)
Same adjacent parallel active link pair, but set ALL passive links identity, so each of five exterior staples equals I. Actual conditional spin density on unit S³ × S³:
μ(u,v)∝exp[β(u·v+5u_0+5v_0)].
For β≥4, U|v vMF concentration κ=β|5e0+v|≥4β≥16. Earlier elementary vMF gap≥κ/6 gives for unit tangent a at v, derivative of F(v)=E[g(U)|v] equals β Cov(g(U),U·a|v), and Var(U·a|v)≤6/κ≤1.5/β. Sum three orthonormal tangents: |∇F|²≤4.5β Var(g|v).

Marginal v is radial t=v0 with log density ℓ(t)=5β t+log Z_+(β r(t)), r(t)=√(26+10t)∈[4,6], Z_+(κ)=∫e^{κu0} Haar. Since derivative logZ is mean u0≥0≤1, ℓ'∈[5β,6.25β]. r'=5/r, r''<0, and variance u0≤6/(4β) by same vMF gap, so ℓ''≤(25/16)β²·6/(4β)=2.34375β. On cap t≥1−2/β≥1/2, Ric−Hess ℓ ≥2+tℓ'−max(ℓ'',0)(1−t²)≥β/2. Neumann cap Poincare≤2/β. Lyapunov W=e^{-2.5β t}, L=Δ+∇ℓ:
−LW/W=−7.5β t+2.5β(ℓ'−2.5β)(1−t²)≥−7.5βt+6.25β²(1−t²).
Outside cap, concavity gives min endpoints ≥7.5β for β≥4; inside ≥−7.5β. As prior Lyapunov proof, subtract cap mean, weighted IBP ∫f²(−LW/W)≤∫|∇f|² gives outside variance ≤(7.5β)^−1 Dirichlet +inside; total Var_v(F)≤5/β E|∇F|². Therefore Var(F)≤22.5 E Var(g|v). Total variance ⇒ max correlation θ²≤22.5/23.5=45/47. Two conditional expectation projections: on centered spaces, ||E_U+E_V||≤1+θ by norm of sum map of their ranges, so D_U+D_V gap ≥1−θ≥1−√(45/47)>0.02, UNIFORM β≥4 for this actual aligned exterior.

This is a nontrivial finite conditional spectral lower in a high-β actual two-link patch, contrasting adverse canceled-staple exterior gap~1/β. It does not bound all exteriors and does not satisfy a large-cluster weighted threshold. It illustrates that physical curvature-aligned surroundings can improve local gap while boundary-uniform criterion remains much harder. No numerical full-patch certificate claimed.

### Replayable exact low PW matrix for the two-link toy
In the canceled-staple pair model, for any normalized matrix coefficient f_n of spin label n≥1, two-dimensional span (f_n(U),f_n(V)) has Gram G_n=[[1,r_n],[r_n,1]] and H coefficient matrix [[1,−r_n],[−r_n,1]] (conditional projections map the other variable by convolution multiplier r_n). Dirichlet matrix is (1−r_n²)I, generalized eigenvalues 1−r_n and 1+r_n. Different coefficient/spin spans orthogonal by Haar/PW; complement orthogonal to both one-variable subspaces has H=2 exactly. Therefore a FINITE low matrix through n=1 plus high bound r_n≤r1^n≤r1² (all n≥2) certifies global pair gap exactly 1−r1. Neutral class character span gives same. This is an exact invariant decomposition (no hard IMS needed in this special model). Internal checker check_r7_two_link_conditional_pw_gap.js independently replayed all six β rational interval certificates; no repo edits. It validates a finite actual conditional spectral certificate in special geometry, not uniform exterior or weighted cluster threshold.

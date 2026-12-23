# Actual annealed collective signed incident sources: missing mean matrix and positive finite momentum-sector tests

This extends the actual one-link-propagated elementary signed incident source to many disjoint stars in the FULL finite Wilson lattice. It proves a relative loss for a large fraction of actual momentum sectors/random sign weights without correlation decay, and isolates precisely the remaining coherent mean matrix for zero-momentum smooth source. It is not the abstract #64 registered source or a physical-scale gap.

## 1. Actual geometry, disjoint source stars, and conditional independent pair fibers

Choose a periodic sparse sublattice Γ of source temporal links U_x far enough apart that their local neighborhoods are disjoint and, for every choice of a pair of their six parallel temporal neighbor links, no plaquette contains selected variables from distinct stars. E.g. spatial spacing at least a fixed 6 lattice units, sufficiently large nonaliased periods and appropriate time margins. For translation/Momentum conclusion below take Γ a full rectangular coarse translation grid on the torus at one time layer, periods multiples of spacing; geometry and orientation identical at each site. All exterior Wilson plaquettes retained. At each star x use fixed real nonzero signed coefficients c_i, i=1,…,m=6, Σ c_i=0, and elementary source
P_x=Σ_i c_i Re(U_x S_{xi}†),
S_{xi} the six transported temporal staples at that source link. The six neighbor temporal sites x±e_μ are pairwise nonadjacent; all other temporal/spatial pins may be arbitrary. Choose a signed coefficient pattern whose actual mean is zero by lattice orientation symmetry (e.g. sum of e1-oriented temporal plaquettes minus e2-oriented temporal plaquettes on symmetric axis periods); more generally center each P_x by its actual expectation, same for all x by translation. Global centering does not affect any conditional variance. No assertion that the abstract registered stencil is this source.

Near X is all raw links except the source U_x, x∈Γ. The U_x conditional factorization follows from no plaquette containing two source links. Thus for arbitrary deterministic real spatial weights w_x,
H_w=E[Σ_x w_x P_x|X]=Σ_x w_x H_x,
where H_x is the elementary propagated incident formula from the previous note (centered if needed). Let F_w=E H_w². Raw formula H_x^raw=k(r_x) Σ_i c_i⟨S_{xi},S_x⟩, S_x=Σ_i S_{xi}, k(r)=M_4(βr)/r, with continuous zero convention. A fixed pair type α=(i,j) defines a local swap of two staple variables at every star in common endpoint frame. For each x define
Δ_{xα}=H_x−H_x∘swap_{xα}=k(r_x)(c_i−c_j)⟨S_{xi}−S_{xj},S_x⟩.
Global constants cancel in Δ. For raw H_x, exact sum over p=binom(m,2)=15 pair types:
Σ_α Δ_{xα}=m H_x^raw.
The same identity for centered covariances holds after subtracting expectations of Δ and H. Distinct-star swaps do not change other H_y because neighborhoods disjoint.

For a fixed α, define far Y_α all remaining near raw links after removing both selected neighbor temporal links at EVERY star. Further condition on B_α=(Y_α, W_{xα}=S_{xi}+S_{xj} for all stars). Source→near→far nesting is literal in this finite test. Given B_α, the selected pair differences D_{xα}=√(4−|W|²)n_x are independent constrained S² vMF, with concentration κ_x≤10β as prior. This factorization is true in the actual near marginal: integrated U_x normalization z(β|C_x+W_x|) is fixed by B_α and other Wilson interactions with selected pair links are local external linear staple terms; no cross-star plaquette involves two selected variables. It is not a generic claim about any integrated near cut. H_x=h_{0x}+h_{1x} z_x on these fibers, Δ_{xα}=2h_{1x} z_x, z_x=n_x·u_x, direction and coefficients B_α-measurable. Degenerate fibers define h1=0.

## 2. Exact matrix reduction and missing coherent conditional mean

Set
v_{xα}(B_α)=Var(Δ_{xα}|B_α), μ_{xα}(B_α)=E[Δ_{xα}|B_α].
Let V_α be diagonal indexed Γ with entries E v_{xα}, and M_α=E[μ_α μ_αᵀ] (total second moment, including possible nonzero mean for a particular pair type). These are actual annealed matrices under the retained law. Conditional pair independence implies
E(Σ_x w_x Δ_{xα})² = wᵀ(V_α+M_α)w.
It also gives actual pair-mask relative loss
L_{α,w}:=E Var(H_w|Y_α) ≥ E Var(H_w|B_α)=¼ wᵀ V_α w.
In particular this is not obtained by substituting raw source variables for propagated H.

By sum identity and Cauchy,
F_w=Var(Σ w H_x^raw) ≤ E(Σ w H_x^raw)²
 ≤ (p/m²) Σ_α E(Σ_x w_x Δ_{xα})²
 = (p/m²) wᵀ(V+M)w,
V=Σ V_α, M=Σ M_α.
One may sharpen M to Cov(μ_α) by centering each Δ before Cauchy, because centered sum identity holds and centered cross conditional noise zero. Total matrix version is safer and sufficient.

Thus one concrete sufficient condition for coherent relative loss at fixed β_B is
**wᵀ M w ≤ C_B wᵀ V w**
on the ACTUAL deterministic spatial weights w of interest, with constant independent growing Γ. Some pair type α then gives L_{α,w}/F_w≥c/[p(1+C_B)] using max≥sum/p. Removing all neighbor staple links across all stars also gives at least this loss. No assumption required on correlations of μ if this single normalized matrix condition is verified. This is still the particular local pair-mask far observation, not physical-separated cut.

Local S² vMF variance estimate gives pointwise μ_{xα}²≤Cβ v_{xα} (indeed EΔ²≤C(1+β)² VarΔ from previous note, so Cβ=O((1+β)²)). Therefore diag M_α≤Cβ diag V_α, and trace M≤Cβ trace V, but no operator bound follows from diagonals. Conditional means can align coherently; the actual pin construction in previous §8 gives a pointwise example with E sum² of order N² versus variance N even though all fibers independent. Global shear sign symmetry centers H, not necessarily each μ_α; it can at most relate orientation-paired means and their distribution, and does not force cross covariance sums to cancel. Translation symmetry alone yields convolution matrices and reduces w=constant case to a zero-momentum susceptibility of the conditional mean field. Positivity/annealed finite local tails do not bound this susceptibility uniformly. A new actual source mechanism is needed to control the displayed quadratic form, not a stronger local S² estimate.

In the translation-grid case, V_α=v_α I, M_α translation-invariant, so on Fourier momentum k its eigenvalue is the Fourier transform of the annealed μ correlation (or centered correlation if using the sharpened version). The desired smooth zero-momentum source needs the corresponding low-k eigenvalues bounded relative to v=Σ v_α. A trace bound controls average over momenta only.

## 3. Positive ACTUAL finite-volume grouped test for many Fourier sectors/random sign weights

Assume Γ is the translation grid and geometry above, H_x nonconstant signed incident source. Let N=|Γ| and σ²=E H_x² (centered), independent x by translation. Show σ²>0: for any nonzero zero-sum c, choose one staple S_i with c_i≠0 and set all others I; taking S_i=−I gives u_i=−(m−2), u_j=m−2 for j≠i, hence signed numerator −2(m−2)c_i≠0. At all staples I numerator zero. These configurations realized by the parallel raw temporal links with other spatial pins identity, open neighborhoods positive actual Haar density. Thus each H_x nonconstant. Moreover every nonzero deterministic real w gives F_w>0: fix all variables other than staples in one weighted source neighborhood; due disjoint source neighborhoods, varying those staples changes only that H_x. Everywhere-positive actual near density and continuity rule out an almost surely constant nontrivial combination. This ensures no division by zero in the mode conclusions.

From §2 diagonal comparison, applying w supported at one site,
σ²≤(p/m²) [V_xx+M_xx]≤Cβ' v, v=Σ v_α,
with Cβ'≤C(1+β)². Hence max_α v_α≥c σ²/(1+β)². Pick that pair type α* for the identical star orientation (or evaluate all 15 actual pair loss tests). Then for EVERY real unit weight w (Σw_x²=1),
L_{α*,w}≥ v_α*/4 ≥ c σ²/(1+β)².
The lower here is absolute in the local variance scale; relative needs upper F_w bounded by σ².

Let K=Cov(H_vector) actual positive definite translation matrix. Its trace=N σ²; real orthonormal Fourier basis (cos/sin modes and constant/Nyquist as applicable) diagonalizes its real symmetric convolution. Average F_w over that orthonormal basis is σ², so at least half the basis modes satisfy F_w≤2σ². Consequently at least half of actual nonzero momentum modes enjoy
**L_{α*,w}/F_w ≥ c/(1+β)²**
on this extensive sparse selected-pair mask, uniformly N. Equivalently using random normalized independent Rademacher weights w_x=±N^-1/2, E_w F_w=σ² and at least half sign patterns have F_w≤2σ². The same selected pair lower applies to each such pattern. The weights are physically legitimate real signed elementary source sums in the actual finite lattice, not an independence assumption on the field. One can choose/verify a deterministic pattern by evaluating its actual Gram. This gives a genuine grouped positive finite-volume test, even as number of disjoint source stars grows, without using full correlation decay. If working in a nontranslation sparse set, v_{xα} vary; random-sign weights still yield Σ_α L_α,w≥¼ N^-1 trace V independent signs, so one common α maximizes the diagonal trace and the same average F_w bound with averaged local variance applies; Fourier diagonalization is optional.

This result does NOT guarantee the constant or any specified low-momentum weight. In fact a PSD translation-invariant covariance can have almost all its spectral mass in a tiny low-k set while retaining the same trace. Odd shear symmetry globally can force zero expectation but allows a rank-one covariance in the signed order parameter. Thus averaging momenta or randomizing weights is not a route to the actual registered smooth/zero-momentum source unless those weights are independently permitted by the source definition. No such substitution is made.

## 4. Why conditional independent fibers do not solve collective amplitude response

For H_w on B_α fibers, H_w=constant plus Σ_x w_x h_{1x} z_x. Conditional variances add, but conditional means of the odd terms may add coherently. The pair-pure amplitude identity H_x²=Q_x φ_x is lost on squaring a sum because of cross terms. A tilt of local squared directional features can be bounded in terms of local h1² moments, but not necessarily F_w if F_w dominated by the conditional mean field M. The source-marked amplitude/finite-tilt criterion from prior note can still be tested with a bounded coherent aggregate or two-measure Gram cost under the actual paired-source mark; its normalized response is then an independent possible route. Conditional independence of unmarked pair fibers does not imply factorization under H_w² weighting; the cross terms are precisely the missing matrix.

The previous actual pin-fiber obstruction is directly a counterexample to the pointwise analogue of wᵀM w≤C wᵀV w for coherent constant weights, though not to the ordinary annealed matrix inequality. A new actual annealed cancellation, e.g. a verified summable directional mean covariance or a source-specific divergence representation with zero-momentum cancellation, would close the displayed reduction. Neither follows from translation or shear oddness alone. No actual bound of that form for the registered weights is established here.

No full #64/#210 stencil or physical-scale contraction, and no continuum mass-gap claim.

## 5. Coherent aggregate amplitude and bounded finite conditional tilt on the proven good sectors

For the fixed extensive pair-mask type α and its B_α fibers, write globally centered H_w=M+X,
M=E[H_w|B_α], X=Σ_i X_i, X_i=a_i(z_i−E[z_i|B_α]), a_i=w_i h1_i, independent centered conditioned on B_α. Set v_i=E[X_i²|B_α], V=Σ v_i. This is the actual variance after additionally retaining all selected staple sums W; E V=¼ wᵀV_α w. For good Fourier/sign sectors with selected α* from §3, E V/F_w≥cβ>0.

There is an explicit coherent quadratic amplitude feature with no volume-dependent cost. On V>0 define
γ = E[X³|B_α]/V,
Q = X²−V−γ X,
φ = Q/V,
and set φ=0 if V=0. These are functions of actual near data and fixed pin-fiber moments; for this elementary source X and its conditional moments are explicit sums of S² directional moments. The feature is gauge neutral, conditionally centered Eφ=0, and E[X φ|B_α]=0.

**Conditional residual quadratic lower.** For any real linear subtraction λ, independence/centering imply orthogonal ANOVA:
Var(X²−λX|B_α)
 = Σ_i Var(X_i²−λ X_i|B_α) + 4Σ_{i<j} v_i v_j.
Indeed singleton terms orthogonal to distinct centered two-site products and those products orthogonal to each other. For a_i≠0, X_i²−λ X_i as polynomial in z_i has quadratic coefficient a_i², and the uniform S² vMF degree≤2 covariance lower (previous elementary note §7) gives Var≥cβ a_i⁴≥cβ v_i². For a_i=0 both vanish. Therefore for λ=γ,
Var(Q|B_α)≥cβ V².
Since X²=Q+V+γX and Q orthogonal to 1,X, exactly
E[H_w² φ|B_α]=E[X²Q|B_α]/V=Var(Q|B_α)/V≥cβ V.
Thus normalized amplitude response D=E(H_w² φ)/F_w ≥cβ E V/F_w, strictly positive on the good momentum/sign sectors. This proof does not factor the H_w² mark; it uses only independent unmarked conditional fibers and exact ANOVA with their coherent sum.

**Two-measure cost uniform in #stars.** Since |z_i|≤1 and uniform directional variance≥cβ at fixed β, |X_i|≤Cβ sqrt(v_i). For each fixed even p≤8, multinomial expansion of independent centered X_i has only terms with multiplicities≥2 and yields E|X|^p≤C_{β,p} V^(p/2) (sum each index power by Σ v_i and finite combinatorial constants). Odd lower absolute moments follow by Hölder. Hence |γ|≤Cβ sqrt V, E Q²≤Cβ V² and E X²Q²≤Cβ V³. These imply
E[φ²|B_α]≤Cβ,
E[H_w² φ²|B_α]≤Cβ(M²+V)=Cβ E[H_w²|B_α].
Integrate: for actual source mark ν=H_w² μ/F_w and lifted ordinary conditional law μ̃=dν_B dμ(·|B), both Eν φ² and Eμ̃ φ² ≤Cβ independent Γ. Therefore the exact aggregate Hellinger amplitude test from previous note gives a relative conditional loss bound from this coherent feature (without assuming conditional independence under ν). It is consistent with and weaker in constants than the already verified signed loss on good sectors, but is a genuinely positive actual two-replica amplitude-response test for a distributed source.

**Bounded conditional tilt witness.** On good sectors D≥dβ>0. Clip φ to [−K,K] and divide by K, defining ψ. Under both above lifted laws, absolute first-moment truncation error ≤Cβ/K from second moments. Thus the signed conditional amplitude response of ψ is
D_ψ=(Eν ψ−Eμ̃ ψ)≥(dβ−2Cβ/K)/K≥dβ/(2K)>0
for fixed K≥4Cβ/dβ, independent Γ. ψ is bounded by 1 and gauge neutral. Apply normalized conditional tilt r_t=exp(tψ)/E[exp(tψ)|B_α], leaving actual B marginal fixed. H_w conditional on near unchanged, and derivative at 0 of tilted near-plus-far Gram F_t/F_w equals D_ψ. Uniform bounded r_t'' for |t|≤1 gives a finite t_β>0 with F_{t_β}/F_w−1≥cβ'>0, independent #stars. This is a coherent finite conditional-tilt witness under the actual explicit elementary disjoint-star source family for its verified good weighting sectors, not a product of independent tilted source marks. It requires actual variance fraction E V/F_w; for the desired constant/low-momentum weights this fraction is exactly the unresolved coherent matrix issue. There is no inference from orientation symmetry or trace averaging to that particular mode.
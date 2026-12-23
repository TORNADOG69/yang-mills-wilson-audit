# Actual two-cut Wilson guard pressure and extensive cap locality in a retained positive seam model

## Scope
Finite, nondegenerate raw SU(2) Wilson lattice with periodic Euclidean time, two distinct spatial time cuts. The specified filtered shear source P is supported on one arc (including its allowed cut links); no elementary source substitution is made. Let O=(X,Y) be the physical cuts, h=E[P|O], F=E[h²]>0. All cap modifications below are positive and are confined to the opposite (source-free) arc; conditional on O the two arcs are independent by raw Wilson locality. Consequently h does not change under any such dressing, including its signed cancellation within the source arc. Only the normalized cut law and thus F change. If a centered source is required, we refer to the originally specified P, and any new centering under asymmetric cap perturbations needs separate justification. No proof of the full continuum mass gap or width-uniform Wilson mixing.

## 1. Exact pressure stability for arbitrary extensive interior caps behind two unchanged Wilson guards

On each time slice let N be the number of spatial links. Raw spatial configurations have compact product Haar measure. The usual time transfer kernel is
T(x,y)= exp((V(x)+V(y))/2) ∫∏_{e spatial} exp(β Re Q_e(x,y,g)) dg,
where V is the within-slice spatial Wilson exponent and g are temporal links between the slices; Re Q_e∈[-1,1]. This is a strictly positive continuous symmetric kernel. Gauge redundancy does not affect the argument: the raw kernel already includes temporal Haar integration. The integral factor lies in [e^{-βN},e^{βN}]. Let A=T^{L_s} describe the source arc (orientation Y to X); the source-free arc consists of left unchanged guard G=T^m, a core of r≥1 transitions, and right unchanged guard G=T^m. A nonnegative cap product supported entirely in the core, with integrable nonzero weight, changes the core to a nonnegative kernel K(u,v) obtained by exact conditional integration over its interior links. Its weight may couple arbitrarily many core plaquettes; no smallness, factorization, or locality of K within the core is required. No cap factor involving cut or guard links is included here. Spatial endpoint potential factors can be split exactly as in T.

The bare and dressed source-free kernels are B=G T^r G and B'=G K G. Both are positive (nonzero K means positive integral, not just pointwise nonzero on a null set). Let g(x,y)=B'(x,y)/B(x,y). Then
F_K/F = E_{ν_h}g / E_{μ_O}g,
where ν_h has density h²/F with respect to bare cut probability μ_O proportional to A(y,x)B(x,y). Exact cancellation of the forecast follows from the arc conditional independence; normalization factors of the cap product cancel from this ratio.

For a positive kernel H define its projective crossratio diameter
Δ(H)= sup_{x,x',z,z'} log[H(x,z) H(x',z')/(H(x,z') H(x',z)].
For fixed x,x', the ratio H(x,z)/H(x',z) lies in some interval [a,b] with b/a≤e^{Δ(H)}. For every nonnegative nonzero core K and every fixed output y, (H K H)(x,y)/(H K H)(x',y) is a positive weighted average of H(x,z)/H(x',z), and lies in [a,b]. The same statement applies to the bare K_0=T^r, so the variation of log g when x changes and y stays fixed is at most Δ(H). By symmetry or the analogous column ratio, variation when y changes alone is also at most Δ(H). Thus with H=G,
osc log g ≤ 2 Δ(G), and e^{-2Δ(G)} ≤ F_K/F ≤ e^{2Δ(G)}.
This is independent of cap count, strengths, and source normalization F. In particular it controls extensive small cap products without summing their pointwise log ranges. It is an exact finite actual Wilson pressure theorem, not a large-width contraction estimate.

For Wilson T, endpoint potentials cancel from the crossratio, and the pointwise temporal bound gives Δ(T)≤D=4βN. Classical Birkhoff-Hopf contraction for a positive kernel in Hilbert projective distance, with contraction coefficient at most tanh(Δ/4), yields
Δ(T^m)≤ 4 artanh[tanh(D/4)^m].
Indeed the positive-map contraction coefficient τ(H)=tanh(Δ(H)/4) for such full-support continuous kernels (sup over positive vectors; approximate point masses if needed), τ(T^m)≤τ(T)^m. If β=0 the kernel factorizes, diameter zero. An elementary independent bound, not requiring this sharp theorem, is
Δ(T^m)≤log(1+(e^D−1)tanh(D/4)^{m−1}).
To verify it, normalized row weights T(x,z)b(z)dz for any b>0 have pairwise likelihood ratio range quotient ≤e^D, hence TV ≤ tanh(D/4). This TV bound follows by maximizing E|R−1|/2 over a≤R≤b, E R=1, b/a≤e^D; extrema give (√(b/a)−1)/(√(b/a)+1). For f/g range [a0,b0], Tf/Tg is the row average of f/g with row weights T(x,z)g(z)dz, so its range stays inside [a0,b0] and oscillation shrinks by this TV. Start with f=T(·,z),g=T(·,z') and iterate. The ratio of range length to minimum shrinks at least geometrically as stated.

The sharp bound requires m of order exp(2βN) for fixed small pressure error by this crude D, since 1−tanh(βN)~2e^{-2βN}. This is precisely a width barrier. It does not give a guard of fixed physical length as N grows. Even improving to fixed-width spectral gap is not the desired uniform physical estimate.

## 2. Exact actual-source weaker diagnostic: only propagate its square mark through guards

Write W(y,x)=h(x,y)²/F. Normalize T by its Perron eigenvalue λ0 and ground function ψ>0, with π(dx)=ψ(x)² dx (norm1). The symmetric Markov kernel t(x,y)=T(x,y)/(λ0 ψ(x)ψ(y)) is taken with respect to π. Powers t^n represent original kernels by telescoping ψ and λ0 factors. The Wilson positive-semidefinite transfer property (reflection positivity, temporal convolution decomposition) implies eigenvalues λ_i∈[0,1], λ0 normalized to1, λ_i<1 for i>0 at fixed finite transverse volume. The exact conditional identities below use only symmetry/strict positivity; absolute eigenvalues may replace λ_i in estimates if PSD is not invoked.

Use this normalized kernel for all powers, write g_m=t^m, A=t^{L_s}. Define square-marked contrast kernel
D(y,x)=A(y,x)(W(y,x)−1), M=g_m D g_m.
Then the bare conditional expectation of W given core endpoints u,v is exactly
Q(u,v)=1 + M(v,u)/t^{2m+L_s}(v,u).
Derivation: cut-source arc contributes A(y,x), cut mark W(y,x), and guards g_m(x,u),g_m(v,y); integrate x,y with π. Bare core factor t^r(u,v) cancels. If caps are inside core, they merely replace the core endpoint probability by density proportional to K(u,v)t^{2m+L_s}(v,u); conditional exterior given u,v unchanged. Therefore F_K/F= E_{core,K} Q. In particular Q bounded in [1−ε,1+ε] suffices for every nonnegative core cap kernel, independently of cap count; if one permits arbitrary nonnegative K, its essential inf/sup are exactly the optimal uniform pressure bounds by indicator tilts. Actual cap products form a smaller family.

The actual F normalization gives
Tr(t^r M)=0.
Indeed the unmodified full periodic ring average of W is1. In the eigenbasis of t write D_{ij}=⟨ψ_i,D ψ_j⟩ (ground basis function here 1). Then
D_{00}=−Σ_{i>0} λ_i^{2m+r} D_{ii},
||M||²_HS=Σ_{i,j} λ_i^{2m}λ_j^{2m}|D_{ij}|².
D may be asymmetric; these formulas still hold for the real kernel with the standard conjugations, or with trace orientation as above. All powers with m,r≥1 make traces well-defined; t is compact Hilbert-Schmidt and D bounded on a fixed compact raw lattice since P is a finite polynomial source and F>0. Products involving ψ transform stay bounded since ψ has positive min.

This exposes a source-specific alternative to worst-case projective mixing. Put U=sup_x ||t(x,·)||_{2,π} and l=inf_{x,y}t(x,y)>0 at fixed finite lattice. The Markov property implies t^n≥l for n≥1. For m≥1,
||Q−1||∞ ≤ (U²/l) [Σ_{i,j} λ_i^{2(m−1)}λ_j^{2(m−1)} |D_{ij}|²]^{1/2}.
Proof: remove one t factor on each side of M and use Hilbert-Schmidt domination of operator norm and row Cauchy-Schwarz. The coefficient U²/l may itself grow rapidly with width, so this is a falsifiable finite guard criterion, not claimed physical uniform. For a chosen slow window λ≥q, split the sum into slow-slow block and its complement; the latter is at most q^{2(m−1)}||D||²_HS. Vacuum coefficient is itself constrained by exact diagonal trace cancellation above. Thus a genuinely source-specific small slow-slow square-mark block could yield pressure stability even without a blanket gap. Neither smallness nor uniform row regularity is proved for the registered source.

A less demanding weighted comparison avoids the pointwise row bound. Let ρ be the bare core endpoint probability with density proportional to t^r(u,v)t^{2m+L_s}(v,u) and Z its integral. Then
E_ρ |Q−1|² = Z^{-1} ∫ t^r(u,v)|M(v,u)|²/t^{2m+L_s}(v,u) dπ(u)dπ(v).
For likelihood L_K=(K/t^r)/E_ρ(K/t^r) (normalization chosen in the same transformed convention), E_ρ L_K=1 and
|F_K/F−1| ≤ [E_ρ |Q−1|²]^{1/2}[E_ρ |L_K−1|²]^{1/2}.
This is endpoint likelihood, not the much larger full interior cap product before integration. For actual caps it may be a practical finite test. Extensivity of cap count alone does not imply endpoint likelihood variance bounded.

## 3. Count-independent marked cap pressure in the genuine retained positive seam network

Use the earlier exact positive cyclic closed-surface model: seam variables X_i independent Haar initially, mutually compatible face-disjoint smooth optional closed objects, private raw links conditionally integrated. Each object e has k_e distinct simple disjoint seam circles; exact positive factor
K_e=1+Σ_{n odd≥3} n^{χ_e}(∏_{p∈e}r_n(β_p))∏_{i∈e} χ_n(X_i)².
Each seam belongs to at most three such objects (six incident raw plaquette faces, two per closed object). For k≥2, A_e≥4k−2 and 1≤K_e≤1+δ_e with
δ_e<.034 (.012)^{k−2} (.189)^{A−(4k−2)}
through β≤2.5, established in previous note. k=0 factors constant cancel pressure. k=1 may be arbitrary fixed positive unary reference factors, but for optional perturbed caps we can also bound their δ by .004 when A≥6 (min closed nondegenerate six faces; n3 contributes 81*.189^6<.0037; factorial tail small). Below it suffices that affected unary caps have uniformly bounded log oscillation.

Let μ_t use all fixed objects plus caps weighted K_e^t, 0≤t≤1, and arbitrary fixed single-seam reference measures (including fixed unary factors with zeros). Cap weights here are exactly those of positive restricted network at endpoints; intermediate powers are only comparison measures. Let W≥0 nonzero mark be measurable on seam subset S, fixed under interpolation. Define F_t=E_{μ_t} W, so
d log F_t/dt = Σ_{e cap} [E_{μ_{t,W}} log K_e − E_{μ_t} log K_e],
where μ_{t,W} has density W/F_t. This is EXACT normalized pressure derivative without F prefactor. W may be h² if actual source-free cut forecast is unchanged and supported on S inside this restricted model; arbitrary W on S is allowed regardless how small F_t is. The conditional Gibbs law outside S given S is the same under marked and unmarked.

For i≠j conditional TV influence has symmetric majorant
C_{ij}=Σ_{e containing i,j} δ_e/2.
In detail, changing X_j affects only incident factors; each K_e^t∈[1,1+δ_e] and the raw density ratio varying X_i lies in [(1+δ_e)^{-1},1+δ_e]. Its likelihood range quotient ≤(1+δ_e)². The TV bound proved in §1 gives TV≤δ_e/(2+δ_e)≤δ_e/2; multiple factors telescope or apply triangle one factor at a time. Unaries cancel conditional ratio. This holds with arbitrary fixed conditional surrounding values and reference measures, and uniformly t.

Define edge traversal cost 2A_e for hyperedge e (its connected raw surface contains 2A_e links, so this dominates raw distance between seam supports). Let d(i,j) be the shortest sum of such costs between sites; alternatively use actual minimal raw distance provided triangle inequality on chosen sites (choose seam representatives, costs including route to representative bounded by connected surface edge count). Define symmetric tilted matrix
C^γ_{ij}=Σ_{e∋i,j} (δ_e/2) exp(2γ A_e), γ=.0005.
Prior exact bound (k−1)(δ_e/2)exp(.001 A_e)<.018 and incidence at most three imply row sums κ<.054. Symmetry gives same column bound. For disconnected sites weighted influence paths absent.

For deterministic boundary X_S=s,s', retain conditional laws outside S. A coupled random-scan Gibbs update on outside S with maximal conditional TV coupling has disagreements p_i satisfying
p'_i ≤ (1−1/n)p_i+(1/n)(Σ_{j outside S} C_{ij}p_j+Σ_{j∈S} C_{ij}).
Start with the two stationary conditional Gibbs marginals; the coupled updates preserve each. Iterate the finite matrix recursion, whose homogeneous part contracts since row<1. In the limit p≤(I−C_{S^c,S^c})^{-1}C_{S^c,S}1. Thus for any bounded f,
|E[f|s]−E[f|s']|≤Σ_{i outside S} osc_i(f) Σ_{j∈S} Σ_{l≥1}(C^l)_{ij} + Σ_{i∈S} osc_i(f).
This uses telescoping f as configurations differ, and no claim about actual original Wilson conditional laws. Integrating s,s' against arbitrary marked/unmarked boundary distributions yields the same bound.

Suppose all perturbed cap seam variables are at weighted distance at least L>0 from S, and define b=sup_i Σ_{e cap∋i} log(1+δ_e). For the pure optional-closed catalog with k≥2 δ≤.034 and k=1 δ≤.004, b<3*.034=.102. If there are more arbitrary unary factors use their actual b. Cap f_e=log K_e has one-site oscillation at most log(1+δ_e). For i distance≥L, every influence path linking i to j∈S costs≥L. Consequently Σ_l(C^l)_{ij}≤ e^{-γL}Σ_l((C^γ)^l)_{ij}. Summing first over all cap sites then using COLUMN sums κ<.054,
|d log F_t/dt| ≤ b |S| e^{-γL} κ/(1−κ).
Integrate t∈[0,1]:
exp[−b|S|e^{-γL}κ/(1−κ)] ≤ F_1/F_0 ≤ exp[b|S|e^{-γL}κ/(1−κ)].
The number of caps can grow extensively and even without bound along a thermodynamic sequence; local incidence, b and weighted distance control the ratio. For fixed finite S, uniform geometric pressure decay; for growing S require L≫γ^{-1}log|S| or a refined site-weighted influence sum. In particular all cap locations not interacting with S through any hyperedges cancel exactly. This establishes normalized source-free pressure locality in an actual positive restricted character network, not a positive surrogate ratio.

The same argument works if fixed base seam factors have a symmetric tilted influence majorant with column and row sums κ<1 after including caps; do not assume this solely from nonbacktracking bounds. It does not establish the necessary positive network decomposition or influence matrix for full four-dimensional Wilson law. A signed core is not an allowed positive base reference. The actual registered forecast may depend on a large cut set; no assumption that it is supported on finitely many seams as cutoff grows.

## Next falsifiable tests
1. For the actual source-free arc, compute the endpoint square-mark kernel D and its slow-slow weighted block (including off-diagonal matrix elements) from registered P/cut data. A bound on scalar cap coefficient norms is not enough; the slow-square-mark sector may include scalar excitations invisible to the shear alone.
2. In actual full Wilson geometry, seek a local normalized conditional influence estimate through the private-link staple effective A factors; a volume-independent summable column influence from the cut would make §3 applicable. Present projective guard D=4βN is exponentially width-limited. No pointwise frozen exterior mixing assertion.
3. In retained seam networks, derive actual signed source insertion that remains a square norm with support S and survives cyclic cap fusion; separately compare that source Gram to the full Wilson marked law. Neither comparison is automatic.


## 4. Stronger direct relative contraction-loss comparison for two nested physical cut pairs

This is the more relevant source-normalized statement, because it cancels both pressure denominators at once. Let near and far physical cut pairs surround the same source arc, near strictly inside far, and put the entire support of P inside the near arc. The raw observations O_N and O_F need not be nested sigma-fields. Temporal Wilson Markov separation implies E[P|O_N,O_F]=h_N and hence E[h_N|O_F]=h_F, where h_N=E[P|O_N], h_F=E[P|O_F]. Let W_N(O_F)=E[h_N²|O_F], W_F(O_F)=h_F², V(O_F)=W_N−W_F≥0 by conditional Jensen. Then near F_N=E W_N and far F_F=E W_F. The actual contraction loss is ℓ_0=1−F_F/F_N=E V/E W_N.

Place unchanged guards G between the far cuts and the source-free core, and all cap factors inside that core. Conditional on far cuts, the source-bearing arc (including near cuts, source P and W_N calculation) is unchanged. Conditional on near cuts, the original P forecast is unchanged as well, by the same source arc separation. Thus h_N,h_F,W_N,W_F,V are identical functions under every admissible source-free core dressing; only the far-cut marginal changes. All equalities are for the same specified source P and period. Additional mean recentering under asymmetry is not automatic.

Let A be the far source arc transfer kernel, and form the nonnegative kernels
B_N(y,x)=A(y,x) W_N(x,y), B_D(y,x)=A(y,x) V(x,y).
They satisfy 0≤B_D≤B_N pointwise. For arbitrary nonnegative integrable nonzero K inside the opposite core,
ℓ_K = 1−F_{F,K}/F_{N,K}
    = Tr(K G B_D G)/Tr(K G B_N G)
    = E_{η_{N,K}} R_D,
R_D(u,v)=(G B_D G)(v,u)/(G B_N G)(v,u) ∈[0,1],
where η_{N,K} has endpoint density proportional to K(u,v)(G B_N G)(v,u). This cancels the partition function exactly; there is no need to bound either near or far pressure separately. If ℓ_0=0 then V vanishes almost everywhere and ℓ_K=0 for every absolutely continuous admissible cap perturbation. Dressing strictly outside the far arc cannot create positive conditional variance when it was identically zero.

For ℓ_0>0 and F_N>0 both smoothed kernels G B_D G and G B_N G are strictly positive. The same row/column interval argument as §1, now with the two nonnegative marked source kernels B_N,B_D rather than bare/dressed core kernels, gives
osc log R_D ≤ 2Δ(G).
Consequently for the original K_0 and any new K,
e^{-2Δ(G)} ℓ_0 ≤ ℓ_K ≤ e^{2Δ(G)} ℓ_0.
In particular a dressed contraction loss ℓ_K≥δ>0 yields bare ℓ_0≥e^{-2Δ(G)}δ. Only bounded projective diameter is needed, not a diameter tending to zero or error smaller than 1−q. This is stronger than applying the separate F_K/F bounds to near and far followed by subtracting their ratio from1. It preserves a small positive loss multiplicatively. Crude actual Wilson D=4βN still does not give bounded Δ(G) at fixed physical guard scale uniformly in growing width.

The exact source-specific substitute for Δ(G) is directly the variation of R_D, or an essential lower bound on R_D under the desired core endpoint mark. For all admissible arbitrary K, optimal loss bounds are essinf/sup R_D. For narrower actual cap family, the exact weighted mean is the criterion; a nonuniform small region may be harmless. Define D_L=B_D−ℓ_0 B_N. Then Tr(K_0 G D_L G)=0 by original loss normalization, and
R_D−ℓ_0 = (G D_L G)/(G B_N G).
This is the signed source contrast with POSITIVE near-mark denominator, rather than a square-mark pressure contrast with bare denominator. Its transform and spectral weighted HS expression follow §2, but division requires the actual G B_N G lower or weighted comparison. No uniform lower is inferred.

For the retained positive seam network of §3, if both near and loss marks W_N,V are fixed nonnegative functions of a common site set S under interpolation (as when exact source-free conditional separation holds), then ℓ_t=E_{μ_t} V/E_{μ_t} W_N. Its logarithmic derivative is the sum of differences of expected log K_e under the two positive marks. The same conditional boundary comparison proves directly
|log(ℓ_1/ℓ_0)| ≤ b |S| e^{-γL} κ/(1−κ)
for positive ℓ_0; no factor2 from comparing each mark to unmarked. This holds regardless small ℓ_0, and arbitrary extensive distant cap count, in the exact retained positive model only. Actual registered source signed insertion into this model and uniform full Wilson guard criterion remain unproved.


## 5. Source-specific endpoint score cost instead of full projective diameter

In the actual two-guard geometry of §4, assume ℓ_0>0, so R_D>0 on the compact raw core endpoint configuration space z=(u,v). For fixed z, consider two positive conditional laws on the exterior of the cap core (far source arc and unchanged guards): the first weights the integrated Wilson exterior by W_N(O_F), the second by V(O_F). Call them N_z and D_z. Their normalizers are G B_N G and G B_D G at the corresponding endpoints. The core cap product is absent from both; all its effects are in the endpoint law. Their likelihood ratio is exactly
dD_z/dN_z = [V(O_F)/W_N(O_F)]/R_D(z),
with ratio zero on W_N=0 (where V=0); no source support substitution is involved.

For a spatial raw core-endpoint link e, perturb it along a unit imaginary left tangent (SU2 unit quaternion metric). The only Wilson term in the unchanged exterior involving e beyond the common half spatial action is its single boundary temporal plaquette. Differentiation of the exterior integral is justified by compactness and bounded finite action and marks: W_N(O_F),V(O_F) live on the far cuts, strictly separated by m≥1, and do not depend explicitly on the core endpoint e. The common spatial potential derivative cancels from the difference of logarithmic normalizers. If s_e is the left-frame R³-valued score of the boundary temporal plaquette, ||s_e||≤β pointwise. Thus
∇_e log R_D(z) = E_{D_z}s_e−E_{N_z}s_e
              = Cov_{N_z}(V/W_N,s_e)/E_{N_z}(V/W_N).
This is an exact source-relative connected local score, involving the actual near-versus-loss marks. Orientation changes may change the score sign or rotate its frame, but not the bound; use the same orientation in both laws.

Let a_e(z)=TV((s_e)_*D_z,(s_e)_*N_z) for the local score distributions in the fixed endpoint frame. Then
||∇_e log R_D(z)|| ≤ 2β a_e(z).
For any piecewise smooth endpoint path z(t) joining z,z', set
c(z(t))=2β∫ Σ_e a_e(z(t)) |ż_e(t)| dt.
Integration gives |log R_D(z')−log R_D(z)|≤c(z(t)). As an all-endpoints sufficient condition, take coordinatewise group geodesics of length≤π:
osc log R_D ≤ 2πβ Σ_{e on both endpoints} sup_z a_e(z).
If the sum of actual local mark-difference TV were bounded uniformly in width, relative loss transfer of §4 would hold with that bound rather than the O(N) raw projective estimate. This is a specific source-dependent test on boundary temporal-plaquette statistics. A generic absolute covariance or fixed frozen-field estimate is not assumed. Gauge directions have zero derivative automatically under gauge-invariant marks, but this alone does not bound the sum.

A weaker typical-field criterion does not take sup_z or require global domination. For any coupling Γ(dz,dz') of the bare and cap-dressed near-mark endpoint probabilities η_{N,0} and η_{N,K}, choose measurable endpoint paths, for example fixed-order coordinate geodesics with arbitrary deterministic choices at antipodes. Let Good consist of pairs with path cost≤C. Then the relative loss lower bound is
ℓ_K ≥ e^{-C} ℓ_0 (1−p),   p=ℓ_0^{-1}∫_{Good^c} R_D(z) dΓ.
Proof: integrate R_D(z')≥e^{-C}R_D(z) over Good, and discard nonnegative bad contribution. To import a dressed positive loss into the bare law, reverse the two marginals and use the loss-biased bad probability of the dressed side. Thus only a source-loss-marked typical coupling is required; arbitrary rare frozen endpoint configurations may be ignored with the correct relative normalization. This formulation does not identify pressure cancellation with stationarity or absolute small bad probability. The missing actual Wilson input is precisely a coupling (or another estimate of the same marked path cost) whose C and p<1 survive width/physical limits. In the positive restricted seam network §3 already supplies direct coupling comparison without such endpoint scores; full Wilson does not yet.

# Physical twist transport no-go: fixed linkwise multipliers become TV-singular (24 Dec 2026)
Status: PROVED actual Wilson finite-volume inequalities and growing-lattice weak-coupling limit for a specified class of comparison maps. Applies both rank-two and rank-four spatial+temporal twists, no assumption of zero-action rank-four background. Does NOT bound the actual twisted partition ratio, dyonic seam posterior bias, or continuum mass gap. Shows why simple deterministic thick-background transports cannot furnish the needed normalized free-energy comparison by matching full path measures/Jensen.

## 1. Exact global relative-seam positive partition criterion
For fixed magnetic b, use root's actual double-half posterior: H_b/G_b = E_{ν_b} m_b² with ν_b the normalized squared neutral half-kernel law. Expanding the square of the character projection,
H_b/G_b = Σ_r χ_e(r) Z_{b,r}(2k) / Σ_r Z_{b,r}(2k), e=bdual,
where Z_{b,r}=Tr(U_r T_b^{2k}) positive ordinary temporally twisted partition, and r=t+s is the relative label in the actual doubled history, not the marginal latent seam t of a single half slab. This follows also from HS gluing K_t K_s giving twisted trace for relative seam. Define Z_+=Σ_{χ_e(r)=+1}Z_{b,r}, Z_−=Σ_{χ_e(r)=−1}Z_{b,r}; all positive. Then
Eν m²=(Z_+−Z_−)/(Z_++Z_−)=tanh[(log Z_+−log Z_−)/2].
Thus it suffices to bound actual parity-paired tempered partition ratios or their aggregate positive free-energy difference. E.g. a uniform pairing Z_{b,r+r0}≥e^{−δ} Z_{b,r} for χ_e(r)=+1, χ_e(r0)=−1 yields Eν m²≤tanh(δ/2). This is stronger than necessary (only aggregate required), does not assert local posterior similarity, and no such actual bound is known.
A natural candidate approach is a Haar-preserving deterministic transport of untwisted/rank-two histories to odd temporal twist histories via a smoothly distributed non-Abelian background. The following result rules out comparing full path distributions by any field-INDEPENDENT linkwise left/right multiplication, or obtaining uniformly small Jensen mean action costs from them, even if the multipliers vary on a physical scale.

## 2. Actual signed plaquette energy concentration averaged per orientation
Four-dimensional periodic torus sides L_μ≥3, V=∏L_μ, E=4V links, P=6V plaquettes, all sides tend to infinity at fixed physical aspect ratio; β→∞ (in particular admitted AF β~log(1/a)). Twist represented by closed Z₂ plaquette cocycle s, Boltzmann measure P_s(dU)=Z_s^{-1} exp(−β E_s(U))dHaar, E_s=Σ_p [1−s_p Re U_p]. Ordinary positive twisted Wilson path integrals have this form. Any twist class has standard sparse stack representative, each nonzero orientation μν stack fixed in its two coordinates, extending all other coordinates. Number Q of negative plaquettes obeys Q/V≤Σ_{μ<ν}1/(L_μL_ν)≤6/L_min². Center-link multiplication changes representative by coboundary and preserves Z_s and all signed plaquette energies correspondingly; use sparse representative for lower bound, applicable to any cohomologous choice.
Take reference U_e=I and each link within Haar geodesic radius r=(1+β)^{-1/2}≤1. Haar cap volume at least c0 r³ with c0=8/(3π³), as earlier cap inequality. Any positive plaquette product has angle≤4r by bi-invariant telescoping, energy≤8r²; negative plaquettes energy≤2. Thus E_s≤2Q+8P r² throughout product cap, giving
Z_s≥c0^E r^{3E} exp(−β[2Q+8P r²]).
f(β)=log Z_s convex, f(0)=0, f'(β)=−E_{P_s} E_s; hence −f'(β)≤−f(β)/β. Divide by V:
E_{P_s}E_s/V ≤ 2Q/V +48/(1+β) +[4 log(1/c0)+6log(1+β)]/β
≤ ρ :=12/L_min² +48/(1+β)+[4 log(1/c0)+6log(1+β)]/β.
Translation of a cocycle on torus is cohomologous (can slide standard stacks by center coboundaries). Combining any lattice translation with suitable fixed center-link sign change preserves P_s and maps signed plaquette energies equivariantly. Thus each orientation μν has constant expected deficit across its V plaquettes. Nonnegative deficits then imply each a_p:=E_{P_s}[s_p Re U_p]≥1−ρ, uniformly all p and all twist classes. This is only mean local energy, not probability all fine plaquettes small. Along physical AF scaling ρ→0 even for rank-four twists; no zero-action rank-four assumption.

## 3. Exact gauge-average formula for field-independent left/right transport
Let s,s' distinct twist cohomology classes, τ=s's their nontrivial closed cocycle. Consider ANY field-independent linkwise map Φ with fixed SU2 half-edge multipliers h_{v,e}, i.e. for positively oriented edge e=(v,w),
Φ(U)_e=h_{v,e} U_e h_{w,e}^{−1}.
Multipliers can be arbitrary functions of position, β, sizes, twists, including thick smooth rotations; not of actual U. Reverse oriented edge swaps the two half-edge matrices. This map is bijective Haar-measure-preserving.
For oriented plaquette p, at corner v let H_{v,p}=h_{v,e_prev}^{−1} h_{v,e_next}, where incoming/outgoing edges along oriented boundary. Cyclic product expression inserts H between original link matrices. Gauge-rotate original U by independent Haar g_v (source law invariant). At each corner H→g_v^{-1} H g_v; average independently gives scalar Re H times identity by SU2 Schur. Thus for each fixed U,
E_g Re[Φ(g·U)_p] = c_p Re U_p, c_p=∏_{v∈p} Re H_{v,p}∈[−1,1].
Distinct plaquette vertices guaranteed by nondegenerate lattice. In particular expected action difference under source is exactly
E_{P_s} β[E_{s'}(Φ U)−E_s(U)] = β Σ_p a_p d_p,
d_p=1−τ_p c_p≥0.
This exact formula exposes that gauge orientation averaging of a fixed background cannot generate cancellations among plaquettes.

## 4. Topological lower bound on bad corner plaquettes and deterministic variational cost
Set ε0=1/20, δ=arccos(1−ε0)<π/8. A plaquette is bad if d_p≥ε0. If p good, τ_p c_p>1−ε0>0, so sign(c_p)=τ_p and every corner |Re H_{v,p}|>1−ε0. The projective distance of its two half-edge multipliers is then <δ (SU2 metric modulo center). 
At a vertex not touching any bad plaquette, every pair of incident half-edges of distinct coordinate axes occurs as a plaquette corner (all adjacent plaquettes good). The corner graph on eight half-edges is complete multipartite by four axes, diameter two. Fix one reference half-edge h_v. Every other half-edge has projective distance <2δ to h_v by triangle along at most two corners. Choose sign z_{v,e}=±1 so ordinary SU2 distance d(z_{v,e}h_{v,e},h_v)<2δ. For any corner, these signed-aligned matrices are at distance <4δ<π/2, so their relative Re>0; hence sign Re H_{v,p}=z_{v,e_prev}z_{v,e_next}. At bad-adjacent vertices assign arbitrary half-edge signs. Define link cochain l_e=z_{v,e}z_{w,e}; for any plaquette none of whose vertices touch a bad plaquette, sign c_p=(δl)_p=τ_p. Thus q=τ δl is a closed cocycle in the same nontrivial class as τ, supported only on plaquettes touching a vertex of some bad plaquette.
A nontrivial 2-cocycle evaluates −1 on some coordinate 2-torus orientation μν. By closedness all parallel μν tori at each fixed complementary coordinates have same evaluation (product cubes between tori). Each must contain at least one negative q-p, so support size≥L_ρL_σ≥L_min². A bad plaquette touches 4 vertices, each vertex belongs to 24 plaquettes, hence q support ≤96 |B| where B bad plaquettes. Therefore |B|≥L_min²/96. 
With a_p≥1−ρ and eventually ρ<1/2, expected action cost of any such deterministic transport is ≥β(1−ρ) ε0 |B|≥ β L_min²/(3840). In particular diverges faster than merely β along physical scaling. This is the exact expected-cost lower, not a free-energy lower. The variational identity
Z_s'/Z_s=E_{P_s} exp(−β[E_{s'}(ΦU)−E_s(U)])
holds; Jensen gives upper bound log(Z_s/Z_s') by this mean cost, but no small bound can result from the mean cost of these maps. Huge entropy cancellation may still make actual partition ratio near1. No contradiction to confinement or B1.

## 5. Stronger full-measure transport obstruction: TV→1 uniformly
Choose greedy vertex-disjoint subset B' of bad plaquettes; each conflicts via vertices with at most 96 candidates incl itself, so m=|B'|≥|B|/96 ≥L_min²/9216. Test observable
A(U') = m^{-1} Σ_{p∈B'} [1−s'_p Re U'_p] ∈[0,2].
Under true target P_s', E A≤ρ by §2, so Pr(A≥ε0/2)≤2ρ/ε0.
Under pushforward Φ_*P_s, exploit original gauge invariance by first drawing U∼P_s and independent Haar g_v; gU has same law. For fixed U and p∈B', target deficit of Φ(gU) has conditional mean (by §3)
1−τ_p c_p (s_p Re U_p)
= d_p+τ_p c_p (1−s_p Re U_p)
≥ ε0−(1−s_p Re U_p).
The average original source deficit across B' has expectation≤ρ, hence ≤ε0/4 except probability ≤4ρ/ε0. On this event conditional mean of A≥3ε0/4. The transformed plaquette deficits for p∈B' depend only on their disjoint vertex gauge variables, independent conditional on U and bounded [0,2]. Hoeffding gives Pr_g(A<ε0/2 | U)≤exp(−m ε0²/32). Consequently
TV(Φ_*P_s, P_s') ≥1−6ρ/ε0−exp(−m ε0²/32)→1
uniformly in all deterministic half-edge multipliers, even depending on β and torus sizes. Hellinger affinity ≤sqrt(1−TV²)→0. This is an actual torus weak-coupling/growing-volume no-go under physical AF scaling, not fixed-lattice Laplace-only. It rules out matching the full positive twisted path measures by any such field-independent linkwise background multiplication. It also applies to a randomized family if the random choice is retained as observation with same reference choice (joint laws), but marginal random-mixture TV is not asserted. Jensen mean cost lower applies averaged over independent choice.
 
## 6. Scope and useful next test
This does NOT say conditioning or a configuration-dependent gauge-covariant map cannot control physical seam free energy. Indeed a map using actual coarse frames/relative holonomies circumvents the independent gauge averaging in §3 precisely because multipliers depend on U equivariantly; then Jacobian/reference law and entropy must be analyzed. Nor does full-path TV→1 imply normalized partition-function separation, since two very different measures can have equal free energies (and likelihood-ratio exponential average may be dominated by rare events). The result rules out deriving the desired tiny seam free-energy difference via small expected action/Jensen or high full-path affinity of any fixed half-link rotation interpolation, even if one spreads center twist smoothly over physical distances. A genuine nonabelian route must use configuration-dependent gauge-covariant coarse transport with correct conditional entropy, or compare normalized coarse partition pressures directly, not bare deterministic rotations. No actual H_b/G_b suppression, B1 or continuum proof.


## Checkpoint review, 10:31 UTC
Independent proof audit passed within the fixed-field-independent transport scope only.


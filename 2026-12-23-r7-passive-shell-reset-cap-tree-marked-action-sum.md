# Passive-shell marginal reset: exact remote marked cancellation and bounded action sum on actual Wilson cap trees
A restricted interacting Wilson geometry with genuinely changed exterior/shell marginal, not same-shell hybrid. Uses previously audited cap-annulus exact kernel and cross-ratio lemmas. Not arbitrary overlapping 4D Wilson lattice or physical #64/#210 cut.

## 1. Exact Markov cancellation and variance ratio derivative
Let actual finite positive law μ_t on interacting graph, source P (local), observation V_s for reading s=n,f. Perturbation H_t (or real differentiable action derivative Ḣ_t) supported in remote component separated from P by V_s. If conditional factorization makes distribution of P|V_s unchanged for ALL t, then f_s(V_s)=E_t[P|V_s] is fixed. Its centered variance D_s(t)=Var_t f_s, center may change with marginal. Exact
d log D_s/dt = −(E_{ρ_s} Ḣ_t−E_{μ_t}Ḣ_t), ρ_s=(f_s−E_t f_s)² μ_t/D_s,
when D_s>0. Hence ratio derivative only −(E_{ρ_f}Ḣ−E_{ρ_n}Ḣ), thermal background cancels. Crucially no normalization penalty for tiny D: marks are probability laws depending only observations. If relevant core C contains both observations, for ANY remote local action term H_z
|E_{ρ_f}H_z−E_{ρ_n}H_z| ≤ osc E_{μ_t}[H_z|C].
Both marks merely reweight C, conditional remote law same. This is exact positive marked cancellation, not a generic claim osc decays. A remote region with conditional partition constant in core contributes zero exactly.

Concrete zero case on actual lattice: pendant connected region shares only a set of boundary links forming a tree/forest, no other active coupling; its conditional partition integrates all its other links with gauge-invariant plaquette weights. For any assignment of shared tree link values, site gauge can transform to identity on every tree edge; Haar covariance gives partition independent of those values. Thus changing arbitrary pendant couplings changes only scalar normalizer, conditional effective shell action constant. This requires no shared loop holonomy or additional fixed boundary links. It does not hold for genuine loop/cap attachments.

## 2. Actual cap tree with annular sheets
Use previous marked-cactus-caps-weighted-normalized-covariance.md exact original Wilson motif: disjoint cap plaquette loops, tree skeleton, annular sheets with link-disjoint interiors and shared cap boundaries only, all other plaquette couplings zero. Bounded sheets per edge M. Integrating interior gives normalized central kernel per sheet
K_e(H,G)=Σ_{n≥0} a_n χ_n(H)χ_n(G), a_n=Π_{p in sheet} r_n(p),
times scalar Π_p z_p; multiply sheet factors for parallel sheets. Cap-local normalized law Haar with class weight. Actual joint cap law ∝ product edge kernels × onsite weights. Positive kernels by integral, bounded ratios if sheets large enough. This is a restricted interacting gauge geometry, not abstract replacing general surfaces.

Take core C connected subtree containing source/observation cap path. All perturbed couplings lie in remote branches disjoint core. For each reading V_s require it separates its P_s support from ALL perturbed branches; e.g. chain source at 0, V_n cap k, V_f cap m>k, perturb beyond m. Then conditioning on cap cut leaves source-side law unaffected by remote right messages. Exact f_s fixed, as §1. More generally include all attachment articulation cap variables in each observation if needed. If observation does not separate, local conditional forecast can change and this proof does not apply.

## 3. Positive path from canonical Wilson to annealed mixture, per-face derivative small
Canonical b_c=β(1+pε), narrow mixture w_mix(E)= (1−p)e^-βE+p e^-β(1+ε)E. Use POSITIVE LINEAR interpolation of unnormalized weights
w_t=(1−t)e^-b_c E+t w_mix(E).
Endpoints actual desired; avoids requiring fractional log interpolation preserve positive Fourier coefficients. Each central weight convex mixture Wilson couplings in [β,β(1+ε)], normalized character multiplier r_n(t) likewise positive mixture of Bessel ratios, bounded by r_1(B)^n, B=β(1+ε). Actual action derivative u_p=−dot log w_t (sign immaterial). Since w_mix/w_can=e^{ψ(βε E)}, 0≤ψ≤C(βε)^2 E² and βε≤C fixed, |u_p(E)|≤C(βε)^2 E². Under normalized single-face central law w_t/z_t,
E|u_p|≤C ε²,
because each mixture component has E E²≤C β^-2 by elementary radial Haar integral (same #36 one-face bound). Thus normalized coefficient derivative
|dot r_n(t)|=|Cov_{w_t}(χ_n/d_n, u_p)|≤2 E|u_p|≤C ε²
uniform n (|χ_n|≤d_n). No global correlated Wilson moment needed here; this is single-face central integral used in exact annular representation.

For β≥1, r1(B)≤exp(−c/β) with constants if ε≤C/β. Proof 1−r1=E_B E; SU2 Haar t=cosθ density proportional √{E(2−E)}, tilted e^-B E. After scaling y=B E, mass y∈[1,2] bounded below for B≥2 (normalization upper C, interval lower c), hence E E≥c/B. B bounded [1,2] adjust. Bessel ratio monotonic in order yields r_n≤r1^n (previous audit). Put ρ=e^-c/β.

Sheet area A_e≥Cβ: normalized kernel deviation
b_e=||K_e−1||∞≤Σ_{n≥1}(n+1)² ρ^{n A_e}≤C ρ^{A_e}.
Choose C large so b_e≤b0<1/3 and product of ≤M sheets similarly positive with ratios R_e bounded, Dobrushin TV contraction q_e=(R_e−1)/(R_e+1)≤C_M ρ^{A_e,min}<q0<1. This holds all t even if different subset faces/branches perturbed and others canonical/mixture endpoints, since same central bounds.

Differentiating normalized kernel for sheet, only perturbed faces contribute (at most A_e), and using derivative absolute normalized r_n:
||dot K_e||∞≤C ε² A_e Σ_{n≥1}(n+1)² ρ^{n(A_e−1)}≤C ε² A_e ρ^{A_e−1}.
Thus normalized log-edge action derivative osc≤C ε² A_e ρ^{A_e−1}, summed over parallel sheets. Scalar derivative Σ dot log z_p from each sheet EXACTLY cancels marked expectation difference since constant. All sheet interior action derivative in effective cap law equals derivative of its integrated kernel (conditional expectation of score); no hidden discarded connected term. For very unequal sheet areas use sum of A_s ρ^{A_s−1}≤M sup_A≥A_min Aρ^{A−1}. This is small even with many remote sheet plaquettes.

## 4. Remote cap-local face score and path oscillation
Conditional cap law along tree after integrating side branches is a true Markov chain; adjacent-cap conditional Y|X with positive onsite endpoint messages has pair TV≤q_e and density ratios ≤R_e². For onsite cap u_v=−dot log w_t, normalized base moment ≤C ε². Under bounded degree Δ and edge ratio R≤R0, ANY conditional cap distribution given incoming parent and/or other neighbor one-site messages has density relative normalized onsite measure bounded by R0^Δ (or fixed constant), since likelihood factors range ratio R. Thus E conditional |u_v|≤C ε² independent volume, all t.

For direct incoming parent X, compare X=x vs x': conditional density ratio over Y max/min≤R_e², so
|E[u_v|X=x]−E[u_v|X=x']|≤(R_e²−1) E[|u_v||X=x']≤ C ε² q_e,
since R uniformly bounded. Unlike TV times sup, uses single-face expectation. Along earlier path from core articulation z to parent compose oscillation contraction q on true conditional kernels (side branch messages absorbed). Hence
osc E[u_v|core] ≤C ε² Π_{e on path(z,v)} q_e.
For normalized edge score H_e=−dot log L_e involving adjacent caps, conditional-mean osc at edge parent ≤2||H_e||∞ after subtract scalar, ≤C ε² A_e ρ^{A_e−1} (sum sheets). Transport along earlier path from core to parent contributes product of its q_e. Therefore each remote term variation bounded without source support/amplitude normalization. If perturbation cap weights arbitrary positive not Wilson mixture, replace moment bound by appropriate local E|score|; no automatic ε².

## 5. Sum over remote branches, true near/far ratio
Assume tree degree≤Δ fixed, finite core size (#attachments B_core), all sheets area≥A_min and q_e≤q*, with (Δ−1)q*<1. Then sum over remote cap scores ≤C B_core ε² q*/(1−(Δ−1)q*) (root children count absorbed). Sum remote edge scores ≤C B_core ε² [sup_{A≥A_min} Aρ^{A−1}]/(1−(Δ−1)q*). For d=chain degree2 no branching issue; polynomial growth alternative. At fixed weak β, finite constant independent length/volume and tiny source variance. If A_min≥C β logβ (C sufficiently large for q*≤β^-κ), then Aρ^A decreasing on that range and sheet bound ≤C ε² β logβ ·β^-κ. For ε=Oβ^-1, derivative ratio defect ≤C B_core β^-1−κ logβ, summable along beta ladder if B_core fixed. Cap term even smaller. For fixed β≤2.5 earlier area≥4 enough for q* small with limited sheets; choose longer if branching. All estimates uniform interpolation t and actual weights.

Apply §1 exact marked ratio derivative. Sum conditional osc bounds yields |d log(D_f/D_n)/dt| ≤ above (factor2 harmless). Integrate t∈[0,1], volume-free relative shell marginal drift. Need D_s>0 at one endpoint: since f_s fixed nonconstant on common positive-support cap law, all t nondegenerate; no tiny variance lower needed for derivative. Also can bound individual D_s logs by comparing mark vs ordinary measure same osc. This genuinely changes remote passive/observed cap marginal rather than holding shell fixed, in a restricted actual interacting gauge model. Source P arbitrary real bounded core function (including cap-local shear-like character) with no source coefficient norm assumption, but not actual #64 stencil under full Wilson lattice.

## 6. Limitations and explicit obstruction
For arbitrary full 4D Wilson lattice, remote conditional partition depends on many boundary loop degrees, no single-cap separator, and no verified normalized conditional TV decay at weak coupling. Conditioning near/far cut may not isolate source from all perturbed exterior branches due to topology/observation partiality. If f_s changes, internal covariance term in ratio derivative remains; cap shell argument only handles genuine separator. Even if each local conditional reset stable, shell marginal can drift dramatically: toy shared fair bit H_i=h, source P=q·1{h=+} with q observed independent, perturb εΣ h_i. Conditional fine law given shell h unchanged exactly; global shell reweights h, projected forecast norm decays like exp(-4ε M). Or choose observation includes h, source P=h, D=Var(h) suppressed; conditional forecast h unchanged, shell drift alone. Positivity and local per-site action smallness insufficient absent remote mixing or exact tree gauge cancellation. This toy is not actual Wilson, but demonstrates logically why same-shell reset cannot prove full global reset. Our bounded-sum theorem relies on actual restricted annulus factorization, not assumed for Balaban regional histories or full lattice. Physical M53/continuum gap unresolved.

### Actual neutral loop-shell drift example
Even one loop attachment is not exactly gauge-invisible. Let shared cap H have Haar base, remote cap G with normalized Wilson onsite coupling γ, one annulus of area A and coupling B. Integrating G gives message m_γ(H)=Σ_n d_n r_n(B)^A r_n(γ) χ_n(H), Haar mean1. At γ=0 message1; γ>0 nonconstant. Take unchanged physical center-even shell observable f(H)=χ_2(H). Since χ_2²=χ_0+χ_2+χ_4, its variance in shell law m_γ dH equals
1+d_2 r_2(B)^A r_2(γ)+d_4 r_4(B)^A r_4(γ)−[d_2 r_2(B)^A r_2(γ)]².
For small γ>0, r_2(γ) positive order γ² and r_4 order γ⁴, so variance differs at leading positive order γ². Source conditional forecast f(H) unchanged (indeed deterministic given shell), yet remote interaction changes neutral shell marginal and variance. This is an actual finite Wilson annulus motif, not abstract bit model; it establishes only failure of exact shell cancellation for loop attachments, not failure of uniform mixing/bounded derivative in this geometry. The latter is precisely what §4–5 do provide.

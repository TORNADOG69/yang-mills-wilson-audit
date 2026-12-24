# Lane C: full-cut source retention, relative to the filtered innovation

21 December 2026. Track 3 of the 21 Dec spec ("collective source retention"). Builds on draft #281 (low-energy site-local pilot compactness), #282 (same-period quotient derivative), #209/#210 (filter, ordered limits). Main unchanged. No mass gap claimed.

**How this bears on β≈1 and the continuum limit.** Every statement holds at every β and the errors vanish as a→0 at fixed physical scale; nothing here is a strong-coupling or Gaussian-only result (Prop. OS is a labelled model remark). Only Lemma FP uses SU(2)-specific geometry (S³). Theorem VR and Theorem RA hold for U(1) as well, so by the abelian obstruction (#232 Follow-up 10) none of this can close the gap alone. Its role is to show that the o(a) issue does not arise for the physical-b innovation under neighbour-measurable classes, and that on the actual ring track 3 leads to a reverse unequal-arc quotient of the same type as track 2's. **Integrator focus test (21 Dec): this note FAILS the β≈1 test.** It is kept as a draft only as a record that microscopic retention is empty.

**Status labels.** PROVED = complete argument here, checked by `check_lane_c_retention_20261221.py`. CONDITIONAL = proved from a named hypothesis. OPEN = named, not proved.

**Summary.**
1. PROVED (Theorem VR). In #281's own setting (actual finite SU(2) physical transfer, its ground Doob path, a state W=ψf in the band 0≤H−E0≤Λ), retention on the *entire* cut slice, every link and every color at once, is automatic: the forecast of f(U) from the two neighbouring slices already has error at most (1−e^{−2aΛ})‖W‖². Every #281-type conditional fiber projection whose range contains functions of the neighbouring slices (for #281's own Π_e, after keeping degree-0 terms on bad pins and outside the cap z>R instead of zero) inherits this bound, for every truncation degree L≥0, with no R, L, β or aβΛ conditions and no volume or cutoff dependence.
2. PROVED (Corollary VR-b). Applied to the **physical-step filtered innovation** w_b=(1−T̂^{b/a})x of a band vector x (b fixed in physical units; this is the vacuum-sector form of the innovation in F and D(u+b)≤qD(u), not the actual registered source, which is not band-limited), the retention error is ≤(1−e^{−2aΛ})‖w_b‖², i.e. relative to the innovation, not the total norm, and →0 in the continuum limit. The o(a) obstruction named at the end of #281 concerns only the **one-lattice-step** innovation; for that one the neighbour forecast keeps only a fixed fraction in the Gaussian model (exact value 1/2 in the limit, Prop. OS), and numerically also for generic reversible chains. Nothing is proved for Wilson there.
3. PROVED (Theorem RA). On the actual finite-period ring with the marked forecast m=J/K of #282, the same one-step retention is an *exact unequal-arc quotient*: the retained norm equals Z^{−1}∫|TJ|²·T^{H−1}/T^{H+1}. The identity is exact. A lower bound on retention then follows, via Cauchy–Schwarz, from a bound on a reverse unequal-arc quotient Q of the same type as #282's K_θ/K problem (track 2). Q is not the same object: it has weight |TJ|² and arcs H±1. This is the exact version of #282's remark (§4) that the one-step forecast has marginal K_{H−1}K_{H+1}/Z.
4. PROVED (Lemma FP). The exact conditional single-link law in the Wilson Gibbs measure (von Mises–Fisher on S³=SU(2), any concentration κ≥0) has Poincaré constant ≤1/3 (unit-speed generators), uniformly in κ, including small-κ "bad pins". Hence one whole color of a cut is retained up to (1/3)Σ_{e∈color} E|∇_e·|² on any Gibbs-type law, on the ring included (Prop. FC). This replaces the good-pin/bad-pin split and the tail terms of #281 §2–3 by a single exact gradient bound.
5. OPEN. What is left of track 3 is not microscopic approximation. It is (i) the passage from vacuum-sector band vectors to the finite-period thermal marked readings (equivalently the unequal-arc quotient in Theorem RA), and (ii) a physical lower response by a *fixed, cutoff-independent* pilot family. Microscopic retention, by itself, carries no gap information (Remark after VR).

## 0. Setting and notation

Finite isotropic SU(2) Wilson action at fixed cutoff and spatial volume, temporal gauge. Physical transfer between time slices T=MKM, with K(x,y)=Π_e exp((β/2)Re tr(x_e y_e^†)) the temporal-plaquette kernel (unprojected; on gauge-invariant functions it agrees with the gauge-projected physical transfer, as in #281 §1) and M the half spatial action multiplier. λ is the Perron root, ψ>0 the gauge-invariant Perron vector, T̂=T/λ=e^{−a(H−E0)} with a the lattice spacing in physical units, π=ψ²·Haar. T̂ is a positive operator (reflection positivity). The Doob kernel

    p(x,y) = K(x,y) M(x) M(y) ψ(y) / (λ ψ(x)),    Pf(x) = ∫ p(x,y) f(y) dy,

is a Markov kernel, reversible for π, and ⟨ψf, T̂ ψg⟩ = ⟨f, Pg⟩_π. The stationary vacuum path (the "ground Doob path" of #281) has consecutive slices …,V,U,Y,… (Y is a slice; W always denotes the state ψf); the stationary three-slice law used in #281 §2 (#278) is the law of (V,U,Y). Its U-marginal is π and E[g(U)|V]=(Pg)(V).

Band: W=ψf with spectral support of H−E0 in [0,Λ]. Then e^{−aΛ}≤T̂≤1 on W.

## 1. Theorem VR (PROVED): vacuum-sector retention on the full cut is automatic

For any f∈L²(π),

    E Var( f(U) | V, Y ) ≤ E Var( f(U) | V ) = ‖f‖²_π − ‖Pf‖²_π = ⟨W, (1 − T̂²) W⟩.      (VR)

If W is in the band, the right side is ≤ (1 − e^{−2aΛ}) ‖W‖².

*Proof.* Conditioning on more information lowers the averaged conditional variance: E Var(X|G) = E X² − E(E[X|G])² is decreasing in G (Pythagoras for nested conditional expectations). With G=σ(V) ⊂ σ(V,Y) and E[f(U)|V]=Pf(V): E Var(f(U)|V)=‖f‖²−‖Pf‖². Reversibility and the Doob identity give ‖Pf‖²_π=⟨W,T̂²W⟩. On the band T̂²≥e^{−2aΛ}. ∎

**Consequence for #281's projections.** Let Π be any orthogonal projection in L²(three-slice law) whose range contains every σ(V,Y)-measurable function. #281 §2–3's conditional fiber projection Π_e has coefficients that are "arbitrary functions of the frozen data", and the frozen data contain the neighbouring slices. But #281 sets the approximant to zero on bad pins and outside the cap. Its range therefore contains the σ(V,Y)-measurable functions only after one keeps the degree-0 (frozen-data-measurable) terms on those events: on bad pins, and outside the cap z>R on good pins too. Define Π_e⁺ as the orthogonal projection onto the closure of Range Π_e + L²(σ(V,Y)), and the one-color tensor version and every truncation degree L≥0 the same way. Degree 0 alone already achieves the bound, so #281's fiber-polynomial structure plays no role here: the result is a forecasting bound. "No cutoff dependence" means beyond the explicit factor 1−e^{−2aΛ}. Enlarging the range can only lower the error, and #281's tail term disappears. Since E[f|V,Y] lies in the range,

    ‖ f − Π f ‖² ≤ ‖ f − E[f|V,Y] ‖² ≤ (1 − e^{−2aΛ}) ‖W‖².

The bound is uniform in volume, cutoff and β. It needs no bad-pin tail, no R, no L and no aβΛ restriction. It holds on the **whole** cut slice at once, so the "growing physical cut cardinality costs m" limitation of #281 §3 does not arise for norm-relative retention.

**Corollary VR-b (PROVED): relative to the filtered innovation.** Let x be any band vector and b>0 fixed in physical units. The filtered innovation w_b=(1−T̂^{b/a})x (and every vector T̂^{s}(1−T̂^{b/a})x that enters the filtered reading G(n)=∫λ^{n−b}(1−λ^b)²dν of #210) is again in the same band, by spectral calculus. (Here "physical units" for b and Λ presuppose a scale-setting a(β), which is itself gap-type information.) Applying (VR) to w_b itself (Π acts on the function w_b/ψ of the slice U, norms in L²(π)),

    ‖ w_b/ψ − Π(w_b/ψ) ‖² ≤ (1 − e^{−2aΛ}) ‖ w_b ‖².

So the error is relative to the actual innovation's own norm and tends to 0 as a→0 at fixed physical Λ. No o(a) error estimate is needed, because one approximates the innovation vector directly instead of approximating the source and then differencing.

**Remark (why this carries no gap information).** E[f|V,Y] is just the time-shifted forecast from adjacent slices. Retention by σ(V,Y)-measurable or fiber-polynomial classes therefore says nothing about whether the slow part of the shear is visible to a *fixed physical* observable. Any useful lower-response statement must use a cutoff-independent pilot family (OPEN (ii) below). This is the precise sense in which #281 §4's "collective retained variance … and a physical lower response" is the real remaining issue.

### Prop. OS (PROVED, exact Gaussian model): the one-lattice-step innovation is different

The one-step innovation ι_1=f(U)−Pf(V) has ‖ι_1‖²=⟨W,(1−T̂²)W⟩=O(aΛ)‖W‖², the scale #281's last paragraph refers to. Its retained fraction by σ(V,Y) is exactly

    1 − E Var(f(U)|V,Y) / E Var(f(U)|V).

For a stationary Gaussian AR(1) chain with one-step correlation ρ=e^{−aω} (one free mode), Var(U|V,Y)/Var(U|V)=1/(1+ρ²)→1/2 as a→0. So neighbour forecasts retain only about half of ι_1, and an o(1) relative error for ι_1 really does need within-fiber structure. This is a model computation, not a Wilson statement. It shows that the "o(a)" concern of #281 is correct for ι_1 and irrelevant for the physical-b innovation of Corollary VR-b.

## 2. Theorem RA (PROVED): on the actual ring, retention is an unequal-arc quotient

Use #282's notation, with T the gauge-projected physical transfer so that Z=Tr T^{2H} is the physical ring partition function (the identity itself holds for any symmetric T with positive entries): even ring of P=2H slices, cuts U=U_0 and U'=U_H, K=T^H, J=T^sAT^r with s+r+ℓ=H and A the registered mark in a cell of length ℓ, μ=K²/Z the two-cut law (Z=Tr T^{2H}), m=J/K. Let U_1 be the slice next to the left cut (either neighbour gives the same value, since the ring law itself is unmarked; the left side below is an expectation under the ring path law). Under the ring path law,

    E_μ[ m | U_1, U_H ] = (TJ)(U_1,U_H) / T^{H+1}(U_1,U_H),

and

    ‖ E[m | U_1,U_H] ‖²_μ = Z^{−1} ∫ |TJ|²(Y,U') · T^{H−1}(Y,U') / T^{H+1}(Y,U') dY dU'.      (RA)

Also ‖m‖²_μ = Z^{−1}‖J‖²_HS.

*Proof.* The (U_0,U_1,U_H) marginal is T(U_0,U_1)T^{H−1}(U_1,U_H)T^H(U_H,U_0)/Z, so U_0 given (U_1,U_H) has density T(U_1,U_0)T^H(U_0,U_H)/T^{H+1}(U_1,U_H) (T symmetric). Multiply by m=J/T^H and integrate: the T^H cancels, leaving (TJ)/T^{H+1}. The (U_1,U_H) marginal is T^{H−1}T^{H+1}/Z. ∎ (Checked exactly by brute force over all ring paths.)

Consequences.
- H≥2 is needed (at H=1, T^{H−1} is a delta and Q below is undefined).
- Centred form. E_μ m = Z^{−1}Tr(J^T T^H) is a trace on the same ring, and the retention that matters is the centred fraction (‖E[m|U_1,U_H]‖² − (E m)²)/(‖m‖² − (E m)²). It can be much smaller than the uncentred one (0.11 vs 0.76 in one random case found in review). Both numerators come from (RA) and one trace.
- The (uncentred) retained fraction of the actual marked forecast under one-step forecasting on the same ring is ρ_1 = ∫|TJ|²T^{H−1}/T^{H+1} / ‖J‖²_HS. Conditioning additionally on U_{−1} can only increase it (Theorem VR's monotonicity), so ρ_1 is a lower bound for two-sided neighbour retention.
- Cauchy–Schwarz gives ρ_1 ≥ ‖TJ‖⁴_HS / ( ‖J‖²_HS · ∫|TJ|² T^{H+1}/T^{H−1} ). The numerator ‖TJ‖²_HS=Tr(T^rA^T T^{2s+2}AT^r) (the transpose matters for a nonsymmetric mark) is a trace of period P+2=2H+2, so its ratio to Z=Tr T^{2H} mixes periods. The only non-trace object is the reverse quotient Q=∫|TJ|²·T^{H+1}/T^{H−1}. A bound Q ≤ (1+ε)λ²‖TJ‖²_HS would give ρ_1 ≥ (1+ε)^{−1}‖TJ‖⁴_HS/(λ²‖J‖²_HS‖TJ‖²_HS), i.e. thermal retention as good as the vacuum one up to ε and the trace ratio.
- Q is of the same type as #282's marked denominator ∫|J|²K_θ/K (a positive extra transfer factor divided by the plain arc, weighted by a marked square), but not the same inequality: Q has weight |TJ|² and arcs H±1, while #282 has weight |J|² and the same arc with a weakened face. The Q bound is only sufficient (via Cauchy–Schwarz). RA retains m itself, uncentred; per VR-b and OS the innovation is what matters, and the centred fraction can be small. #282 §3's abstract two-state counterexample shows that positivity, bounded insertion and trace controls alone cannot bound such a quotient, so any proof must be Wilson-specific. This is #282 §4's "unequal-arc geometry" remark (the one-step forecast marginal K_{H−1}K_{H+1}/Z), made exact for retention; credit #282 for the observation.

## 3. Lemma FP (PROVED): κ-uniform Poincaré constant 1/3 for the exact link conditional law

In the Wilson Gibbs measure (on the ring, on the three-slice law, or on any finite box), the conditional law of one link q∈SU(2)≅S³ given all other links is μ_κ(dq) ∝ exp(κ⟨q,s⟩)dq, with s a unit quaternion and κ=β|Σ staples| ≥ 0 (#281 §2 writes κ=β|S|). Let ∇ be the round gradient on the unit S³, equivalently Σ_i|X_i f|² for the three left-invariant fields X_i(q)=q·e_i with e_i the unit quaternions i, j, k (unit speed). If one uses the generators iσ_a/2 instead, Σ_a|X_a f|²=¼|∇f|² and the constant below becomes 4/3. Then for every κ≥0,

    Var_{μ_κ}(f) ≤ (1/3) ∫ |∇f|² dμ_κ,

with equality possible at κ=0 (Haar, first eigenvalue 3 on S³).

*Proof.* Polar coordinates θ∈(0,π) from s, n∈S²: dμ_κ ∝ e^{κcos θ}sin²θ dθ dn and |∇f|²=|∂_θf|²+sin^{−2}θ|∇_nf|². Expand f=Σ g_{lm}(θ)Y_{lm}(n). Sectors are orthogonal both in L²(μ_κ) and in the Dirichlet form, and sectors l≥1 have mean zero. Write V(θ)=−κcos θ−2log sin θ, ρ=e^{−V}.

*Sectors l≥1.* The sector operator is L_l g=−g''+V'g'+l(l+1)sin^{−2}θ·g in L²(ρ). It increases with l, so it suffices to treat l=1. Take ψ=sin θ·e^{−(κ/5)cos θ}>0. Direct computation (symbolic check):

    L_1ψ/ψ = 3 + (5c+κ)cos θ − c(c+κ)sin²θ |_{c=−κ/5} = 3 + (4κ²/25) sin²θ ≥ 3.

Ground-state substitution g=ψφ gives Q_1(g)=∫ρψ²|φ'|²+∫ρ(L_1ψ/ψ)g² ≥ 3‖g‖²_ρ. The boundary terms ρψψ'φ² vanish at both ends, since ρ~θ², ψ~θ and φ is bounded for g~θ (smoothness of gY_{1m} on S³), and symmetrically at π.

*Radial sector l=0.* Let g be a nonconstant Neumann eigenfunction, L_0g=λg (the spectrum is discrete because S³ is compact). Then u=g' satisfies L̃u=λu with L̃u=−u''+V'u'+V''u, a Schrödinger-type operator in L²(ρ) (Chen's derivative trick). Take ψ=sin θ·e^{−(2κ/5)cos θ}. Symbolic check:

    L̃ψ/ψ = 3 + (5c+2κ)cos θ − c(c+κ)sin²θ |_{c=−2κ/5} = 3 + (6κ²/25) sin²θ ≥ 3.

Ground-state substitution for u (boundary terms vanish: ρ~θ², ψ~θ, u=g'~θ) gives λ‖u‖²_ρ=Q̃(u)≥3‖u‖²_ρ, and u≢0. Hence λ≥3. ∎

The checker also computes both sector gaps numerically for κ from 0 to 120. They are ≥3 and grow roughly like κ (radial ≈2κ, l=1 ≈κ+½). The proof gives only the uniform 3, which is what Prop. FC needs. Novelty unchecked: monotonicity of the vMF spectral gap may be known; treat this as a folklore check.

### Prop. FC (PROVED): one color of the full cut, any Gibbs-type law

Let c be a set of spatial links of the middle cut slice U sharing no plaquette ("a color", #281 §2). In the three-slice law the outer slices V, Y carry ψ weights, so only middle-slice links have vMF conditionals. On the actual ring, condition on all other links including the temporal ones (Wilson Gibbs measure on the full lattice without gauge fixing, or temporal gauge with one free Polyakov layer). Then the links of c are conditionally independent, each with a law μ_κ as above. By Efron–Stein and Lemma FP, for any square-integrable F,

    E Var( F | all links except c ) ≤ (1/3) Σ_{e∈c} E |∇_e F|².

On the ring with F=m=J/K, summing #282 §1's exact integration by parts over e∈c and the three directions,

    Z Σ_{e∈c} ‖∇_e m‖²_μ = Σ_{e∈c} ( ‖∇_e J‖²_HS + ∫ |J|² (Δ_e K / K) dHaar ).

So one-color retention of the actual marked forecast is controlled by the full-color marked gradient. The two terms on the right are each extensive in the cut area, and only their sum is small for smooth m. The cancellation needed is exactly the "actual marked gradient" that #282/#283 leave uncontrolled. OPEN (iii) below.

## 4. Lemma BD (PROVED, ordered-limit level): the band hypothesis costs nothing unless the gap is already large

With ν the phase-averaged spectral probability of #210 (energies E, λ=e^{−E}) and G(n)=∫λ^{n−b}(1−λ^b)²dν, let G_{>Λ}(n) be the part from E≥Λ. Then for n≥b,

    G_{>Λ}(n) ≤ e^{−(n−b)Λ} ν(E≥Λ) ≤ e^{−(n−b)Λ} G(b) / (1−e^{−bΛ})².

If ν((0,Λ'])>0 for some Λ'<Λ, then G(n)≥c e^{−nΛ'} for all n (take ε>0 with ν([ε,Λ'])>0, because the weight (1−λ^b)² vanishes as E→0), so G_{>Λ}(n)/G(n)→0. If instead ν((0,Λ))=0, the positive shear threshold is ≥Λ and (CONDITIONAL on the hypotheses of #64/#209) the selected gap is ≥Λ/2. The constant c depends on ν, so this gives no rate that could feed cutoff-uniform watchpoints. So at the ordered-limit level the late filtered innovation is low-band dominated unless the gap is already at least Λ/2. *Scope:* the ordered limit has no link variables, so this lemma cannot be combined with Theorem VR directly. That combination is OPEN (i).

## 5. Open, in order

(i) **Thermal ring retention.** Prove Q=∫|TJ|²T^{H+1}/T^{H−1} ≤ (1+ε)λ²‖TJ‖²_HS (or any lower bound on ρ_1 in Theorem RA) for the actual registered mark at the late watchpoints, cutoff-uniformly under the #64 order of limits. This is the same Wilson-specific marked quotient as track 2 (#282). Positivity alone is insufficient (#282 §3).

(ii) **Physical lower response.** Find a fixed, cutoff-independent finite family of physical observables B_1…B_k such that sup_j |E[w_b B_j]|²/E[B_j²] ≥ c‖w_b‖² for the late filtered innovation. Microscopic retention (Theorem VR, Prop. FC) does not supply this.

(iii) **Full-cut marked gradient.** Bound Σ_{e∈cut}‖∇_e m‖²_μ by o(1)·‖m‖²_μ (or by the filtered innovation), i.e. control the cancellation in Prop. FC's identity. A sufficient Wilson-specific input in the vacuum sector is the Fisher-information bound sup_x ‖Cov_{y∼p(x,·)}(∇_x log K(x,y))‖_op ≤ Cβ. Under it, the exact score identity

    Σ_e |∇_e (Ph)(x)|² ≤ ‖Cov_{p(x,·)}(∇_x log K(x,·))‖_op · Var_{p(x,·)}(h)

(the M and ψ scores cancel exactly because they are the negative mean of the kinetic score) gives Σ_e E_π|∇_e f|² ≤ Cβ⟨f,(P^{−2}−1)f⟩ ≤ Cβ(e^{2aΛ}−1)‖f‖² for band f. That is a full-cut, volume-uniform version of #281's single-link bound (1), smaller by the factor aΛ. The identity is PROVED (Cauchy–Schwarz on D_e(Ph)=∫p·s_e·(h−Ph)); the covariance bound is OPEN. It holds in the free Gaussian model, where the conditional covariance is configuration-independent and ≤1/β per mode. For SU(2) it is a uniform covariance bound for the first slice of the half-space Wilson measure with a pinned boundary slice, where the kinetic concentration (order β) and the tilt by Mψ (also order β) compete at the same order, so Bakry–Émery does not close it directly.

No uniform D(u+b)≤qD(u), q<1, no mass gap. Main unchanged.

## Checker

`python3 -I check_lane_c_retention_20261221.py` (numpy, scipy, sympy). It verifies: the two symbolic test-function identities of Lemma FP and numeric sector gaps ≥3 for 12 values of κ; Theorem VR and its band bound on 200 random strictly positive transfers T=MKM; the ring identity (RA) and ‖m‖²_μ=‖J‖²_HS/Z by brute force over all ring paths (40 rings); the AR(1) value 1/(1+ρ²). Last run: ALL 260 checks PASS. An independent adversarial review re-derived Lemma FP, ran Rayleigh–Ritz over all non-radial polynomials of degree ≤4 (min ratio ≥3 for κ in [0,60]) and re-checked (RA) on five more (n,H,s,r,ℓ) settings with non-symmetric marks. It found no fatal error, and its seven fixes are applied above.

## Handoff note for Codex Astra 2

- **Proved:** Theorem VR and Corollary VR-b (for band vectors only; vacuum-sector full-cut retention, relative to the physical-step filtered innovation, error ≤1−e^{−2aΛ}); Prop. OS (Gaussian, one-step innovation retained only ~½ by neighbour forecasts); Theorem RA (ring one-step retention = unequal-arc quotient, exact); Lemma FP (vMF Poincaré ≤1/3 for every κ≥0, analytic proof plus numerics); Prop. FC (one color retained up to (1/3)Σ gradient, on the ring too); Lemma BD (ordered-limit band dichotomy); the score identity in OPEN (iii).
- **Conditional:** full-cut gradient bound Σ_eE|∇_ef|²≤Cβ(e^{2aΛ}−1)‖f‖², from the Fisher-information hypothesis in (iii).
- **Open:** (i) reverse quotient Q on the actual ring, which is the same inequality as track 2; (ii) fixed physical pilot lower response; (iii) the Fisher-information bound or a direct full-cut marked gradient bound.
- **Next step:** attack (i) jointly with the #282 lane. The weight |TJ|² is a marked square at pads (s+1,r). Try the Lemma FP/Efron–Stein route inside the bridge T^{H+1}/T^{H−1}=E[T²-insertion], i.e. bound the two-step bridge insertion by its vacuum value λ² plus a gradient term that Prop. FC can pay.
- **Run the checker:** `python3 -I check_lane_c_retention_20261221.py` from the repo root. It needs `pip install numpy scipy sympy`, takes from about 1 minute up to about 12 minutes depending on the machine (sympy simplification dominates) and should print ALL 260 checks PASS.

## Follow-up 1 (22 Dec): integrator and Lane B reviews applied; Fisher-information data

- Integrator review (lane-c/INTEGRATOR-REVIEW-PR286.md): no fatal error. Fixes applied: the transpose and period of ‖TJ‖²_HS, H≥2 for RA, "same type, not same inequality" for Q with credit to #282 §4, degree-0 terms outside the cap, a Gaussian-only label for Prop. OS, a CONDITIONAL label in Lemma BD with the ε detail, a scale-setting footnote, a folklore label for FP, and the checker runtime. **Focus verdict: FAILS the β≈1 test.** Nothing here uses nonabelian input at β≈1. Lane B's review agrees.
- Fisher-information hypothesis (Open iii) was measured independently by Lane D (#289) and by my own half-space heat-bath runs (pinned slice 0 and pinned 0→1 temporal layer, open top, T=4–10). My runs, slice-1 coherent k=0 variance of the kinetic score direction Im(y_e) per component, for a flat boundary at β=2.4, with batch errors: L=4: 0.264, L=6: 0.279, L=8: 0.287, L=10: 0.287, L=12: 0.281 (±0.005). For a center-flux boundary: 0.264, 0.278, 0.281, 0.286, 0.289. Both saturate, with no volume growth. At β=1 the full spectrum is flat in L for L≤12 (sup_k λ_max≈0.27, identity boundary) and for Haar and flux boundaries (holdout λ_max 0.22–0.25, L≤8). So the vacuum-typical (FI) holds numerically at β≈1 with C≈0.3 (I=β²Cov). Lane D found that the sup_x form fails at weak coupling for Haar-random boundaries (β=6). Either way, (FI) is the UPPER side, which by Lane B's (GW) is not the wall.
- Stale number in TRACK3-STATUS: the single-link Dobrushin threshold is β<2/9 with the chordal W1 metric (Lane B audit), not 0.0556. The conclusion is unchanged.
- Scripts: lane_c_fi/fi_mc.py (Fourier spectrum, identity boundary), fi_mc2.py (general boundary, holdout), fi_k0.py (coherent mode with batch errors). Run e.g. `python3 -I lane_c_fi/fi_k0.py 2.4 8 6 8000 1 id` (about 3 minutes).

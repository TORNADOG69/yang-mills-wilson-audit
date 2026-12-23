# Local Haar contrast and actual source-weighted active-mask certification

This refines the fixed-β_B propagated PW lane. One need not approximate the entire near forecast by a spatially local function or require its Haar-constant part to be small in absolute norm. What is needed is a source-relative nonconstant conditional component on a local active mask. The following gives exact dual finite tests and a sign-mark alternative, including a positive winding-support benchmark. No uniform actual registered-source fraction is asserted.

## 1. Exact geometry, local density and quotient residual

Write near raw observation X=(A,B0), with A a finite chosen active set of near raw links and B0 the remaining near data. Let Y be farther observation, possibly disjoint raw cut. Assume actual Markov property E[P|X,Y]=E[P|X]=H(X) for the true centered source P. Set B=(B0,Y). Then H=E[P|A,B] even though H as a function ignores extra Y. This is the precise sufficient geometry: do not include arbitrary hidden interior pins unless the conditional source equality remains true.

Let μ_B be actual B marginal, and ρ_b(a)=conditional density of A given B relative to normalized product Haar da. For actual Wilson law with finite A and fixed coupling, action exponent variation upon changing A at fixed other raw links is bounded by Cβ|A| (finite plaquette incidence). Integrating any unobserved links and normalizing gives e^−L≤ρ_b≤e^L, L=Cβ|A|, uniformly compatible pins. Same applies with fixed retained plaquette couplings bounded above; hidden label integrations require their weights not changing under A-shifts. This assertion is on the raw cut coordinate density (or on a fixed admissible gauge chart with its correct Haar factors), not arbitrary coarse nonlinear observations.

Put F=E H²>0 and L_A=E Var(H|B). Because Y⊂B, target nested loss E Var(H|Y)≥L_A. Let C_A H(b)=∫H(a,b) da. Define Haar residual norm
R_A²=E_{μ_B}∫|H−C_AH|² da.
Minimizing over constants in each fiber gives exactly
e^−L R_A² ≤ L_A ≤ e^L R_A².
Thus no need to require the Haar constant itself small; its B-measurable contribution is annihilated by conditional variance. To prove relative contraction one needs R_A²/F bounded below, not a globally local approximation of H. For example a nonzero constant C_AH independent of b is irrelevant, and even very complicated b-dependence can be retained as pins.

If g approximates H in actual L² with error δ√F, its local Haar residual q=(I−C_A)g approximates (I−C_A)H in μ_B×Haar norm with error ≤e^{L/2}δ√F (orthogonal Haar projection). Therefore
sqrt(L_A) ≥ e^−L/2 [ ||(I−C_A)g||_{μ_B×Haar} − e^{L/2}δ√F ]_+.
No term ||C_A g|| is paid, unlike a bound requiring approximation of the full H by Haar-zero q. In actual L² one can instead work with P_B=E[·|B]: sqrt L_A=||(I−P_B)H||≥||(I−P_B)g||−||H−g||. Both give a useful finite-block test even for proxies with arbitrary B dependence.

## 2. Exact finite local PW dual coefficient test using the actual source directly

Choose finite real Haar-orthonormal zero-mean PW basis φ_1,…,φ_m on product group of A (all nonconstant modes up to selected cutoff, or any finite span). Let
u_j(b)=∫ H(a,b) φ_j(a) da
      = E[P φ_j(A)/ρ_B(A) | B=b],
M_ij(b)=∫ φ_i(a)φ_j(a)/ρ_b(a) da.
The second equality for u is the actual tower E[P|A,B]=H. The positive matrix M is uniformly bounded e^−L I≤M≤e^L I. For any square-integrable b-dependent coefficient vector c, define near/far-measurable contrast
W_c(a,b)=Σ_j c_j(b) φ_j(a)/ρ_b(a).
Then E[W_c|B]=0, actual response E[P W_c]=E[H W_c]=E_B c·u, and actual square cost E W_c²=E_B c^T M c. Therefore Cauchy against H−E[H|B] gives a rigorous lower L_A≥(E_B c·u)²/(E_B c^T M c) for nonzero cost. Optimize pointwise c=M^-1 u:
**L_A ≥ T_A(m):=E_B u^T M^-1 u**, with optimum contrast response equal to its square norm equal to T_A(m). This is exactly the squared projection of H onto the closed contrast space of such finite-mode numerator tests with arbitrary b-dependent coefficients; eigenbounds give e^−L E_B||u||²≤T_A≤e^L E_B||u||². If the basis increases densely through all mean-zero L² Haar modes, the contrast spaces exhaust the actual B-conditional zero-mean space: for any such v(a,b), ρ_b v has Haar mean zero and bounded-density norm equivalence ensures finite-mode approximants converge. Thus T_A→L_A by monotone projection convergence.

Gauge neutrality: choose the full PW cutoff span (invariant under independent left/right endpoint action), and coefficient functions of b unconstrained until optimizing. Actual joint measure, conditional density and the contrast subspace are equivariant under gauge transformations of observed links. If H gauge invariant, the optimal contrast is invariant by uniqueness in L²; alternatively gauge-average any candidate (retains conditional zero-mean and degree, response fixed and norm cannot increase). A hand-selected span not invariant must be closed under gauge action or its gauge-average feasibility checked. The finite test thus needs no global gauge fixing or gauge-variant forecast claims.

This is a source-weighted finite coefficient check, not a mere norm approximation of H: compute u_j using actual source and bounded reciprocal conditional density importance weight, including the correct far pins B. To certify contraction in original normalization, need verified T_A(m)≥cF (or a single explicit c test meeting that ratio). Coefficients arbitrary B functions can be approximated by finite dictionary/partition and matrix integrated under actual B marginal; all approximation residuals paid in actual L². No generic lower bound on these signed moments is claimed.

Prior local PW smoothing can certify truncation completeness if H=E[G|near] on a disjoint guard and adjacent relative retention known. Let g be the finite PW convolution on A only, with ||H−g||₂≤δ√F on actual near marginal; adding actual far Y to B does not change this error because H,g may ignore Y. Then Haar orthogonal cutoff Π_A H in μ_B×Haar norm has error ≤e^{L/2}δ√F. The omitted zero-mean Haar coefficient energy is at most e^L δ² F. Thus if local loss is substantial it cannot hide entirely in arbitrarily high PW modes when the adjacent ratio and finite A are controlled. Conversely small observed coefficients plus this tail bound certify small local loss (using e^L comparison), which can falsify a proposed mask. At fixed β_B, L depends only on finite A, not total cut width. It does not lower bound L_A without nonzero actual finite coefficient response.

## 3. Source-marked sign ambiguity and local involution criterion

Define actual near source mark ν=H² μ/F; include B in the joint law as above. Its B marginal has density E[H²|B]/F. Exact law of total variance yields
L_A/F = E_{ν_B}[1−(E[H|B])²/E[H²|B]]
on positive conditional signal (zero-signal fibers have no ν mass). If on a set of ν_B mass≥ρ, both conditional positive and negative sign energies E[H²1_{H>0}|B], E[H²1_{H<0}|B] are at least η E[H²|B], then |E H|≤max(E H_+,E H_−)≤sqrt((1−η) E H²), by Cauchy dropping sign probabilities. Hence L_A/F≥ρη. This is sign ambiguity weighted by the actual near source amplitude, not sign balance under unweighted typical pins.

A local Haar-preserving involution T_b on A (for instance center flip of a chosen subset) gives another explicit sufficient criterion. Density ratio under T_b is bounded R≤e^{2L}. With c_b=E H|B,
E[(H−H∘T_b)²|B] ≤2 E[(H−c_b)²|B]+2 E[(H∘T_b−c_b)²|B]≤2(1+R)Var(H|B).
If actual ν probability of event H(a,b) H(T_b a,b)≤0 is at least ρ, then squared difference≥H² there, giving L_A/F≥ρ/[2(1+R)]. More generally if |H−H∘T_b|≥η|H| on ν-mass≥ρ, get η²ρ/[2(1+R)]. No global support assumption, no tiny loss-mark division. A valid local transformation must preserve B and Haar; if gauge-neutral signs are used, T_b must act compatibly with gauge or the event be formulated physically. The exact registered source may not satisfy this local sign reversal: its shear sign symmetry is generally global, not a single-link center sign. This is a concrete falsifiable source-specific check, not inferred from global signedness.

## 4. Winding-support obstruction revisited: finite local mask captures ALL loss in the exact benchmark

Take the actual retained 2D Wilson cylinder of spatial length L and T≥3 time slabs, source P fixed local interior plaquette trace minus expectation, near X both end-slice raw loops. Prior exact calculation: boundary density Z(Ahol,Bhol)=Σ_n c_n(β)^(LT) χ_n(Ahol)χ_n(Bhol), and H is centered nonconstant function of the two end holonomies. Every subset of boundary links missing at least one link in each end cycle is Haar independent of both holonomies, and reweighting by Z preserves independence. This ruled out uniform bounded-support relative approximation of H.

Now choose active A to contain exactly one link of EACH end cycle, B0 all remaining end links. Then the same independence shows H independent of B0 under the ACTUAL near marginal, not just Haar. Consequently E[H|B0]=0 and E Var(H|B0)=F, i.e. a two-link local active mask captures 100% of the normalized near variance despite nonlocal winding dependence of H. In each conditional pin fiber, varying the two selected links realizes arbitrary pair of holonomies through left/right Haar translations, so Haar constant C_AH equals one global scalar (may differ from actual mean); its value is irrelevant to loss. Finite PW contrasts on those two links with pin-dependent coefficients converge to the whole variance by §2. This gives a concrete reason not to demand a globally local polynomial forecast before testing local active masks. It is a positive benchmark in the same retained 2D winding model only: no far observation Y beyond that benchmark is included, and it is not the actual 4D contractible shear normalization.

## 5. Efron–Stein limitation and actual next test

For product Haar on a full cut, ANOVA orthogonality gives global variance≤Σ_e Haar single-coordinate residual energies. But the actual near marginal is not product Haar; the μ_B weights in each local R_A use the actual pin law. Uniform finite one-link density ratios compare each local Haar residual to actual conditional variance, NOT their sum to global F. The latter would be an approximate tensorization/Poincaré-type statement for the actual weighted near law. No such statement follows just from finite energy or PW regularity, and a globally signed shear symmetry may leave a large local Haar-constant term on a chosen mask (global swapping transforms other pins as well). Even genuine product models with a normalized sum of n independent centered site functions have variance fraction |A|/n for any fixed local subset A, so no arbitrary-H fixed-mask fraction bound without a source-specific mechanism. A positive-density independent mask can capture a fraction in a product model, but conditioning a complete Wilson near cut need not factor by colors after other fields integrated out; keeping additional hidden pins can break E[P|A,B]=H unless actual Markov geometry proves it. Avoid replacing that conditional forecast with the raw source in a different sigma-algebra.

The concrete next test at fixed β_B is to pick actual near A intersecting the registered source's propagated shear features, compute finite conditional u_j(b) using its actual source and reciprocal ρ_b, and check T_A/F under the exact near/far law (or test ν-weighted local sign ambiguity). Adjacent PW approximation controls truncation error without requiring globally local H, as shown in §2. If every finite local mask tested has negligible signed coefficients, that is evidence for a distributed coherent source requiring a larger-scale mechanism; it is not a mass-gap counterexample. No uniform actual normalized coefficient floor established in this note.

## 6. Bounded neutral two-replica amplitude response: local mark-vs-ordinary TV certificate

The source-squared mark can also remove explicit forecast reconstruction. On a B fiber with E_μ H²>0, write ν_A|B=H² μ_A|B / E_μ[H²|B]. Its Hellinger affinity with the ordinary conditional law is
a_b=∫ sqrt(dν/dμ) dμ = E_μ[|H| |B]/sqrt(E_μ[H²|B]).
The conditional signed mean survival ratio is ≤a_b². By Cauchy on density square roots, TV(ν_A|B,μ_A|B)≤sqrt(1−a_b²). Combining with the exact variance identity in §3 gives
**L_A/F ≥ E_{ν_B} TV(ν_A|B, μ_A|B)²**.
For any bounded gauge-neutral local conditional observable φ(A,B), |φ|≤1, total variation gives |E_ν φ|B−E_μ φ|B|≤2 TV. Jensen then yields the concrete signed amplitude-response lower
**L_A/F ≥ [ E_μ(H² [φ−E_μ(φ|B)]) / (2F) ]²**.
No density ratio penalty appears in this inequality; it is exact for arbitrary actual law and finite or infinite feature space. The conditional observable can depend on the pins/far observation, but should test genuine A variation.

For actual source P with E[P|A,B]=H, sample two conditionally independent copies of its remaining variables under the actual conditional law. Their source product has conditional expectation E[P^(1) P^(2)|A,B]=H². Thus the numerator is an actual signed two-replica source amplitude response
E[P^(1)P^(2) (φ(A,B)−E_μ[φ|B])],
normalized by F=E P^(1)P^(2)>0. This may be accessible without reconstructing H pointwise or assigning a Haar-constant approximation: test a bounded local neutral Wilson loop, staple Gram, or finite feature function against the actual paired source mark. Correct near/far conditioning and conditional independence are mandatory; two unconditioned replicas or a single squared source P² do not give H². For numerical certification one needs a verified lower on the normalized numerator, not just a raw nonzero response that vanishes relative to F.

This amplitude criterion can miss pure sign information: if |H| is constant on each fiber, ν_A|B=μ_A|B despite possible large signed conditional variance; then §3 sign ambiguity or §2 signed contrasts remain relevant. Conversely a nontrivial ν-vs-ordinary local conditional distinction necessarily implies positive signed loss because signed mean survival can only be smaller than magnitude affinity. No generic actual source lower follows from scalar thermal tails or source-global symmetry.

A finite conditional-tilt variant avoids differentiating the paired mark. For |φ|≤1 define r_t(A,B)=e^{tφ}/E_μ[e^{tφ}|B], and tilt the full actual law by this normalized local factor measurable in A,B. It leaves the B marginal unchanged, and E_t[P|A,B]=H (conditional source law unchanged). Its near-plus-far Gram is F_t=E_μ[r_t H²]. This is the analogous near Gram only if the tilted law still obeys E_t[P|near]=H, which follows here by tower since H ignores Y and E_t[P|A,B]=H. Derivative ∂_t log F_t|0 is the conditional amplitude response of §6 divided by F. More robustly,
F_t/F−1 = E_{ν_B}[E_ν(r_t|B)−E_μ(r_t|B)],
and e^−2|t|≤r_t≤e^2|t|. The TV bound and Jensen therefore give
|F_t/F−1| ≤ (e^2|t|−e^−2|t|) sqrt(L_A/F).
A certified finite RELATIVE change of source Gram under a bounded local conditional tilt thus supplies a positive loss fraction without taking a derivative or reconstructing the full H. The B-dependent normalizing denominator is essential; an ordinary global coupling change modifies B marginal and is not this criterion. At t=0 inequality understood by limit. This is a possible actual finite source test using two-replica insertion on selected neutral active features.

### Extension to unbounded coherent aggregate tests with actual two-measure cost

Let ν be the source-squared law on (A,B), and μ̃ the lifted ordinary conditional law with the SAME B marginal ν_B: dμ̃=dν_B(b)dμ(a|b). For a real feature φ square-integrable under both, D=E_ν φ−E_μ̃ φ is the normalized paired-source amplitude response. With common dominating measure and densities p,q, Cauchy gives
|D|²≤∫(sqrt p−sqrt q)² · ∫φ²(sqrt p+sqrt q)²
≤4 (L_A/F) [E_ν φ²+E_μ̃ φ²].
Indeed the first factor is 2 E_ν_B(1−a_b)≤2 L_A/F by signed survival bound, the second ≤2 times displayed cost. For any finite feature vector Φ, set b=E_ν Φ−E_μ̃ Φ and M=E_ν ΦΦᵀ+E_μ̃ ΦΦᵀ. Optimizing real linear coefficients therefore yields L_A/F≥¼ bᵀ M† b; b is automatically orthogonal to null M by the same Cauchy bound. This is exact for coherent aggregate features of many local blocks, without clipping or a volume-dependent Haar density penalty; it replaces bounded-feature TV by an explicit two-measure second-moment cost. To compute μ̃ terms, average ordinary active conditional features at the source-marked pins, not the unmarked global pins. Conditional centering φ by any B function preserves b and may reduce M. The proof requires no conditional independence of features, and does not justify dropping off-diagonal Gram entries.

The bounded amplitude and finite conditional-tilt tests earlier likewise have no exp(Cβ|A|) penalty, so they apply to extensive active masks whenever the actual sufficient conditioning geometry is valid. This avoids the fixed-site normalized-response obstruction for potentially distributed sources only as a candidate test; no accumulation of independent local responses or actual positive aggregate lower has been proved. In contrast the inverse-Haar contrast cost and simple density comparison do contain finite-block L and should not be extrapolated to extensive masks without paying it.

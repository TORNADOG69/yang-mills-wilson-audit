# Transferable portion of Xu's stress-curl Ward iteration: pure-YM conditional target
December 23, 2026. Primary source: Kai Xu, *The Chiral Ring and the Mass Gap in Four-Dimensional Super Yang–Mills Theory*, arXiv:2612.20720v2 (17 Dec 2026), https://arxiv.org/html/2612.20720v2 , especially §7, Appendices D/E. This is a conditional preprint for N=1 supersymmetric YM, assumes continuum existence and stated local identities/short-distance bounds. The following mines only a bosonic translation-generator mechanism and its exact missing inputs; no import of chiral ring or supercharge assumptions into pure YM, no claim about validity of all SUSY antecedents, no pure mass-gap proof.

## 1. Local charge test from projected curl of conserved stress is bosonic

In a continuum theory with conserved symmetric stress tensor T, locality and stress translation Ward identity, define D_{αβγ}=Π(∂_α T_{βγ}), where Π is the orthogonal algebraic hook projection (antisymmetric first pair, remove trace and full three-form; use the consistent normalization). Xu adds a dual-current derivative fixed by supersymmetry, but the stress-only part of his App E.1 charge test makes sense without that current.

For constant translation vector a, choose smooth temporal step θ(t/R) equal 0 in distant past and 1 in distant future. Set V_μ=(x²/6)a_μ θ(t/R), B=dV, w_β=∂^α B_{αβ}, C_{αβγ}=(3∂_γ B_{αβ}−g_{αγ}w_β+g_{βγ}w_α)/2 (metric +--- as in paper). C has hook symmetry and vanishing traces, by dB=0 and definition of w; ∂^α C_{αβγ}=∂_γ w_β (App E.1). In past B=w=C=0; in future B=(x_α a_β−x_β a_α)/3, w=a, C=0. Hence C is supported in compact time interval O(R), scales as a fixed dimensionless smooth function of x/R. Multiply by spatial cutoff χ(x_space/R) equal1 for |x_space|≤2R and zero ≥3R. For local test A with fixed compact spacetime support near origin, boundary derivatives of χ lie spacelike to A for large R because temporal support of C is inside |t|≤R.

Integrate L_R(a)=−∫ χ_R C^{αβγ} D_{αβγ}. Since ΠC=C, derivative integration by parts replaces its commutator with A by that of ∫χ_R (∂^γ w^β)T_{βγ}; spatial cutoff derivative terms commute by locality. Replace w by aθ(t/R): their difference compactly supported in time, and conservation integrates it to spatial boundary terms commuting with A. Remaining expression is usual stress charge with temporal profile derivative of θ of integral one, so i[L_R(a),A]=a·∂A for sufficiently large R (with conventional sign). This argument is exact on the presumed common smeared local domain, and uses no SUSY. Extension from basic local smears to products is the ordinary derivation Ward identity. Point-field limit in estimates below must be justified by actual operator-energy bounds. The charge test is local, not a formal inverse of a zero transfer derivative.

This differs from #55's stress-to-spectrum step: projected curl D vacuum matrix elements alone need not see all stress channels. For timelike scalar stress amplitude T_{μν} proportional p_μp_ν−g_{μν}p² (conserved), curl is proportional p_α g_{βγ}−p_β g_{αγ} and removed by trace projection. Null longitudinal amplitudes may also disappear. Thus a gap for DΩ alone does not automatically give stress singleton gap or full spectrum via #55. Xu's subsequent OPERATOR low-energy Ward iteration is the important additional mechanism, not merely another two-point argument.

## 2. Abstract operator hypotheses and why extra transfer power matters

Let P_E=1_[0,E](H), B(E)=max_I ||P_E D_I P_E||, G(E)=max_{μ,I} ||P_E ∂_μ D_I P_E||, point compressions interpreted through legitimate common energy bounds. Suppose the following hold in a single pure continuum phase:

(A) Strict small-energy operator bound B(E)=o(E^5). In particular B=O(E^5) near zero. Also polynomial energy bounds for larger E on all intermediate bands and smeared operators, sufficient for absolute Fourier tails below; for each small e and l≥1, B(2^l e)≤C e^5 2^{m l} with fixed m≥5 follows from small-energy O(E^5) and polynomial high-energy bound after increasing m.

(B) Smooth low-transfer cutoff, with exponent α>1:
max_I ||P_E (D_I)_{≤τ} P_E||≤C E^{5−α} τ^α for 0<τ≤E sufficiently small, plus valid smooth angular multiplier inverse of nonzero derivative on remaining transfers. Transfer cutoff is four-momentum transfer, not merely energy of the pair; spectrum cone implies bounded transfer on P_E. Dyadic smooth frequency patches where some component |k_μ|≥cτ allow inverse derivative Fourier L1 cost C/τ, summed over dyadic high transfers. This is an operator bound, not the norm of one vacuum-created vector.

(C) Point-split charge test commutator above valid and energy-tail estimate of the form in §3, with Schwartz Fourier cutoff constants and uniformly summable high-energy shell bounds.

Set b=B(E)/E^5, g=G(E)/E^6. Splitting at τ=sE, 0<s≤1, hypothesis B gives b≤C(s^α+g/s). Minimize at s≈g^(1/(α+1)) for 0<g≤1 (boundedness covers g≥1, limit s→0 covers g=0), obtaining b≤C g^p with p=α/(α+1)>1/2.

The derivative structure D=Π∂T alone ordinarily gives at most one transfer factor: under ||P_E T P_E||≤C E^4, smooth transfer differentiation multiplier gives ||D_{≤τ}||≤C E^4 τ, α=1. This is BORDERLINE, not enough for the superlinear argument. Xu's α=3/2 uses SUSY-specific shell estimates, including odd-field spacelike anticommutation. Pure bosonic locality is not an anticommutator norm bound. A genuine additional low-transfer gain (or a carefully quantified modulus improving α=1) is needed.

## 3. Exact generalized summable-cutoff iteration

Fix small e, E_n=(e/2)(1+2^−n), h_n=E_n−E_{n+1}=e 2^−n/4, R_n=L 2^{2n}/e, L≥4. Normalize b_n=B(E_n)/e^5. All E_n comparable to e, so using e instead of E_n changes only uniform constants. Apply charge identity to D itself between P_{E_{n+1}} states. Intermediate states below E_n give norm ≤C R_n^4 B(E_n)^2, since the smeared charge test has L1 norm C R_n^4. Above E_n the smeared charge insertion transfers energy ≥h_n, so its test Fourier high-transfer cutoff has inverse transform L1 cost ≤C_N R_n^4(R_n h_n)^−N for any N, from a fixed smooth compact test's Schwartz tails. For higher dyadic bands use corresponding larger transfer threshold and B(2^l e) polynomial bounds; sum converges for sufficiently large N>2m (increase N if extra harmless dyadic powers appear in actual energy bound). Both commutator orderings obey the same estimate. This is Xu App E.2's tail mechanism; it requires actual common point/smear energy estimates, not supplied by abstract stress distribution alone.

Consequently the dimensionless derivative bound on E_{n+1} is
G(E_{n+1})/e^6 ≤ C L^4 2^{8n} b_n² + C_N L^{4−N} 2^{(8−N)n}.
Combine §2 interpolation (power p<1) with concavity of scalar sum:
b_{n+1} ≤ C L^{4p}2^{8pn} b_n^{2p} + C_N' L^{(4−N)p}2^{(8−N)pn}.
For every α>1, choose A≥4p/(2p−1), B0>8p/(2p−1), and induct b_n≤c L^−A 2^−B0 n. First term ≤ C c^{2p}L^−A 2^−B0 n times a nonincreasing extra factor by the chosen exponents; choose c small so C c^{2p−1}≤2^−B0/2. Then choose N large with (4−N)p<−A, (8−N)p≤−B0 and sufficient dyadic tail summability, and L sufficiently large so second term ≤(c/2)L^−A 2^−B0(n+1). Finally choose e sufficiently small for b_0≤c L^−A by strict hypothesis A. Induction and monotonicity of B give B(e/2)=0 EXACTLY.

The exponent 2p=2α/(α+1)>1 is essential here: at α=1 there is no finite A,B0 absorbing growing geometry constants by this induction. This is a rigorous conditional generalization of the paper's explicit α=3/2, p=3/5 iteration. It does not supply A, B or C for pure YM.

## 4. From exact low-energy operator vanishing to all-state gap

If P_{e/2}D P_{e/2}=0, for d<e/2 the smeared local charge L_R P_d has only transfers across the positive energy difference e/2−d. The same Schwartz-tail energy-bound argument with fixed h gives ||L_R P_d||+||L_R*P_d||→0 as R→∞ (choose N larger than dimension and energy growth). For any bounded local smooth A, translation Ward gives after applying P_d to AΩ,
H P_d AΩ = ± P_d[L_R^{(0)},A]Ω
in the large-R limit (overall conventional i/sign immaterial). The two terms vanish by the just-proved norms and bounded A, since Ω∈P_d. Under cyclic density of such local vectors and boundedness of H P_d, conclude H P_d=0. Unique vacuum in selected sector implies P_d is vacuum projection. This is a whole-sector result, not just a stress-vacuum two-point threshold. Actual domain and locality hypotheses are necessary.

## 5. Strict vacuum vs strict operator: precise missing phase-space input

Xu obtains strict DΩ estimate via SUSY shell/boost argument and then promotes it to B(E)=o(E^5) using a uniform local-measurement inequality (D.4) derived from supercharges: low-energy compression of any bounded even local contraction minus its vacuum value is O(Er) for localization radius r with Er≤1. Pure YM has no such supercharges. A possible separate hypothesis, not asserted here, is an infrared phase-space estimate
sup_{||A||≤1, local radius≤r} ||P_E(A−ω(A))P_E|| ≤ ω_*(Er), with ω_*(u)→0 as u→0,
uniform in the relevant scaling. Together with uniform polynomial scaled energy bounds and local bounded approximation, this would permit the D.3 argument (Schwartz density using spectrum cone, then polar spectral projection of local approximants) to replace the strict vacuum-to-operator step without SUSY. Ordinary Reeh–Schlieder separating at fixed scale is not uniform and does not supply this estimate. A fixed physical-scale OS field construction or local Ward identity alone is not its proof. Even this phase-space input would leave the strict vacuum D estimate and extra low-transfer factor to a nonabelian mechanism.

Free gapless theory demonstrates why strictness cannot be a general stress identity: in free 4D Maxwell the nonzero dimension-five derivative stress has exact scale-invariant nonzero low-energy vacuum ray after rescaling, with ||P_E DΩ|| proportional E^5 (for any nonzero surviving polarization), not o(E^5). This follows from free dilation covariance and nonzero two-photon spin-2 stress amplitudes. Thus ordinary engineering scaling saturates the necessary smallness. No assertion that pure Wilson inherits SUSY local shell estimates. The genuine nonabelian open target is a strict IR improvement plus an extra transfer power or phase-space mechanism in actual continuum stress, with controlled energy compressions; existing microscopic Ward curvature upper and #210 filtered late ratio work at different scales/projections and do not prove these. The route is distinct from #55/#210 but conditional on stronger operator-level input.

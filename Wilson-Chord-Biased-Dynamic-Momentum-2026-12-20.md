# Quantitative chord-biased transverse momentum and bounded matched-pilot sign test

20 December 2026. Follow-up to #214, #247, #265, #266 and #269. Exact continuum identities under the oriented radial covariance and positive Laplace hypotheses of #247, plus a conditional Wilson truncation improvement. Independently checked. No uniform Wilson dynamical lower bound or mass-gap proof.

## 1. Radial spectral setting

For the actual fixed reflected compact smear, use the ordered continuum radial covariance C(s,x)=G(sqrt(x²+s²)) with G(r)=∫ exp(−rE) ρ(dE), E≥0, as in #247. Assume nonzero positive-energy weight and finiteness at an earlier positive radius, so all tilted positive energy moments used below are finite on a late interval. Any zero-energy atom is removed by the chord bias. This is a statement about that continuum phase average under the actual stress/smear hypotheses, not finite anisotropic transfer rotation symmetry. Let x=λt², λ>0 fixed, b>0 fixed, and p the real transverse momentum of the normalized positive cosine law of C(·,x)/C(0,x). Let V=t p.

For E>0, the subordination measure of U≥0 under the x tilt has density proportional to E u^(−3/2) exp[−E²/(4u)−x²u]; E is sampled with weight exp(−xE)ρ/G(x). For E=0, take U=0. Given U, p is N(0,2U). The conditional Laplace transform of U is exp[−E(sqrt(x²+s)−x)], giving mean E/(2x) and variance E/(4x³); these also follow by differentiating the positive subordination integral. The real underlying measure is symmetric, and the Gaussian mixture realizes its unique characteristic function.

## 2. Uniform W2 approximation under square and chord bias

First tilt the law of p by p² (equivalently V²). The normalized E law becomes ρ_x^*(dE)=E exp(−xE)ρ(dE)/∫ E exp(−xE)ρ(dE), with no E=0 atom. Conditional U becomes its size-biased version U*. Differentiating its Laplace transform shows that U* has the exact distribution U+G_x conditional on E, where G_x is an independent Gamma(shape=1/2, rate=x²). Hence U* mean E/(2x)+1/(2x²) and variance E/(4x³)+1/(2x⁴). Conditional V in the square-biased law is sqrt(2t²U*) S, where S is a signed χ_3 variable (independent fair sign times chi with three degrees of freedom), independent of U*, with E S²=3, E S⁴=15.

Couple the same E and S to Y=sqrt(E/λ) S. For the ordinary U, the squared difference of square roots is bounded by the squared amplitude difference divided by E/λ, giving E[(sqrt(2t²U)−sqrt(E/λ))²|E]≤1/(λx). For the independent gamma shift use (sqrt(z+g)−sqrt(z))²≤g, so its expected squared amplitude change≤1/(λx). Triangle in L² and E S²=3 give

W2²(law of V under p² bias, law of Y) ≤12/(λx).       (1)

This local coupling does NOT divide by the tilted mean energy, which can go to zero. It works at threshold, including continuous spectrum and gapless cases. Here W2 is the quadratic-cost Wasserstein distance of probability laws on the real line.

Now use the TRUE finite chord l_b(p)=2(1−cos(bp)). Relative to the square-biased law Q, chord-biased law Q_b has density w(V)/(1−δ), w(V)=2(1−cos(qV))/(q²V²), q=b/t (set w(0)=1), δ=E_Q(1−w). Taylor with global remainder gives 0≤w≤1 and 1−w≤q²V²/12. The square-biased second and fourth moments are bounded uniformly in late x at fixed λ: E_Q V²=3 E_ρx*[E/λ+1/(λx)], and E_Q V⁴=15 E_ρx*[(E/λ+1/(λx))²+E/(λ²x)+2/(λ²x²)]. The first two moments of the energy-biased tilted law are bounded by their values at an earlier positive x by positive exponential tilt (covariance monotonicity). Thus δ=O(q²), with constants not dividing by ∫E under the original normalized source. Match the common part of Q_b and Q and couple the remaining parts. Since |y−z|²≤2y²+2z²,

W2²(Q_b,Q)≤2 ∫ V² |1−w/(1−δ)| dQ ≤ [2/(1−δ)] [q² E_Q V⁴/12+δ E_Q V²]=O(q²).

Combining with (1):

**W2(Q_b, law(sqrt(E/λ) S))=O(x^−1/2+b/t), E∼ρ_x^*.**       (2)

The constants depend on λ and earlier finite E-weighted moments. For any bounded Lipschitz tester use its Lipschitz constant times this coupling error. In particular the characteristic of signed χ_3 scale sqrt(E/λ), at z, is (1−u)e^(-u/2), u=E z²/λ. The bounded loss 1−cos(zV) under the actual chord distribution approaches E_ρx*[1−(1−u)e^(-u/2)] with error ≤|z|O(x^-1/2+b/t). This function is comparable to min(u,1), so bounded scaled tests suffice, even without a proof of convergence of unbounded lattice moments.

## 3. A two-reading matched singlet sign certificate (no high derivative)

Use the same subordination G(sqrt(x²+s²))=∫e^(-(x²+s²)u)dν(u). Define F_b(t,x)=C(t+b,x)+C(t−b,x)−2C(t,x), and D_b(x)=−F_b(0,x)=2[C(0,x)−C(b,x)]>0, the exact chord mass (factor TWO is essential). Introduce the probability ν_x^b with weight (1−e^(-b²u))e^(-x²u) against ν and let w=t²u. For c≥0 define the entirely bounded reading

R(c)=E_νx^b exp(−cw) = [C(sqrt(c)t,x)−C(sqrt(ct²+b²),x)]/[C(0,x)−C(b,x)].

These are SAME registered singlet differences at fixed separated physical positions. Under the radial hypotheses,

F_b(t,x)/D_b(x)=E[e^(-w){(cosh(2εw)−1)/(exp(ε²w)−1)−1}], ε=b/t.

Using cosh≥1+2ε²w² and z/(exp z−1)≥1−z gives integrand ≥e^(-w)(2w−1)−2ε²w²e^(-w); the last term is bounded by (8/e²)ε² uniformly. For η>0, under the normalized e^(-w) tilt Jensen gives E_tilt w≥η^−1 log[R(1)/R(1+η)]. Therefore the exact lower certificate is

**F_b(t,x)/D_b(x) ≥ R(1){(2/η) log[R(1)/R(1+η)]−1} −(8/e²)(b/t)².**      (3)

If the actual late Wilson ordered readings have R(1) bounded below and R(1+η)/R(1) below e^(-η/2) by a fixed margin, (3) gives a positive signed fraction; the node criterion of #214 under its hypotheses would then give a positive radial edge at the corresponding quadratic distances. This bound does not rely on high momentum derivative moments or a bare contact term. There is no proof of that ratio inequality here. In a single positive mass shell of edge m, w approaches m/(2λ), so the limiting sign is (m/λ−1)e^(-m/(2λ)), showing the test's sharp limiting threshold. In a gapless power law G∝r^(-α), the energy-biased tilted mean=(α+1)/x and scaled chord response tends to zero (and (3)'s massless limit is negative, not a false positive). Positive gap at each finite x or fixed unscaled momentum tightness do not provide the uniform late estimate.

## 4. Actual ordered-lattice use and a chord-relative spin refinement

At each fixed compatible x,t,b, #269 integrated smooth shift convergence gives weak physical transverse momentum convergence. Chord weights are bounded continuous and their continuum denominator is nonzero for the nontrivial registered law at that x. Thus the bounded testers above pass through the mesh/period order at each fixed x,t, before varying late t. This does NOT claim lattice W2 convergence, uniform in x cutoff, or convergence of arbitrary unbounded chord-normalized moments. The new W2 statements are continuum comparisons for bounded-test certificates.

A refinement of #266 is to apply the cutoff-wise #265 electric half-step operator sandwich to the translated DIFFERENCE rather than the full mark. In normalized transfer notation with commuting tangent translations and polar transformation, J=T^s A T^r, ΔJ=J−V_bJ=T^s(A−V_bA)T^r. With the electric bad-spin projector Qbad and averaged single-edge multiplier as #266, the discarded endpoint HS norm squared is bounded by CN exp(−v(J0)) times ||T^(s−1/2)(A−V_bA)T^r||_HS², or the analogous earlier right-end free half-step. Powers here count elementary steps; both ends may be treated by telescope. It is an actual earlier CHORD norm, not full unfiltered R_k. Where the same-operator earlier physical guard anchors and normalizations are available, log convexity of F(s)=||T^s(A−V_bA)T^r||² gives F(s−h)/F(s)≤[F(s0)/F(s1)]^(h/(s1−s0)) for s−h≥s1>s0 and T norm one, with h=half elementary step. Fixed earlier positive normalized readings in the compatible geometry can therefore control this truncation without an independent division by a vanishing late full-source ratio. No claim this comparison is established uniformly in late periods for the selected source. In contrast a raw unfiltered HS truncation error ε√(ZR_k) yields discarded CHORD norm at most 2ε√(ZR_k), which is not relative to the tiny chord anchor without an extra estimate.

**Remaining:** prove actual Wilson signed ratio (3), or a positive bounded chord-weighted annular response at the prescribed late scaled x, using the same registered source and phase-transfer comparison. Finite pilot data when the one-sided bound has no slack do not determine the sign. Conditional criterion, no mass-gap claim.

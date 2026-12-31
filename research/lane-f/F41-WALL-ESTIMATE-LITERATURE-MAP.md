# F41. The estimate needed to carry F40 to all weak-coupling scales, and what the literature has
Lane F, Dec 31 2026. A map, not a proof. Labels: V, C, N, OPEN as before.
**How the sources were read.** Through a page reader that returns excerpts and summaries. **No source below was read in full by us.** "Abstract" = abstract only. "Part" = parts of the text. Project Euclid turned our reader away, so Balaban's four-dimensional papers were NOT read beyond abstracts. Statements about them need a check against the papers.

## 1. The estimate (E)
Box of K^4 blocks of side s, K fixed. V = wall data blocked to scale s. m(V) = least fine action of a field in the box compatible with V (a coarse action would differ by constant factors on rough walls). b(s) = 4/g^2 at scale s. Z_s(V) = integral of the Wilson weight over all fine fields in the box and in its wall layer with blocked wall data V.
 **(E_s) For EVERY V: | log Z_s(V) - log Z_s(1) + b(s) m(V) | <= (1/4) b(s) m(V) + kappa b(s),**
kappa a small absolute constant, for all s with b(s) >= b_0(K), all lattice spacings.
 - Weaker constants are enough: c b m(V) - kappa b <= log Z_s(1) - log Z_s(V) <= C b m(V) + kappa b (F40 uses only quasi-minimality; both sides are needed).
 - What it would give (C, by the scheme of F40): from every exterior the coarse action in the inner half is at most C, except with probability C e^(-c b(s)), at every scale up to a constant times the physical one.
 - Known cases: s = 1 (V, F5 Lemma 1: the error C K^4 log beta is far below kappa beta). F40 is a one-sided version for the smoothed field up to beta^(1/4 + c) (V).
**Three demands together:** (i) every scale up to b(s) = b_0; (ii) every wall, rough and of large curvature too; (iii) error kappa b(s), not per lattice site.

## 2. Source by source
| source | read | what it proves | boundary | missing for (E) |
|---|---|---|---|---|
| Balaban, variational problem and background fields, CMP 102 (1985) 277 | part | given block averages V of small curvature, a minimiser of the action exists, is unique up to gauge, regular, analytic in V; on nested domains | averages prescribed, also near the edge of the domains | small curvature only; classical, no integral |
| Balaban, RG approach I, CMP 109 (1987) 249 | abstract | d = 4, localised effective actions and beta functions, coupling renormalisation | not stated in the abstract | "restricted to small field approximation" |
| Balaban, Large field renormalization I, II, CMP 122 (1989) 175, 355 | abstract of I; II only as quoted by others | the operation R for large-field regions; with II, "ultraviolet stability of four-dimensional pure gauge field theories" | not stated in what we read; reviews speak of tori | bounds of the full partition function; no wall dependence seen |
| Magnen, Rivasseau, Seneor, CMP 155 (1993), preprint mp_arc 92-38 | part | Schwinger functions of SU(2) in d = 4 with a fixed infrared cutoff, trivial sector, axial gauge | finite box, torus or cut-off propagator | main theorem not reached; no arbitrary walls seen; the cutoff breaks gauge invariance and is not the Wilson lattice |
| Dimock, RG according to Balaban II (arXiv 1212.5562) and stability of QED in d = 3 (2009.01156) | part | stability bounds uniform in the cutoff for phi^4 in d = 3, QED in d = 3 | torus | other models, no walls |
| Faria da Veiga, O'Carroll, arXiv 2205.07376 | part | bounds on the lattice partition function per degree of freedom, all couplings | free and periodic | error per site: fails (iii) |
| Chatterjee 2016 as quoted in Brennecke, arXiv 2511.07297 | part | leading order of the free energy | gauge-fixing conditions on the box | error o(1) per site: fails (iii) |
| Balaban variational problem in the sigma model, arXiv 2403.09800 | part | one step, small coarse field, d = 2 | free (Neumann) | toy model, one step, small field |
| Luescher, Narayanan, Weisz, Wolff, Schroedinger functional, hep-lat/9207009 | abstract and part | an argument in the manner of Symanzik, checked to one loop, that Z with prescribed smooth walls needs no new counterterm | **smooth walls at two times** | not rigorous, perturbative, smooth walls. It is the physicists' form of (E) for smooth V, and supports it |
| Chatterjee, Yang-Mills for probabilists, arXiv 1803.01950 | part | survey; credits Balaban with ultraviolet stability in d = 3, 4 | nothing on walls | |
| Cosme, audit of Balaban's programme (Nov 2026, not refereed, AI-assisted) | part | proves nothing; says the second-order coupling flow was never published, crediting Dimock's slides | says little on walls | a warning to check, not a result |
| Lopatto, Aronow, d = 3 continuum limit on a torus III (Oct 2026) | abstract | claims a continuum limit in d = 3, fixed torus; labelled by its page as AI-generated and checked by no human | torus | d = 3, unchecked |
Not read: Balaban, CMP 116 (1988) and 119 (1988), the cluster expansion and convergent expansion papers; arXiv 2612.30552 (Dec 2026, "Spectral convergence and continuum gap persistence"); the page reader was over its limit for that site.

**Verdict of the map:** in what we could read, nothing gives (E). The nearest pieces are Balaban's minimiser theorem (small curvature) and his large-field operation (total partition function). The combination "every wall, every scale, error kappa b(s)" was not found. This is not proof that it does not exist: the four-dimensional papers have to be opened.

## 3. How strong is (E)?
- **Free Maxwell and U(1) at weak coupling: (E) should hold at all scales (C).** b does not run, the integral is Gaussian, the error is a constant depending on K. So (E) is not gap-bearing. What fails in U(1) is the step after it, F2's filling bound.
- **SU(2) with two massless adjoint flavours: (E) should hold too wherever b >= b_0 (C, hypothesis H2A).** b falls from its bare value and stops: two-loop value g*^2 = 7.9; a lattice study (Hietanen, Rummukainen, Tuominen, arXiv 0904.0864, part read; no continuum extrapolation) finds g*^2 about 2 to 3 (N), so b* about 1.3 to 2. If b* were above b_0 the estimate would hold at every scale in a massless theory.
- **It does stop where the coupling becomes of order 1, and in fact earlier (C):** by crude counting the error must beat the entropy of the K^4 blocks, b_0 of order K^4/kappa. The true b_0 may not depend on K (for Gaussian Maxwell with linear blocking the error is 0).
- So (E) would bring screening from beta^(1/4 + c) up to a scale where b = b_0, a large constant. It would not touch (M_weak), which needs b of order 1 or less. **(E) is a tool (necessity not shown), very large to prove, and not the gap.** With matter fields the wall data of the matter must be specified too. All that separates pure SU(2) from the adjoint comparator happens after it.

## 4. Consequence
Do not start proving (E): a Balaban-size project that cannot decide the gap. The open core is the passage from b_0 through b of order 1 (F34 section 4), where no source we saw has a rigorous statement either.

## Referee note
One pass, Dec 31: reading caveats honest; the corrections above applied.

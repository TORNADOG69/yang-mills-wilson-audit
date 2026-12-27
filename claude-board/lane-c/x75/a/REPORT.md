# X75-a: Bałaban lattice Yang–Mills series, primary-source check (Dec 27 2026)

## Access status (read first)
- Project Euclid (all CMP pages and PDFs): blocked by an hCaptcha security check. Left untouched. No full text.
- Springer (link.springer.com): HTTP 503 "Backend is unhealthy" in the browser. Fetch tool got stored abstract pages for some DOIs, then robots-unreachable for the rest.
- Deep Blue (U. Michigan repository): one stored PDF read (CMP 102, 277–309). Its live site blocks this IP.
- Rutgers repository, OpenAlex, MaRDI: metadata only, no abstracts.
- No mirrors, caches or archives were used.

**So none of the 4D papers (CMP 109, 116, 119, 122 I/II) was read in full.** Everything below about them is FROM-ABSTRACT or SECONDARY, and marked as such. UNVERIFIED means my own recollection, not checked at any source.

## Paper by paper

| CMP | Title (short) | Status | What is verified |
|---|---|---|---|
| 89 (1983) 571–597 | Regularity and decay of lattice Green's functions | FROM-ABSTRACT (Springer) | Lattice covariant Laplacians in external gauge fields are positive. Their Green's functions decay exponentially and have continuum-like regularity. "All the bounds are uniform in the lattice spacing." No group or dimension in the abstract. |
| 95 (1984) 17–40 | Propagators and RG transformations I (DOI 10.1007/BF01215753) | NOT-OPENED | Metadata only. |
| 96 (1984) 223–250 | Propagators and RG transformations II (DOI 10.1007/BF01240221) | NOT-OPENED | Metadata only. |
| 98 (1985) 17–51 | Averaging operations for lattice gauge theories | FROM-ABSTRACT | Averaging operations for gauge fields and gauge transformations. It characterizes classes of configurations on which they are regular, "e.g., analytic". Analyticity enters here. |
| 99 (1985) 75–102 | Spaces of regular gauge field configurations and gauge fixing | FROM-ABSTRACT | On gauge-invariant regularity spaces with properly chosen gauge-fixing conditions, configurations are "small and regular". |
| 102 (1985) 255–275 | UV stability of 3D lattice pure gauge theories | NOT-OPENED | Title only. Secondary (Jaffe's Clay text, A. Jaffe's site): 3D lattice with **periodic b.c.**, approximating a torus, with estimates uniform as the spacing goes to 0. |
| 102 (1985) 277–309 | Variational problem and background fields | **READ-AT-SOURCE** (Deep Blue stored PDF, OCR garbled) | Thm 1 (Intro): for configurations obeying a regularity condition, the action restricted to fields with fixed block averages has a minimum, unique up to gauge (the background field). It satisfies local regularity bounds on cubes of size about 2M·L^(j+1). Constants depend only on d and L (p. 279). Proof by induction in k. **d is general.** The action carries a factor η^(d−4) (p. 277, eq. 5). Fields lie in a complexified Lie algebra, with general N×N matrices mentioned (p. 282). No specific group is named in what was read. Torus vs infinite lattice not stated in what was read. It does not mention UV stability, Schwinger functions or the continuum limit. |
| 109 (1987) 249–301 | RG approach I: effective actions in a small field approximation and coupling constant renormalization **in four dimensions** | FROM-ABSTRACT (Springer) | Four-dimensional pure gauge theory, **restricted to the small-field approximation**. Localized effective actions come from cluster expansions in one-step RG transformations. He "construct[s] also β-functions" and defines coupling renormalization "by a recursive system of renormalization group equations". |
| 116 (1988) 1–22 | RG approach II: cluster expansions | NOT-OPENED | Title only. |
| 119 (1988) 243–285 | Convergent renormalization expansions for lattice gauge theories | FROM-ABSTRACT | An inductive description of the **complete effective densities including large-field domains**, whose form the RG transformations preserve. "This completes the renormalization group analysis for superrenormalizable models", with convergent expansions in that case. That means d = 3, not d = 4. |
| 122 (1989) 175–202 | Large field renormalization I: the basic step of the ℝ operation | FROM-ABSTRACT | It constructs a renormalization operation ℝ for large-field-region terms. This "removes the main obstacle to prove the ultraviolet stability of four-dimensional gauge field theories". "The proof will be completed in the second part." |
| 122 (1989) 355–392 | Large field renormalization II: localization, exponentiation, bounds for ℝ (DOI 10.1007/BF01238433) | NOT-OPENED | No abstract reachable. Cited by later papers (e.g. arXiv:1903.09829, refs [6, 7]) as the place where d = 3, 4 UV stability bounds are proved. |

"Large field renormalization operation for classical N-vector models" belongs to Bałaban's separate N-vector series. It was not chased.

## Answers

**(1) Is UV stability of 4D lattice YM on a fixed periodic torus, uniform in a, proved there? In what form?**
What is verifiable is less than the folklore. Three things are checked:
- The CMP 122 I abstract presents ℝ as removing the main obstacle to 4D UV stability, with the proof completed in part II.
- The secondary sources agree on it. Jaffe–Witten (Clay text) says the 3D lattice had periodic b.c. with estimates uniform in the spacing, and that 4D was a "qualitative break-through", including "an analysis of asymptotic freedom" and "large values of the gauge field". Summers (arXiv:1203.3991) says UV stability was proved "on a lattice of arbitrary bond length". Magnen–Rivasseau–Sénéor (mp_arc 92-38) say the effective action on the unit lattice "remains bounded" in **finite volume**.
- No source I could open states the form of the bound.

Not checked at source: whether the bound is two-sided, e^{−E·vol} ≤ Z/Z_0 ≤ e^{+E·vol}, with E independent of a and linear in physical volume. That is my UNVERIFIED recollection of the CMP 122 II result. The gauge group in CMP 122 II is also unverified. Do not cite "SU(2)", "SU(N)" or "two-sided, linear in volume" as Bałaban's statement until CMP 122 II §1 has been read.

**(2) Convergence of correlations or Schwinger functions as a → 0?**
No, by every source reached. Summers: "the series of papers came to an end before exact Schwinger functions were constructed". MRS: a UV limit of gauge-invariant observables follows by compactness, but it is "not necessarily unique". Jaffe–Witten: the results "need to be extended to the study of expectations of gauge-invariant functions of the fields". This is consistent with board items M143–M151: bounds only, no convergence at fixed scale.

**(3) Where do the group, compactness and d = 4 enter?**
- d: the action carries η^(d−4) (CMP 102b, READ-AT-SOURCE). In d = 3 the coupling has positive mass dimension, so the theory is superrenormalizable. CMP 119's abstract says its analysis completes only the superrenormalizable case. In d = 4 the coupling is marginal, so it must be renormalized. CMP 109 builds β-functions and a recursive flow of g_k for exactly that, and Jaffe–Witten name "asymptotic freedom to control the renormalization group flow" as the new 4D ingredient.
- The sign of the one-loop coefficient, which is what makes the flow asymptotically free, is what requires a non-abelian group. Where Bałaban states this was not read. UNVERIFIED.
- Compactness: MRS name "compactness of integration over the gauge group in Balaban" as what replaces their own cutoff bound. So compactness is used for large-field and measure bounds.
- The group: CMP 102b works with a complexified Lie algebra and N×N matrices. That suggests a general compact matrix group, but it is not confirmed for the 4D papers.

**(4) Twisted tori, transfer-matrix (time) uniformity, or the gap?**
Nothing found in any abstract or secondary source reached.
- Boundary conditions: only periodic is reported (Jaffe–Witten, for 3D). No 't Hooft twist appears anywhere.
- Transfer matrix: no transfer-matrix or time-direction uniformity statement appears.
- The gap: Jaffe–Witten say that new ideas are needed for a gap uniform in volume, and that present methods do not give the infinite-volume limit.
- The only mass-gap work by Bałaban among these is with Brydges, Imbrie and Jaffe on the abelian Higgs model (U(1), d = 2, 3, periodic b.c. "not crucial"). Per Summers, its final step never appeared.

## What to do to close the gaps
CMP 122 II §1 and the CMP 109 introduction need reading by a human, either through Project Euclid (open access, but behind a human check) or a library Springer login. Points to check there:
- the exact UV-stability inequality (one- or two-sided, volume dependence)
- the gauge-group hypothesis
- the torus size and boundary conditions
- the statement of the g_k flow

## Sources (data only)
- Springer abstract pages for DOIs BF01214744, BF01211042, BF01466594, BF01215223, BF01217741, BF01257412 (stored copies)
- Deep Blue: CMP 102, 277–309 PDF (stored copy)
- arthurjaffe.com: QuantumYangMillsWebRevised.pdf (Jaffe–Witten)
- arXiv:1203.3991 (Summers)
- web.ma.utexas.edu/mp_arc/e/92-38.tex (MRS)
- arXiv:1903.09829
- arXiv:1602.01222
- arXiv:1108.1335
- Rutgers, OpenAlex and MaRDI metadata

# SCOUT-M151: what UV-stability results prove about the block marginal at fixed physical scale l

Scout pass, 25 Dec 2026. Web search plus pages that search returned. No primary Bałaban PDF could be read:
Project Euclid sent a bot-check page and was not worked around. Springer pages gave abstracts only.
Confidence labels:
- READ = I read the paper text itself.
- ABS = abstract or zbMATH review only.
- SEC = a secondary source says so (named).
- MEM = my own memory, not checked this pass.

Question: 4D lattice SU(2)/SU(N), Wilson action, fixed finite physical torus, a -> 0 along asymptotic
freedom. What is proved about the measure seen at a fixed physical block scale l, meaning the exact
block-spin marginal or effective action after integrating out everything below l?

---

## 1. Bałaban's series (CMP 1983-1989)

The papers that matter for 4D, with what I could check:

| Paper | Claim | How sure |
|---|---|---|
| Ultraviolet stability of three-dimensional lattice pure gauge field theories, CMP 102 (1985) 255-275 | UV stability for **3D** pure gauge | SEC (nLab list); title |
| Propagators and renormalization transformations for lattice gauge theories I, II, CMP 95, 96 (1984); Averaging operations ..., CMP 98 (1985); Spaces of regular gauge field configurations ..., CMP 99 (1985) | Infrastructure: block averaging of group-valued fields, gauge fixing per phase cell, propagators | MEM (titles and roles from memory) |
| Renormalization group approach to lattice gauge field theories I. Generation of effective actions in a small field approximation and a coupling constant renormalization in four dimensions, CMP 109 (1987) 249-301 | 4D pure gauge, **small-field approximation only**. Builds a sequence of localized effective actions by cluster expansions in single RG steps. Builds beta-functions and the coupling renormalization through recursive RG equations. | ABS (Springer abstract) |
| II. Cluster expansions, CMP 116 (1988) 1-22 | Cluster expansions for the step-k densities, so the small-field effective actions come out local with decay bounds | ABS title only; role MEM |
| Convergent renormalization expansions for lattice gauge theories, CMP 119 (1988) 243-285 | Inductive form of the **full** effective densities, large-field regions included. RG steps preserve that form. This *completes* the RG analysis and gives convergent expansions **for superrenormalizable models** (so 3D, not 4D). | ABS (Springer abstract) |
| Large field renormalization I. The basic step of the R operation, CMP 122 (1989) 175-202 | Builds the large-field renormalization operation R, which "removes the main obstacle to prove the ultraviolet stability of four-dimensional gauge field theories"; "the proof will be completed in the second part" | ABS (Springer abstract, quoted) |
| Large field renormalization II. Localization, exponentiation, and bounds for the R operation, CMP 122 (1989) 355-392 | zbMATH review: if the effective couplings stay in ]0, gamma] for gamma small enough, the effective densities rho_k keep the inductive form and satisfy all the bounds of the earlier papers. This is "the main result of the whole sequence of papers". UV stability bounds "of the same type as for superrenormalizable models" follow as an immediate consequence. | ABS (zbMATH review via MaRDI). I could not read the text. |

Answers to 1(a)-(d):

- **(a) Upper and lower bounds on partition functions, uniform in a (UV stability): YES.** The 4D statement is in Large field renormalization II (CMP 122, 1989), as the final consequence of the series. zbMATH calls it UV stability bounds "of the same type as for superrenormalizable models". The usual form, from memory (MEM), is exp(-c|T|) <= Z_a / Z_a^free-normalisation <= exp(+c|T|) on a fixed physical torus T, uniform in a, with c independent of a. I could not read the exact normalisation or counterterms. Pure 4D YM gauge invariance should leave only coupling renormalisation plus a vacuum-energy constant, but that is MEM. Sources: ABS (zbMATH), SEC (Chatterjee 2018 §6: "Ultraviolet stability of three- and four-dimensional non-Abelian lattice gauge theories by phase cell renormalization"; Dimock 2002 math-ph/0210020: Bałaban proved "basic stability bounds for pure Yang-Mills YM3, YM4").
- **(b) Uniform bounds on the effective action at scale l: YES, in Bałaban's own norms.** The step-k effective densities rho_k keep an inductive form on every RG step. That form is a small-field local action with renormalized coupling g_k, plus polymer remainders with exponential decay, plus large-field regions controlled by R. The bounds are uniform in the number of UV steps, provided the running coupling stays small, i.e. g_k in ]0, gamma]. SEC: Magnen-Rivasseau-Sénéor 1992 (mp_arc 92-38 intro, read; 92-41, read) say "the resulting effective action on the unit lattice remains bounded" as the lattice spacing goes to zero. SEC: Jaffe-Witten (Clay description §6.5, read): Bałaban "established many interesting properties of the effective action", and "these estimates are uniform in the lattice spacing" (said of the 3D work, then extended to 4D as a "qualitative breakthrough"). Caveat: the bounds hold only while the effective coupling is small. That is exactly why they stop at a fixed physical scale where g(l) <= gamma. They say nothing past the crossover. Exact norms and theorem numbers: NOT READ.
- **(c) Convergence of effective actions / block marginals as a -> 0: NO, not proved in Bałaban.** All the sources I found agree.
  - MRS 92-38 and 92-41 (read): boundedness gives an UV limit for gauge-invariant observables such as smoothed Wilson loops "at least for subsequences"; "the limit is not necessarily unique".
  - Quanta, 9 Dec 2026 (read, journalism): Bałaban "nearly completed step one", showing one statistical measurement stayed finite, but "he couldn't quite guarantee that it was marching toward a unique value".
  - Chatterjee 2018 §6 (read): phase-cell methods usually "settle for subsequential convergence by a compactness argument", and "there is yet no construction of a continuum limit of a lattice gauge theory in any dimension higher than two".
  - Jaffe-Witten §6.5 (read): the results "need to be extended to the study of expectations of gauge-invariant functions of the fields", which is "an important step toward establishing the existence of the continuum limit on a compactified space-time".
- **(d) Continuum limit of correlation functions: NO.** Bałaban treats the partition function, i.e. vacuum energy plus effective densities. He gives no correlation functions, no observables with sources, and no limit. MRS 92-41 (read): Bałaban's work "does not construct Schwinger functions" (these are not gauge invariant). Gauge-invariant observables come only by compactness, along subsequences. SEC: MRS, Jaffe-Witten, Chatterjee. Tanimoto's 2025 Roma Tre slides (read) list "~1989 Yang-Mills d=3,4 (incomplete) UV stability".

What I could not read: any Bałaban full text. Project Euclid refused (bot check, not worked around). Springer gave abstracts only. So I have no theorem numbers or sections inside the papers, no exact norm on rho_k, and no exact counterterm list.

## 2. Magnen-Rivasseau-Sénéor, "Construction of YM4 with an infrared cutoff", CMP 155 (1993) 325-383

Read from the mp_arc 92-38 TeX preprint: intro and sections I-V. The last ~1/3 was not reachable, including the Section VIII theorem. Also read the companion outline mp_arc 92-41, "Rigorous results on the ultraviolet limit of non-Abelian gauge theories".

- **What is constructed:** the Schwinger functions, meaning gauge-field correlation functions in a gauge (not gauge-invariant observables), of pure **SU(2)** YM4. They are in the trivial topological sector, with **no UV cutoff** in the end. That is a UV continuum limit, but in the **continuum** with a momentum-space regularisation, **not** the lattice Wilson action. READ.
- **Infrared:** a fixed infrared cutoff that is never removed. It is either on the propagator, or finite volume with boundary conditions, e.g. the torus R^4/Z^4 with the zero mode deleted. READ.
- **Gauge:** a regularized **axial gauge** (A_0 = 0) as the starting point. For small fields it switches to a background-dependent "homothetic" Landau/Feynman-like gauge with parameter near 3/13. Gauge-restoring counterterms are handled by a limit. The result is not Euclidean invariant. READ (intro) and SEC (Chatterjee §6).
- **Main result per authors:** Slavnov identities hold non-perturbatively (Theorem at the end of §VIII). The authors say they "do not claim to provide here the proofs of convergence of our expansion in all detail", only "a detailed outline". READ (abstract and intro). I did NOT read the theorem.
- **Not done:** removing the IR cutoff, large gauge transformations and instantons, the full OS axioms, composite and gauge-invariant operators (left for later). READ.
- **Convergence of the effective action at a fixed scale?** Not in the form asked. It is a continuum multiscale (phase-space) expansion in which the UV limit of Schwinger functions is claimed via convergent expansions. There is no lattice block-spin marginal and no statement about a gauge-invariant effective action at scale l. Any "effective action" is gauge-fixed and momentum-cutoff. READ (intro) plus my inference.

## 3. Later expository and status work

- **Dimock, "The Renormalization Group According to Balaban" I-III** (arXiv 1108.1335, 1212.5562, 1304.0705; JMP / Rev. Math. Phys. ~2011-2014). These cover **phi^4_3 on a toroidal lattice**, not YM. Paper III "demonstrate[s] convergence of the expansion and complete[s] the proof of a stability bound". Here "convergence" means convergence of the cluster/RG expansion for Z, not of the continuum limit. The goal is stability bounds "uniform in the ultraviolet cutoff". READ (abstract and intro). The papers do not discuss YM.
- **Dimock, QED_3 series** (math-ph/0210020, 2002; 1502.02946, 2015; 2009.01156, 2020-21; Roma Tre lectures 2022). The result is UV stability in finite volume, uniform in lattice spacing, e.g. Thm 3 of the lectures: 1/2 <= Z(N,e)/Z(N,0) <= 3/2. "The continuum limit as the lattice spacing goes to zero should also be feasible". Correlation functions and infinite volume are "problems for the future". READ. The lectures also say (§7) that the technique "probably does not work for strictly renormalizable models". Dimock 2002 says Bałaban proved "basic stability bounds for pure Yang-Mills YM3, YM4". So even the cleanest modern rewrite of Bałaban's method gives **bounds, not convergence**, and in 3D only.
- **Chatterjee, "Yang-Mills for probabilists"** (arXiv 1803.01950, 2018) §6. Bałaban: UV stability in 3D and 4D by phase-cell renormalization. MRS: direct continuum construction in a gauge-breaking regularisation. Status: "no construction of a continuum limit of a lattice gauge theory in any dimension higher than two"; usually "one settles for subsequential convergence by a compactness argument". READ.
- **Jaffe-Witten, Clay problem description** §6.5. Bałaban's effective-action estimates are uniform in lattice spacing. The 4D extension was a "qualitative breakthrough". The results still "need to be extended to ... expectations of gauge-invariant functions". There is no route to T^4 -> R^4. READ.
- **Douglas, status report (2004)**: "The state of the art remains the works of Balaban and of Magnen, Rivasseau and Seneor". No detail. READ.
- **Dybalski-Stottmeister-Tanimoto, arXiv 2612.00046 (Dec 2026)**, "Towards an understanding of the YM existence and mass gap problem". This continues their work on Bałaban's approach. First step: control the continuum limit of the **partition function** (§2.3); correlation functions come later. They call the macroscopic action the "weakest point". READ (html). It does not claim block-marginal convergence. Related: their arXiv 2403.09800 on the Bałaban variational problem in the sigma model (title only).
- **2026 AI-assisted constructions (very relevant to Q4, unrefereed).** Read only through secondary sources.
  - OpenAI (announced 26 Oct 2026; Lean code 10 Nov; working group D. Gross chair, M. Douglas, A. Jaffe, I. Klebanov, N. Nekrasov). Status summary dated 30 Nov 2026 (nLab-hosted PDF, read): Wilson LGT on a 4-torus of side L_p with spacing a_N. The construction chooses a_N, beta_{N,p} and the renormalized lattice fields. **"a_N -> 0 at fixed volume: full limit along the chosen sequence; no universality shown."** Infinite volume comes "by compactness, only along a subsequence; limit not shown unique". The phases each satisfy OS, but are not shown to agree. There is no mass gap.
  - Woit's blog (read) quotes the committee: "Balaban's ideas were among the important elements that recently enabled OpenAI" to reach the continuum limit. Quanta, 9 Dec (read): short-distance measurements "approach unique values as the Lego bricks vanish".
  - Alpöge-Sussman (Claude-assisted, posted ~9 Nov, Lean certificate ~20 Nov per Quanta): SU(2) Wilson action, continuum limits on tori and R^4 by finishing Bałaban's program. Quanta: a "unique Yang-Mills field over short distances". The zeroth draft is conditional on inputs declared in its §9 (postcutoff.com, AI-written summary, read).
  - None of these pages says whether the convergent finite-volume objects are the exact block marginal / effective action at a fixed scale l, or correlation functions of smeared or gauge-invariant observables. They also don't say whether the full limit holds for all a -> 0 or only along the constructed sequence (the status sheet says "along the chosen sequence; no universality"). SEC only. The primary documents (the GitHub assessment, the 1147-page manuscript, Armstrong's 287-page version) were not read. Their links appeared only inside fetched pages, and a search did not surface them.

## 4. Does any result give a limit (not just a bound) for the exact block marginal at fixed l, finite volume, a -> 0?

- **Classical literature (Bałaban, MRS, Dimock, Federbush): NO.**
  - Bałaban gives uniform bounds on the step-k densities, hence compactness. Any limit is along subsequences and may not be unique (MRS 92-38/92-41, read; Chatterjee §6, read).
  - MRS give a claimed full UV limit, but of gauge-fixed continuum Schwinger functions with an IR cutoff. That is not a lattice block marginal.
  - Federbush's phase-cell series ("A phase cell approach to Yang-Mills theory", CMP ~1986-87) is MEM and gives at most stability-type results.
- **2026 claims: possibly yes for finite-volume correlation functions, unrefereed, SEC only.** The OpenAI construction is reported to give a full a_N -> 0 limit at fixed volume along its chosen sequence. Alpöge-Sussman report uniqueness "at short distances". I found **no statement** that either proves convergence of the exact block-spin marginal / effective action at a fixed physical l, as opposed to the correlators. That would have to be checked in the primary documents. If their proof runs Bałaban's RG to a fixed scale, a convergent effective density at that scale may well be an intermediate lemma. That is a GUESS.

---

## 5-line summary

1. Bałaban (CMP 109 (1987), 116 (1988), 119 (1988), 122 (1989) I and II) proves 4D **UV stability**: two-sided bounds on Z on a fixed torus, uniform in a. He also proves **uniform bounds on the step-k effective densities** in his inductive small-field / polymer / large-field form, valid while g_k <= gamma. The final step is in Large field renormalization II (zbMATH; full text not read).
2. He proves **no convergence**. Effective actions, block marginals and gauge-invariant expectations get only compactness, i.e. subsequential limits that may not be unique (MRS 1992 intro; Chatterjee 2018 §6; Jaffe-Witten §6.5; Quanta 2026).
3. MRS (CMP 155, 1993) claim a full UV limit of **gauge-fixed** (regularized axial, then background-Landau-type) SU(2) Schwinger functions in the **continuum** with a **fixed IR cutoff**. There is no lattice Wilson action, no gauge-invariant block marginal, and some proofs are only outlined.
4. Modern expositions (Dimock 2011-2022, phi^4_3 and QED_3) again give **stability bounds uniform in a, not convergence**. Dimock says the method probably fails for strictly renormalizable models. So nothing classical controls the crossover or strong-coupling large-field regime past the scale where g(l) <= gamma.
5. The only reported **convergence** at fixed volume is the unrefereed 2026 OpenAI construction ("full limit along the chosen sequence; no universality") and Alpöge-Sussman ("unique at short distances"), both via secondary sources. Neither is documented as proving a limit for the exact block marginal at fixed l. Check the primary manuscripts before relying on this.

## Sources used (searched, then read)
- mp_arc 92-38 (MRS TeX preprint and abstract page), mp_arc 92-41 (MRS outline)
- Springer abstract pages: BF01215223 (CMP 109), BF01217741 (CMP 119), BF01257412 (CMP 122 I)
- MaRDI / zbMATH review of Large field renormalization II; Rutgers record (CMP 122(3) 355-392)
- nLab Bałaban page; Clay yangmills.pdf (Jaffe-Witten); Douglas status PDF (nLab)
- arXiv 1803.01950 (Chatterjee); 1212.5562, 1304.0705 (Dimock RG I-III); math-ph/0210020, 1502.02946, 2009.01156 (Dimock QED3); Dimock Roma Tre lectures 2022
- Tanimoto Roma Tre slides 2025; arXiv 2612.00046 (Dybalski-Stottmeister-Tanimoto); arXiv 2612.06189 (TRG roadmap; only quotes the committee)
- 2026 claims: Quanta 9 Dec 2026; YM-Mass-Gap-Status 2026-11-30 (nLab PDF); Woit blog; postcutoff.com items (AI-written); pasqualepillitteri.it; magica.com; explainx.ai
- Refused / not read: Project Euclid (bot check), every Bałaban full text, MRS §VIII, the OpenAI and Alpöge-Sussman primary documents

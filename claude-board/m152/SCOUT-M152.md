# SCOUT-M152: literature check (written 2026-12-25)

Scope: web search plus pages that search returned. I did not follow links that showed up only inside fetched pages. I left pages that refused the fetch.
Our normalization (O): S = beta_W * sum_p (1 - 1/2 tr U_p), SU(2). This is the standard Wilson beta_W.
Conversion: SZZ-type weight exp(N beta Re Tr Q_p) at N = 2 equals exp(4 beta * (1/2 tr U_p)). So beta_W = 4 beta_SZZ, and in general beta_W = N^2 beta_SZZ.
How-sure tags:
- PRIMARY: I read the primary text through the fetch tool's extraction.
- ABSTRACT: I read only the record page or abstract.
- SECONDARY: another source describes it.
- MEMORY: background knowledge, not checked here.

---------------------------------------------------------------------
## Part A: explicit strong-coupling ranges for 4D SU(2)/SU(N) lattice YM

### A1. Shen–Zhu–Zhu, "A stochastic analysis approach to lattice Yang–Mills at strong coupling", CMP 400 (2023) 805–851 (arXiv 2204.12737)
- Claim: Assumption 1.1 requires K_S = (N+2)/2 - 1 - 8N|beta|(d-1) > 0 for SU(N). That is equivalent to |beta| < 1/(16(d-1)), uniform in N. Under it they prove:
  - a unique infinite-volume limit;
  - exponential decay of covariances of cylinder functions (Cor. 1.6);
  - a Langevin/Poincaré spectral gap.
- Their weight is exp(N beta Re sum Tr Q_p).
- For d = 4 the bound is beta_SZZ < 1/48. In (O) that is **beta_W < 1/12 ≈ 0.0833**.
- Conversion is high confidence. Two independent 2026 preprints use the same map, beta_W = N^2 beta_SZZ, giving 4/48 for SU(2) and 9/48 for SU(3).
- The decay rate c_N is given only roughly (Remark 4.12).
- Refereed: yes. The CMP citation was confirmed in Shen's 2026 reference list.
- Wording note: SZZ prove exponential decay of correlations in infinite volume and a gap for the Langevin generator, not a transfer-matrix gap. A 2026 unrefereed 3D paper (Francescato, hexagon 2612.00919) makes this point explicitly. For a reflection-positive state, uniform exponential decay on a dense set does give a transfer-matrix gap. Still, "lattice gap" should mean "exponential decay of correlations / mass gap" when citing SZZ.
- How sure: PRIMARY.

### A2. Osterwalder–Seiler, Ann. Phys. 110 (1978) 440–471; Seiler, LNP 159 (1982)
- Claim: convergent cluster expansion at strong coupling, uniform in volume. It gives:
  - a mass gap;
  - an infinite-volume limit;
  - analyticity;
  - an area law for groups with nontrivial center.
- Condition: "beta sufficiently small". Every source I read that describes it, five of them, gives no number:
  - SZZ 2023 say it becomes "beta N small" under 't Hooft scaling, with no explicit range.
  - Cao–Nissim–Sheffield 2025 Fig. 1 give "beta <<_d 1/N", i.e. beta <= c(d)/N with an unspecified c(d).
  - Francescato 2026 says "no numerical threshold in the sources read".
  - Shen 2026 and Lemoine 2026 give no number either.
- The "Sonny" Zenodo preprint (A12) says OS gave a qualitative gap and calls its own contribution "strictly quantitative".
- I could not read OS78 or LNP 159 themselves. The Project Euclid copy that search returned served a bot-protection page, which I left alone. LNP 159 is paywalled at Springer.
- How sure: SECONDARY, but the secondary sources agree. I cannot rule out a buried numerical constant in OS78 or Seiler. If one exists, it would be tiny, as is usual for cluster expansions.

### A3. Schor (SU(2) glueball spectrum, early 1980s)
- Claim: gap = -4 ln beta + r(beta) for beta << 1. This is asymptotic and gives no explicit range.
- Where: cited in Faria da Veiga–O'Carroll (arXiv 2509.03513, Jan 2026, unpublished). That paper itself gives only "beta << 1".
- How sure: SECONDARY.

### A4. Brydges / Federbush / Battle cluster expansions; Kotecký–Preiss; Fröhlich–Spencer; Mack–Göpfert
- Not found by search with an explicit 4D SU(N) range. A Cambridge book chapter that search returned (Creutz, "Quarks, gluons and lattices") gives only a leading-order gap formula and a heuristic "radius of convergence about 5" for the SU(3) string-tension series.
- From MEMORY, not checked here:
  - Fröhlich–Spencer (1982) and Mack–Göpfert (1982) concern abelian U(1)/Z_N models: the Coulomb phase, and 3D confinement at all beta.
  - Brydges–Fröhlich–Seiler concerns Higgs models.
  - Kotecký–Preiss is a general polymer criterion with no stated gauge-theory number.
  - None of these gives a 4D non-abelian range that beats 1/12.
- How sure: MEMORY / SECONDARY.

### A5. Chatterjee, strong coupling SO(N) large N (CMP 366 (2019), arXiv 1502.07719)
- Claim: Wilson-loop limits, factorization, an area-law upper bound and analyticity for |beta| <= beta_0(d). beta_0(d) is never computed.
- No mass gap or decay-of-correlations claim.
- Weight exp(N beta Tr Q_p) on SO(N).
- Refereed.
- How sure: PRIMARY.

### A6. Chatterjee, "A probabilistic mechanism for quark confinement" (arXiv 2006.16229; CMP 2021, journal from MEMORY)
- Claim: conditional. It assumes exponential decay of correlations under all boundary conditions at some coupling and derives confinement. No explicit beta range and no gap proved.
- How sure: ABSTRACT.
- "Wilson loops in Ising lattice gauge theory" (Chatterjee, CMP 2020) is Z_2 at weak coupling, so it is not relevant to the SU(2) gap. That is from MEMORY, not fetched.

### A7. Basu–Ganguly, "SO(N) lattice gauge theory, planar and beyond" (arXiv 1608.04379; CPAM, journal from MEMORY)
- Claim: 2D, area-law bounds for |beta| < beta_0 with beta_0 unspecified. No gap.
- How sure: PRIMARY.

### A8. Jafarov, "Wilson loop expectations in SU(N) lattice gauge theory" (arXiv 1610.03821)
- Claim: 1/N expansion for |beta| <= beta_0(d,k), unspecified. No gap.
- How sure: PRIMARY.

### A9. Cao–Nissim–Sheffield, "Expanded regimes of area law for lattice Yang–Mills" (arXiv 2505.16585 v3, Sep 2025)
- Claim: area law for U(N), uniform in N. Standing assumptions are N >= 10^{10 d^10} and beta <= 10^{-10d}/d. Small N falls back to the non-explicit OS thresholds.
- No explicit mass gap range. SU(N) is only expected (Remark 1.3(5)). SU(2) gets no explicit number.
- Journal status not stated in the text.
- Francescato 2026 cites a CNS area law (not a gap) for beta < 1/4 in 3D Wilson normalization. I did not open that source.
- How sure: PRIMARY for 2505.16585.

### A10. Adhikari–Cao, Ann. Probab. 53 (2025); Forsström et al.
- Finite gauge groups at weak coupling: beta >= (114 + 4 log|G|)/Delta_G. Explicitly not SU(N).
- Forsström et al. work on finite and abelian groups (Wilson loops, decay of correlations).
- How sure: PRIMARY (Adhikari–Cao), SECONDARY (Forsström).

### A11. Nissim, "U(N) lattice Yang–Mills in the 't Hooft regime" (arXiv 2510.22788, 2025)
- Claim: mass gap, a unique infinite-volume limit and factorization for U(N) at small beta. Shen 2026 groups it with SZZ as giving an "explicit beta_0 uniform in N", but I saw no number.
- U(N), not SU(2).
- Refereed status unknown.
- How sure: SECONDARY (Shen's citation and an AI review site).

### A12. 2026 papers with explicit ranges (all unrefereed unless noted)

**(a) Bhattacharjee, Bhattacharya, Lockwood, Romanov, Sessford, Singha Roy (Preprints.org 202611.1282)**
- The claimed range changes between versions:
  - v2 (20 Nov 2026), "Lattice Yang–Mills at Weak Coupling": SU(2) Dobrushin clustering for |beta_W| < 1/3, with gap >= -log(3 beta_W). The cube condition gives a gap for 0 <= beta_W <= 9/25 = 0.36.
  - v5 (posted 23 Dec 2026), "Proof of the Yang–Mills Mass Gap from Finite Tori": abstract says gap "up to beta_W = 0.3626", uniform in volume. Torus partition functions are zero-free for |beta_W| <= 0.09.
- Normalization: beta_W = N^2 beta, which is (O).
- The page says "not peer-reviewed".
- I found no version stating 0.345. The draft's figure is probably from an intermediate version (v3/v4), which I did not read.
- How sure: PRIMARY for v2 (extracted), ABSTRACT for v5.

**(b) "Sonny" (single name), Zenodo 10.5281/zenodo.24592591 (27 Nov 2026)**
- Title claims SU(2) correlation decay and an L^2 Langevin gap "to beta_W = 0.5325", and SU(3) to beta_W = 0.7230.
- Normalization beta_W = N^2 beta_SZZ, which is (O). It says it is not a continuum gap.
- Preprint, no review stated.
- How sure: ABSTRACT, via a Global Research Space record page. I did not read the PDF.
- **This claimed range covers beta_W = 1/2.**

**(c) Shen, "Anisotropic lattice Yang–Mills: mass gap at semi-strong couplings" (arXiv 2611.39042, Dec 2026)**
- Two couplings are allowed to be finite. The rest need N^2 beta <= b_*(4), about 3e-11 by the fetch tool's arithmetic from the paper's formulas.
- The isotropic 4D case gives nothing beyond strong coupling.
- arXiv, unrefereed.
- How sure: PRIMARY.

**(d) Other 2026 preprints that search returned, not relevant to the 4D strong-coupling range**
- Faizal–Shabir (arXiv 2606.19362) claims a full 4D gap. Its beta_0 = 1/(2e C_0 c_1) has unevaluated constants.
- Fontes (Zenodo 18906249) claims SU(2) decay for beta >= 9587 (weak coupling). Normalization not given.
- Francescato (hexagon 2612.00919) is 3D only, beta <= 1.80.
- Faria da Veiga–O'Carroll (arXiv 2509.03513) gives only beta << 1.

### Part A summary
- "Largest refereed explicit range beta_W < 1/12 (SZZ, CMP 2023)":
  - The conversion is correct. SU(2) at d = 4 gives beta_SZZ < 1/48, so beta_W < 1/12.
  - I found no refereed 4D SU(N) result with a larger explicit range.
  - The older refereed work (OS78, Seiler LNP 159, the Chatterjee, Basu–Ganguly and Jafarov papers, CNS 2025) is stated as "beta small" with constants never computed, as far as the sources I could read show.
  - So the claim looks accurate, with two caveats:
    1. I could not read OS78 or LNP 159 directly.
    2. Nissim 2025 is said to have an explicit beta_0, but I did not see the number. It is also U(N), not SU(2), and its refereed status is unknown.
- The second sentence, "One unrefereed 2026 preprint (Bhattacharjee, Bhattacharya et al.) reaches about beta ≈ 0.345", should change:
  1. There is more than one such preprint.
  2. The Bhattacharjee figure depends on the version: 1/3 (Dobrushin) and 9/25 (cube) in v2, and 0.3626 in the v5 abstract (23 Dec). Neither says 0.345.
  3. The "Sonny" Zenodo preprint claims SU(2) up to beta_W = 0.5325 in the same normalization. That is above 1/2.
- Suggested wording: "In our reading, the largest refereed explicit range for a 4D SU(2) lattice mass gap (exponential decay of correlations) is beta < 1/12 ≈ 0.083 in the normalization S = beta sum(1 - 1/2 tr U_p) (Shen–Zhu–Zhu, CMP 2023, whose |beta| < 1/48 in their normalization exp(N beta Re Tr U_p)). Older strong-coupling results (Osterwalder–Seiler 1978; Seiler 1982) give the gap for beta sufficiently small without an explicit constant, as far as we found. Several unrefereed 2026 preprints claim larger explicit ranges, e.g. beta ≈ 0.36 (Bhattacharjee et al., Preprints.org 202611.1282, value depends on version) and beta ≈ 0.53 (Zenodo 10.5281/zenodo.24592591). We have not checked these."
- beta_W = 1/2 by an older result:
  - No refereed result found.
  - The only claim I found that covers beta_W = 1/2 is the unrefereed Zenodo 24592591 (to 0.5325). Reading and checking it is the obvious next step before any novelty claim at beta = 1/2.
  - Bhattacharjee et al. stop at about 0.36.

---------------------------------------------------------------------
## Part B: the 2026 AI-assisted continuum constructions

### B1. OpenAI construction (Lean source "OpenAI-YM-20261028", released by the Yang–Mills working group in the yang-mills-group GitHub organization, 10–11 Nov 2026; informal PDF "OpenAI-informal-20261115")
- Primary manuscript: not on arXiv. Search did not return the yang-mills-group repository pages themselves. Their names come from a searched page (Armstrong's informalization repo) and Woit's blog, and I did not follow those links. So I have no PRIMARY read.
- **What converges**: per Armstrong's informalization README, which compares definition by definition with the Lean statement:
  - correlation functions of renormalized lattice versions of gauge-invariant local polynomials in the curvature and its covariant derivatives;
  - the limits are smooth Euclidean correlation functions away from coincident points.
  - No Wilson loops or block marginals are mentioned. The UV part is a Bałaban-type RG at fixed volume with bounds uniform in volume.
- **Gauge group**: any compact matrix group with simple non-abelian Lie algebra, e.g. SU(N), N >= 2. The nLab sheet says "for all compact simple G".
- **Volume and mesh sequence**:
  - Lattices on 4-tori, with a -> 0 and beta / log(1/a) converging to a positive constant (the construction gives 11 C_G / (24 pi^2)).
  - First a -> 0 at fixed volume, along the whole chosen sequence. The nLab sheet says no universality is shown.
  - Then volume -> infinity along a subsequence, by compactness.
  - The infinite-volume limit is not shown unique. It decomposes into phases, and each phase reconstructs to a Wightman QFT.
  - No mention of dyadic meshes.
- **Mass gap**:
  - Not claimed (Armstrong's README "not claimed" list).
  - The nLab working-group sheet says it gives "no evidence for or against a mass gap".
  - Quanta: "The proof made no progress on the mass gap."
- **Refereeing**: none. The working group says it does "not claim to fully understand the proof yet", and later reports are AI-drafted with limited human review. Quanta reports experts calling the long-distance step "soft" (Kupiainen) and "a bit of a cop-out" (Imbrie).
- How sure: SECONDARY. Sources: Armstrong's README (detailed), the nLab status sheet dated 30 Nov 2026 by Gross, Douglas, Jaffe, Klebanov and Nekrasov, Quanta 9 Dec 2026, and Woit.

### B2. Alpöge–Sussman (Claude-assisted completion of Bałaban's program)
- Primary manuscript: not on arXiv. Material is in Sussman's GitHub repo "Yang--Mills-LLM-experiment":
  - a 153-page "ym4_manuscript_zeroth_draft.pdf";
  - LaTeX "theorem_0_complete_account_raw_I–III";
  - QED3 and YM3 folders.
- Search found a fork (mariastellaadamo/Yang--Mills-LLM-experiment) and its README. Its README says the work is "work-in-progress, written largely by LLM" and "has not been satisfactorily vetted". It states no theorem for YM4.
- Quanta reports roughly 1,400 pages of informal proof posted 9 Nov and a Lean version 20 Nov. I found neither by search.
- I did not read the PDF.
- **What converges**: per postcutoff.com's summary of the draft:
  - continuum limits on tori and on R^4, with the Wilson action;
  - Osterwalder–Schrader regularity, reflection positivity, and a Hilbert space with a vacuum;
  - conditional on the proof inputs in its Section 9.
  - Quanta: a unique field at short distances, no uniqueness at long distances.
  - The object (Schwinger functions vs. Wilson loops vs. an effective action) is not specified in what I read.
- **Gauge group**: SU(2), per postcutoff.
- **Finite vs. infinite volume**: both claimed. Uniqueness of the infinite-volume limit is not claimed.
- **Mesh sequence**: not stated in anything I read.
- **Mass gap**: not claimed. The draft says "the present paper does not address the mass gap" (quoted by postcutoff).
- **Refereeing**: none. The authors themselves call it unreadable ("slop"). Woit notes it is unchecked.
- I tried a related note in Armstrong's balaban-lean repo (notes/phase1/YMACCOUNT.md) three times and could not read it: the fetch service's own rate limit, not the site.
- How sure: SECONDARY.

### Part B summary
- Neither work has a primary manuscript on arXiv. Both live on GitHub. I did not read the main PDFs or Lean code.
- OpenAI:
  - fixed-volume torus continuum limit of renormalized local gauge-invariant correlation functions, along the full chosen mesh sequence with beta ~ (11 C_G / 24 pi^2) log(1/a);
  - any compact simple G;
  - infinite volume only along a subsequence, not unique;
  - no mass gap, unrefereed.
- Alpöge–Sussman:
  - SU(2), claimed continuum limits on tori and on R^4 with OS properties, conditional on listed inputs;
  - mesh sequence and object not visible to me;
  - no mass gap, unrefereed, self-described as unvetted.
- On the brief's "effective action / block marginal at a fixed scale" option: none of the descriptions I read say that the convergent object is a block marginal. The OpenAI statement is about correlation functions of local composite fields.

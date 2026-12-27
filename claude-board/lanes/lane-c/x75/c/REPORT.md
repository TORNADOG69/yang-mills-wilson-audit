# X75 literature audit: 2026 finite-volume continuum-limit claims (Dec 27)

Labels: READ-AT-SOURCE / SECONDARY / NOT-OPENED; V = read verbatim, C = inferred.
Already on the board (not repeated): M151 and M152 (both secondary); X31 and X50-X56 (YM Lean at 319ecd52: `Converges` quantifiers, tokens, κ, `Accepted` fields).

## 1. OpenAI construction (yang-mills-group/YM at 319ecd52, Nov 25; local clone lc/x50/src/ym). READ-AT-SOURCE
New compared with M152, which had no primary read. I read the group's assessment PDF (docs/assessment-1.pdf), docs/checks.md, checks/AcceptanceSpec.lean, checks/CommonScaleAudit.lean, submission/PublicWilson.lean, YM/Lattice/Scale.lean, YM/RG/History.lean, YM/Price/Waits.lean and ConcreteSU2.lean.

**Statement (assessment Thm 4.1; Lean `LatticeAndScale.public_limit` and `Converges`)**
- G is any closed G ⊂ U(m) with a simple nonabelian Lie algebra. SU(2) has an explicit specialization, `su2Theory` (ConcreteSU2.lean). That one goes through the weaker public `jointExistence`; `combined_acceptance` is stated for general g. (V)
- d = 4, periodic torus (sites `ZMod`), plain Wilson action with Re Tr/m. Nothing is twisted. (V)
- The construction chooses everything. Mesh a_N = 1/∏ blocks, each block odd and ≥ 3, with block sizes allowed to grow. Periods L_p = 4(M+p+1) in units of the reference spacing a_0 = 1, where M is "arbitrarily large" (Waits.lean `page`, `book`). `Fits.sizeT` forces L_p ≥ 100(⌈(log β̂_0)²⌉+1). (V)
- Bare β_{N,p} is "adjusted with the volume and lattice spacing" (assessment §4). It is fixed by a shooting condition: the RG trajectory reaches the same β_ref = `clock.bar` at spacing 1 for every (N, p). The bare β may depend on p. Only the asymptotic law is uniform in p: lim sup_N sup_p |β_{N,p}/log(1/a_N) − 11C_g/(24π²)| = 0. (V)
- **What converges.** Fix p. Take smeared n-point correlations of renormalized local gauge-invariant composites. Labels are polynomials in F and D·F. Their lattice representatives carry (N,p)-dependent coefficients c_j that are not explicit. The test functions are C_c^∞, avoid all coincident points and lie strictly inside the cell (−L_p/2, L_p/2)^4. These correlations converge along the **whole** chosen N-sequence, with no subsequence (V). The limit kernel S_p is smooth away from coincidences modulo L_p (V).
- **Infinite volume.** Only along a subsequence of p, via Arzelà-Ascoli. Bounds are uniform in p on compacts. Not unique. (V)
- Proof route: an explicit Bałaban-type RG with a symmetric gauge fixing, showing C_{N,p} is Cauchy in N (assessment §4.3, informal summary).

**Formal status**
- Lean 4.32. Comparator passed. The audit found no project axioms and no `sorryAx`; only propext, Classical.choice and Quot.sound are used (V, from the assessment and checks.md). I did not rebuild it.
- "Proposed acceptance specification, not a record of human signoff" (AcceptanceSpec header). The group: "We do not claim to fully understand the proof yet." Unrefereed.
- Our earlier "1 million lines" figure comes from Quanta. The clone has 9,457 files and about 225k lines under YM/ (C, wc).

**What it does NOT give** (V, from the assessment's "does not" list and §8)
- No mass gap.
- No uniqueness of the infinite-volume limit or of the vacuum. The infinite-volume theory is a mixture of phases.
- No Wilson loops (open question 4).
- No universality over mesh sequences or actions.
- No measure.
- No all-orders perturbative matching.
- The Lean statements say nothing about transfer matrices, block marginals or effective actions as converging objects. Whether the Cauchy proof passes through convergence of the level-0 effective density is not visible in the statements. NOT checked in the proof terms.

**Value of β_ref.** The visible `Fits` constraints only force β_ref ≳ e^0.6 and `threshold ≤ 1` at every level. I could not determine whether β_ref is large, so I cannot say whether L_p is physically small (L_p·Λ ≪ 1) (GUESS: large).

## 2. Alpöge-Sussman. NOT-OPENED (primary); SECONDARY only
- Repo github.com/ethanwsussman/Yang--Mills-LLM-experiment. I saw only its listing, and the fetch returned a stored copy from Nov 3. Files: ym4_manuscript_zeroth_draft.pdf, YM4_sketch_500.tex, YM4_assembly_overview.pdf, theorem_0_complete_account_raw_I–III.tex.
- README excerpt (V): "work-in-progress, written largely by LLM… not been satisfactorily vetted"; "YM4 (i.e. ℝ⁴, not just in finite volume)"; "YM4: Current manuscript, unfinished"; "~61k pages total slop".
- No theorem statement was visible. I did not open the PDF or .tex files, because their addresses were not in any search result.
- Armstrong's balaban-lean notes/phase1/YMACCOUNT.md: fetch-service rate limit twice (the service's cap, not the site's). Not read.
- Quanta, Dec 9 (read, SECONDARY): "constructs a unique Yang-Mills field over short distances"; long-distance uniqueness not shown; slop proof posted Nov 9; "a Lean version certifying its correctness on November 20"; about 1,400 pages. Quanta names no gauge group or volume.
- I found no Lean repo for it by search. The yang-mills-group README at 319ecd52 lists "Alpöge and Sussman, 15 November 2026 — work in progress", with no package.
- Correction to M152's wording: "SU(2), continuum limits on tori and R⁴, conditional on §9" rests only on postcutoff's AI summary. Treat the group, the volume, the observables and any uniformity in a as unknown.

## 3. Other 2026 preprints (new)
- arXiv:2612.30552 (Shabir, Gunara, Faizal; v1 18 Dec 2026). Read via fetch, first 100k of 120k characters: READ-AT-SOURCE, partial.
  - Self-described **conditional** mass-gap theorem for local fields on "a tuned family of Wilson lattices".
  - Its hypotheses include the uniform Wilson estimates, the exact-blocking UV trajectory, a matching hypothesis (4.2) and the identification with Yang-Mills. The abstract says that "establishing the uniform Wilson estimates and constructing and identifying the renormalized local fields remain open."
  - Any compact simple G. Spatial ℓ³ torus with N_t → ∞; then ℓ → ∞ along a subsequence; then a → 0.
  - Proves no continuum limit. Not an input.
- I did not open arXiv:2612.00046 ("Towards an understanding…", a title-only search hit).
- No arXiv preprint found claiming an unconditional 4D finite-volume construction or a gap. The search is not exhaustive.

## 4. Answer to the question
Does either claim give, as a proved input, the continuum limit of 4D SU(2) lattice YM on a small fixed periodic (or twisted) torus, uniformly in a?

**Alpöge-Sussman: no usable input.** The primary text is unread and the statement is unknown.

**OpenAI: yes in a narrow form, but not the form we need** (unrefereed; machine-checked with standard axioms only; the definitions are not yet human-validated).
- What it gives, for SU(2):
  - a periodic 4-torus of side L_p, in the construction's list, with L_p ≥ 100((log β_ref)²+1);
  - Wilson action with bare β_{N,p} tuned per (N, p) so that the RG reaches β_ref at unit scale;
  - mesh sequence a_N = 1/∏(odd blocks);
  - full-sequence convergence as a_N → 0 of smeared, separated, in-cell correlations of renormalized local composites.
- Ways it falls short of our need:
  - (a) Not "our" torus or β(a). Both L and β are chosen by the construction, β may depend on the volume, and no universality is shown.
  - (b) No Wilson loops, Polyakov or twisted observables, transfer matrices or block-spin marginals.
  - (c) No twisted boundary conditions.
  - (d) "Uniform in a" holds only as the Cauchy property along the chosen sequence. No rate is stated.
  - (e) Physical smallness depends on β_ref, which I could not determine.
- Where G and d enter:
  - G only through a closed matrix group with a simple Lie algebra, with Casimir C_g in the one-loop law 11C_g/(24π²).
  - d = 4 is hard-wired: periodic `Axis → ZMod`, marginality of F² and the asymptotic-freedom rate.
  - Nothing is specific to SU(2) beyond the instance file.

M117's hidden input (convergence of exact block marginals at a fixed scale) stays OPEN.

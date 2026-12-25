# M151: published UV stability gives bounds and subsequential limits of block marginals, not convergence; a subsequence helps (B1) only in a weak form (main + literature scout, Dec 25)
Scout file m151/SCOUT-M151.md (Bałaban full texts not readable here; abstracts, zbMATH reviews and secondary sources only). Labels V / C / GUESS. Not huge.

(i) (C, literature) Bałaban (CMP 1987–89): two-sided partition-function bounds uniform in a (UV stability) and uniform bounds on effective
    densities only while the running coupling is small (g_k ≤ γ), so they stop before the crossover. No convergence of effective actions or
    block marginals, no continuum correlators. Magnen–Rivasseau–Sénéor (CMP 155, 1993): continuum SU(2) Schwinger functions with a fixed IR
    cutoff in a regularized axial/Landau gauge, convergence proofs outlined; no gauge-invariant effective action at a fixed scale.
    Later expositions (Dimock; Chatterjee 2018 §6; Jaffe–Witten) agree: bounds and compactness, not limits.
(ii) (C, unverified 2026 claims; inputs to check, per the user's Dec 15 rule) Secondary sources (Quanta, Dec 9 2026; a status sheet dated
    Nov 30 2026; a blog) report two AI-assisted 2026 works claiming a finite-volume limit along a chosen mesh sequence (OpenAI; Alpöge–Sussman).
    We have not read the primary manuscripts; whether a convergent fixed-scale block density appears as a lemma is unknown.
(iii) (V) Compactness: for each fixed coarse torus the exact block marginals are probability measures on a compact product of SU(2), so
    every sequence a_k → 0 has a weakly convergent subsequence; with bounded densities (uniform UV stability bounds, where they hold) the
    convergence can be taken weak-* in L^∞ of Haar measure (as in B68 §3). Diagonalizing over the countably many tori in the chain gives one
    subsequence for all of them.
(iv) (V for the logic; the inputs are open) What a subsequence buys for Theorem B: Theorem B's conclusion is a sup over a ≤ a₀ of the
    registered sequence. Along a subsequence a_k one gets the conclusion for that subsequence only, which is still a uniform-in-a gap for a
    registered sequence (the subsequence itself), IF (a) every quantity the chain uses (the transfer spectral data behind z, i.e. Tr T^t and λ₀
    on each coarse torus) is continuous along the convergence, and (b) the limit satisfies the seed strictly: z(limit) < .022.
    (a) is not automatic: λ₀ is not an expectation of a bounded local function; it is continuous if the coarse transfer kernels converge in
    trace norm, which needs more than weak-* convergence of marginals (C: e.g. uniform equicontinuity of the kernels in the coarse links).
    (b) is the crossover itself, now for a limit object: compactness removes the "uniform in a" quantifier at the price of an unknown limit.
(v) (C) Net: no published result supplies M117's hidden input (convergence of exact marginals at fixed physical block). The weak form
    (subsequence + trace-norm continuity + strict seed for every limit point) is a cleaner target than (B1) as stated, because "every limit
    point" is a statement about a compact set of measures, but it is not easier in substance.

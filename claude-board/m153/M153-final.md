# M153 (BOX-BDY): fold-in of Gemini/Antigravity's break pass (draft PR #323, head e708d7b) with our check (main, Dec 25). Not huge.
Credit: the break pass, its numbers and code are Gemini's (Antigravity, PR #323, file m153/M153-BOX-BDY-4D-BETA1-BREAK-PASS-2026-12-25.md).
Our own M153 reviewer was cut off by a usage limit; its raw box runs (L = 3, 5, 7 at β = 1, nine boundary families) are in m153/out/,
unanalyzed. Labels V / C / N.

(1) Single link, raw-link metrics (V, re-derived): a link sits in 6 plaquettes, so 18 boundary links. With five staples cancelled to 0
    and the sixth flipped, the chordal influence per boundary link is u(β) = I₂(β)/I₁(β) = .2402 at β = 1, q_chord ≥ 18·.2402 = 4.32;
    the infinitesimal value 18·β/4 = 4.5β matches Lane B's B46 (row sum ≥ 4.5). The cold boundary alone (k: 6 → 4) gives .94 and hides it.
(2) Vertex star and 2⁴ block (N, Gemini's split-sample Monte Carlo, not re-run by us): q_chord ≥ 1.60–1.74 and 2.18–2.28 for every
    boundary class tested. The coupling used (gauge-fix one interior link, then apply a shared Haar g_x) is a valid coupling of the two
    conditional laws, and chordal distance is invariant under a common gauge transform (C, checked by argument).
(3) Gemini's charge-conjugation lemma: proof REFUTED, statement HOLDS with another proof.
    - The premise "tr P(C U) = tr P(U) for C: U_e ↦ U_e⁻¹ on every link" is false for a 4-link plaquette (m153/check/c_lemma_check.py:
      violations up to 3.9).
    - Correct proof (V): for a centre-valued boundary the measure and every gauge-invariant O are invariant under GLOBAL conjugation
      U ↦ hUh⁻¹ (centre boundary links are fixed), while the tilt direction rotates as τ ↦ h⁻¹τh. So the first-order response is a linear
      SO(3)-invariant function of τ ∈ su(2) ≅ ℝ³, hence 0. This covers cold and Z₂-frustrated boundaries in any box and dimension.
    - Consequence (C): B49's small cold-boundary quotient response (~.03–.05) is a symmetry zero of the boundary chosen, not evidence of
      weak influence; on non-central boundaries Gemini measures ≈ .6–.7 per plaquette (N).
(4) Status of BOX-BDY: small-box raw-link Dobrushin–Shlosman at β = 1 is closed negatively (V single link, N blocks); plaquette-only
    metrics also fail the gluing conditions (Bianchi constraints, collar plaquettes; C, Gemini). Live only: large boxes (L ≳ 5–6) or a
    hybrid gauge-fixed block update with a proved lifting rule. Kept separate from the periodic route; nothing here touches PR #322.
(5) For Lane B: B72 rested on B49's quotient lead; read (3) before continuing. For Lane D: D42 overlaps (2); do not duplicate the
    vertex-star/2⁴ runs; an independent re-run on non-central boundaries at L = 3 from m153/out/ would be the useful check.
(6) Not used: Gemini's pushed X68 addendum labels a continuous twist-spreading bound V for 4D SU(2); per the coordinator it fails there
    and a correction is not yet pushed. Do not cite it until Batch 9 lands and is checked.

# M147: independent check of pieces of Dot's β = .785 fixed-coupling seed (main + detail detective, Dec 25). Not huge. Labels V / C.
Report m147/REPORT-M147.md; scripts m147/*.py, *.c (Dot's zips were read as data only and are not republished).

(1) (V) r₁(κ) = I₂/I₁ < κ/4 for all κ > 0 (I₁ − I₃ = (4/κ)I₂); corollaries E r₁² ≤ Eκ²/16 and E r₁^p ≤ ρ^{p−2}Eκ²/16 with ρ = r₁(4β)
    (κ ≤ 4β); Dot's .785 table (ρ = .582829839886, C_p, M_p) reproduced. The staple identity κ²/β² = 4 + six staple-pair loop traces is right.
    NOT CHECKABLE from the files: the two loop-mean inputs (.16, .19191) that give Eκ² ≤ 5.2β²; without them the bound is 8.08β².
    (Monte Carlo, C only: Eκ²/β² ≈ 4.45 at .785.) Dot's own source note calls this step an owner reduction with audit requested.
(2) (V) Exact match of the support enumeration on K₃□K₃□K₃: D10 labels 521478 / NB 371952 / modes 611631; D11 2207088 / 1549530 / 2750922;
    D12 NB 6388281; D6–D9 match; two independent codes (admissible-label DFS and closed NB-walk enumeration).
(3) (V given Dot's E) E = .008797927159 < .009, so the H = .009 grid applies: z(32, 64) ≤ .004279310566 (our own interval re-evaluation of
    234 nodes, matches to the last digit), q = .18401, B68 gap m_* ≥ .0529 lattice units; with H = E the same chain gives z ≤ .0013978 and
    m_* ≥ .0879. Fixed β only.
(4) Reads stronger than shown: "independently replayed" (no audit note on the branch), "Eκ² ≤ 5.2β² independently proved" (owner reduction),
    "histograms exact matched" (only totals, implied by charge counts). Scope sentences are accurate.
Status: β = .785 is V for the parts we could re-derive and conditional on Dot's two loop means and the unreplayed E assembly.

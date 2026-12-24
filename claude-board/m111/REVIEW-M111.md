# REVIEW of M111 (adversarial, 24 Dec 2026)

Overall: HOLD WITH FIXES. Nothing refuted. The arithmetic reproduces (nc_table.py rerun; K = 3π²/11, exponent 51/121 = b₁/2b₀² for SU(2),
4K = 12π²/11 = 10.77, log₂ n_c = 3.52, 5.35, 9.04, 16.58). The conclusion (sup-norm transfer from a Wilson reference does not close; the
0.022 level is IR) stands. The fixes are about scope, labels and two misdescribed inputs.

(1) "Exactly (B1), no convergence". OK on no convergence: §4(a)–(e) of Theorem B use z_a(n₀) ≤ 0.022 at each a separately, plus Lüscher and
    §1. FIX on "weakest" and "exactly": the proof also runs with an a-dependent seed size n₀(a) ≥ 2 with sup_a n₀(a)a =: L₂ < ∞ (m and P₁
    then use L₂ instead of L + a₀). So "one physical L" is not needed, and the weakest form read off the proof is
    sup_{a ≤ a₀} min_{2 ≤ n ≤ L₂/a} z_a(n) ≤ 0.022. Dot §7 also allows threshold 0.023 (Theorem B's 0.6052 and m not re-derived there).
    This freedom is also what lets n₀ be a multiple of 2^k, which Lemma BI needs (fine tori tiled by blocks). ⌈L/a⌉ is generally not.
    Say "(B1) suffices" rather than "exactly".
(2) Two-sided bound. OK (V). z_i = 2 log(1+ν(n)) − log(1+ν(2n)) for the transfer along the short axis on the spatial slice (2n)³: tori n×(2n)³
    and (2n)⁴, matching Theorem B's z. Because ν(t) = Σ_{r≥1}(λ_r/λ₀)^t, it is decreasing for any positive trace-class T. No seed is
    needed, and the lower bound uses that correctly. FIX (notation): ν(n) = Tr(T/λ₀)^n − 1 = Tr e^{−naH} − 1 with H in physical units, not
    Tr e^{−nH}. FIX (precision): replace "⇔ up to the factor 2" with the exact form: ν(n₀) ≤ e^{0.011} − 1 ≈ 0.0111 implies z ≤ 0.022, which
    implies ν(n₀) ≤ e^{0.022} − 1 ≈ 0.0222.
(3) (UVz⁻). The equivalence with sup_a ν_a(L) < ∞ is V (from (2)). "Not sufficient" is V for the positive-transfer class (free Maxwell:
    z ≥ 1.83 for every n ≥ 2, M98). FIX labels: "IR content / class (b)" and "no a-uniform 0.022 bound is a purely UV statement" are C
    (interpretation), but they sit under the (V) heading. FIX content: say that (UVz⁻) is what UV stability actually gives. Bounds of
    the form e^{±K·(coarse volume)} with shape-independent or bounded normalizations give sup_a z_a(L) ≤ 32K n_c⁴ + O(1) < ∞ at every L.
    This is C, given Bałaban, who as published is conditional (M57). It is better than "expected from UV finiteness".
(4) Transfer |z_a − z_ref| ≤ 32 ε_B n_c⁴. Dot's constant is OK. c is the sup over configurations of the total log-Boltzmann difference
    per site (per block here). Volumes 8n⁴ and 16n⁴ give 2·8 + 16 = 32. n is the short side, and positive transfer is not needed for this
    step (M98(b)). FIX, substantive: Bałaban-type effective actions do NOT give per-block sup bounds. On large-field regions only the
    weight is small (e^{−p_k²} per block). The log-density difference from (1/g_B²)S_W is not bounded there, and large-field blocks have
    positive density in both measures (M57 §5). The board already records that Bałaban's actions are not in Dot's sup neighbourhood: O(1)
    relative irrelevant terms plus large fields (BOARD, Dot seed audit, ~l. 2709). So write the premise as a hypothetical best case
    (GUESS), not as "what UV stability gives at best". A version that covers large fields would need convergent polymer control of the
    large-field part in both measures, with the large-field activity added to c. That makes the effective c ≥ ρ_LF, which only strengthens
    the negative conclusion.
(5) Table and scaling. OK as heuristic (C). The two-loop formula and anchor a√σ = 0.185 at β 2.5 are correct for SU(2) (β = 4/g²), and
    the draft's numbers match the script. FIX: "≈ 1.2·10⁴⁰" must read "log₁₀ n_c ≈ 1.2·10⁴⁰". Note that identifying l_B with a(β_B) is
    itself C. Two-loop scaling is known to be off at β 2.5–3 (C, recall), so the table is order-of-magnitude only. The script's column
    "(2n_c)^4" is unused; harmless.
(6) Growth and large-field comparison. The growth n_c⁴ ∝ e^{(12π²/11)β}β^{−204/121} is OK. FIX citations and form: #160 is a fiber Case-A
    chord constant (576 → 1440 slip in #169), not a large-field cost. Cite #93, #124 and #126. In the board's own use η = (2/π)ρ/√β, so
    #93's e^{−βη²/576} is e^{−ρ²/1422} per block. That cost is β-independent, not e^{−cβ}. With η fixed, c = η²/576 ≤ 1/576. Either way it
    is ≪ 10.8, so the conclusion holds. But large-field suppression bounds a weight, not sup|E| (see (4)). Also, "β ≳ 10⁴⁰ (#145–#175)":
    the board states it for the #91–#151 chain (#126 10^40.43 conditional, #153 10^40.69; #145's 10^40.66 was withdrawn).
(7) Wrapping clusters. The conclusion is OK, but the numbers need a FIX. The correlation length is ξ ≈ n_c/(mL) ≈ 0.13 n_c blocks
    (m ≈ 3.6√σ, L√σ = 2.1), not "~n_c". At β_B = 2.5 it is ≈ 1.5 blocks, still far outside any convergent expansion (β ≲ 1.2, D19). For
    β_B ≳ 3 add that the correlations are algebraic below ξ. Also add the natural sharper transfer and why it fails. Interpolate,
    Δz = ∫₀¹dt [2⟨E⟩_{t,short} − ⟨E⟩_{t,long}]. The bulk cancels and leaves finite-size differences of one-point functions along the
    interpolation, which is an IR (finite-size) input. So write "no improvement without IR input" rather than "no improvement".
(8) Overstatements. FIX: the title's and §4's "exact loss" should be "the loss of the sup-norm transfer" (it is an upper bound of one
    method). FIX: "never closes at any β_B" holds only for the Wilson reference. A Cauchy transfer between exact marginals at two meshes,
    |z_a − z_{a′}| ≤ 32 n_c⁴ ‖E_a − E_{a′}‖_sup, could close in principle (M97 Set B). Even then it only reduces (B1) to one instance at a
    fine mesh, which is uncertifiable (M98 §4), and large fields break its sup norm too. Say so, so that the reader does not take (a) as
    covering all transfers. No restatement of the gap: the draft claims nothing positive.

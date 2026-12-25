# M154: our own BOX-BDY box runs at β = 1, analyzed (main, Dec 25). Not huge. Labels N (Monte Carlo) and C.
Data: m153/out/ (heat bath, box {0..L}⁴ with every shell link fixed, L = 3, 5, 7; boundary classes cold, Z₂ π-flux (ff), forced Z₂
sheet (twist), Haar-random, random centre (z2rand), abelian fields F = π/2, π (abel, abel2), and thermal cuts from a periodic 2L⁴ run).
Code m153/box4d.c, m153/analyze.py; table m153/out/ANALYSIS.txt. Independent of Gemini's runs (PR #323).
(1) (N) The boundary's imprint on the mean plaquette dies within two layers for every class. Difference from the cold boundary,
    in units of 1e−4: L = 7, depth 0 / 1 / 2: π-flux −422 / −61 / +0.7(0.8); Haar −395 / −36 / −0.2(0.8); thermal −374 / −30 / −0.3(1.0).
    L = 5 depth 2: all twelve non-cold runs within 1e−4·(±6) of cold. A factor ≳ 10 per layer from depth 0 to 1, and ≳ 50 to depth 2.
(2) (N) A forced centre-vortex sheet (twist) is invisible in the profile: twist − cold = −1.2(0.5), −0.2(0.4), −1.2(0.7) e−4 at L = 7.
    At β = 1 the box pays almost nothing for a Z₂ sheet, as expected deep in the confined (vortex-condensed) regime.
(3) (N) Linear response to tilting one face-centre shell link: the closing 3-link arc moves by kT ≈ .239–.242 ≈ u(1) = I₂(1)/I₁(1)
    = .2402 for every class (the single-plaquette value). The response of the near plaquette sums (within distance 2 of the tilted
    link) by depth at L = 7: ≈ .08–.10, .13–.16, .04–.06 (depth 0, 1, 2), the same for central and non-central boundaries within errors.
(4) (C) Reading. Raw-link Dobrushin–Shlosman fails on small boxes (M153), but gauge-invariant local observables forget the boundary within
    about two lattice spacings at β = 1 for every boundary class sampled, including non-central ones. That is what a BOX-BDY theorem
    would have to capture with a gauge-invariant metric; sampling a few boundaries is not a supremum over all of them, and nothing here
    is a proof. The order of magnitude agrees with Gemini's non-central responses (sums over the first layer of O(.5) per boundary link).

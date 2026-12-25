# M126: the M125 loophole: one-axis purity doubling is sharp, so a large-threshold theorem needs multi-axis input (main, Dec 25)
Self-checked; short analytic note; labels V / C / GUESS. Not huge.

1. (V) F(u) = −log(1 − (e^u − 1)²/2) is EXACT for two-state transfers: with p = (x, 1 − x), P = x² + (1 − x)², the doubled purity is
   P′ = (x⁴ + (1 − x)⁴)/P² and 1 − P′ = 2x²(1 − x)²/P² = (1 − P)²/(2P²). (Numerically identical at x = 0.6, 0.75, 0.9, 0.99.) So no
   single-axis doubling inequality using only that axis's purity can beat F anywhere on its domain.
2. (V) Every purity entry has c < 1: Dot's lemma needs d_r < (r − 1) log 2 (p₀ > 1/2), so ν(T) < e^{log 2} − 1 = 1. With M124 (i) and
   E₁ ≤ σM (C): the absolute floor at aspect k is M√σ ≥ (k log 3)^{1/2} = 1.05√k: 1.48 at k = 2, 2.10 at k = 4. So M124/M125's floors
   (2.67–3.29 for the board's entries) come from the actual thresholds; the purity limit itself allows a k = 2 box at the window's edge.
3. (C) Where the recursion's smallness comes from: each cross step doubles the running bound (the defect is extensive in the transverse
   volume: d_i(D_j n) ≈ 2d_i(n) for a dilute gas), and each doubling squares (F(u) ≈ u²/2). So D₄ ≈ F(8x + …) ≈ 43x² and the threshold is
   ≈ 1/43 = 0.0232. Dot's mixed aspect shrinks the growth factor (s³ instead of 8) but entry caps fall with (r − 1); no schedule on the
   board beats c ≈ 0.024.
4. (C) Falsifier side: for a (T)-valid scale-invariant theory with a massless particle and periodic spatial torus of side 2n, the six minimal
   momentum states give ν(n, (2n)³) ≥ 6e^{−π} ≈ 0.26 and z^(2) ≥ log(1 + ν) ≥ 0.23 (M124 (i)); antiperiodic fermions sit higher (1.37).
   So no known (T) gapless model lies below z^(2) ≈ 0.23, and a hypothetical theorem with threshold in [0.53, log 2) is neither built nor
   falsified (OPEN).
5. (C) What such a theorem would need: input beyond one-axis purity, i.e. that excitations are spread over many states (the dilute-gas
   factor |S|ρ ≫ 1 makes the true doubling ν(2n,(4n)³) ≈ 8ν²/(|S|ρ) instead of F's worst case ≈ 32ν²). That is spectral (multiplicity /
   density-of-states) information about the box at M√σ ≈ 1.5–3: physics input of the same crossover kind as M124's flux bound. So the
   loophole does not escape the crossover; it moves it into a density-of-states statement (GUESS for how hard that is).

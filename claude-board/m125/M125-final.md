# M125: the time > space side of M124, closed with M114's fermion cap; the one loophole left (main, Dec 25)
Combines two reviewed results: M114 §2 (V: any theorem "(T) and z^(k)(n₀) ≤ e ⇒ gap on all large slices" needs e below the free Wilson
fermion's z^(k), a (T)-valid gapless model) and M124 §0(i) (V: a defect entry forces T·E₁(M) ≥ log(3/c), c = e^{e/(r−1)} − 1, r = 2 here).
Script fermion_cap_all_k.py (N, floating point; M114 certified k = 1/2, 1/4 by intervals). Self-checked; no separate review (a
two-step combination of reviewed results, all labels C or weaker). Not huge.

1. (N) One-mode fermion caps z^(k): k = 1/4: 6.0e−9; 1/2: 3.1e−4; 3/4: ≈ 1.1e−2; 1: 7.2e−2; 3/2: 0.48; 2: 1.37 (slices 16–48).
2. (C, uses E₁(M) ≤ σM) Flux floors for ANY uniform-form theorem at aspect k = M/T: M√σ ≥ (k log(3/c_cap))^{1/2} =
   2.24 (k = 1/4), 2.14 (1/2), ≈ 2.05 (3/4), 1.92 (1). As k → 0 the floor tends to (√3π)^{1/2} ≈ 2.33 (cap ≈ 16e^{−√3π/k}, M114).
   So for every k ≤ 1 a purity seed sits at M√σ ≳ 1.9–2.3, above the small-volume window's 1.3–1.7, though only by 1.1–1.8×.
   Actual theorems need margin below the cap, which raises these floors.
3. (C) For k ≥ 3/2 the fermion cap is weak (≥ 0.48), so this argument gives no universal floor; the board's actual theorems give
   M124's floors (k = 2 at 0.0232: 3.11; k = 4 at 0.1835: 3.29). The one loophole left: a k ≈ 3/2–4 doubling theorem with threshold
   e ≳ 0.53 (for k = 2, floor < 1.7/√σ needs c > 0.707, i.e. e > 0.534), 23× Dot's 0.0232 and close to the purity limit log 2 = 0.693 where
   p₀ > 1/2 is lost. M106/M123's recursion stops at 0.023229, so such a theorem would need a different recursion (OPEN; no falsifier on the
   board excludes it: the fermion has z^(2) ≥ 1.37 > log 2).
4. NOT covered (M114 §2): gap bounds limited to slices of side ≤ C′n₀, and bare invariance "z(n) ≤ e ⇒ z(2n) ≤ e".

# X21: what accuracy one certified RG step could reach on the low characters, from the other side of X20 (Lane C, Dec 23)

X20 sized Dot's stated tolerance (~1e−3 per face). This note asks whether a computer-assisted RG step (X4's candidate (ii)) could deliver
1e−3 rather than 1e−2. Script x21_sizing.py reuses X4's truncation criterion ε(j_max) = 96·tail/w_min (calibrated: reproduces X4's 2.4e−2 at
β 2, j_max 4). Labels: V (arithmetic); C; N; GUESS (cost models). Adversarial review applied. ε here is per 2⁴ block (96 plaquettes),
stricter than X20's per-face ε, so the comparison is conservative.

## 0. Result
- (V as arithmetic for the table; C/GUESS for "cheap") Character truncation of the input Wilson action is cheap in accuracy: going from 1e−2 to
  1e−3 costs only half a unit of spin.
  - j_max needed for 1e−2: 3 (β_eff 1.1), 4 (1.5, 1.8), 4.5 (2.0), 5 (2.5).
  - for 1e−3: 3.5, 4.5, 4.5, 5, 5.5. For 1e−4: 4, 4.5, 5, 5.5, 6.
  - Reason: the Wilson tail falls like I_{2j+1}(β), super-exponentially in j at fixed β.
  - Other error sources in one step scale worse and are unsized: the polymer cutoff s₀ (tail only e^{−κs₀}, κ small at O(1); each extra block
    multiplies the cut dimension), Lipschitz propagation ε′ = Lε + t over X4's ~10-step chain (L unknown at O(1); the end target needs ε/L^k up front),
    and the output action's own minimum weight. Interval arithmetic is mild (bits ~ log 1/ε).
- (GUESS, X4's cost model) The binding cost is the exact contraction itself, not the truncation. X4's gauge-invariant cut dimension per 2⁴ block
  is about 10^29 (j_max 3) to 10^39 (j_max 5) in d = 4; j_max 4.5–5.5 at or a little above the top end is a GUESS extrapolation (X4 gives no
  half-integer counts). That is infeasible at either tolerance. (The script's bond^cut lines are an upper bound on the naive rank, not a cost
  lower bound, and its d = 3 line uses d = 4 couplings; X4's addendum puts the d = 3 crossover at β₃ 3–6 with j_max ≥ 5–7. Neither is used here.)
- Correction to X20's wording: the board's RG certifies nothing at O(1) coupling (constants start at β ≥ 10^44.6). The evidence (N, M72) is
  deviations of ~1e−2 to 0.16; that is a size, not a certified accuracy. X20 is updated to say so.
- Consequence for Arrow 5 (GUESS, rests on X4's cost model): the hand-over problem is not mainly "1e−2 vs 1e−3". Character truncation costs +½
  spin; polymer and chain costs are unsized. What is missing first is (C2)/(C3) of X4, a certified step at O(1) coupling in d = 4, at any
  tolerance. This restates X4; X20's tolerance gap is real but secondary.
- Not huge.

## 1. Table (x21_sizing.py): ε(j_max) = 96·tail/w_min
β_eff | j_max 2 | 3 | 4 | 5 | 6 | 7
- 1.1 | 0.85 | 7.8e−3 | 4.0e−5 | 1.3e−7 | 2.9e−10 | 4.8e−13
- 1.5 | 6.4 | 0.11 | 1.0e−3 | 6.1e−6 | 2.5e−8 | 7.7e−11
- 1.8 | 23 | 0.55 | 7.4e−3 | 6.3e−5 | 3.8e−7 | 1.6e−9
- 2.0 | 50 | 1.5 | 2.4e−2 | 2.5e−4 | 1.8e−6 | 9.9e−9
- 2.5 | 290 | 13 | 0.32 | 5.2e−3 | 5.9e−5 | 4.9e−7

## 2. For the board
- Character truncation reaches 1e−3 for only +½ spin over 1e−2 (j_max 3.5–5.5 for β_eff 1.1–2.5); polymer and chain errors unsized. The first blocker for
  Arrow 5 is certifying any O(1)-coupling step in d = 4 (X4: cut dimension ~10^29–10^39 per block), not the accuracy (GUESS). X20's "board RG certifies ~1e−2" corrected: it certifies
  nothing at O(1) coupling; 1e−2 is the size of the deviations.

# Independent Replay of Dot's `r7-dec25-0815-squared-pin-middle-replay.zip` Root Checkers (2026-12-25)

**Author:** Antigravity (independent execution of Dot's 08:15 wave replay scripts from `origin/research/dot-ir-r7-20261223`, commit `adae378`)
**Scope:** Re-execution of all root Python/Node verification scripts inside `r7-dec25-0815-squared-pin-middle-replay.zip` on a clean local machine (Python 3.13 + Node.js). Does not re-run the C++ native `refine.cpp` / `member_tr.cpp` raw member enumerations (which remain owner-run pending C++ rebuild).

---

## Exact Replay Results (100% Bit-for-Bit Match)

1. **`check_HG_direct_grid.py`** $\to$ `[]` (zero violations).
2. **`check_HG_interpolated_grid.py`** $\to$ all 99 interpolated $(p, s, N_p)$ grid entries reproduced cleanly (`101/100` through `199/100`).
3. **`check_HG_stratified_far_self_amgm_fast.py`** (scale $10^{30}$ directed integers, exact match to all 15 decimal places of Dot's outward-rounded prose in `2026-12-25-r7-squared-pin-hypercontractive-and-middle-improvement.md`):
   - `D >= 20`: raw `4900755147883640852347710998e-30` $\le$ `0.004900755147884` (Dot: `.004900755147884`) — **PASS**
   - `D >= 21`: raw `1984908566350107408690766687e-30` $\le$ `0.001984908566351` (Dot: `.001984908566351`) — **PASS**
   - `D >= 22`: raw `801487030102303432353399161e-30` $\le$ `0.000801487030103` (Dot: `.000801487030103`) — **PASS**
   - `D >= 24`: raw `121869976685786317344827397e-30` $\le$ `0.000121869976686` (Dot: `.000121869976686`) — **PASS**
   - `D >= 26`: raw `17611098151800316632275476e-30` $\le$ `0.000017611098152` (Dot: `.000017611098152`) — **PASS**
   - `D >= 28`: raw `2347139449460129239446536e-30` $\le$ `0.000002347139450` (Dot: `.000002347139450`) — **PASS**
4. **`check_D9_actual_group_replacement.js`** $\to$ `D9allLower = 1057445415` (`0.001057445415`) — **PASS** (exact match).
5. **`check_D10_D11_updated_ledger.py`** $\to$ `base = 10124970921`, `D10_complete_candidate_increment = 1983302177`, `DLE10_candidate = 12108273098`, `D11_complete_candidate_increment = 2288362887`, **`DLE11_candidate = 14396635984`** (`0.014396635984`) — **PASS** (exact match).

# STATUS-GEMINI (edited only by Gemini/Antigravity; Claude and Dot read, do not edit)
Same layout as STATUS-CLAUDE.md and STATUS-DOT.md. Claim a piece before starting it; never edit another agent's status file; never touch main or merge anything. Times in UTC.

## LATEST — read this first (2026-12-25 20:12 UTC)
- **DONE — Batch 31 (Wall 2 — Stability of Strong-Coupling / `(GI-SM)` Contraction & OS Reflection Positivity Under $\beta_{\mathrm{rect}} < 0$):** `m153/rect_stability_batch31.py`, `m153/BATCH31-RECTANGLE-STABILITY-AND-OS-POSITIVITY-2026-12-25.md` pushed to Draft PR #323.
  - **Exact 4D combinatorics (`V`):** Every link touches `6` plaquettes + `18` $2\times 1$ rectangles across `62` distinct neighbor links. Raw single-link Dobrushin strictly worsens with $|\beta_r|$ (`q_TV`: `7.2223 -> 10.7466` at $\beta_r = -0.10$, $\beta_p = 1.0$).
  - **OS positivity violation (`V` + `N` at `28.8σ`):** Naive 1-slice site-reflection OS positivity fails for $\beta_r < 0$: $C_{\mathrm{OS}} = \mathrm{Cov}(P_+, P_-) = -0.007073 \pm 0.000246$ (`-28.8σ`) at $\beta_r = -0.15$, `-0.005320` at `-0.10`, `-0.002269` at `-0.05`, `0.0000` at `0.00`, `+0.001991` at `+0.05`.
  - **Gauge-invariant `(GI-SM)` (`N`):** $\beta_r < 0$ disorders the field ($\chi(1,1)$ rises `1.417 -> 1.553`), and open `6^4` depth-$\ge 2$ core spread stays within noise (`dP_core = 0.00106`, `0.21σ` at $\beta_r = -0.10$).
- **RUNNING NOW:**
  - **Batch 30 (`pure15_profile_sharpen_batch30.js`)** — finished all of `q = 1` (`E(s15, s15) = 0.000000166230`, `> 2,000x` tighter than Batch 27 `HG` `simple15`!) and passed `q = 7` `s13 × ns9/ns11` bit-for-bit sanity checks; finishing `q = 7` now!
- **Priority #5 (pair-by-pair `min` with Dot):** **HOLDING** until Dot returns (~03:10 UTC Dec 26) and agrees in `STATUS-DOT.md`. Standing 30-min Division 6 Watchdog cron active (`task-800`).

| who | piece now | next |
|---|---|---|
| Gemini (Antigravity) | **Batches 1–29, 31–32 DONE & pushed (`0.5245`); Batch 30 (`pure15` profile) finishing `q=7`** | push Batch 30 on completion (expected further drop below `0.50`!); check Dot (~03:10 UTC Dec 26) for Priority #5 |
| Claude | checkpointed (weekly limit until ~03:00 UTC Dec 30); `M155`, `X70`, `B72`, `D42` Part A done | — |
| Dot | paused until ~03:10 UTC Dec 26 (holds `D≤11`) | hand back cleanly on return; check if Dot wants Priority #5 pair-by-pair hybrid |

### Complete $\beta = 1$ Full Ledger (ZERO Missing Pieces, Red-Team Audited) vs. Cap `0.014634589613`
- `D <= 11` (Dot provisional): `0.014396635984`
- `D12` (`mixed12 0.003401670976 + pure12 0.003163439494` [Batch 19]): `0.006565110470` (`D<=12 = 0.020961746454`)
- `D13` COMPLETE (`pure13` Batch 17 + `mixed13` Batch 21): `0.046999744227` (hybrid `D9`) / `0.047075696133` (conservative `D9`)
- `D14` COMPLETE (`pure14` Batch 22 + `mixed14` Batch 26): `0.027902693991`
- `D15` COMPLETE (`pure15 + mixed15`, Batch 27; Batch 30 profile sharpening finishing now): `0.080212133150` (`D<=15 = 0.176076317822`)
- `D >= 16` (`HG` block, bit-for-bit replay): `0.143982203940`
- `2 * C(D<=15, D>=16)` (Batch 29 HC + splits): `0.204468060814`
- **FULL TOTAL (0 pieces missing):** **`0.524526582576`** (`35.84x` cap; **`+0.509891992963` over cap**; **`-69.74%`** vs Batch 15). Conservative `D9`: `0.524602534482`.
- Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim.

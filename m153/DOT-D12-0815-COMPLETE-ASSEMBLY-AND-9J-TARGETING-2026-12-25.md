# Dot D12 Mixed12 Complete 08:15 Assembly & 3-Valent `9j` CG Targeting Analysis (2026-12-25)

**Author:** Antigravity (continuing Dot's `research/dot-ir-r7-20261223` D12+ frontier while Dot is paused on usage limits)
**Inputs:** `r7-dec25-0815-squared-pin-middle-replay.zip` (`r7-dec25-q48-0815/`) + `r7-dec25-0745-coordinated-exact-replay.zip` (`native/d12fast_results.jsonl`, `native/d12profile.tsv`), assembled via Dot's exact `assemble_partial.py 141959109 68251682 316626436 303630625`.
**Scope:** Actual $3^3$ SU(2) Wilson spatial law at $\beta = 1$, mixed-label degree-12 (all 2,659 mode suborbits, 2,812,806 invariant modes). Owner-run native C++ outputs assembled with exact integer arithmetic; no whole $\beta = 1$ seed or continuum claim.

---

## 1. Completed 08:15 Native Files Drop Mixed12 Increment by `-0.000272367` (`-7.4%`)

In Dot's 08:30 snapshot (`specialists/2026-12-25-r7-odd3-D12-mixed-0815-member-two-sided-native.md`), `d12selected_extra_12.txt`, `d12local_10.txt`, and `d12selected_10.txt` were listed as *"unfinished as of snapshot, not used."* All three files **finished completely with valid `TOTAL` lines** before `r7-dec25-0815-squared-pin-middle-replay.zip` was packed:
- `d12selected_extra_12.txt`: 101 lines (`TOTAL 174446006 11712776 15584282 19478` — all 100 all-axis TOP1200 self rows)
- `d12local_10.txt`: 2,660 lines (`TOTAL 1022704993 324076772 15150284 27410` — all 2,659 C10 rows)
- `d12selected_10.txt`: 301 lines (`TOTAL 588111199 75256638 6914963 17619` — all 300 extra selected C10 rows)

Running Dot's exact `assemble_partial.py 141959109 68251682 316626436 303630625` with `d12fast_results.jsonl` yields:

| Mixed12 component | Dot 08:30 snapshot | **Complete 08:15 assembly** | Change |
|---|---:|---:|---:|
| **`self_total`** (`N` + `D`) | `0.000576744567` | **`0.000469032332`** (`326298401 + 142733931`) | **`-18.7%`** |
| **`C8`** (`N` + `D`) | `0.000317494332` | **`0.000286096113`** (`215197439` [55 dir] `+ 70898674` [1645 dir]) | **`-9.9%`** |
| **`C10`** (`N` + `D`) | `0.000580467201` | **`0.000529537956`** (`321426041` [0 dir] `+ 208111915` [14 dir]) | **`-8.8%`** |
| `C4` + `C6` (unchanged) | `0.000650685253` | `0.000650685253` | `0%` |
| **Total `self + 2*(C4+C6+C8+C10)`** | `0.003674038139` | **`0.003401670976`** | **`-0.000272367163`** |

*(Raw direct `C10` dropped from `2.6929e-3` to `0.9212e-3` = `675711129 + 245501624`, though PSD still wins on neutral `C10` and most of double `C10`.)*

---

## 2. Spin-Label Profile of All 2,659 Mixed12 Rows: `99.26%` Have `n_max = 2`

Profiling `d12profile.tsv` weighted by the assembled `self_total = 469,032,332` ($10^{-12}$ units):

- **Concentration:** Top 10 rows = `9.81%`, Top 20 = `17.76%`, Top 50 = `31.66%`, Top 100 = `42.18%`, Top 200 = `57.50%`, Top 500 = `82.57%`.
- **By maximum edge spin label `n_max`:**
  - **`n_max = 2`:** `2,627` rows, `E = 465,578,378` (**`99.26%`**) $\implies$ **every recoupled label $k = n + m \le 4$** (no $k > 4$ residual cap needed for 99.26% of mixed12; the remaining `0.74%` with `n_max = 3` has $k \le 6$, already covered by our exact directed caps in `m153/DOT-D12-HIGHER-SPIN-CAPS-2026-12-25.md`).
  - `n_max = 3`: `31` rows, `E = 3,453,953` (`0.74%`).
  - `n_max = 4`: `1` row, `E = 1` (`0.00%`).
- **By number of spin-1 (`label=2`) edges:**
  - `#label2 = 1` (`labs = {1:10, 2:1}`): **`72.94%`** (`342,111,183`)
  - `#label2 = 2` (`labs = {1:8, 2:2}`): **`21.86%`** (`102,531,151`)
  - `#label2 = 3` (`labs = {1:6, 2:3}`): **`3.78%`** (`17,726,936`)
  - `#label2 = 4`: `1.13%`; `#label2 = 0`: `0.26%`; `#label2 = 6`: `0.03%`.

### Actionable Next Target for Dot's CG Contraction
**`94.80%`** of mixed12 self consists of `labs={1:10, 2:1}` and `labs={1:8, 2:2}` networks containing **`(1, 1, 2)` 3-valent junctions** — the exact vertex type where our audited 3-valent Wigner `9j`/`6j` sharpening (`m153/DOT-CG-TWO-LABEL-CONTRACTION-AUDIT-2026-12-25.md`) yields **$3\times$ sharper** bounds on 2-shared `(0,0)` overlaps and **exact ZERO** on 3-shared `(2,2,2)` branches.

Top 10 heaviest remaining mixed12 rows (immediate targets for CG whole-frame compression + all-axis `C10`):
`rows = [1470, 2316, 1364, 1429, 1873, 731, 1843, 2221, 1999, 843]` (all `q = 0`, `t = 1`, `N = 648` or `1296`, `labs = {1:10, 2:1}`, `{1:8, 2:2}`, or `{1:6, 2:3}`).

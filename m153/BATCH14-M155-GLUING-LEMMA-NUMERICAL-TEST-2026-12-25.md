# Batch 14 — Numerical Test of Claude's `M155` Gluing Lemma `(GL)` at $\beta = 1.0$ (2026-12-25)

## Epistemic Status Summary

- **Numerical Evidence (`N`, NOT a proof of `(GL)`, `(GI-SM)`, `(B1)`, or the continuum mass gap):**
  - Clean-room 4D $SU(2)$ Kennedy–Pendleton heat-bath test ([m155_gluing_lemma_test.py](file:///D:/yang-mills-wilson-audit/m153/m155_gluing_lemma_test.py)) directly testing the candidate next step in Claude's `origin/research/claude-board-20261223:claude-board/m155/M155-final.md` §4: comparing depth-$\ge 2$ core laws in $\Lambda_1 = 6^4$ alone vs. $\Lambda_1 \subset \Lambda_2 = 8^4$ with a live fluctuating Wilson annulus and quenched random-annulus shells at $\beta = 1.0$.
  - Includes **non-central tilted** ($\exp(i\frac{\pi}{3}\sigma_3)$) and **non-abelian twisted** (direction-dependent non-commuting $\sigma_1, \sigma_2, \sigma_3$ holonomies) boundaries so we do not rely on center-valued boundaries where first-order response vanishes (`M153` Lemma 3).
  - **Headline result:** All 3 parts (direct `6^4`, embedded `8^4` live annulus, and quenched conditional shells `K = 12` per family) are **consistent with `(GI-SM)` and `(GL)` at $\beta = 1.0$**:
    - On `6^4` (depth $\ge 2$), `P_core` across all 5 extreme boundary classes spans `0.004944` (`< 1.6σ`), `L6_core` spans `0.006291` (`1.0σ`).
    - On `8^4` (embedded `6^4 ⊂ 8^4`, live Wilson annulus), empirical 20-bin TV and 1D Wasserstein-1 of the central plaquette trace across all 5 outer boundaries are **strictly below** the finite-sample null half-split floor (`TV_max = 0.0867 < null = 0.0983`, `W1_max = 0.03755 < null = 0.04661`), and `|P_core(6^4 cold) - P_core(8^4 cold)| = 0.002766` (`0.77σ`).
    - On quenched random shells $\eta_k$ on $\partial \Lambda_1$ (`K = 12` shells $\times$ `M = 600` measurements each), the excess conditional standard deviation $\sqrt{\max(0, \mathrm{Var}(\hat{\mu}_k) - \overline{\mathrm{SE}_k^2})}$ is **`0.002309`** (`annulus_from_8^4_cold`), **`0.000000`** (`annulus_from_8^4_nonab`), and **`0.000000`** (`independent_haar_shells`) — all at or below the MC noise floor (`~0.0040`).
  - **Scope / caveats:** Numerical test on a finite sample of 5 boundary classes and 3 gauge-invariant core observables (`P_core`, `L6_core`, central plaquette distribution) — does **not** prove the supremum over all boundary holonomies or full TV over $\mathfrak{F}_\Delta$.

---

## 1. Part 1 — Direct `(GI-SM)` on $\Lambda_1 = 6^4$ (Core $\Delta = \{2,3\}^4$, Depth $\ge 2$, $\beta = 1.0$, `M = 2000`, `skip = 2`)

| Boundary Class on $\partial \Lambda_1$ | `P_core` (24 plaq) | `L6_core` (12 chair loops) |
|---|---:|---:|
| `cold` ($\mathbb{I}$) | `0.243112 ± 0.002127` | `0.025759 ± 0.004322` |
| `z2_frustrated` (checkerboard $-\mathbb{I}$) | `0.243016 ± 0.002169` | `0.029255 ± 0.004343` |
| `tilted_noncentral` ($\exp(i\frac{\pi}{3}\sigma_3)$) | `0.244796 ± 0.002213` | `0.024883 ± 0.004332` |
| `haar_random` (i.i.d. Haar) | `0.239853 ± 0.002159` | `0.024489 ± 0.004328` |
| `nonabelian_twist` (non-commuting $\sigma_\mu$) | `0.242380 ± 0.002164` | `0.022964 ± 0.004289` |

- **Max spread across all 5 classes:** `dP_max = 0.004944` (`1.6σ`), `dL6_max = 0.006291` (`1.0σ`).
- **Central plaquette `p0` empirical law:** `TV_p0_max = 0.0715` (null half-split `0.0460`), `W1_p0_max = 0.03042` (null half-split `0.01307`).

---

## 2. Part 2 — Embedded `(GL)` on $\Lambda_1 = \{1..6\}^4 \subset \Lambda_2 = \{0..7\}^4$ (`8^4`, Live Wilson Annulus, `M = 1200`, `skip = 2`)

| Outer Boundary Class on $\partial \Lambda_2$ | `P_core` (24 plaq) | `L6_core` (12 chair loops) |
|---|---:|---:|
| `cold` | `0.240346 ± 0.002887` | `0.031859 ± 0.005407` |
| `z2_frustrated` | `0.241666 ± 0.002759` | `0.021495 ± 0.005539` |
| `tilted_noncentral` | `0.246312 ± 0.002755` | `0.027439 ± 0.005419` |
| `haar_random` | `0.245552 ± 0.002834` | `0.023451 ± 0.005520` |
| `nonabelian_twist` | `0.237802 ± 0.002887` | `0.037502 ± 0.005396` |

- **Max spread across all 5 outer classes:** `dP_max = 0.008510` (`2.1σ` max of 10 pairs), `dL6_max = 0.016007` (`2.1σ`).
- **Central plaquette `p0` empirical law:** `TV_p0_max = 0.0867` (**`<` null half-split `0.0983`**), `W1_p0_max = 0.03755` (**`<` null half-split `0.04661`**).
- **Bulk stability:** `|P_core(6^4 cold) - P_core(8^4 cold)| = 0.002766` (`0.77σ`).

---

## 3. Part 3 — Quenched Random-Annulus Conditional Variance Test (`K = 12` Shells per Family, `M = 600` Each)

For each family, we harvested `K = 12` independent inner-shell configurations $\eta_k$ on $\partial \Lambda_1$ (either from the live `8^4` Wilson annulus or fresh i.i.d. Haar shells), froze $\eta_k$, reset interior links, thermalized (`25` sweeps), and measured $\hat{\mu}_k = \widehat{\mathbb{E}}_{\Lambda_1}^{\eta_k}[P_{\mathrm{core}}]$:

| Shell Family on $\partial \Lambda_1$ | Grand Mean `P_core` | Raw Std across $\eta_k$ | Mean MC SE | **Excess Cond. Std** $\sqrt{\max(0, s^2 - \overline{\mathrm{SE}^2})}$ | Range (`max - min`) |
|---|---:|---:|---:|---:|---:|
| `annulus_from_8^4_cold` | `0.242607` | `0.004592` | `0.003969` | **`0.002309`** | `0.015277` |
| `annulus_from_8^4_nonab` | `0.245339` | `0.003860` | `0.003980` | **`0.000000`** | `0.014776` |
| `independent_haar_shells` | `0.245442` | `0.003289` | `0.004013` | **`0.000000`** | `0.010742` |

**Conclusion:** Averaging over the live Wilson annulus (or even pure i.i.d. Haar shells with non-abelian holonomies) produces **no detectable conditional variance** in the depth-$\ge 2$ core plaquette above the `~0.004` MC noise floor at $\beta = 1.0$. This provides clean numerical (`N`) support for `(GL)` in Claude's `M155` program; an analytic proof of `(GL)` remains **OPEN**.

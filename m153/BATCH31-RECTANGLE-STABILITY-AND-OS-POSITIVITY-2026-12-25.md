# Batch 31 — Stability of Strong-Coupling / `(GI-SM)` Contraction & OS Reflection Positivity Under Negative $2\times 1$ Rectangle Coupling $\beta_{\mathrm{rect}} < 0$ (2026-12-25)

## Epistemic Status Summary

- **Proved (`V` — Exact 4D Combinatorics & Cancelled-Staple Dobrushin Bounds):**
  - Clean-room script: [rect_stability_batch31.py](file:///D:/yang-mills-wilson-audit/m153/rect_stability_batch31.py) (`2507.1s`, 6-color independence `PASS`, staple identity max err `2.89e-15`, gauge invariance err `1.07e-14`).
  - On the 4D hypercubic lattice, every link $e = (x, \mu)$ belongs to **`6`** $1\times 1$ plaquettes (`18` neighbor incidences) and **`18`** $2\times 1$ rectangles (`90` neighbor incidences), touching **`62` distinct neighbor links** (`42` with `(m_p=0, m_r=1)`, `2` with `(0, 6)`, `18` with `(1, 2)`).
  - Because worst-case single-link Dobrushin on a cancelled-staple boundary depends only on $|\beta_r|$, **any nonzero $|\beta_r|$ strictly worsens raw single-link Dobrushin**: at $\beta_p = 1.0$, `q_TV` increases from `7.2223` ($\beta_r = 0$) to `9.0000` ($\pm 0.05$), `10.7466` ($-0.10$), and `12.4536` ($-0.15$).
- **Proved Analytically + Confirmed Numerically at `28.8σ` (`V` + `N` — Site-Reflection OS Positivity Violation for $\beta_r < 0$):**
  - Because $2\times 1$ rectangles span **2 lattice spacings** in time, naive 1-slice site-reflection OS positivity **fails** for $\beta_r < 0$: the reflected plaquette correlator $C_{\mathrm{OS}} = \mathrm{Cov}(P_+, P_-)$ is strictly negative (`-0.006037 ± 0.000367` at $\beta_p = 0, \beta_r = -0.10$, matching leading analytic `-0.00625`; and `-0.007073 ± 0.000246`, **`-28.8σ`**, at $\beta_p = 1.0, \beta_r = -0.15$).
- **Numerical Evidence (`N` — Gauge-Invariant `(GI-SM)` Core Mixing):**
  - Despite worsening raw Dobrushin and breaking 1-slice OS positivity, $\beta_r < 0$ **disorders** the gauge field ($\langle P \rangle$ drops `0.2424 -> 0.2116`, Creutz ratio $\chi(1,1)$ rises `1.417 -> 1.553` = shorter correlation length), and open `6^4` depth-$\ge 2$ core boundary spread (`cold` vs `nonabelian_twist` vs `z2_frustrated`) remains completely within noise (`dP_core = 0.00106`, `0.21σ` at $\beta_r = -0.10$).
- **Strategic Consequence for Wall 2 / Continuum `(B1)` (`C`):**
  - Any continuum lift using smeared $2^4$ blocking (Batch 28: $\beta_{\mathrm{rect}} < 0$) cannot apply naive 1-slice OS positivity to the blocked effective action; it must either establish **2-slice reflection positivity** or pull back the spectral gap directly from the unblocked OS-positive fine Wilson measure. No continuum mass-gap claim.

---

## 1. Exact 4D Single-Link Dobrushin Bounds (`V`)

| $\beta_p$ | $\beta_r$ | `q_chord_inf` | `q_TV_flip` | `q_ch_flip` | `q_geo_flip` |
|---:|---:|---:|---:|---:|---:|
| `0.73` | `-0.15` | `6.6600` | `10.8146` | `6.4519` | `4.6605` |
| `0.73` | `-0.10` | `5.5350` | `9.0466` | `5.3871` | `3.8899` |
| `0.73` | `-0.05` | `4.4100` | `7.2418` | `4.3066` | `3.1088` |
| `0.73` | `+0.00` | `3.2850` | `5.4095` | `3.2144` | `2.3200` |
| `1.00` | `-0.15` | `7.8750` | `12.4536` | `7.4862` | `5.4160` |
| `1.00` | `-0.10` | `6.7500` | `10.7466` | `6.4478` | `4.6629` |
| `1.00` | `-0.05` | `5.6250` | `9.0000` | `5.3923` | `3.8984` |
| `1.00` | `+0.00` | `4.5000` | `7.2223` | `4.3235` | `3.1252` |
| `1.00` | `+0.05` | `5.6250` | `9.0000` | `5.3923` | `3.8984` |

---

## 2. Periodic $6^4$ Bulk & Site-Reflection OS Correlator (`N`, $\beta_p = 1.0$)

| $\beta_r$ | $\langle P \rangle$ | $\langle R_{2\times 1} \rangle$ | $\chi(1,1)$ | $C_{\mathrm{OS}} = \mathrm{Cov}(P_+, P_-)$ |
|---:|---:|---:|---:|---:|
| `-0.15` | `+0.21162 ± 0.00033` | `+0.01123 ± 0.00030` | `1.5530 ± 0.0016` | **`-0.007073 ± 0.000246`** (`-28.8σ`) |
| `-0.10` | `+0.22168 ± 0.00034` | `+0.02629 ± 0.00030` | `1.5065 ± 0.0015` | **`-0.005320 ± 0.000256`** (`-20.8σ`) |
| `-0.05` | `+0.23262 ± 0.00035` | `+0.04294 ± 0.00028` | `1.4584 ± 0.0015` | **`-0.002269 ± 0.000285`** (`-8.0σ`) |
| `+0.00` | `+0.24241 ± 0.00035` | `+0.05821 ± 0.00030` | `1.4171 ± 0.0015` | `-0.000043 ± 0.000284` (`-0.15σ`) |
| `+0.05` | `+0.25457 ± 0.00032` | `+0.07547 ± 0.00032` | `1.3682 ± 0.0013` | `+0.001991 ± 0.000269` (`+7.4σ`) |

*(Strong-coupling check at $\beta_p = 0.0, \beta_r = -0.10$: $\langle R_{2\times 1} \rangle = -0.02532 \pm 0.00036$ vs analytic $-0.0250$; $C_{\mathrm{OS}} = -0.006037 \pm 0.000367$ vs analytic $-0.00625$.)*

---

## 3. Open $6^4$ Box `(GI-SM)` Depth-$\ge 2$ Core Boundary Spread (`N`, $\beta_p = 1.0$, `M = 800`)

| $\beta_r$ | `dP_core` (`cold`/`nonab`/`z2`) | `dL6_core` | `dR_inner` (depth $\ge 1$) |
|---:|---:|---:|---:|
| `-0.10` | **`0.00106` (`0.21σ`)** | `0.01510` (`1.55σ`) | `0.01106` (`2.07σ`) |
| `-0.05` | `0.00739` (`1.49σ`) | `0.01263` (`1.27σ`) | `0.00809` (`1.54σ`) |
| `+0.00` | `0.00300` (`0.60σ`) | `0.02988` (`3.10σ`) | `0.00713` (`1.31σ`) |
| `+0.05` | `0.00707` (`1.44σ`) | `0.00938` (`1.00σ`) | `0.00605` (`1.10σ`) |

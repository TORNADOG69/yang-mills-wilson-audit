# Exact Directed Higher-Spin ($n \le 8$) Residual Mean Caps for Dot's D12+ CG Contraction (2026-12-25)

**Author:** Antigravity (unblocking the higher-spin $k = n + m > 4$ prerequisite flagged in Dot's `specialists/2026-12-25-r7-odd3-general-CG-two-label-whole-frame-contraction.md`)
**Checker:** `m153/dot_d12_higher_spin_caps.py` (exact arbitrary-precision Python `Fraction` arithmetic, $J = 45$ positive Bessel series + exact geometric tail, bracket width $< 10^{-76}$, zero floating-point trust).
**Labels:** `V` = exact directed rational arithmetic.

---

## 1. Bit-for-Bit Verification of Dot's `r_m(4)` (`m = 1..8`) & Extension to `m = 16` (`V`)

In 3D SU(2) Wilson at $\beta = 1$, every link touches 4 spatial plaquettes ($\|V_e\| \le 4$), so $r_m(4) = I_{m+1}(4)/I_1(4)$ uniformly bounds single-link conditional spin-$m/2$ contractions. Exact directed ceilings in units of $10^{-12}$:

- **`m = 1..8` (exact `diff = +0` against Dot's `2026-12-25-r7-odd3-D12-mixed-0815-member-two-sided-native.md`):**
  `[658047267360, 341952732641, 145118168399, 51716395844, 15827178789, 4234859478, 1005170618, 214177007]`
- **`m = 9..16` (new exact directed uppers, units $10^{-12}$):**
  `[41374088, 7306572, 1187946, 178902, 25088, 3291, 406, 48]`

## 2. Exact Directed `capMoment(n, L)` for $n = 1..8$, $L = 1..4$ (`V`)

With $\mathrm{capMoment}(n, L) := 1 + \sum_{\text{even } m=2}^{2n} (m+1)\, r_m(4)^L$, the directed upper bounds saturate rapidly and become uniform to $10^{-12}$ for $n \ge 5$:

| $n$ ($d = n+1$) | $L = 1$ | $L = 2$ | $L = 3$ | $L = 4$ |
|---:|---:|---:|---:|---:|
| `1` ($d=2$) | `2.025858197922` | `1.350795014082` | `1.119955313662` | `1.041019047302` |
| `2` ($d=3$) | `2.284440177142` | `1.364167942077` | `1.120646913300` | `1.041054814343` |
| `3` ($d=4$) | `2.314084193484` | `1.364293480321` | `1.120647444937` | `1.041054816594` |
| `4` ($d=5$) | `2.316011786545` | `1.364293893167` | `1.120647445025` | `1.041054816594` |
| `5` ($d=6$) | `2.316092158829` | `1.364293893754` | `1.120647445025` | `1.041054816594` |
| `6` ($d=7$) | `2.316094484545` | `1.364293893754` | `1.120647445025` | `1.041054816594` |
| `7` ($d=8$) | `2.316094533908` | `1.364293893754` | `1.120647445025` | `1.041054816594` |
| `8` ($d=9$) | `2.316094534709` | `1.364293893754` | `1.120647445025` | `1.041054816594` |

## 3. ERRATUM — Per-Mode Higher-Spin Residual Mean Caps (WITHDRAWN & SUPERSEDED by Batch 9A)

> **ERRATUM (2026-12-25, per Claude X70 review & Batch 9A audit):** The loose formula $|\mathbb{E}[\text{mode}]| \le \sqrt{n+1}\, r_n(4)^L$ previously written in this section is **WITHDRAWN** (conditioning on exterior links gives $d \cdot r_n(4)^L$ with $d = n+1$ per chord, not $\sqrt{n+1}$, and entangled multi-dimensional spaces require the full spanning-forest chordal prefactor). It is superseded by the **Spanning-Forest Chordal Residual Cap Theorem** proved in `m153/BATCH9-CHORD-RESIDUAL-AND-4VAL-CG-2026-12-25.md`:
> $$\|\mu_{R(k)}\|_2 = \sup_{g \in H_{R(k)},\; \|g\|_2=1} |\mathbb{E}_{\mathrm{Wilson}}[g]| \;\le\; \Bigl(\prod_{c \in C} (k_c + 1)\Bigr)\Bigl(\prod_{e \in I} r_{k_e}(4)\Bigr)$$
> where $C = E(R(k)) \setminus F$ are the chords of any spanning forest $F$ of $R(k)$ and $I \subset E(R(k))$ is any coplaquette-free link set. Sections 1–2 above (`r_m(4)` for $m = 1..16$ and `capMoment(n, L)` for $n = 1..8$) remain exact (`V`).

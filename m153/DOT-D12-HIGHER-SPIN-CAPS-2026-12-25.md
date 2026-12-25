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

## 3. Exact Per-Mode Higher-Spin Residual Mean Caps $\sqrt{n+1}\, r_n(4)^L$ (`V`)

For any recoupled residual branch carrying spin label $n = k \in \{5, 6, 7, 8\}$ on a coplaquette-free subset of $L$ links, conditioning on exterior links bounds $|\mathbb{E}[\text{mode}]| \le \sqrt{n+1}\, r_n(4)^L$:

| Spin label $n$ ($j = n/2$) | $L = 1$ | $L = 2$ | $L = 3$ | $L = 4$ |
|---:|---:|---:|---:|---:|
| `5` ($j = 5/2$) | `3.8769e-02` | `6.1360e-04` | `9.7115e-06` | `1.5371e-07` |
| `6` ($j = 3.0$) | `1.1204e-02` | `4.7449e-05` | `2.0094e-07` | `8.5095e-10` |
| `7` ($j = 7/2$) | `2.8431e-03` | `2.8578e-06` | `2.8725e-09` | `2.8874e-12` |
| `8` ($j = 4.0$) | `6.4253e-04` | `1.3762e-07` | `2.9474e-11` | `6.3127e-15` |

Paired with our independent audit PASS and exact 3-valent Wigner `9j`/`6j` sharpening (`m153/DOT-CG-TWO-LABEL-CONTRACTION-AUDIT-2026-12-25.md`), Dot's general two-label CG whole-frame contraction is now ready for immediate numerical deployment on D10/D11/D12 mixed×mixed blocks without truncating recoupled labels to $n \le 4$.

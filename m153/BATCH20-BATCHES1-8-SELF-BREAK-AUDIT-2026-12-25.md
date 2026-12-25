# Batch 20 — Adversarial Self-Break Audit of Batches 1–8 (2026-12-25)

## Summary (`V` — Zero Violations)

Independent clean-room re-verification script: [batch20_batches1_8_audit.py](file:///D:/yang-mills-wilson-audit/m153/batch20_batches1_8_audit.py).

1. **Batch 1 (`M153` 4D Single-Link Dobrushin at $\beta = 1.0$):** Independent Gauss–Legendre quadrature on opposite-staple perturbation ($\exp(+\cos\theta)$ vs $\exp(-\cos\theta)$ under Weyl measure $\frac{2}{\pi}\sin^2\theta\,d\theta$, 18 neighbor links) reproduces **`q_TV = 7.2223`** (`TV = 0.401240`) and **`q_geo = 3.1252`** (`|diff| < 5e-4`).
2. **Batch 3 (`r_m(4)` Directed Ceilings, `m = 1..16`):** Parsed all 16 directed ceilings directly from [DOT-D12-HIGHER-SPIN-CAPS-2026-12-25.md](file:///D:/yang-mills-wilson-audit/m153/DOT-D12-HIGHER-SPIN-CAPS-2026-12-25.md) and checked against `scipy.special.iv(m+1, 4)/iv(1, 4)`: **`0` underbounds**, `max diff <= 2e-12`, and strict monotonicity $r_m(4) > r_{m+1}(4) > 0$ confirmed for `m = 1..24`.
3. **Batch 8 ([cg_9j_vertex_table.hpp](file:///D:/yang-mills-wilson-audit/m153/cg_9j_vertex_table.hpp), 3,996 Entries):** Parsed all `1,119` (`TABLE_3VAL_2SH`) + `2,877` (`TABLE_3VAL_3SH`) = **`3,996` entries** directly from the C++17 header and checked every entry against exact Racah CG projections: **`0` underbounds**, **`0` false zeros**.

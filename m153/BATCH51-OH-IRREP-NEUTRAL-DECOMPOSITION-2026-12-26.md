# Batch 51 — Exact Cubic $O_h$ & Full $G = \mathbb{Z}_3^3 \rtimes O_h$ ($|G| = 1{,}296$) Irrep Decomposition of the $q = 0$ Neutral Sector on $C_3^3$ (2026-12-26)

## Epistemic Status Summary (`V / C / N` — Honest Quantitative Verdict)

- **`V` (Verified — 100% Pure Exact Integer / `Fraction` Group Theory & Conservation Audit):**
  - Clean-room pure-Python exact group-theory engine: [oh_irrep_neutral_batch51.py](file:///D:/yang-mills-wilson-audit/m153/oh_irrep_neutral_batch51.py) (`0.47s`, exit `0`, pure Python stdlib `int` + `fractions.Fraction` + `math.isqrt` at `S = 10^30`, **zero floating-point arithmetic in any bound**).
  - **Exact 1,296-element automorphism group $G = \mathbb{Z}_3^3 \rtimes O_h$ & all 22 irreps (`V`):**
    - Constructed all $27 \times 48 = 1{,}296$ lattice symmetries acting on $27$ vertices, $81$ edges, and $81$ plaquettes of $C_3^3$, and induced all **22 irreducible representations** of $G$ across the 4 momentum stars ($\mathbf{k}=(0,0,0)$ [$O_h$, 10 irreps], $\mathbf{k}=(1,0,0)$ [$C_{4v}$, 5 irreps], $\mathbf{k}=(1,1,0)$ [$C_{2v}$, 4 irreps], $\mathbf{k}=(1,1,1)$ [$C_{3v}$, 3 irreps]).
    - Every character value $\chi_\rho(g)$ of all 22 irreps is an **exact integer** (because every momentum star is closed under $\mathbf{k} \mapsto -\mathbf{k}$ and $e^{2\pi i/3} + e^{-2\pi i/3} = -1 \in \mathbb{Z}$); verified $\sum_{\rho=1}^{22} d_\rho^2 = 1{,}296$ and all $22 \times 22$ character orthogonality relations $\frac{1}{1296}\sum_{g \in G}\chi_\rho(g)\chi_{\rho'}(g) = \delta_{\rho\rho'}$ in exact integer arithmetic.
  - **Exact $G$-irrep decomposition of $D4_N$ ($81$ plaquettes, `V`):**
    - Only **8 of 22 irreps** of $G$ appear in $D4_N$: at $\mathbf{k} = 0$, ONLY $A_{1g}$ (dim 1, mult 1) and $E_g$ (dim 2, mult 1) are active (`8` of `10` $O_h$ irreps, `43/48 = 89.5833%` of $O_h$ regular-rep weight, are **identically zero**).
    - Across all 22 irreps of $G$, **14 of 22 irreps** carrying **`611 / 1296 = 47.1451%`** of the regular representation $\mathbb{C}[G]$ have **identically zero covariance** with all 81 plaquettes of $D4_N$.
  - **Exact Neutral (`q = 0`) Haar-basis dimension split `triv` ($A_{1g}, \mathbf{k}=0$) vs `perp` ($\rho \neq A_{1g}$, $m_\psi = 0$ identically) across `D4..D16` (`V`):**
    - Clean-room exhaustive enumeration of `D4_N` (`1` orbit, `81` modes), `D6_N` (`6` orbits, `729` modes), and `D8_N` (`29` orbits, `11,826` supports, `12,636` modes) matches Batch 45 (`d3_d12_batch45_q30.json`) **bit-for-bit**.
    - By Frobenius reciprocity, for every orbit $\mathcal{O}$ of size $N_{\mathcal{O}}$ and intertwiner multiplicity $t_{\mathcal{O}}$, $\dim(\mathcal{H}_{\mathcal{O}}^{\mathrm{triv}}) = \dim(V_p^{\mathrm{Stab}_G(p)}) \le t_{\mathcal{O}}$, so **`98.7654%`** (`D4_N`) rising to **`99.9221%`** (`pure16_simple_N`, exact `1 - 34810/44672634`) of all Neutral Haar-basis modes live in zero-mean orthogonal irreps $\mathcal{H}_\perp$ ($m_\psi = 0$ identically).
  - **Exact Orthogonal Irrep Block-Diagonalization Bound (`V`):**
    - For any two $G$-invariant Neutral blocks $A = A_{\mathrm{triv}} \oplus A_\perp$ and $B = B_{\mathrm{triv}} \oplus B_\perp$:
      $$\operatorname{Cov}_\mu(A_{\mathrm{triv}}, B_\perp) = 0, \qquad \operatorname{Cov}_\mu(A_\perp, B_{\mathrm{triv}}) = 0, \qquad C(A, B) = \sum_{\rho \in \widehat{G}} C(A_\rho, B_\rho) \le \sum_{\rho \in \widehat{G}} \sqrt{E(A_\rho) E(B_\rho)}.$$
    - On $A_\perp$ alone, $m_\psi = 0$ identically, so $W_{A,\perp}^{(p)} = \sum_{\psi \in \mathrm{ONB}(A_\perp)} \lambda_\psi \mathbb{E}_{\mu_p}[\psi^2] \le W_{A,\mathrm{raw}}^{(p)} = \sum_{a \in A} \lambda_a V_a^{(p)}$ — an exact **`3.23x–3.61x`** centering-penalty elimination relative to $2V_a^{(p)} + 2V_a^{(1)}$ on $A_\perp$.
- **`N` / `FAILED` (Honest Quantitative Verdict on Unconditional Ledger Ceiling Reduction — `0.000000000000`):**
  - **Exact Pythagorean Conservation & Centering-Energy Concentration Obstruction (`V`):**
    For every $G$-orbit $\mathcal{O}$ of size $N$ with $L^2(\mathrm{Haar})$-orthonormal $G$-irrep basis $\{\psi_1, \dots, \psi_M\} = Q\varphi$ ($Q \in O(M)$), pointwise Euclidean invariance gives
    $$\sum_{k=1}^M \big(\psi_k(U) - \mathbb{E}_\mu[\psi_k]\big)^2 \;\equiv\; \sum_{i=1}^M \big(\varphi_i(U) - \mathbb{E}_\mu[\varphi_i]\big)^2 \qquad \forall\, U \in SU(2)^{81},$$
    and therefore after taking $\mathbb{E}_{\mu_p}[\cdot]$:
    $$W_{\mathcal{O},\mathrm{triv}}^{(p)} + W_{\mathcal{O},\perp}^{(p)} \;\equiv\; \sum_{i=1}^M \lambda_{\mathcal{O}} \mathbb{E}_{\mu_p}\big[(\varphi_i - m_i)^2\big] \;=\; W_{\mathcal{O},N}^{(p,\mathrm{exact})}.$$
    Although `98.77%–99.92%` of the **Haar-basis dimension** lies in $\perp$ with zero mean, **100.0000% of the centering energy** $\sum m_i^2 = N m_1^2$ (and $O(N)$ of the uncentered second moment $\mathbb{E}_{\mu_p}[\psi_1^2]$) concentrates into the **single** $A_{1g}$ mode $\psi_1 = \frac{1}{\sqrt{N}}\sum_{i=1}^N \varphi_i$.
  - **Consequence for Target Crosses (Unconditional Batch 47 Ledger Ceiling Reduction = `0.000000000000`):**
    1. **`C(D14_N, (D>=17)_N)` & `C(D16_N, (D>=17)_N)` (`0.000691383395` in B47):** Without an independent non-trivial bound on $E((D_{\ge 18})_{\mathrm{triv}})$ or $\mathrm{Var}_{\mu_p}(\psi_1)$ that beats $O(N)$, adding back the `triv` block $C(A_{\mathrm{triv}}, (D_{\ge 18})_{\mathrm{triv}})$ cancels the `perp` centering cut identically.
    2. **`C(D12_N, D14_N)` (`0.001190117857`) & `C(D14_N, D16_N)` (`0.001059063891`):** Both blocks are dominated by full-size orbits ($N \approx 1{,}026\text{–}1{,}283 \approx 1{,}296$), so their regular-representation irrep weight profiles are nearly parallel ($\sum_\rho \sqrt{p_\rho q_\rho} \approx 1$), AND single-orbit trace bounds cannot prevent a PSD $G$-invariant matrix from concentrating in $A_{1g}$.
    3. **`C(D4_N, D16_N)` (`0.000807513350`):** Even though `611/1296 = 47.15%` of $D16_N$ regular-rep modes are identically orthogonal to $D4_N$, the active support $\mathrm{Supp}(D4_N)$ contains $A_{1g}$, so bounding $E(D16_N|_{\mathrm{Supp}(D4_N)}) < E(D16_N)$ rigorously requires off-diagonal 2-point correlation control (a lower bound on $\mathrm{Tr}((I - P_{\mathrm{Supp}(D4)}) M)$), not single-orbit trace bounds alone.
  - **`D <= 11` untouched; Batch 47 full $\beta = 1$ ledger remains unchanged (`0.169775507197` old `D<=11` / `0.166770238351` additive `aaed640`).**

---

## 1. Exact $G = \mathbb{Z}_3^3 \rtimes O_h$ Irrep Decomposition of $D4_N$ ($81$ Plaquettes, `V`)

Every character $\chi_\rho(g)$ of all 22 irreps of $G$ is an exact integer, with $\sum_{\rho=1}^{22} d_\rho^2 = 1{,}296$. Projecting the $81$-dimensional plaquette representation $D4_N$ onto $\widehat{G}$ gives:

| Irrep $\rho$ | Momentum Star | Little Group Irrep | $\dim(\rho)$ | Mult in $D4_N$ | Modes in $D4_N$ | Regular-Rep Weight $d_\rho^2 / 1296$ |
|---|---|---|---:|---:|---:|---:|
| `k000_A1g` | $\mathbf{k}=(0,0,0)$ | $O_h: A_{1g}$ | `1` | `1` | `1` | `1/1296` |
| `k000_Eg` | $\mathbf{k}=(0,0,0)$ | $O_h: E_g$ | `2` | `1` | `2` | `4/1296` |
| `k100_A1` | $\mathbf{k}=(1,0,0)$ (6) | $C_{4v}: A_1$ | `6` | `2` | `12` | `36/1296` |
| `k100_B1` | $\mathbf{k}=(1,0,0)$ (6) | $C_{4v}: B_1$ | `6` | `1` | `6` | `36/1296` |
| `k110_A1` | $\mathbf{k}=(1,1,0)$ (12) | $C_{2v}: A_1$ | `12` | `2` | `24` | `144/1296` |
| `k110_B1` | $\mathbf{k}=(1,1,0)$ (12) | $C_{2v}: B_1$ | `12` | `1` | `12` | `144/1296` |
| `k111_A1` | $\mathbf{k}=(1,1,1)$ (8) | $C_{3v}: A_1$ | `8` | `1` | `8` | `64/1296` |
| `k111_E` | $\mathbf{k}=(1,1,1)$ (8) | $C_{3v}: E$ | `16` | `1` | `16` | `256/1296` |
| **Active Total (`8/22`)** | — | — | — | — | **`81`** | **`685/1296 = 52.8549%`** |
| **Zero Irreps (`14/22`)** | — | — | — | **`0`** | **`0`** | **`611/1296 = 47.1451%`** |

---

## 2. Exact Neutral (`q = 0`) Haar-Mode Split (`triv` vs `perp`) Across `D4..D16` (`V`)

| Degree / Family | Orbits | Supports | Modes | Avg $N_{\mathcal{O}}$ | `triv` ($\mathbf{k}=0, A_{1g}$) Dim Fraction | `perp` ($m_\psi = 0$) Dim Fraction | $W_N^{(p,\text{std})} / W_N^{(p,\text{raw})}$ (`p=31/20`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `D4_N` (all, clean-room) | `1` | `81` | `81` | `81.00` | `<= 1/81 = 1.2346%` *(exact)* | **`98.7654%`** | `3.614x` *(mink `1.914x`)* |
| `D6_N` (all, clean-room) | `6` | `729` | `729` | `121.50` | `<= 6/729 = 0.8230%` *(exact)* | **`99.1770%`** | `3.476x` *(mink `2.507x`)* |
| `D8_N` (all, clean-room) | `29` | `11,826` | `12,636` | `407.79` | `<= 31/12636 = 0.2453%` *(exact)* | **`99.7547%`** | `3.368x` *(mink `2.500x`)* |
| `D10_N` (all, B45 JSON) | `234` | `177,795` | `205,173` | `759.81` | `~ 0.1316%` *($1/\bar{N}$)* | **`99.8684%`** | `3.307x` *(mink `1.987x`)* |
| `D12_N` (all, B45 JSON) | `2,619` | `2,686,338` | `3,446,631` | `1025.71` | `~ 0.0975%` *($1/\bar{N}$)* | **`99.9025%`** | `3.230x` *(mink `1.817x`)* |
| `D14_N` (`mixed14` B39) | `(N+D: 49k)` | `18,183,528` | `23,138,784` | `~1250` | `~ 0.0800%` *($1/\bar{N}$)* | **`~99.9200%`** | — |
| `D16_N` (`pure16_sim`) | `34,810` | `44,672,634` | `44,672,634` | `1283.33` | `<= 0.0779%` *(exact, $t=1$)* | **`99.9221%`** | — |
| `D16_N` (`pure16_ns`) | `167,260` | `211,232,448` | `480,895,380` | `1262.90` | `~ 0.0792%` *($1/\bar{N}$)* | **`99.9208%`** | — |
| `D16_N` (`mixed16` B43) | `274,956` | `343,714,752` | `507,055,302` | `1250.07` | `~ 0.0800%` *($1/\bar{N}$)* | **`99.9200%`** | — |

---

## 3. Why Unconditional Gain is `0` & What *Would* Unlock a Real Cut (`V`/`N`)

1. **Exact Pythagorean Conservation (`V`):** Verified on an exact rational $N = 81$ model (`W_std_basis_exact = 5481/100 = 923/300 [triv] + 776/15 [perp]`), where `100.0000%` of the centering energy $N m_1^2$ and `44.7824%` (not `1/81 = 1.23%`) of the uncentered second moment $\mathbb{E}_{\mu_p}[\psi^2]$ concentrate into the single $1$-dimensional $A_{1g}$ mode $\psi_1 = \frac{1}{\sqrt{N}}\sum_{i=1}^N \varphi_i$.
2. **What is ACTUALLY needed to unlock the Neutral centering cut on `D14_N/D16_N × (D>=17)_N`:**
   - **Immediate zero-obstruction route (already proven in Batch 45, not $O_h$-dependent):** Replace Batch 39/43's standard $2 V_a^{(p)} + 2 V_a^{(1)}$ on `mixed14_N`, `mixed16_N`, `pure16_N` with Batch 45's **Minkowski** $(\sqrt{V_a^{(p)}} + \mu_a)^2$ (cuts $W_N^{(p)}$ by **`~1.5x–1.8x`** cleanly, as seen at `D10_N`/`D12_N` above) or **Cauchy-Schwarz with an $A_{\mathrm{mid}}$ 1-point norm bound**.
   - **To unlock the $O_h$ irrep block-diagonalization (`triv` vs `perp`) on `C(A_N, B_N)`:** One needs an **irrep-resolved** bound on $E(B_{\mathrm{triv}})$ (controlling the connected correlation sum $\sum_{j \neq 1} \operatorname{Cov}_\mu(\varphi_1, \varphi_j)$ so that $\operatorname{Var}_\mu(\psi_1) = O(1)$ rather than $O(N)$). Without off-diagonal 2-point correlation control, $O_h$ / $G$-irrep symmetry alone yields **`0.000000000000`** unconditional reduction on `C(D12_N, D14_N)`, `C(D14_N, D16_N)`, `C(D4_N, D16_N)`, and `C(D14_N/D16_N, (D>=17)_N)`.

---

## 4. Verification Command (`V`)

```powershell
py D:\yang-mills-wilson-audit\m153\oh_irrep_neutral_batch51.py
# Exit code: 0 | Runtime: 0.47s | Pure Python stdlib int + Fraction + isqrt
```

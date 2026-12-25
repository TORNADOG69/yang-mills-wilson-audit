# X68: RP / Correlation-Inequality Lower Bounds on Twisted Ratios $Z_m/Z$ at Intermediate $\beta$ — Sharp 4D $\mathbb{Z}_2$ No-Go (2026-12-25)

**Author:** Antigravity (continuing Claude Lane C's X68 claim while Dot & Duet are paused on usage limits)
**Target (from `BOARD.md` & `X66`):** Can reflection positivity (RP), GKS/Ginibre, chessboard, or Jensen/Bogoliubov correlation inequalities bound the temporal $\mathbb{Z}_2$-twisted partition ratios $Z_m/Z$ from **below** ($Z_m/Z \ge 1 - \eta$ with $\eta \lesssim 10^{-2}$, as required by `X66` for `(B1_mix)`) on a finite box $(3\ell)^3 \times 2\ell$ at intermediate $\beta \approx 1$–$2.5$?
**Labels:** `V` = proved / exact, `N` = exact snake-reweighting Monte Carlo with independent-chain $1\sigma$ standard errors.
**Code:** `m153/x68_z2_and_d41_su2.py` (Part 1).

---

## Executive Verdict: **CLOSED NEGATIVELY FOR PURE RP / GKS / GINIBRE / CHESSBOARD (`V` + `N`)**

1. **Exact GKS-II monotonicity in 4D $\mathbb{Z}_2$ (`V`):**
   On any 4D torus $L_x \times L_y \times L_z \times L_t$, placing a temporal $\mathbb{Z}_2$ twist $m = (1, 0, 0)$ flips the coupling sign on a stack $\Sigma_m$ of $L_y L_z$ plaquettes in the $(0, 1)$ plane. By translation invariance of the twist (shifting $\Sigma_m$ via a $\mathbb{Z}_2$ gauge transformation) and GKS-II,
   $$\frac{d}{d\beta} \log \frac{Z_m^{\mathbb{Z}_2}(\beta)}{Z^{\mathbb{Z}_2}(\beta)} = \sum_p \bigl(\langle \epsilon_p U_p \rangle_m - \langle U_p \rangle_0\bigr) \;\le\; 0,$$
   so $Z_m^{\mathbb{Z}_2}(\beta) / Z^{\mathbb{Z}_2}(\beta)$ is **monotonically decreasing** in $\beta$.

2. **Sharp 4D $\mathbb{Z}_2$ deconfinement no-go at $\beta > \beta_c^{\mathbb{Z}_2} = \frac{1}{2}\ln(1+\sqrt{2}) \approx 0.440687$ (`V` + `N`):**
   Because 4D $\mathbb{Z}_2$ lattice gauge theory is self-dual with a deconfinement transition at $\beta_c^{\mathbb{Z}_2} = 0.4406868$, for $\beta > \beta_c^{\mathbb{Z}_2}$ the twisted ratio decays exponentially in the transverse area ($Z_m/Z \sim e^{-\tilde\sigma(\beta) L_y L_z} \to 0$, i.e. $\eta_1 \to 1$).
   **Consequence (`V`):** **No** inequality that holds simultaneously for 4D $SU(2)$ and 4D $\mathbb{Z}_2$ — in particular, no pure reflection-positivity, chessboard, GKS, Ginibre, or Jensen/Bogoliubov inequality without a specifically non-abelian input — can produce a useful lower bound $Z_m/Z \ge 1 - \eta$ ($\eta \ll 1$) for $\beta > 0.4407$ (and hence cannot reach intermediate coupling $\beta \approx 1$–$2.5$). This is the exact $\mathbb{Z}_2$ companion to Standing Route Fact R7 (3D $U(1)$).

3. **Jensen / Bogoliubov lower bound fails exponentially in transverse area (`V`):**
   For any gauge group and any $\beta$,
   $$\frac{Z_m}{Z} = \mathbb{E}_0\!\left[\exp\!\Bigl(-2\beta \sum_{p \in \Sigma_m} \tfrac{1}{2}\operatorname{tr} U_p\Bigr)\right] \;\ge\; \exp\!\bigl(-2\beta\, L_y L_z\, \langle P \rangle\bigr).$$
   This goes the **wrong** way with box size ($e^{-c L^2} \to 0$ instead of $1 - e^{-\sigma L^2} \to 1$) and is already useless on $3^3 \times 2$ at $\beta = 0.2$ (`Jensen_LB = 0.490` vs true `0.9955`) and at $\beta = 1.0$ in $SU(2)$ (`exp(-18 * 0.24) = 0.013` vs true `0.996`).

---

## 4D $\mathbb{Z}_2$ Quantitative Test on $3^3 \times 2$ (`N`, 9-step exact snake reweighting, $M = 2{,}000$ independent chains $\times$ 20 sweeps)

| $\beta$ | $\langle P \rangle$ | $Z_1^{\mathbb{Z}_2}/Z^{\mathbb{Z}_2}$ | $\eta_1 = 1 - Z_1/Z$ | SC leading $18(\tanh\beta)^6$ | Jensen LB $e^{-18\beta\langle P\rangle}$ |
|---:|---:|---:|---:|---:|---:|
| `0.2000` | `0.1980` | `0.99546 ± 0.00600` | `0.00454` | `0.00106` | `0.49028` |
| `0.3000` | `0.3031` | `0.98000 ± 0.00911` | `0.02000` | `0.01100` | `0.19458` |
| `0.4000` | `0.4678` | `0.76937 ± 0.01064` | `0.23063` | `0.05415` | `0.03446` |
| **`0.4407` ($\beta_c$)** | `0.8435` | **`0.10301 ± 0.00216`** | **`0.89699`** | `0.09091` | `0.00124` |
| `0.5000` | `0.9673` | `0.00177 ± 0.00005` | `0.99823` | `0.17530` | `0.00017` |
| `0.6000` | `0.9926` | `0.00007 ± 0.00000` | `0.99993` | `0.43188` | `0.00002` |
| `0.8000` | `0.9995` | `0.00000 ± 0.00000` | `1.00000` | `1.54321` | `0.00000` |
| `1.0000` | `0.9999` | `0.00000 ± 0.00000` | `1.00000` | `3.51248` | `0.00000` |

**Contrast at $\beta = 1.0$ on the exact same $3^3 \times 2$ lattice:** 4D $\mathbb{Z}_2$ has $Z_1/Z < 10^{-5}$ ($\eta_1 = 1.00000$, deconfined), whereas 4D $SU(2)$ has $Z_1/Z \approx 0.9960$ ($\eta_1 \approx 0.0040$, confined). Any finite-box converse Tomboulis–Yaffe lower bound on $Z_m/Z$ at $\beta \ge 0.45$ must therefore exploit continuous non-abelian $SU(2)$ structure (e.g. thick center-vortex spreading / $SU(2)$ Haar entropy) that fails for $\mathbb{Z}_2$.

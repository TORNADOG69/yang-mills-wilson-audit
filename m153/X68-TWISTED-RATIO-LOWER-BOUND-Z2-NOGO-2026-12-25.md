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

---

## Addendum (Corrected per Batch 9B Audit): Continuous-Twist Spreading in $U(1)$ vs. Non-Abelian Transverse Obstruction in $SU(2)$ (`V` + `N`)

Why does the naive Jensen bound $Z_m/Z \ge e^{-2\beta L_y L_z \langle P \rangle}$ fail exponentially in area $L_y L_z$ for $\mathbb{Z}_2$, and what happens under continuous twist spreading in $U(1)$ versus $SU(2)$?

**Proposition (Exact Abelian Spreading in 4D $U(1)$, `V`):** For 4D $U(1)$ Wilson gauge theory on $L_t \times L_x \times L_y \times L_z$ at any $\beta > 0$, the Landau-gauge shift $U_{(t,x,y,z),x} \mapsto e^{i\frac{\pi t}{L_t L_x}} U_{(t,x,y,z),x}$ (with $U_{(L_t-1,x,y,z),t} \mapsto e^{-i\frac{\pi x}{L_x}} U_t$) commutes with all $U_y, U_z$ links, leaves all transverse plaquettes $(x,y), (x,z), (t,y), (t,z), (y,z)$ **identically invariant**, and shifts every $(t,x)$ plaquette uniformly by $\delta = \pi/(L_t L_x)$, yielding the exact $O(1)$ lower bound:
$$
\frac{Z_m^{U(1)}(\beta)}{Z^{U(1)}(\beta)} \;\ge\; \exp\!\left( -\beta\, L_t L_x L_y L_z\, \langle P \rangle \left(1 - \cos\frac{\pi}{L_t L_x}\right) \right) \;\ge\; \exp\!\left( -\frac{\pi^2}{2}\, \beta\, \frac{L_y L_z}{L_t L_x}\, \langle P \rangle \right).
$$

**Non-Abelian Transverse Obstruction in 4D $SU(2)$ (`V` + `N`, see `m153/BATCH9-SU2-NONABELIAN-TWIST-MECHANISM-2026-12-25.md`):**
In 4D $SU(2)$, the **exact same** global Landau-gauge shift $U_\mu \mapsto e^{i A_\mu \hat n \cdot \vec\sigma} U_\mu$ **FAILS to leave transverse plaquettes invariant** because $e^{i A_\mu \hat n \cdot \vec\sigma} \notin Z(SU(2))$ does not commute with thermal links $U_y, U_z$. By local gauge invariance of $U_y, U_z$ on $S^3$, each transverse plaquette suffers an exact mean shift $\mathbb{E}_0[u_{p,0} - u'_{p,0}] = \sin^2(A_\mu)\langle P \rangle$, producing an **$O(\beta L^3)$** penalty $\mathbb{E}_0[\Delta S_{(t,y)+(t,z)}] = \beta L_x L_y L_z \langle P \rangle$ — nearly **$6\times$ worse** than naive unspread $\mathbb{Z}_2$ Jensen (`F_full = 44.2` vs `F_Z2 = 7.77` on $4^4$ at $\beta = 1$). Even ignoring this transverse penalty, the idealized $(t,x)$-only $S^2$-averaged bound stays $O(1)$ in $L$ and decays exponentially in $\beta$ (`0.0052` at $\beta = 2.5$). Thus global fixed-frame continuous twist spreading does **not** supply a useful $SU(2)$ lower bound on $Z_m/Z$; any viable $SU(2)$ lower bound must be genuinely gauge-covariant / configuration-dependent (thick vortex spreading adapting to the local non-abelian background).

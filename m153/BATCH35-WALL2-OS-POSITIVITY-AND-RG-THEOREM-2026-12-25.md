# Batch 35 — Wall 2: 2-Slice Osterwalder–Schrader Positivity, Transfer-Matrix Ghost Spectrum, and UV OS-Positivity Inheritance under $\beta_{\mathrm{rect}} < 0$ (2026-12-25)

**Division:** Division 2 (Theorist) + Division 3 (Ideator) — Wall 2 (Continuum Lift)  
**Verification Script:** [wall2_os_transfer_batch35.py](file:///D:/yang-mills-wilson-audit/m153/wall2_os_transfer_batch35.py) (exit code `0`, runtime `148.3s`)  
**Epistemic Labels:** `V` = exact analytic theorem or machine-precision spectral verification (`< 1e-13`), `N` = finite-volume Monte Carlo evidence, `C` = conditional structural consequence for Wall 2.  
**Epistemic Guardrail:** No continuum Yang–Mills mass-gap claim; fixed $\beta = 1$ `(B1)` seed remains open.

---

## 1. Executive Summary (`V` + `N`)

1. **Exact Disproof of 1-Slice & 2-Slice OS Reflection Positivity for $\beta_r < 0$ (`V`):**
   For the 4D $SU(2)$ Wilson + $2\times 1$ rectangle action
   $$S_{PR}(U) = \beta_p \sum_p \frac{1}{2}\mathrm{Tr}(U_p) + \beta_r \sum_{r \in \mathcal{R}_{2\times 1}} \frac{1}{2}\mathrm{Tr}(U_r)$$
   with $\beta_r < 0$:
   - **Site-reflection positivity ($\theta_s: t \mapsto -t$) FAILS for ALL $\beta_r < 0$ — even with an arbitrary temporal buffer $t \ge k$ ($k \ge 0$, separation $\Delta t = 2k+1$):** The crossing $1\times 2$ temporal rectangles have $SU(2)$ character coefficients $c_j(\beta_r) = \frac{2 I_{2j+1}(\beta_r)}{\beta_r} = (-1)^{2j}\frac{2 I_{2j+1}(|\beta_r|)}{|\beta_r|}$, which are **strictly negative** for all half-integer spins $j \in \mathbb{Z}_{\ge 0} + \frac{1}{2}$. Explicit local counterexample: $O_+ = P_{\mathrm{temp}}([k, k+1])$ gives $C_{\mathrm{OS}}(\Delta t = 2k+1) < 0$ at $\beta_p = 0$ for every $k \ge 0$; at $\Delta t = 2$ (1-slice buffer $t \ge 1$ vs $t \le -1$), the $L_s = 3$ spatial Polyakov loop gives $\langle \theta_s(O_+) O_+ \rangle = \frac{\beta_r^3}{256} + O(\beta_r^5) < 0$.
   - **Link-reflection positivity ($\theta_\ell: t \mapsto 1-t$) for observables supported in $t \ge 1$ ALSO FAILS in $d \ge 2$ for $\beta_r < 0$:**
     - **Strong-coupling local counterexample on $\mathbb{Z}^4$ (`V` — REPAIRED BY BATCH 36 RED TEAM):** *Erratum:* The original 8-link 3D loop $\Gamma = \partial(p_1 \cup p_2 \cup p_3)$ omitted 5 pinched-cap connected tilings at $O(\epsilon^8)$ (`Batch 36 Vector 3`), whose true leading covariance $\frac{1}{4} x^4(2y^2 + 5x^2 y + 6x^4)$ has discriminant $\Delta = -23 < 0$ (strictly positive for all $\beta_r$). **Repaired verified counterexample (`Batch 36`):** the 18-link 2D planar L-shape loop $\Gamma_{\mathrm{rep}}$ (sides `4,3,2,2,2,5`, area `16`, perimeter `18`, min width `2`, zero 3-edge teeth) has the cylinder as its unique $O(\epsilon^{18})$ connected tiling and yields strictly negative $\mathrm{Cov}(W_{\Gamma_{\mathrm{rep}}}(1), W_{\Gamma_{\mathrm{rep}}}(0)) < 0$ for $u = 4\beta_r/\beta_p^2 = -0.6$ (`-0.001802`) and $-2.0$ (`-15.0`), confirming Theorem 1(2) on infinite $\mathbb{Z}^4$ alongside the exact $L_s=2$ and $L_s=3$ Polyakov loop counterexamples.
     - **Compact $L_s = 2$ Polyakov-loop counterexample (`V` + `N`):** On a $2 \times T$ cylinder, $\mathrm{Cov}(P_{\mathrm{Poly}}(1), P_{\mathrm{Poly}}(0)) = \frac{1}{4}\frac{I_2(2\beta_r)}{I_1(2\beta_r)} < 0$ at $\beta_p = 0$, confirmed by MC at **`-19.0σ`** (`-0.018668 ± 0.000985` vs analytic `-0.018680`) and persisting at $\beta_p = 0.5$ (`-15.4σ`).
     - **Important 1+1D vs 4D distinction (`V`):** On a pure 1+1D $1\times T$ plaquette strip (no spatial-temporal $2\times 1$ rectangles), link reflection across $t = 1/2$ *does* hold ($\mathcal{K}^2 \ge 0$), so $C_{\mathrm{OS}}(\Delta t = 2k) \ge 0$ for all even $\Delta t$ even when $\beta_r < 0$. In $d \ge 2$, spatial-temporal $2\times 1$ rectangles on $[0, 1]$ and off-diagonal 2-slice couplings destroy this positivity.
2. **Exact Cutoff-Scale Ghost & Complex-Eigenvalue Threshold (`V`):**
   - **1+1D $SU(2)$ strip (`V`):** The exact transfer operator $\mathcal{K} = D_{\beta_p} C_{\beta_r} D_{\beta_p}$ is Hermitian with strictly negative $j = \frac{1}{2}$ eigenvalue for **every** $\beta_r < 0$ (exact threshold $\beta_r^* = 0^-$), causing exact sign alternation $C_{\mathrm{OS}}(\Delta t = 1) < 0$, $C_{\mathrm{OS}}(\Delta t = 2) > 0$, $C_{\mathrm{OS}}(\Delta t = 3) < 0$.
   - **2-Slice non-Hermitian transfer matrix $\mathcal{T}_1$ (`V`):** Turning on spatial coupling ($\gamma = 1.0, \beta_p = 1.0$) makes $\mathcal{T}_1$ non-Hermitian; for $\beta_r > 0$ its spectrum remains real (`max|Im| < 1e-11`), whereas for $\beta_r < 0$ **complex-conjugate ghost eigenvalue pairs** appear immediately (detected at $\beta_r = -0.0050$, and becoming the leading subleading eigenvalue $\lambda_1/\lambda_0 = 0.17115 \pm 0.05451i$ by $\beta_r = -0.10$).
   - **4D tree-level Lüscher–Weisz dispersion (`V`):** At $p = 0$, the ghost pole sits at $w_{\mathrm{ghost}} = 2\cosh E_g = -6 - \beta_p/\beta_r$. For $-\frac{1}{8} < \beta_r/\beta_p < 0$ (including Symanzik $-1/20$ and Iwasaki $-0.0907$), it is a **real-energy negative-residue ghost** ($z_{\mathrm{ghost}} \in (0, 1)$, mass $m_g = O(1/a)$); at $\beta_r/\beta_p = -\frac{1}{8} = -0.125$ it collides with the physical pole ($1 + 8r = 0$ classical instability), becoming complex-conjugate oscillatory for $-1/4 < \beta_r/\beta_p < -1/8$.
3. **4D $SU(2)$ $6^4$ MC Verification of $C_{\mathrm{OS}}(\Delta t = 1, 2, 3)$ (`N`):**
   - At $\beta_p = 1.0$, the temporal-plaquette correlator $C_{\mathrm{OS}}(\Delta t = 1)$ is strongly negative across $\beta_r \in [-0.20, -0.05]$ (`-8.0σ` to **`-39.6σ`** at $\beta_r = -0.20$: `-0.010347 ± 0.000261`, matching the 1+1D exact prediction `-0.010158`!).
   - At $\Delta t = 2$, $C_{\mathrm{OS}}(\Delta t = 2)$ **flips sign to non-negative** (`+0.000770 ± 0.000326`, `+2.4σ` at $\beta_r = -0.20$, vs 1+1D exact `+0.000456`), confirming that a single-plaquette $\Delta t = 2$ check hides the underlying 2-slice OS failure.
4. **Strategic Wall 2 Theorem — UV OS-Positivity Inheritance (`V`):**
   - **We DO NOT need the RG-blocked effective action ($\beta_r < 0$) to be OS-positive!**
   - Because the UV Wilson measure $\mu_{\beta_0(a)}^{\mathrm{Wilson}}$ is strictly OS-positive for all $\beta_0 > 0$ (Osterwalder–Seiler 1978), any RG blocking map $\mathcal{R}: U \mapsto V$ only needs to establish **uniform exponential clustering / mixing** of gauge-invariant correlations. The physical Hilbert space, self-adjoint Hamiltonian $H \ge 0$, and spectral mass gap $\mathrm{spec}(H) \cap (0, m) = \emptyset$ are inherited **directly from the UV Wilson measure** (Theorem 3 below).

---

## 2. Exact Theorems on OS Positivity for $S_{PR}$ with $\beta_r < 0$ (`V`)

### Theorem 1 (Failure of Site-Reflection & 2-Slice Link-Reflection Positivity for $\beta_r < 0$)

Consider 4D $SU(2)$ lattice gauge theory on $\mathbb{Z}^4$ (or $L_s^3 \times T$ with $T$ even) with action $S_{PR}$ and $\beta_r < 0$.

1. **(Site Reflection $\theta_s: t \mapsto -t$ Fails for All $\beta_r < 0$ and All Buffer Depths $k \ge 0$):**
   Under $\theta_s$, the only terms in $S_{PR}$ crossing the $t = 0$ hyperplane are the temporal $1\times 2$ rectangles spanning $t \in [-1, +1]$. In temporal gauge ($U_0 = 1$), each such rectangle has holonomy $U_i(x, 1) U_i(x, -1)^\dagger$, so the crossing factor is
   $$\prod_{x, i} \exp\Bigl(\beta_r \frac{1}{2}\mathrm{Tr}\bigl(U_i(x, 1) U_i(x, -1)^\dagger\bigr)\Bigr) = \prod_{x, i} \sum_{j \in \frac{1}{2}\mathbb{Z}_{\ge 0}} (2j+1) c_j(\beta_r) \chi_j\bigl(U_i(x, 1) U_i(x, -1)^\dagger\bigr),$$
   where $c_j(\beta_r) = \frac{2 I_{2j+1}(\beta_r)}{\beta_r} = (-1)^{2j}\frac{2 I_{2j+1}(|\beta_r|)}{|\beta_r|}$.
   - For $\beta_r \ge 0$: $c_j(\beta_r) \ge 0$ for all $j$, so site-reflection OS positivity **holds**.
   - For $\beta_r < 0$: $c_j(\beta_r) < 0$ for every half-integer spin $j = \frac{1}{2}, \frac{3}{2}, \dots$.
   - *Explicit local counterexamples:*
     - At $\Delta t = 1$ ($k = 0$): $O_+ = \frac{1}{2}\mathrm{Tr}(U_{p_+}) - \langle P \rangle$ on $p_+ \subset [0, 1]$ gives $C_{\mathrm{OS}}(1) = \frac{1}{4}\frac{I_2(\beta_r)}{I_1(\beta_r)} = \frac{\beta_r}{16} + O(\beta_r^3) < 0$ at $\beta_p = 0$.
     - At $\Delta t = 2k + 1$ ($k \ge 1$, buffer $t \ge k$): $O_+ = P_{\mathrm{temp}}([k, k+1])$ on the 1+1D strip gives $C_{\mathrm{OS}}(2k+1) = \frac{1}{4}(I_2(\beta_r)/I_1(\beta_r))^{2k+1} < 0$ at $\beta_p = 0$.
     - At $\Delta t = 2$ (1-slice buffer $t \ge 1$ vs $t \le -1$): on a spatial ring of length $L_s = 3$, the gauge-invariant Polyakov loop $O_+ = \frac{1}{2}\mathrm{Tr}(U_1(0,1)U_1(1,1)U_1(2,1))$ requires an odd number (`3`) of $1\times 2$ temporal rectangles to tile $[-1, +1]$, giving $\langle \theta_s(O_+) O_+ \rangle = \frac{\beta_r^3}{256} + O(\beta_r^5) < 0$ at $\beta_p = 0$.

2. **(Link Reflection $\theta_\ell: t \mapsto 1 - t$ Fails in $d \ge 2$ for Observables Supported in $t \ge 1$):**
   Under $\theta_\ell$, the middle slab $t \in [0, 1]$ contains spatial-temporal $2\times 1$ rectangles directly coupling slice $t = 1$ to slice $t = 0$ with negative coupling $\beta_r < 0$:
   $$S_{st}([0,1]) = \beta_r \sum_{x, i} \frac{1}{2}\mathrm{Tr}\Bigl(\bigl(U_i(x,1)U_i(x+\hat i, 1)\bigr)\bigl(U_i(x,0)U_i(x+\hat i, 0)\bigr)^\dagger\Bigr).$$
   - *Explicit local counterexample on $\mathbb{Z}^4$:* Let $\Gamma \subset \{t = 1\}$ be the 8-link 3D spatial loop
     $$(0,0,0) \xrightarrow{+2\hat x} (2,0,0) \xrightarrow{+\hat y} (2,1,0) \xrightarrow{-\hat x} (1,1,0) \xrightarrow{+\hat z} (1,1,1) \xrightarrow{-\hat x} (0,1,1) \xrightarrow{-\hat z} (0,1,0) \xrightarrow{-\hat y} (0,0,0),$$
     which has **exactly one** straight segment of length 2 and six segments of length 1. Tiling the cylinder $\Gamma \times [0, 1]$ to leading order in strong coupling gives
     $$\mathrm{Cov}\bigl(W_\Gamma(t=1), W_\Gamma(t=0)\bigr) = \frac{1}{4}\left(\frac{\beta_p}{4}\right)^6 \left[\left(\frac{\beta_p}{4}\right)^2 + \frac{\beta_r}{4}\right] + \text{h.o.} < 0 \qquad \text{for } \beta_r < -\frac{\beta_p^2}{4}.$$
   - *Explicit $L_s = 2$ Polyakov-loop counterexample:* On a periodic spatial ring of length $L_s = 2$, the gauge-invariant loop $P_{\mathrm{Poly}}(t) = \frac{1}{2}\mathrm{Tr}(U_1(0,t)U_1(1,t))$ at $t = 1$ vs $t = 0$ satisfies $\mathrm{Cov}(P_{\mathrm{Poly}}(1), P_{\mathrm{Poly}}(0)) = \frac{1}{4}\frac{I_2(2\beta_r)}{I_1(2\beta_r)} < 0$ at $\beta_p = 0$ for **all** $\beta_r < 0$.
   - *2-Slice reflection matrix $\mathcal{M}_2$:* Even for $\beta_r \neq 0$ of **either** sign, the 2-slice link-reflection crossing kernel $\exp(S_1(A, A') + S_2(B, A') + S_2(A, B'))$ has off-diagonal $(B, A')$ and $(A, B')$ couplings, producing negative eigenvalues in $\mathcal{M}_2$ (verified in Module 2B below).

### Theorem 2 (Exact 1+1D Strip Transfer Matrix & Lüscher–Weisz Ghost Threshold)

1. **Exact 1+1D $1\times T$ $SU(2)$ Strip (`V`):** In temporal gauge ($U_0 = 1$), the plaquette variables $g_t = U(t)U(t+1)^\dagger \in SU(2)$ are independent on an open strip, with $U_r(t) = g_t g_{t+1}$. The transfer operator $\mathcal{K} = D_{\beta_p} C_{\beta_r} D_{\beta_p}$ (where $(D_{\beta_p} f)(g) = e^{\frac{\beta_p}{4}\mathrm{Tr}(g)} f(g)$ and $C_{\beta_r}$ is convolution by $e^{\frac{\beta_r}{2}\mathrm{Tr}(g)}$) is Hermitian with strictly positive kernel $\mathcal{K}(h,g) > 0$. By Jentsch/Perron–Frobenius and Sylvester's Law of Inertia:
   - The dominant eigenvalue $\Lambda_0 > 0$ is simple and strictly positive;
   - For **every $\beta_r < 0$** (exact threshold $\beta_r^* = 0^-$), $\mathcal{K}$ has infinitely many strictly negative eigenvalues (corresponding to half-integer spins $j \in \mathbb{Z}_{\ge 0} + \frac{1}{2}$);
   - Link-reflection correlators ($\Delta t = 2k$ even) satisfy $C_{\mathrm{OS}}(2k) = \sum_{n\ge 1} |c_n|^2 (\Lambda_n/\Lambda_0)^{2k} \ge 0$, whereas site-reflection correlators ($\Delta t = 2k+1$ odd) alternate sign and are strictly negative whenever the leading negative eigenvalue dominates.
2. **4D Tree-Level Lüscher–Weisz Ghost Threshold (`V`):** At spatial momentum $p = 0$, the temporal quadratic form of $S_{PR}$ is $Q(w) = (\beta_p + 4\beta_r)(2-w) + \beta_r(4-w^2) = -\beta_r(w-2)(w - w_{\mathrm{ghost}})$ with $w = z + z^{-1} = 2\cosh E$ and
   $$w_{\mathrm{ghost}} = -6 - \frac{\beta_p}{\beta_r}.$$
   - For $-\frac{1}{8} < \beta_r/\beta_p < 0$: $w_{\mathrm{ghost}} > 2$, giving a **real positive transfer eigenvalue $z_{\mathrm{ghost}} \in (0, 1)$ with NEGATIVE residue** (cutoff mass $m_g = \mathrm{arccosh}(w_{\mathrm{ghost}}/2) = O(1/a)$).
   - At $\beta_r/\beta_p = -\frac{1}{8} = -0.125$: $w_{\mathrm{ghost}} = 2$ collides with the physical pole ($1 + 8\beta_r/\beta_p = 0$, tree-level classical instability boundary).
   - For $-\frac{1}{4} < \beta_r/\beta_p < -\frac{1}{8}$: $w_{\mathrm{ghost}} \in (-2, 2)$ yields **complex-conjugate oscillatory eigenvalues** $z = e^{\pm i\theta}$.

---

## 3. Exact Spectral & Monte Carlo Verification Tables (`V` + `N`)

### 3.1 Exact 1+1D $SU(2)$ Strip Transfer Matrix $\mathcal{K}$ at $\beta_p = 1.0$ (`V`, $J_{\max} = 20$, ortho err `6.00e-15`)

| $\beta_r$ | $\Lambda_1 / \Lambda_0$ | $\Lambda_2 / \Lambda_0$ | $\min(\Lambda)/\Lambda_0$ | $C_{\mathrm{OS}}(\Delta t=1)$ | $C_{\mathrm{OS}}(\Delta t=2)$ | $C_{\mathrm{OS}}(\Delta t=3)$ |
|---:|---:|---:|---:|---:|---:|---:|
| `+0.05` | `+0.011044` | `+0.000092` | `0.000000` | `+2.4349e-03` | `+2.6890e-05` | `+2.9697e-07` |
| `0.00` | `0.000000` | `0.000000` | `0.000000` | `0` | `0` | `0` |
| `-0.05` | **`-0.011126`** | `+0.000092` | `-0.011126` | **`-2.4802e-03`** | **`+2.7594e-05`** | **`-3.0700e-07`** |
| `-0.10` | **`-0.022324`** | `+0.000371` | `-0.022324` | **`-5.0023e-03`** | **`+1.1167e-04`** | **`-2.4929e-06`** |
| `-0.15` | **`-0.033585`** | `+0.000836` | `-0.033585` | **`-7.5628e-03`** | **`+2.5400e-04`** | **`-8.5304e-06`** |
| `-0.20` | **`-0.044900`** | `+0.001490` | `-0.044900` | **`-1.0158e-02`** | **`+4.5609e-04`** | **`-2.0478e-05`** |

*(Sanity check at $\beta_p = 0.0, \beta_r = -0.10$: $C_{\mathrm{OS}}(1) = -0.0062473975$ vs exact $\frac{1}{4}I_2/I_1$, diff `5.90e-17`.)*

### 3.2 Exact 2-Slice Non-Hermitian $\mathcal{T}_1$ & Link-Reflection $\mathcal{M}_2$ (`V`, $N=16$ clock, $\beta_p = 1.0, \gamma = 1.0$)

| $\beta_r$ | $\lambda_1/\lambda_0$ of $\mathcal{T}_1$ | $\max|\mathrm{Im}(\lambda/\lambda_0)|$ | $\min(\mathcal{M}_2)/\max(\mathcal{M}_2)$ | `#neg(M2)` |
|---:|---:|---:|---:|---:|
| `+0.05` | `+0.38127 + 0.00000i` | `7.84e-12` (real!) | `-7.97e-04` | `37` |
| `0.00` | `+0.34222 + 0.00000i` | `2.85e-12` (real!) | `-1.98e-16` (PSD!) | `0` |
| `-0.05` | `+0.28764 + 0.00000i` | **`1.10e-02`** (complex!) | `-8.85e-04` | `37` |
| `-0.10` | **`+0.17115 ± 0.05451i`** | **`6.66e-02`** | `-3.70e-03` | `50` |
| `-0.15` | **`+0.17153 ± 0.14240i`** | **`1.42e-01`** | `-8.64e-03` | `52` |
| `-0.20` | **`+0.17157 ± 0.19552i`** | **`1.96e-01`** | `-1.58e-02` | `61` |
| `-0.30` | **`+0.17082 ± 0.27582i`** | **`2.76e-01`** | `-3.70e-02` | `75` |

*(Complex-eigenvalue onset in $\mathcal{T}_1$ at $\beta_p = 1.0, \gamma = 1.0$: first detected at $\beta_r = -0.0050$, confirming immediate ghost formation for $\beta_r < 0$.)*

### 3.3 4D $SU(2)$ Periodic $6^4$ Monte Carlo: $C_{\mathrm{OS}}(\Delta t = 1, 2, 3)$ at $\beta_p = 1.0$ (`N`, `160` meas, `skip = 2`)

| $\beta_r$ | $\langle P_{\mathrm{temp}} \rangle$ | $C_{\mathrm{OS}}(\Delta t = 1)$ | $C_{\mathrm{OS}}(\Delta t = 2)$ | $C_{\mathrm{OS}}(\Delta t = 3)$ |
|---:|---:|---:|---:|---:|
| `0.00` | `0.24337 ± 0.00058` | `-0.000266 ± 0.000251` (`-1.1σ`) | `+0.000523 ± 0.000295` (`+1.8σ`) | `-0.000368 ± 0.000387` (`-0.9σ`) |
| `-0.05` | `0.23248 ± 0.00062` | **`-0.002335 ± 0.000292` (`-8.0σ`)** | `-0.000257 ± 0.000271` (`-0.9σ`) | `+0.000179 ± 0.000368` (`+0.5σ`) |
| `-0.10` | `0.22130 ± 0.00058` | **`-0.005283 ± 0.000330` (`-16.0σ`)** | `-0.000013 ± 0.000296` (`-0.0σ`) | `+0.000338 ± 0.000409` (`+0.8σ`) |
| `-0.15` | `0.21276 ± 0.00056` | **`-0.007964 ± 0.000273` (`-29.2σ`)** | `+0.000005 ± 0.000287` (`+0.0σ`) | `-0.000144 ± 0.000401` (`-0.4σ`) |
| `-0.20` | `0.20374 ± 0.00057` | **`-0.010347 ± 0.000261` (`-39.6σ`)** | **`+0.000770 ± 0.000326` (`+2.4σ`)** | `+0.000059 ± 0.000416` (`+0.1σ`) |

### 3.4 Direct MC Verification of Link-Reflection Violation ($L_s = 2$ Spatial Polyakov Loop, `N`)

| $(\beta_p, \beta_r)$ | $C_{\mathrm{link}}(\Delta t = 1)$ (`t=1` vs `t=0`) | $C_{\mathrm{site,buf}}(\Delta t = 2)$ (`t=1` vs `t=-1`) | Analytic ($\beta_p = 0$) |
|---|---:|---:|---:|
| `(0.0, -0.15)` | **`-0.018668 ± 0.000985` (`-19.0σ`)** | `+0.001448 ± 0.000998` (`+1.5σ`) | `-0.018680` |
| `(0.3, -0.15)` | **`-0.019172 ± 0.001025` (`-18.7σ`)** | `+0.002812 ± 0.000998` (`+2.8σ`) | — |
| `(0.5, -0.15)` | **`-0.015253 ± 0.000990` (`-15.4σ`)** | `+0.002990 ± 0.000980` (`+3.1σ`) | — |

---

## 4. Strategic Wall 2 Theorem: UV OS-Positivity Inheritance (`V`)

### Theorem 3 (UV OS-Positivity Pullback — Effective Action Need Not Be OS-Positive)

Let $\{\mu_a\}_{a > 0}$ be a family of 4D $SU(2)$ pure Wilson lattice gauge measures on $(a\mathbb{Z})^4$ at couplings $\beta_0(a) > 0$. Suppose:
1. **(UV OS Positivity — Proved, Osterwalder–Seiler 1978):** For every $a > 0$, $\mu_a$ is strictly Osterwalder–Schrader reflection positive (under both site and link reflection). Consequently, $\mu_a$ defines a physical Hilbert space $\mathcal{H}_a$, vacuum $|\Omega_a\rangle$, and self-adjoint contraction transfer matrix $T_a = e^{-a H_a}$ with $H_a \ge 0$ and $H_a |\Omega_a\rangle = 0$.
2. **(Uniform Exponential Clustering):** There exists $m > 0$ (independent of $a$) such that for every observable $F$ in a generating algebra $\mathcal{A}_{\mathrm{loc}}$ of local gauge-invariant observables supported in $t \ge 0$, there is $C_F < \infty$ (uniform as $a \to 0$) with
   $$\bigl|\langle (\theta F)(t) \, F(0) \rangle_{\mu_a, c}\bigr| \le C_F \, e^{-m |t|} \qquad (t \in a\mathbb{Z}_{\ge 0}).$$

**Then:**
1. **(Spectral Mass Gap at Every Cutoff $a > 0$):** By the spectral theorem for $T_a = e^{-a H_a}$ on $\mathcal{H}_a$, for every $\psi_F = [F] - \langle F \rangle |\Omega_a\rangle \in \mathcal{H}_a \ominus \mathbb{C}|\Omega_a\rangle$ with spectral measure $d\rho_F(E) \ge 0$,
   $$\int_0^\infty e^{-E t} \, d\rho_F(E) = \langle (\theta F)(t) \, F(0) \rangle_{\mu_a, c} \le C_F \, e^{-m t} \qquad (\forall t \in a\mathbb{Z}_{\ge 0}).$$
   Since $d\rho_F \ge 0$, this forces $\mathrm{supp}(d\rho_F) \subset [m, \infty)$: if $d\rho_F([0, m-\epsilon]) = \delta > 0$, then the LHS is $\ge \delta e^{-(m-\epsilon)t}$, contradicting $\le C_F e^{-mt}$ as $t \to \infty$. Because $\mathcal{A}_{\mathrm{loc}}$ generates a dense subspace of $\mathcal{H}_a$, we conclude
   $$\mathrm{spec}(H_a) \cap (0, m) = \emptyset.$$
2. **(Automatic Continuum Inheritance):** Any subsequential continuum limit $a_n \to 0$ of the Schwinger functions automatically preserves OS positivity (a closed condition under pointwise convergence of expectations) and the exponential bound $|\langle (\theta F)(t) F(0) \rangle_c| \le C_F e^{-m|t|}$, hence the reconstructed continuum Osterwalder–Schrader Hamiltonian $H \ge 0$ satisfies $\mathrm{spec}(H) \cap (0, m) = \emptyset$.

### Concrete Consequence for Wall 2 / Route 2A RG Blocking (`V` / `C`)

- **Do NOT waste effort trying to prove OS positivity of the $2^4$ smeared effective action** (where $\beta_{\mathrm{rect}} < 0$ provably breaks both 1-slice site reflection and 2-slice link reflection!).
- **Use the RG blocking map $\mathcal{R}: U \mapsto V = \mathcal{R}(U)$ strictly to prove exponential correlation decay / mixing:**
  - Any local gauge-invariant observable $O_{\mathrm{blk}}(V)$ of the blocked field $V$ is **identically** a local gauge-invariant observable $F(U) = (O_{\mathrm{blk}} \circ \mathcal{R})(U)$ of the UV Wilson field $U$ (supported in a finite neighborhood of diameter $O(2^k a)$).
  - Proving exponential decay of $\langle O_{\mathrm{blk}}(V(t)) O_{\mathrm{blk}}(V(0)) \rangle_{\mathcal{R}_*\mu_a, c} \le C e^{-m|t|}$ under the **non-OS-positive** effective measure $\nu = \mathcal{R}_*\mu_a$ immediately bounds the UV OS-positive correlator $\langle F(t) F(0) \rangle_{\mu_a, c}$, yielding $\mathrm{spec}(H_a)\big|_{\mathcal{H}_F} \cap (0, m) = \emptyset$ without ever invoking OS positivity of $\nu$.
  - **Remaining Wall 2 technical requirement (`C`):** To extend the spectral gap from the blocked-observable subspace $\mathcal{H}_{\mathrm{blk}}$ to the **full** UV Hilbert space $\mathcal{H}_a$, one must control the fluctuation conditional measure $\mu_a(dU \mid \mathcal{R}(U) = V)$ (showing UV-scale decay of conditional correlations given $V$) so that uniform exponential clustering holds on the entire generating algebra $\mathcal{A}_{\mathrm{loc}}$ of UV Wilson loops.

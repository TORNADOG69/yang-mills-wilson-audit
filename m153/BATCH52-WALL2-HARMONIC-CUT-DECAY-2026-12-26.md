# Batch 52 — Wall 2: Conditional Angular-Increment Decay & Separation Cancellation on the 4D $SU(2)$ Wilson Cut Law (2026-12-26)

**Division:** Division 2 (Theorist) — Wall 2 (Continuum Interface: Bridging Gemini's `(GL)` Gluing with Astra's `WilsonRotation.md` / `SpatialCompression.md`)  
**Verification Script:** [wall2_harmonic_cut_decay_batch52.py](file:///D:/yang-mills-wilson-audit/m153/wall2_harmonic_cut_decay_batch52.py) (exit code `0`, runtime `33.00s`)  
**Epistemic Labels:** `V` = exact analytic theorem or machine-precision numerical identity (`< 1e-13`), `S` = structural/asymptotic scaling law, `N` = finite-volume 4D $SU(2)$ Monte Carlo evidence, `FAILED` = naive approach disproved/obstructed.  
**Epistemic Guardrail:** This report does **not** prove the 4D continuum Yang–Mills mass gap, does **not** close Astra's full aspect-two seed inequality, and does **not** touch `main`, Astra's branch, or `STATUS-*.md`.

---

## 1. Executive Verdict (`V` / `S` / `N` / `FAILED`)

Auditing the exact open problem where Astra paused (`WilsonRotation.md` + `SpatialCompression.md`, `STATUS-ASTRA.md` `25c36ae` — *"The earlier compensated rotation estimate lacks decay with separation"*), we establish a sharp four-part resolution:

1. **Exact Diagnosis of Non-Decay (`V`):** Astra's 1-step collective rotation bound $\mathbb{E}_W[e^{\pm \Delta}] \le e^{C_{\mathrm{raw}}}$ with $C_{\mathrm{raw}} = 9\beta \sum_e |u_e|^2$ fails to decay with cut separation $T$ for **two distinct reasons**:
   - **(i) Temporal gradient concentration:** Holding interior slices $t \ge 1$ fixed forces the entire rotation $u_e$ to drop to $0$ across a single time step $[0, 1]$ (cost $\beta \sum_e |u_e|^2$, independent of $T$).
   - **(ii) Unsubtracted self-seam curvature:** Bounding $-\partial_s^2 \log K(U_s x, z)$ bounds the *total* single-cut curvature $C_{\mathrm{self}} + C_{\mathrm{cross}}$ rather than the *mixed cross-seam* curvature that actually governs $\Delta(x, y, z) = [\log K(Ux, y) - \log K(x, y)] - [\log K(Ux, z) - \log K(x, z)]$.
2. **Exact Non-Abelian Parallel-Transported Temporal Decay (`V`):** Applying the Haar-measure-preserving interior change of variables $U_e(t) \mapsto \exp\!\big(s \phi(t) W_{0\to t}(x_e)^{-1} u_e W_{0\to t}(x_e)\big) U_e(t)$ ($\phi(0)=1, \phi(T)=0$) makes the temporal plaquette trace depend **identically** on $(\phi(t) - \phi(t+1)) u_e$ in exact non-abelian $SU(2)$. Linear interpolation $\phi(t) = 1 - t/T$ reduces the temporal plaquette quadratic cost unconditionally from $\beta \sum_e |u_e|^2$ to **$\frac{\beta}{T} \sum_e |u_e|^2 = O(\beta / T)$** (Theorem 1). In 1+1D $SU(2)$ (no spatial plaquettes), this proves $\log \mathbb{E}_W[e^{\pm\Delta}] \le \frac{\beta |u|^2}{T}$ for all $\beta, T, u$, while the exact $SU(2)$ cross-seam cost decays exponentially as $e^{-2 m_{1+1\mathrm{D}}(\beta) T}$ and matches the Gaussian cross-seam law $\frac{\beta |u|^2}{2T}$ in weak coupling ($\beta \gg T$).
3. **Harmonic Extension & Exact Cross-Seam Cancellation — UV Modes Exponentially Suppressed (`V` + `S`):** On a 4D Gaussian / abelian slab, the minimal-action harmonic extension $\phi_k^*(t) = \sinh(\mu_k(T-t))/\sinh(\mu_k T)$ ($\mu_k = 2\operatorname{arsinh}(\omega_k/2)$) has single-cut cost $C_{\mathrm{harm}}(k, T) = \beta |u_k|^2 \sinh(\mu_k)\coth(\mu_k T)$ (still $O(\beta |k|)$ for $k \neq 0$). However, in Astra's mixed increment $\Delta(x, y, z)$, the self-seam piece $A_{\mathrm{self}}(k, T)$ **cancels identically**, leaving the exact cross-seam MGF (Theorem 2):
   $$\log \mathbb{E}_W[e^{\pm\Delta}] = C_{\mathrm{cross}}^{\mathrm{exact}}(k, T) = \frac{\beta |u_k|^2 \sinh(\mu_k)}{\sinh(2\mu_k T)}.$$
   - **(a) $k = 0$ IR mode:** $C_{\mathrm{cross}}^{\mathrm{exact}}(0, T) = \frac{\beta |u|^2}{2T} = O(\beta / T)$.
   - **(b) $k \neq 0$ UV modes:** $C_{\mathrm{cross}}^{\mathrm{exact}}(k, T) \sim 2\beta |u_k|^2 \sinh(\mu_k)\, e^{-2\mu_k T}$, **exponentially eliminating the $O(a^{-3})$ UV mode divergence** blocking Astra's `SpatialCompression.md` at any fixed physical separation $T_{\mathrm{phys}} = T a > 0$!
   - **(c) Massive crossover ($m > 0$):** A mass gap $m > 0$ shifts $\omega_k^2 \mapsto \omega_k^2 + m^2$, converting the $k=0$ decay from $1/T$ to $e^{-2 m T}$.
4. **Two Exact Non-Abelian / IR Obstructions Remaining (`V` + `FAILED`):**
   - **`FAILED` (Naive uniform linear interpolation on 4D $SU(2)$ spatial plaquettes):** Unlike 1+1D $SU(2)$ or abelian $U(1)$, a configuration-independent uniform non-gauge left-multiplication $U_e(t) \mapsto e^{s(1-t/T) u} U_e(t)$ on a 4D $SU(2)$ slab fails to cancel non-abelian spatial commutators $[A, u]_p$, causing its spatial plaquette curvature to **grow linearly as $O(T)$** (verified in Module 3B). Controlling 4D $SU(2)$ spatial plaquettes requires the background-dependent covariant harmonic extension $(-\Delta_t - D_A^2) u = 0$ and self-seam subtraction.
   - **Exact IR + Asymptotic-Freedom Obstruction (`V` + `S`):** Even after exact self-seam cancellation, for physical-scale IR deformations $u_e = a A_{\mathrm{phys}}(x_e)$ at $p = 0$, the UV cutoff $a$ cancels out to give $C_{\mathrm{cross}}(p=0) \approx \frac{\beta(a)}{2 T_{\mathrm{phys}}} \|A_0\|_{L^2}^2$. Because asymptotic freedom drives $\beta(a) \sim \log(1/a) \to \infty$, perturbative $1/T_{\mathrm{phys}}$ decay cannot close the IR sector at fixed aspect ratio $T_{\mathrm{phys}}/L_{\mathrm{phys}}$ without the non-perturbative 4D Yang–Mills mass gap $m_{\mathrm{YM}} > 0$ (and IR running coupling $g^2(T_{\mathrm{phys}}) = O(1)$).

---

## 2. Exact Analytic Theorems (`V`)

### Setup (Astra's Cut Law on a Slab of Thickness $T$)

Let $Z_{\mathrm{slab}}(x, y; T) = \int \exp\!\big(S_{\mathrm{slab}}(x, U_{\mathrm{int}}, y)\big)\, dU_{\mathrm{int}}$ be the 4D $SU(2)$ Wilson slab partition function on $t \in \{0, 1, \dots, T\}$ with fixed spatial links $x$ on $t=0$ and $y$ on $t=T$ (boundary spatial plaquettes at $t=0, T$ weighted by $\beta/2$ so gluing two slabs forms the periodic $2T$ torus). Put $K(x, y) = Z_{\mathrm{slab}}(x, y; T)/\sqrt{Z_{2T}}$, $g = K^* K$, $A = \int g^2$, and
$$dW(x, y, z) = A^{-1} K(x, y) K(x, z) g(y, z)\, dx\, dy\, dz.$$
For a simultaneous rotation $U_s x = (\exp(s u_e) x_e)_e$ on the $t=0$ cut ($u_e \in \mathfrak{su}(2)$, $|u_e|$ quaternion norm), Astra's mixed (cross-cut) increment is
$$\Delta_s(x, y, z) := \log \frac{K(U_s x, y) K(x, z)}{K(x, y) K(U_s x, z)} = \big[\log K(U_s x, y) - \log K(x, y)\big] - \big[\log K(U_s x, z) - \log K(x, z)\big].$$
Notice that ANY additive term in $\log K(x, y)$ depending only on $x$ (the **self-seam energy** of the $t=0$ cut) **cancels identically** in $\Delta_s(x, y, z)$.

---

### Theorem 1 (Exact Non-Abelian Parallel-Transported Temporal $O(\beta/T)$ Decay, `V`)

Let $\phi: \{0, 1, \dots, T\} \to \mathbb{R}$ be any deterministic schedule with $\phi(0) = 1$ and $\phi(T) = 0$. Inside the integral defining $K(U_s x, z)$, apply the interior link change of variables ($t = 1, \dots, T-1$):
$$U_e(t) \longmapsto \exp\!\big(s \, \tilde{u}_e(t)\big) U_e(t), \qquad \tilde{u}_e(t) := \phi(t) \, W_{0\to t}(x_e)^{-1} u_e W_{0\to t}(x_e),$$
where $W_{0\to t}(x_e) := U_0(0, x_e) U_0(1, x_e) \cdots U_0(t-1, x_e)$ is the timelike Wilson line from $t=0$ to $t$ at the origin $x_e$ of spatial link $e$. Then:

1. **(Haar invariance):** For every fixed configuration of temporal links $U_0$, this map is a Haar-measure-preserving bijection on the interior spatial links $U_{\mathrm{int}}$, leaving $K(U_s x, z)$ identically unchanged.
2. **(Exact temporal plaquette identity in non-abelian $SU(2)$):** Every temporal plaquette $P_{e, t}(s) = U_e(t; s) U_0(t, y_e) U_e(t+1; s)^{-1} U_0(t, x_e)^{-1}$ satisfies
   $$\operatorname{tr}\big(P_{e, t}(s)\big) = \operatorname{tr}\!\Big(\exp\!\big(s (\phi(t) - \phi(t+1)) \hat{u}_e(t)\big) \, P_{e, t}(0)\Big), \qquad |\hat{u}_e(t)| = |u_e|,$$
   because $U_0(t, x_e)^{-1} \exp(s \tilde{u}_e(t)) U_0(t, x_e) = \exp(s \phi(t) W_{0\to t+1}(x_e)^{-1} u_e W_{0\to t+1}(x_e))$ shares the **exact same generator** as $\exp(-s \tilde{u}_e(t+1))$ and therefore commutes with it identically.
3. **(Exact $O(\beta/T)$ temporal curvature bound):** For linear interpolation $\phi(t) = 1 - t/T$, $\phi(t) - \phi(t+1) = 1/T$ for all $t \in \{0, \dots, T-1\}$, so
   $$-\frac{d^2}{ds^2} S_{\mathrm{temp}}(s) \le \beta \sum_{t=0}^{T-1} (\phi(t) - \phi(t+1))^2 \sum_e |u_e|^2 = \frac{\beta}{T} \sum_e |u_e|^2.$$
4. **(Exact 1+1D $SU(2)$ corollary):** On a 1+1D $SU(2)$ Wilson slab (no spatial plaquettes), integrating positive weights preserves lower log-curvature (nonnegative score variance), yielding $-\partial_s^2 \log K_T(U_s x, z) \le \frac{\beta}{T}|u|^2$ and hence
   $$\mathbb{E}_W\big[e^{\pm \Delta}\big] \le \exp\!\left(\frac{\beta |u|^2}{T}\right) \qquad \forall \beta > 0,\; T \ge 1,\; u \in \mathfrak{su}(2). \qquad \square$$

---

### Theorem 2 (Harmonic Extension, Exact Self-Seam Cancellation, and UV Exponential Decay, `V`)

On a 4D Gaussian / abelian lattice slab of thickness $T$ with spatial momentum mode $k$ ($\omega_k^2 = \sum_{j=1}^3 4\sin^2(k_j/2)$ and $\mu_k := 2\operatorname{arsinh}(\omega_k/2) \ge 0$), the slab action for boundary data $\phi(0) = x_k$, $\phi(T) = y_k$ is
$$S_{\mathrm{slab}}[\phi] = \frac{\beta}{2}\left[\sum_{t=0}^{T-1} |\phi(t) - \phi(t+1)|^2 + \frac{1}{2}\omega_k^2\big(|\phi(0)|^2 + |\phi(T)|^2\big) + \omega_k^2 \sum_{t=1}^{T-1} |\phi(t)|^2\right].$$
Then:

1. **(Minimal-action harmonic extension):** Minimizing over interior slices $\phi(1), \dots, \phi(T-1)$ solves the discrete Helmholtz equation $(-\Delta_t + \omega_k^2)\phi(t) = 0$, giving
   $$\phi_k^*(t) = x_k \frac{\sinh(\mu_k(T-t))}{\sinh(\mu_k T)} + y_k \frac{\sinh(\mu_k t)}{\sinh(\mu_k T)}.$$
2. **(Exact effective two-cut action):** Substituting $\phi_k^*$ yields $S_{\mathrm{eff}}(x_k, y_k; T) = \frac{\beta}{2}\big[A_{\mathrm{self}}(k, T)(|x_k|^2 + |y_k|^2) - 2 A_{\mathrm{cross}}(k, T)\mathrm{Re}(x_k^* y_k)\big]$ with
   $$A_{\mathrm{self}}(k, T) = \sinh(\mu_k)\coth(\mu_k T), \qquad A_{\mathrm{cross}}(k, T) = \frac{\sinh(\mu_k)}{\sinh(\mu_k T)}.$$
   In particular, the single-cut harmonic cost $C_{\mathrm{harm}}(k, T) = \beta |u_k|^2 A_{\mathrm{self}}(k, T)$ decays as $\beta |u|^2 / T$ at $k = 0$ but saturates at $\beta |u_k|^2 \sinh(\mu_k) = O(\beta |k|)$ as $T \to \infty$ for $k \neq 0$.
3. **(Exact self-seam cancellation in $\Delta$ and exact cross-seam MGF):** In Astra's mixed increment $\Delta(x, y, z) = \log \frac{K(x+u, y) K(x, z)}{K(x, y) K(x+u, z)}$, the self-seam term $A_{\mathrm{self}}(k, T)$ **cancels identically**, leaving $\Delta = \beta \sum_k A_{\mathrm{cross}}(k, T)\mathrm{Re}(u_k^*(y_k - z_k))$. Under $dW(x, y, z) \propto K(x, y) K(x, z) g(y, z)$, integrating out $x$ gives $W(y, z) \propto g(y, z)^2$, for which $\mathrm{Var}_W(y_k - z_k) = (\beta A_{\mathrm{self}}(k, T))^{-1}$. Hence for every mode $k$:
   $$\log \mathbb{E}_W\big[e^{\pm \Delta}\big] = \frac{1}{2}\mathrm{Var}_W(\Delta) = \frac{\beta |u_k|^2 A_{\mathrm{cross}}(k, T)^2}{2 A_{\mathrm{self}}(k, T)} = \frac{\beta |u_k|^2 \sinh(\mu_k)}{\sinh(2\mu_k T)} =: C_{\mathrm{cross}}^{\mathrm{exact}}(k, T).$$
   - **IR zero mode ($k = 0$):** $C_{\mathrm{cross}}^{\mathrm{exact}}(0, T) = \frac{\beta |u|^2}{2T}$ (exact $1/T$ decay).
   - **UV modes ($k \neq 0$, $\mu_k T \gg 1$):** $C_{\mathrm{cross}}^{\mathrm{exact}}(k, T) \sim 2\beta |u_k|^2 \sinh(\mu_k)\, e^{-2\mu_k T}$ (exponential decay in $2|k|T$).
   - **Massive mode ($m > 0$):** Replacing $\omega_k^2 \mapsto \omega_k^2 + m^2$ gives $\mu_0 = 2\operatorname{arsinh}(m/2) > 0$, turning the $k = 0$ decay into $C_{\mathrm{cross}}^{\mathrm{exact}}(0, T; m) = \frac{\beta |u|^2 \sinh(\mu_0)}{\sinh(2\mu_0 T)} \sim 2\beta |u|^2 \sinh(\mu_0) e^{-2 m T}$. $\square$

---

### Theorem 3 (Physical-Scale Continuum Scaling & Exact Non-Abelian / IR Obstructions, `V` + `S`)

1. **(UV Convergence at Fixed Physical Separation, `S`):** For a smooth continuum field deformation $u_e = a A_{\mathrm{phys}}(x_e)$ on a 3D cut of physical side $L_{\mathrm{phys}} = L a$ and separation $T_{\mathrm{phys}} = T a$, we have $\sum_e |u_e|^2 = a^{-1} \|A_{\mathrm{phys}}\|_{L^2}^2$, $\mu_k \approx a p$, and $\mu_k T \approx p T_{\mathrm{phys}}$. Thus
   $$C_{\mathrm{cross}}^{\mathrm{exact}}(p, T_{\mathrm{phys}}) \approx \beta(a) \cdot \big(a^{-1} \|A_p\|_{L^2}^2\big) \cdot \frac{a p}{\sinh(2 p T_{\mathrm{phys}})} = \beta(a)\, \|A_p\|_{L^2}^2 \, \frac{p}{\sinh(2 p T_{\mathrm{phys}})}.$$
   The $a^{-1}$ factor cancels $a$ **identically**, and the 3D UV sum over all high-frequency modes $p \gg 1/T_{\mathrm{phys}}$ converges exponentially — completely removing the $O(a^{-3})$ UV mode explosion of Astra's raw bound $C_{\mathrm{raw}} = 9\beta \sum_e |u_e|^2$.
2. **(Non-Abelian Spatial Plaquette Obstruction for Naive Linear Interpolation, `V`):** In 4D $SU(2)$, while a pure spatial gauge interpolation $U_i(t, x) \mapsto g(t, x) U_i(t, x) g(t, x+\hat{i})^{-1}$ leaves all spatial plaquettes strictly invariant ($0$ spatial cost), any continuous **non-gauge** uniform left-multiplication $U_e(t) \mapsto e^{s(1-t/T) u} U_e(t)$ fails to cancel on spatial plaquettes due to non-abelian commutators $[A(t), u]_p$, giving spatial curvature $\propto \sum_{t=1}^{T-1} (1 - t/T)^2 \sim T/3$ that **grows linearly with $T$**. Thus a configuration-independent pointwise curvature bound cannot yield $O(1/T)$ in 4D $SU(2)$; one must solve the covariant harmonic equation $(-\Delta_t - D_A^2) u = 0$ and cancel the self-seam.
3. **(Exact IR + Asymptotic-Freedom Obstruction, `V` + `S`):** For the massless $p = 0$ IR mode, $C_{\mathrm{cross}}(p=0) \approx \frac{\beta(a)}{2 T_{\mathrm{phys}}} \|A_0\|_{L^2}^2$. Since asymptotic freedom requires $\beta(a) = 4/g^2(a) \sim \frac{11}{3\pi^2}\log(1/a) \to \infty$ as $a \to 0$, perturbative $1/T_{\mathrm{phys}}$ decay is **insufficient** at fixed physical aspect ratio $T_{\mathrm{phys}}/L_{\mathrm{phys}}$; closing the IR sector requires the non-perturbative 4D Yang–Mills mass gap $m_{\mathrm{YM}} > 0$ (converting $1/T_{\mathrm{phys}}$ to $e^{-2 m_{\mathrm{YM}} T_{\mathrm{phys}}}$ and replacing $\beta(a)$ by the IR effective coupling $O(1)$).

---

## 3. Bridge to Gemini's `(GL)` (Batch 23) and UV OS-Positivity Inheritance (Batch 35) (`C`)

- **With Batch 23 (`(GL)`):** Theorem 1 of Batch 23 showed that shell-orbit Dobrushin contraction across an annulus is automatic once a single-box `(GI-SM)` bound holds, while the true barrier to finite-to-infinite bootstrapping is controlling **spanning Wilson loops** across overlapping boxes. Here, Astra's cross-seam increment $\Delta(x, y, z)$ is the continuum-interface analogue of that same cross-cut coupling: UV modes ($|k| \gg 1/T$) decouple exponentially via harmonic propagation ($e^{-2|k|T}$), leaving **only** the IR ($|k| \lesssim 1/T$) non-abelian modes (spanning/holonomy modes) as the sole obstruction.
- **With Batch 35 (UV OS-Positivity Inheritance):** Because UV OS positivity is inherited automatically from the bare Wilson action without requiring OS positivity of any effective/compressed intermediate law, any non-perturbative IR clustering bound on the compressed low-frequency ($|k| \lesssim 1/T$) cut observables immediately upgrades to a spectral gap of the UV Hamiltonian $H_a$.

---

## 4. Exact & Numerical Verification Results (`V` + `N`)

All results below were produced by `py D:\yang-mills-wilson-audit\m153\wall2_harmonic_cut_decay_batch52.py` (exit code `0`, runtime `33.00s`).

### 4.1 Module 1 — Exact 1+1D $SU(2)$ Wilson Slab (`V`, 2D Gauss–Legendre, max $|\mathbb{E}_W[1]-1| = 1.665 \times 10^{-15}$)

Rotation angle $|u| = 0.25$ ($|u|^2 = 0.0625$):

| $\beta$ | $T$ | $C_{\mathrm{raw}} = \beta |u|^2$ | $C_{\mathrm{harm}} = \beta |u|^2 / T$ | $C_{\mathrm{cross}}^{\mathrm{Gauss}} = \frac{\beta |u|^2}{2T}$ | Exact $SU(2)$ $\log \mathbb{E}_W[e^{\Delta}]$ | Ratio to Gauss | $e^{-2 m_{1+1\mathrm{D}}(\beta) T}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `1.0` | `2` | `0.06250` | `0.03125` | `0.01562` | **`8.26903e-04`** | `5.292e-02` | `3.328e-03` |
| `1.0` | `4` | `0.06250` | `0.01562` | `0.00781` | **`2.75532e-06`** | `3.527e-04` | `1.108e-05` |
| `1.0` | `6` | `0.06250` | `0.01042` | `0.00521` | **`9.17100e-09`** | `1.761e-06` | `3.688e-08` |
| `1.5` | `2` | `0.09375` | `0.04688` | `0.02344` | **`3.47060e-03`** | `1.481e-01` | `1.403e-02` |
| `1.5` | `4` | `0.09375` | `0.02344` | `0.01172` | **`4.89358e-05`** | `4.176e-03` | `1.968e-04` |
| `1.5` | `6` | `0.09375` | `0.01562` | `0.00781` | **`6.86374e-07`** | `8.786e-05` | `2.760e-06` |
| `2.0` | `2` | `0.12500` | `0.06250` | `0.03125` | **`8.62388e-03`** | `2.760e-01` | `3.519e-02` |
| `2.0` | `4` | `0.12500` | `0.03125` | `0.01562` | **`3.08124e-04`** | `1.972e-02` | `1.239e-03` |
| `2.0` | `6` | `0.12500` | `0.02083` | `0.01042` | **`1.08413e-05`** | `1.041e-03` | `4.359e-05` |
| `2.2` | `2` | `0.13750` | `0.06875` | `0.03438` | **`1.13389e-02`** | `3.299e-01` | `4.654e-02` |
| `2.2` | `4` | `0.13750` | `0.03438` | `0.01719` | **`5.38988e-04`** | `3.136e-02` | `2.166e-03` |
| `2.2` | `6` | `0.13750` | `0.02292` | `0.01146` | **`2.50786e-05`** | `2.189e-03` | `1.008e-04` |
| `20.0` | `2` | `1.25000` | `0.62500` | `0.31250` | **`2.93677e-01`** | **`0.93977`** | `7.352e-01` |
| `20.0` | `4` | `1.25000` | `0.31250` | `0.15625` | **`1.41345e-01`** | **`0.90461`** | `5.406e-01` |
| `20.0` | `6` | `1.25000` | `0.20833` | `0.10417` | **`9.01355e-02`** | **`0.86530`** | `3.974e-01` |

*(Confirmed: Theorem 1 bound $\log \mathbb{E}_W[e^{\Delta}] \le \beta |u|^2/T$ holds strictly everywhere; at $\beta \in [1.0, 2.2]$ the exact $SU(2)$ cost decays exponentially at rate $e^{-2 m_{1+1\mathrm{D}}(\beta) T}$; at weak coupling $\beta = 20$ it converges directly to the Gaussian $O(\beta / 2T)$ law.)*

### 4.2 Module 2 — Exact 4D Gaussian / Abelian Slab (`V`, max Schur-complement error `2.665e-15`)

$L_s = 8$, $\beta = 2.0$, $|u_k|^2 = 1.0$ ($C_{\mathrm{raw}} = 9\beta |u|^2 = 18.0$):

| Mode | $\mu_k$ | $T=2$: $C_{\mathrm{harm}}$ | $T=2$: $C_{\mathrm{cross}}$ | $T=4$: $C_{\mathrm{cross}}$ | $T=6$: $C_{\mathrm{cross}}$ |
|---|---:|---:|---:|---:|---:|
| `IR k=(0,0,0)` | `0.000` | `1.00000e+00` | **`5.00000e-01`** | **`2.50000e-01`** | **`1.66667e-01`** |
| `IR k=(1,0,0)` | `0.748` | `1.81233e+00` | **`1.65047e-01`** | **`8.26835e-03`** | **`4.15260e-04`** |
| `Mid k=(2,0,0)` | `1.317` | `3.50000e+00` | **`3.57143e-02`** | **`1.84094e-04`** | **`9.48965e-07`** |
| `UV k=(2,2,0)` | `1.763` | `5.66667e+00` | **`9.80392e-03`** | **`8.49560e-06`** | **`7.36188e-09`** |
| `UV k=(4,4,4)` | `2.634` | `1.38571e+01` | **`7.36377e-04`** | **`1.95668e-08`** | **`5.19924e-13`** |

- **Massive IR zero-mode crossover ($k = 0$, $\beta = 2.0$):** $T=6/T=2$ ratio drops from `3.333e-01` ($m=0$, pure $1/T$) to `1.178e-01` ($m=0.25$), `1.871e-02` ($m=0.50$), and **`4.529e-04`** ($m=1.00$).
- **Full 3D UV Brillouin-zone sum ($|k|_\infty \ge \pi/2$, normalized per link):**
  - $L_s = 8$ (`485` UV modes): `raw/beta = 8.5254` vs cross-seam sum `2.893e-03` ($T=2$) $\to$ `4.046e-06` ($T=4$) $\to$ **`1.131e-08`** ($T=6$).
  - $L_s = 16$ (`3753` UV modes): `raw/beta = 8.2463` vs cross-seam sum `2.516e-03` ($T=2$) $\to$ `2.771e-06` ($T=4$) $\to$ **`6.372e-09`** ($T=6$).

### 4.3 Module 3A & 3B — Direct 4D $SU(2)$ Thermalized Slab Curvature (`V` + `N`, $L_s = 4$, $\sum_e |u_e|^2 = 1$)

| $\beta$ | $T$ | `Temp Raw` | `Temp Harm` | Exact Bound $\beta/T$ | `|dS_gauge|` (spatial) | `Spat Unif` (non-gauge) |
|---:|---:|---:|---:|---:|---:|---:|
| `1.0` | `2` | `0.27232` | **`0.12966`** | `0.50000` | `0.00e+00` | `0.42205` |
| `1.0` | `4` | `0.24449` | **`0.05289`** | `0.25000` | `0.00e+00` | `0.62570` |
| `1.0` | `6` | `0.23265` | **`0.03952`** | `0.16667` | `0.00e+00` | `0.99989` |
| `1.5` | `2` | `0.50671` | **`0.26795`** | `0.75000` | `0.00e+00` | `0.82080` |
| `1.5` | `4` | `0.53630` | **`0.13285`** | `0.37500` | `5.68e-14` | `1.49608` |
| `1.5` | `6` | `0.50510` | **`0.09283`** | `0.25000` | `0.00e+00` | `2.24944` |
| `2.0` | `2` | `1.00281` | **`0.52728`** | `1.00000` | `0.00e+00` | `1.67594` |
| `2.0` | `4` | `1.00094` | **`0.26302`** | `0.50000` | `0.00e+00` | `2.73189` |
| `2.0` | `6` | `1.07457` | **`0.17114`** | `0.33333` | `0.00e+00` | `4.22968` |
| `2.2` | `2` | `1.37262` | **`0.64894`** | `1.10000` | `5.68e-14` | `1.90217` |
| `2.2` | `4` | `1.27033` | **`0.31987`** | `0.55000` | `0.00e+00` | `3.46065` |
| `2.2` | `6` | `1.29250` | **`0.20745`** | `0.36667` | `0.00e+00` | `5.42666` |

*(Confirmed: `Temp Harm` decays cleanly as $1/T$ strictly below $\beta/T$ while `Temp Raw` is $T$-independent; pure spatial gauge interpolation has `|dS_gauge| <= 5.68e-14`; naive uniform non-gauge interpolation grows linearly as $O(T)$ on 4D $SU(2)$ spatial plaquettes.)*

### 4.4 Module 3C — 4D $SU(2)$ MC ($4^3 \times 2T$): Cross-Seam Temporal-Plaquette Correlator (`N`, `200` meas, `skip=2`)

| $\beta$ | $T$ | $\mathrm{Var}(k=0)$ | $\mathrm{Cov}_T(k=0)$ | $|\mathrm{Cov}|/\mathrm{Var}$ | $\mathrm{Var}(\mathrm{UV})$ | $\mathrm{Cov}_T(\mathrm{UV})$ |
|---:|---:|---:|---:|---:|---:|---:|
| `1.0` | `2` | `0.07557` | `+0.00449 ± 0.00378` | `0.0595` | `0.07031` | `+0.00224 ± 0.00370` |
| `1.0` | `4` | `0.07537` | `+0.00084 ± 0.00275` | `0.0111` | `0.07338` | `+0.00417 ± 0.00269` |
| `1.0` | `6` | `0.07426` | `-0.00074 ± 0.00239` | `0.0099` | `0.07163` | `-0.00119 ± 0.00203` |
| `1.5` | `2` | `0.07095` | `+0.00093 ± 0.00388` | `0.0131` | `0.06522` | `+0.00276 ± 0.00338` |
| `1.5` | `4` | `0.06809` | `+0.00027 ± 0.00233` | `0.0039` | `0.05514` | `-0.00316 ± 0.00180` |
| `1.5` | `6` | `0.06996` | `-0.00116 ± 0.00213` | `0.0165` | `0.05837` | `+0.00173 ± 0.00168` |
| `2.0` | `2` | `0.07233` | `-0.00510 ± 0.00400` | `0.0706` | `0.04290` | `-0.00211 ± 0.00230` |
| `2.0` | `4` | `0.07233` | `+0.00230 ± 0.00268` | `0.0318` | `0.04002` | `+0.00332 ± 0.00141` |
| `2.0` | `6` | `0.07307` | `+0.00194 ± 0.00214` | `0.0265` | `0.04108` | `+0.00045 ± 0.00112` |
| `2.2` | `2` | `0.07089` | `+0.00280 ± 0.00353` | `0.0395` | `0.03248` | `+0.00039 ± 0.00153` |
| `2.2` | `4` | `0.06671` | `+0.00107 ± 0.00238` | `0.0161` | `0.02885` | `+0.00001 ± 0.00100` |
| `2.2` | `6` | `0.06342` | `-0.00155 ± 0.00170` | `0.0245` | `0.03006` | `-0.00099 ± 0.00091` |

*(Confirmed: while the self-seam variance $\mathrm{Var}(k=0) \approx 0.063\text{--}0.076$ and $\mathrm{Var}(\mathrm{UV}) \approx 0.029\text{--}0.073$ remain $T$-independent, the cross-seam covariance $|\mathrm{Cov}_T|$ is already suppressed to $\lesssim 1\text{--}3\%$ of $\mathrm{Var}$ by $T = 4, 6$ across all $\beta \in [1.0, 2.2]$.)*

# Batch 9B: Non-Abelian $SU(2)$ Electric-Flux Twist Mechanism & Audit of X68 Continuous Spreading (2026-12-25)

**Target:** Test whether the non-abelian $S^2$-averaged continuous twist-spreading mechanism (exploiting $-\mathbf{1} = e^{i\pi \hat{n}\cdot\vec{\sigma}}\;\forall\,\hat{n}\in S^2$) improves the X68 continuous-spreading lower bound on $Z_m/Z$ for 4D $SU(2)$ toward the `X66` `(B1_mix)` target $Z_m/Z \ge 1 - \eta$ ($\eta \lesssim 10^{-2}$) at intermediate $\beta \in [1.0, 2.5]$, compare with 4D $U(1)$'s 1D $\cosh$ analogue, and analyze $(y,z)$-varying axes $\hat{n}(y,z)$.
**Labels:** `V` = proved / exact analytic identity, `C` = conditional / heuristic discussion, `N` = vectorized Monte Carlo verification.
**Code:** `m153/su2_nonabelian_twist_test.py`.

---

## Executive Verdict: **CLOSED NEGATIVELY — TWO INDEPENDENT OBSTRUCTIONS (`V` + `N`)**

1. **Critical Audit Correction to X68 Addendum — Non-Abelian Obstruction to Naive Continuous Twist Spreading (`V` + `N`):**
   The X68 Addendum claimed that applying a Landau-gauge continuous link shift $U_\mu \mapsto e^{i A_\mu(t,x)\hat{n}\cdot\vec{\sigma}} U_\mu$ spreads the $\mathbb{Z}_2$ twist uniformly over all $L_t L_x$ $(t,x)$ plaquettes in **both** 4D $U(1)$ and 4D $SU(2)$, yielding an $O(1)$-in-$L$ lower bound.
   - **In 4D $U(1)$ (and $U(N)$ via central $U(1)$), this is 100% EXACT (`V` + `N`, verified to $10^{-15}$):** because $e^{i A_\mu(t,x)}$ commutes with all links, all transverse plaquettes $(x,y),(x,z),(t,y),(t,z)$ are identically invariant and every $(t,x)$ plaquette shifts by $\delta = \pi / (L_t L_x)$.
   - **In 4D $SU(2)$, this FAILS (`V` + `N`):** because $g_\mu(t,x) = e^{i A_\mu(t,x)\hat{n}\cdot\vec{\sigma}} \notin Z(SU(2)) = \{\pm\mathbf{1}\}$ does **not** commute with $U_y, U_z, U_t, U_x$. By local gauge invariance of $U_y, U_z$ on $S^3$, every transverse plaquette incurs an **exact** expectation penalty
     $$\mathbb{E}_0\bigl[u_{p,0} - u'_{p,0}\bigr] = \sin^2\bigl(A_\mu(t,x)\bigr)\,\langle P \rangle,$$
     yielding an **$O(\beta L^3)$** total action penalty (`F_full = 44.20` at $\beta=1.0$ and `296.23` at $\beta=2.5$ on $4^4$) — **nearly $6\times$ worse** than the unspread $\mathbb{Z}_2$ Jensen penalty $2\beta L_y L_z \langle P \rangle = O(\beta L^2)$ (`F_Z2 = 7.77` and `52.34`). Thus, naive link-shift continuous twist spreading does **not** even establish an $O(1)$ bound in 4D $SU(2)$.

2. **Even in the Idealized $(t,x)$-Only Model, $S^2$ Averaging Cannot Escape the $O(1)$ Ceiling (`V` + `N`):**
   Ignoring the transverse non-commutativity, the elementary $S^2$ integral $\int_{S^2} e^{-A - B(\hat{n}\cdot W)} d\hat{n} = e^{-A}\frac{\sinh(B\|W\|)}{B\|W\|}$ gives a strictly positive bonus $\mathbb{E}_0[\log(\sinh(B\|W\|)/(B\|W\|))]$ that beats both the abelian spreading bound and the 1D $\cosh$ bound (on $4^4$ at $\beta = 1.0$: `LB_ab = 0.3027` $\to$ `LB_cosh = 0.6538` $\to$ `LB_S2 = 0.7750`).
   **However**, by exact local gauge invariance $\mathbb{E}_0[\vec{u}_p\cdot \vec{u}_q] = 0$ for all $p \ne q \in (t,x)$, so $\mathbb{E}_0[\|W\|^2] = V(1 - \langle P^2 \rangle)$ and $B\|W\| = O(1)$ in $L$, $O(\sqrt{\beta})$ at large $\beta$. Hence the $S^2$ bonus remains $O(1)$ in $L$ and grows only as $O(\sqrt{\beta})$ against $F_{\text{ab}} = O(\beta)$, collapsing to `LB_S2 = 0.0052` on $4^4$ at $\beta = 2.5$ — far from $1 - O(e^{-\sigma L^2})$.

3. **4D $U(1)$ 1D $\cosh$ Comparison & Stokes' Theorem Cancellation (`V` + `N`):**
   In 4D $U(1)$, the $\pm\pi$ symmetry gives the exact 1D $\cosh$ lower bound $\log(Z_m/Z) \ge -F_{\text{ab}} + \mathbb{E}_0[\log\cosh(B W_3)]$. Because $\sum_{(t,x)}\theta_p \equiv 0 \pmod{2\pi}$ by Stokes' theorem on the $(t,x)$ torus, $W_3 = \sum_{p\in(t,x)} \sin\theta_p$ cancels at leading $O(\beta^{-1/2})$ order in the Coulomb phase, making the $\cosh$ bonus vanish rapidly (`0.5096` at $\beta=1.0$ $\to$ `0.0516` at $\beta=2.5$ on $4^4$).

4. **$(y,z)$-Varying Axis $\hat{n}(y,z)$ Killed by Transverse Cost (`V`):**
   Choosing independent $\hat{n}(y,z)\in S^2$ on each $(t,x)$ slice would keep $B\|W(y,z)\| \sim \sqrt{\beta}/L$ in the quadratic regime (improving the idealized $(t,x)$ bonus to $\frac{\pi^2}{4}\beta$, half of $F_{\text{ab}}$), **but** incurs an $O(\beta L^3)$ transverse $(x,y)/(x,z)/(t,y)/(t,z)$ penalty even on a cold ($U = \mathbf{1}$) configuration.

---

## 1. Exact Analytic Audit of Continuous Twist Spreading in $U(1)$ vs $SU(2)$ (`V`)

### 1.1 Exact Landau-Gauge Spreading in 4D $U(1)$ (`V`)
On a 4D periodic torus $\Lambda = \mathbb{Z}_{L_t} \times \mathbb{Z}_{L_x} \times \mathbb{Z}_{L_y} \times \mathbb{Z}_{L_z}$ ($V = L_t L_x L_y L_z$), place a $\mathbb{Z}_2$ twist $m = (1,0,0)$ on the stack $\Sigma_m = \{p = ((L_t-1, L_x-1, y, z), t, x)\}$ of $L_y L_z$ plaquettes. To cancel this twist and spread it uniformly to $\delta = \frac{\pi}{L_t L_x}$ across all $L_t L_x$ $(t,x)$ plaquettes, one **must** shift both $x$- and $t$-links (transforming $U_x$ alone has zero total curl on a periodic torus):
$$
A_x(t,x) = \frac{\pi t}{L_t L_x} \quad (0 \le t < L_t), \qquad
A_t(t,x) = \begin{cases} 0 & (0 \le t < L_t - 1), \\ -\dfrac{\pi x}{L_x} & (t = L_t - 1,\; 0 \le x < L_x). \end{cases}
$$
In 4D $U(1)$, the Haar-preserving shift $\theta_\mu \mapsto \theta_\mu + A_\mu(t,x)$ commutes with all link variables:
- Every $(y,z), (x,y), (x,z), (t,y), (t,z)$ plaquette angle $\theta_p$ is **identically invariant**.
- Every $(t,x)$ plaquette shifts by $+\delta$ (with the $-\pi$ wrap at $(L_t-1, L_x-1)$ canceling the $\mathbb{Z}_2$ twist).

Because $-1 = e^{+i\pi} = e^{-i\pi}$, averaging the exact identity over $\pm \delta$ and applying Jensen to $\mathbb{E}_0$ yields the **exact 4D $U(1)$ $\cosh$ lower bound**:
$$
\log \frac{Z_m^{U(1)}}{Z^{U(1)}} \;\ge\; -\beta V \langle \cos\theta_p \rangle (1 - \cos\delta) \;+\; \mathbb{E}_0^{U(1)}\!\left[\log \cosh\!\Bigl(\beta \sin\delta \sum_{p \in (t,x)} \sin\theta_p\Bigr)\right].
$$

### 1.2 Exact Non-Abelian Obstruction in 4D $SU(2)$ (`V`)
Apply the exact same Haar-preserving link shift $\Phi_{\hat{n}}$ in 4D $SU(2)$:
$$
U_{(t,x,y,z), x} \mapsto g_x(t) U_{(t,x,y,z), x}, \qquad U_{(t,x,y,z), t} \mapsto g_t(t,x) U_{(t,x,y,z), t},
$$
with $g_\mu(t,x) = e^{i A_\mu(t,x) \hat{n}\cdot\vec{\sigma}}$. Consider any transverse $(x,y)$ plaquette $U_{xy} = W Y^\dagger$, where $W = U_x U_y U_x^\dagger$ and $Y = U_{(t,x,y,z), y}$. Under $\Phi_{\hat{n}}$:
$$
U'_{xy} = \bigl(g_x W g_x^\dagger\bigr) Y^\dagger.
$$
Conjugation $g_x W g_x^\dagger$ leaves $w_0$ invariant and rotates $\vec{w}$ around $\hat{n}$ by angle $2 A_x$. Writing $W = U_{xy} Y$ with $U_{xy} = (p_0, \vec{p})$ and $Y = (y_0, \vec{y})$, we have $\vec{w}\cdot\vec{y} = p_0 \|\vec{y}\|^2 + y_0 (\vec{p}\cdot\vec{y})$. By local gauge invariance at site $(t,x,y,z)$ (left-multiplying $U_x, U_y$ by $h \in SU(2)$ leaves $U_{xy}$ fixed while making $Y$ Haar-uniform on $S^3$), $\mathbb{E}[\|\vec{y}\|^2] = \frac{3}{4}$ and $\mathbb{E}[y_0 \vec{y}] = 0$, so $\mathbb{E}_0[\vec{w}\cdot\vec{y}] = \frac{3}{4}\langle P_{xy} \rangle$. By global color-rotation invariance, $\mathbb{E}_0[\vec{w}_\perp \cdot \vec{y}_\perp] = \frac{2}{3}\mathbb{E}_0[\vec{w}\cdot\vec{y}]$, giving the **exact identity** at all $\beta$ and all volumes:
$$
\mathbb{E}_0\Bigl[\frac{1}{2}\operatorname{tr}(U_{xy}) - \frac{1}{2}\operatorname{tr}(U'_{xy})\Bigr] = \frac{2}{3}\bigl(1 - \cos(2 A_x)\bigr) \cdot \frac{3}{4}\langle P_{xy} \rangle = \sin^2\bigl(A_x(t,x)\bigr)\,\langle P_{xy} \rangle.
$$
The identical derivation applies to $(x,z)$, $(t,y)$, and $(t,z)$ plaquettes! Summing over the lattice:
1. **$(x,y)+(x,z)$ penalty (`V`):**
   $$\mathbb{E}_0\bigl[\Delta S_{(x,y)+(x,z)}\bigr] = 2\beta L_x L_y L_z \langle P_{xy} \rangle \sum_{t=0}^{L_t-1} \sin^2\!\Bigl(\frac{\pi t}{L_t L_x}\Bigr) \;\sim\; \frac{2\pi^2}{3}\beta \frac{L_t L_y L_z}{L_x}\langle P \rangle = O(\beta L^2).$$
2. **$(t,y)+(t,z)$ penalty at $t = L_t - 1$ (`V`):** using $\sum_{x=0}^{L_x-1} \sin^2(\pi x / L_x) = L_x / 2$ for all $L_x \ge 2$,
   $$\mathbb{E}_0\bigl[\Delta S_{(t,y)+(t,z)}\bigr] = \beta L_x L_y L_z \langle P_{ty} \rangle = O(\beta L^3).$$
3. **$(t,x)$ plaquettes (`V`):** $U'_{tx} = g_t(t,x) U_t g_x(t+1) U_x U_t^\dagger g_t(t,x+1)^\dagger U_x^\dagger g_x(t)^\dagger \ne e^{i\delta\hat{n}\cdot\vec{\sigma}} U_{tx}$, incurring an additional $O(\beta L^3)$ non-commutativity cost on the $t=L_t-1$ row plus $O(\beta L^2)$ in the bulk.

**Alternative fixed shifts also fail at $O(\beta L^3)$ (`V`):**
- *1D spreading* ($U_{(t,0,y,z),x} \mapsto e^{i\frac{\pi t}{L_t}\hat{n}\cdot\vec{\sigma}} U_x$): gives $\mathbb{E}_0[\Delta S_{(x,y)+(x,z)}] = \beta L_t L_y L_z \langle P \rangle = O(\beta L^3)$.
- *Symmetric gauge* ($A_x = \frac{\pi t}{2 L_t L_x}, A_t = -\frac{\pi x}{2 L_t L_x}$ plus boundary jump): still has an $O(1)$ transition line of length $L_x$, hence $O(\beta L^3)$.
- *'t Hooft twist-eater* ($U_{(0,\cdot), t} \mapsto (i\sigma_1) U_t$, $U_{(\cdot, 0), x} \mapsto (i\sigma_2) U_x$): has zero classical action at $U = \mathbf{1}$, yet on a gauge-unfixed thermal ensemble has $\sin^2(\pi/2) = 1$ on $2(L_x + L_t)L_y L_z$ transverse plaquettes, giving $2\beta(L_x + L_t)L_y L_z \langle P \rangle = O(\beta L^3)$.
- *Parallel-transported $(U_y, U_z)$-dependent bijection (`V` + `C`):* defining $g_x(t,x,y,z), g_t(t,x,y,z)$ by parallel transport of $g_\mu(t,x,0,z)$ along $y$ using $U_y$ (which is untouched, so the triangular Jacobian is identically $1$) eliminates all $(x,y)$ and $(t,y)$ penalties (including the $y=L_y-1$ wrap if $\hat{n}$ is aligned with the $y$-Polyakov loop $P_y$), but leaves a $(y,z)$-curvature mismatch on $(x,z)$ and $(t,z)$ plaquettes of order $O((1-\langle P \rangle)\cdot \beta L^3) = O(L^3)$ at large $\beta$.

---

## 2. Exact Analytic Verification of the Idealized $(t,x)$-Only $S^2$-Averaged Bound & $(y,z)$-Varying Axis (`V`)

Even if one sets aside the transverse non-commutativity and considers the idealized $(t,x)$-only action difference
$$\Delta S_{\hat{n}}^{\text{ideal}}(U) = \beta \sum_{p \in (t,x)} \bigl[(1 - \cos\delta) u_{p,0} + \sin\delta\, (\hat{n}\cdot \vec{u}_p)\bigr] = A(U) + B\, (\hat{n}\cdot W(U)),$$
with $A = \beta (1 - \cos\delta)\sum_{p\in(t,x)} u_{p,0}$, $B = \beta\sin\delta$, and $W = \sum_{p\in(t,x)} \vec{u}_p \in \mathbb{R}^3$:

1. **Exact $S^2$ integral (`V`):** Aligning $\hat{e}_3 \parallel W$,
   $$\int_{S^2} e^{-A - B(\hat{n}\cdot W)}\, d\hat{n} = e^{-A} \cdot \frac{1}{2}\int_{-1}^{1} e^{-B\|W\| u}\, du = e^{-A}\,\frac{\sinh(B\|W\|)}{B\|W\|}.$$
   Applying Jensen to the outer $\mathbb{E}_0$ gives the exact idealized lower bound
   $$\log \mathbb{E}_0\!\left[\int_{S^2} e^{-\Delta S_{\hat{n}}^{\text{ideal}}}\, d\hat{n}\right] \;\ge\; -F_{\text{ab}} + \mathbb{E}_0\!\left[\log\frac{\sinh(B\|W\|)}{B\|W\|}\right], \qquad F_{\text{ab}} = \beta V \langle P \rangle (1 - \cos\delta).$$

2. **Exact variance identity & scaling in $L$ and $\beta$ (`V`):**
   Every $(t,x)$ plaquette $p$ has a **distinct** basepoint $(t,x,y,z)$. Under a local gauge transformation $V(x)$ at $x$, $\vec{u}_p$ rotates independently of $\vec{u}_q$ for all $q \ne p$, so $\mathbb{E}_0[\vec{u}_p \cdot \vec{u}_q] = 0$ for all $p \ne q \in (t,x)$. Since $u_{p,0}^2 + \|\vec{u}_p\|^2 = 1$,
   $$\mathbb{E}_0\bigl[\|W\|^2\bigr] = \sum_{p \in (t,x)} \mathbb{E}_0\bigl[\|\vec{u}_p\|^2\bigr] = V\bigl(1 - \langle P^2 \rangle\bigr).$$
   Therefore, on a symmetric box $L^4$:
   - $F_{\text{ab}} \to \frac{\pi^2}{2}\beta \langle P \rangle = O(1)$ in $L$, $O(\beta)$ as $\beta \to \infty$.
   - $\mathbb{E}_0[(B\|W\|)^2] = \beta^2 \sin^2(\pi/L^2) L^4 (1 - \langle P^2 \rangle) \to \pi^2 \beta^2 (1 - \langle P^2 \rangle)$. Since $1 - \langle P^2 \rangle \approx \frac{3}{2\beta}$ at large $\beta$, $B\|W\| \sim O(\sqrt{\beta})$ (independent of $L$).
   - Consequently, the $S^2$ bonus $\mathbb{E}_0[\log(\sinh(B\|W\|)/(B\|W\|))]$ is strictly positive and $O(1)$ in $L$, beating the 1D $\cosh(B W_3)$ bonus (same quadratic coefficient $\frac{1}{6}B^2\mathbb{E}[\|W\|^2]$, twice the linear slope $\mathbb{E}[\|W\|]/\mathbb{E}[|W_3|] = 2$ at large $B\|W\|$, minus $\log(2B\|W\|)$), **but** grows only as $O(\sqrt{\beta})$ vs $F_{\text{ab}} = O(\beta)$ and remains $O(1)$ in $L$.

3. **Analysis of $(y,z)$-varying axis $\hat{n}(y,z) \in S^2$ (`V`):**
   - *Idealized $(t,x)$ gain:* Each $(y,z)$ slice has $W(y,z) = \sum_{t,x}\vec{u}_{t,x,y,z}$ with $\mathbb{E}_0[\|W(y,z)\|^2] = L_t L_x (1 - \langle P^2 \rangle)$, so $x_{y,z} = B\|W(y,z)\| \sim \sqrt{\beta}/L$. For $L \gg \sqrt{\beta}$, every slice stays in the quadratic regime $\log(\sinh x_{y,z}/x_{y,z}) \approx \frac{1}{6} x_{y,z}^2$, summing over $L_y L_z$ slices to $\frac{1}{6} B^2 V (1 - \langle P^2 \rangle) \approx \frac{\pi^2}{4}\beta \frac{L_y L_z}{L_t L_x}$ — $O(\beta)$ (half of $F_{\text{ab}}$), strictly beating constant $\hat{n}$ at large $\beta$.
   - *Transverse $(x,y)/(x,z)/(t,y)/(t,z)$ cost kills it:* Even on a cold configuration ($U = \mathbf{1}$), mismatched axes $\hat{n}(y,z) \ne \hat{n}(y+1, z)$ produce
     $$\frac{1}{2}\operatorname{tr}\!\left(e^{i A_\mu \hat{n}(y,z)\cdot\vec{\sigma}} e^{-i A_\mu \hat{n}(y+1,z)\cdot\vec{\sigma}}\right) = 1 - \sin^2(A_\mu)\bigl(1 - \hat{n}(y,z)\cdot \hat{n}(y+1,z)\bigr).$$
     For independent $\hat{n}(y,z)$, $\mathbb{E}[\hat{n}(y,z)\cdot\hat{n}(y+1,z)] = 0$, giving the exact same $O(\beta L^2)$ penalty on $(x,y)+(x,z)$ and $O(\beta L^3)$ penalty on $(t,y)+(t,z)$ at $t = L_t - 1$. Even for a smooth field with $\|\nabla_{y,z}\hat{n}\| \sim \epsilon$, the $t = L_t - 1$ cost is $O(\beta L^3 \epsilon^2)$, forcing $\epsilon \lesssim L^{-3/2}$ (effectively constant $\hat{n}$) to keep the transverse cost $O(1)$.

---

## 3. Quantitative Monte Carlo Results (`N`)

Measured by `m153/su2_nonabelian_twist_test.py` via vectorized checkerboard heat-bath (4D $SU(2)$) and checkerboard Metropolis (4D $U(1)$) on `3^3 x 2` ($M = 120$ independent chains $\times 20$ measurements) and `4^4` ($M = 60$ chains $\times 15$ measurements).

### 3.1 4D $SU(2)$ on $3^3 \times 2$ ($L_t = 2, L_x = L_y = L_z = 3, V = 54, \delta = \pi/6$)

| $\beta$ | $\langle P \rangle$ | $F_{\text{ab}}$ | $\text{LB}_{\text{ab}}$ | $b_{S^2}$ | $\text{LB}_{S^2}$ | $b_{\cosh}$ | $\text{LB}_{\cosh}$ | $\frac{\langle\|W\|^2\rangle}{V(1-\langle P^2\rangle)}$ | $\Delta S_{tx}$ | $\Delta S_{xy,xz}$ (pred) | $\Delta S_{ty,tz}$ (pred) | $F_{\text{full}}$ | $F_{\mathbb{Z}_2}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `1.0` | `0.2127` | `1.5385` | `0.2147` | `1.1805` | `0.6991` | `0.9284` | `0.5433` | `0.9725` | `4.60` | `2.56` (`2.87`) | `6.44` (`5.74`) | `13.59` | `3.83` |
| `1.5` | `0.3235` | `3.5106` | `0.0299` | `2.1461` | `0.2555` | `1.5064` | `0.1348` | `0.9715` | `10.03` | `6.19` (`6.55`) | `14.16` (`13.10`) | `30.38` | `8.73` |
| `2.0` | `0.4910` | `7.1041` | `0.0008` | `2.9710` | `0.0160` | `2.0279` | `0.0062` | `0.9581` | `20.05` | `12.40` (`13.26`) | `27.86` (`26.51`) | `60.31` | `17.68` |
| `2.5` | `0.6411` | `11.5955` | `0.0000` | `3.5403` | `0.0003` | `2.3576` | `0.0001` | `0.9492` | `31.48` | `20.80` (`21.64`) | `44.83` (`43.27`) | `97.11` | `28.85` |

*(Note: On anisotropic $3^3\times 2$ with $L_t=2$, $\langle P_{ty}\rangle > \langle P\rangle > \langle P_{xy}\rangle$ slightly due to length-2 temporal Polyakov loops, explaining the ~10% offset between $\Delta S_{ty,tz}/\Delta S_{xy,xz}$ and the isotropic-$\langle P\rangle$ prediction; on symmetric $4^4$ below, the exact prediction matches to $< 1\%$.)*

### 3.2 4D $SU(2)$ on $4^4$ ($L_t = L_x = L_y = L_z = 4, V = 256, \delta = \pi/16$)

| $\beta$ | $\langle P \rangle$ | $F_{\text{ab}}$ | $\text{LB}_{\text{ab}}$ | $b_{S^2}$ | $\text{LB}_{S^2}$ | $b_{\cosh}$ | $\text{LB}_{\cosh}$ | $\frac{\langle\|W\|^2\rangle}{V(1-\langle P^2\rangle)}$ | $\Delta S_{tx}$ | $\Delta S_{xy,xz}$ (pred) | $\Delta S_{ty,tz}$ (pred) | $F_{\text{full}}$ | $F_{\mathbb{Z}_2}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `1.0` | `0.2429` | `1.1949` | `0.3027` | `0.9401` | `0.7750` | `0.7700` | `0.6538` | `1.0277` | `13.43` | `15.06` (`15.33`) | `15.71` (`15.55`) | `44.20` | `7.77` |
| `1.5` | `0.3624` | `2.6736` | `0.0690` | `1.6794` | `0.3700` | `1.2592` | `0.2431` | `0.9994` | `30.00` | `33.99` (`34.31`) | `34.77` (`34.79`) | `98.76` | `17.39` |
| `2.0` | `0.5022` | `4.9410` | `0.0071` | `2.4099` | `0.0796` | `1.7142` | `0.0397` | `1.0020` | `55.03` | `63.92` (`63.41`) | `64.44` (`64.29`) | `183.39` | `32.14` |
| `2.5` | `0.6542` | `8.0452` | `0.0003` | `2.7774` | `0.0052` | `1.9023` | `0.0021` | `0.9549` | `88.85` | `103.19` (`103.24`) | `104.19` (`104.68`) | `296.23` | `52.34` |

### 3.3 4D $U(1)$ Exact Landau-Gauge Spreading & 1D $\cosh$ Comparison (`N`)

| Lattice | $\beta$ | $\langle P \rangle$ | $F_{\text{ab}}$ | $\text{LB}_{\text{ab}}$ | $b_{\cosh} \pm \text{SE}$ | $\text{LB}_{\cosh}$ | $\langle W_3^2 \rangle$ | $\max|\Delta P_{\text{trans}}|$ | $\max|\Delta P_{tx} - \text{id}|$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `3^3 x 2` | `1.0` | `0.6409` | `4.6369` | `0.0097` | `0.3880 ± 0.0136` | `0.0143` | `4.637` | `2.7e-15` | `2.6e-15` |
| `3^3 x 2` | `1.5` | `0.8071` | `8.7589` | `0.0002` | `0.1243 ± 0.0040` | `0.0002` | `0.520` | `1.7e-15` | `2.0e-15` |
| `3^3 x 2` | `2.0` | `0.8613` | `12.4617` | `0.0000` | `0.0763 ± 0.0027` | `0.0000` | `0.168` | `1.7e-15` | `1.8e-15` |
| `3^3 x 2` | `2.5` | `0.8910` | `16.1151` | `0.0000` | `0.0619 ± 0.0021` | `0.0000` | `0.087` | `1.7e-15` | `1.8e-15` |
| `4^4` | `1.0` | `0.6540` | `3.2168` | `0.0401` | `0.5096 ± 0.0329` | `0.0667` | `41.217` | `1.8e-15` | `3.4e-15` |
| `4^4` | `1.5` | `0.8141` | `6.0068` | `0.0025` | `0.1128 ± 0.0054` | `0.0028` | `2.924` | `1.8e-15` | `1.7e-15` |
| `4^4` | `2.0` | `0.8653` | `8.5128` | `0.0002` | `0.0643 ± 0.0036` | `0.0002` | `0.904` | `1.8e-15` | `1.7e-15` |
| `4^4` | `2.5` | `0.8945` | `10.9997` | `0.0000` | `0.0516 ± 0.0024` | `0.0000` | `0.458` | `1.4e-15` | `1.1e-15` |

---

## 4. Audit Conclusions (`V` + `C`)

1. **Correction to X68 Addendum (`V`):** The continuous-twist spreading lower bound $Z_m/Z \ge \exp(-\beta V \langle P \rangle (1 - \cos(\pi/(L_t L_x))))$ is **exact for 4D $U(1)$** (and $U(N)$), **not** for 4D $SU(2)$ via naive link multiplication. In 4D $SU(2)$, non-abelian non-commutativity turns the naive Landau-gauge link shift into an $O(\beta L^3)$ penalty, worse than $\mathbb{Z}_2$'s $O(\beta L^2)$ penalty.
2. **Closure of Global Link-Shift / $S^2$-Averaged Spreading Route (`V` + `N`):** Both the non-abelian transverse obstruction ($O(\beta L^3)$) and the idealized $(t,x)$-only scaling ceiling ($O(\sqrt{\beta})$ bonus vs $O(\beta)$ cost, $O(1)$ in $L$) rule out proving $Z_m/Z \ge 1 - \eta$ ($\eta \lesssim 10^{-2}$) at $\beta \in [1.0, 2.5]$ via global abelian or $S^2$-averaged link-shift Jensen inequalities.
3. **Implication for `(B1_mix)` (`C`):** Any rigorous intermediate-$\beta$ lower bound on $Z_m/Z$ in 4D $SU(2)$ must operate in a **gauge-invariant / dual / RG** framework (e.g., Tomboulis–Yaffe converse, thick center-vortex free-energy bounds, or rigorous computer-assisted block-RG) rather than a single global link-variable change of variables.

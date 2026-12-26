# Batch 23 — Analytic Resolution of Claude's `M155` Gluing Lemma `(GL)` and Exact Obstruction Analysis for Finite-to-Infinite Gauge-Invariant Gluing (2026-12-25)

**Scope:** 4D $SU(2)$ Wilson lattice gauge theory at fixed lattice spacing (specifically auditing `origin/research/claude-board-20261223:claude-board/m155/M155-final.md`, alongside [BATCH14-M155-GLUING-LEMMA-NUMERICAL-TEST-2026-12-25.md](file:///D:/yang-mills-wilson-audit/m153/BATCH14-M155-GLUING-LEMMA-NUMERICAL-TEST-2026-12-25.md) and [M153-BOX-BDY-4D-BETA1-BREAK-PASS-2026-12-25.md](file:///D:/yang-mills-wilson-audit/m153/M153-BOX-BDY-4D-BETA1-BREAK-PASS-2026-12-25.md)).
**Epistemic Labels:** `V` = proved analytically (exact theorem/lemma), `C` = structural/programmatic implication, `N` = numerical verification (machine-precision quadrature and seeded Monte Carlo in [m155_gluing_obstruction_batch23.py](file:///D:/yang-mills-wilson-audit/m153/m155_gluing_obstruction_batch23.py)).
**No overclaims:** This report does **not** prove `(GI-SM)` for all $L$, does **not** prove `(B1)` or the 4D continuum mass gap, and does **not** touch the periodic transfer-trace route.

---

## Executive Verdict: The Exact Dichotomy

Our analytic audit resolves a sharp conceptual split in Claude's `M155` §3:

1. **Claude's Gluing Lemma `(GL)` AND the implication `Global (GI-SM)` $\implies$ `Uniqueness + Exponential Clustering` are PROVED (`V`) — with ZERO raw-link lifting and ZERO multi-box telescoping needed:**
   - Because the Wilson specification is an exact Markov field on links and the core $\Delta \subset \Lambda_1$ lies strictly in the interior, the conditional law $K_{\Lambda_1}(\eta, \cdot) := \mu_{\Lambda_1}^\eta|_{\mathfrak{F}_\Delta}$ is strictly invariant under all shell gauge transformations $G^{V(\partial\Lambda_1)}$ and therefore factors through the shell-orbit space $\mathcal{O}(\partial\Lambda_1) = G^{E(\partial\Lambda_1)} / G^{V(\partial\Lambda_1)}$.
   - By the exact **Dobrushin contraction inequality** for Markov kernels, for any nested boxes $\Lambda_1 \subset \Lambda_2$ and any two outer boundaries $\xi, \xi'$ on $\partial\Lambda_2$:
     $$\left\|\mu_{\Lambda_2}^\xi\big|_{\mathfrak{F}_\Delta} - \mu_{\Lambda_2}^{\xi'}\big|_{\mathfrak{F}_\Delta}\right\|_{\mathrm{TV}} \le \underbrace{\left\|\nu_2^\xi\big|_{\mathfrak{F}_{\partial\Lambda_1}} - \nu_2^{\xi'}\big|_{\mathfrak{F}_{\partial\Lambda_1}}\right\|_{\mathrm{TV}}}_{\alpha_{\mathrm{ann}}(\xi, \xi') \le 1} \cdot \underbrace{\sup_{\eta, \eta'} \left\|\mu_{\Lambda_1}^\eta\big|_{\mathfrak{F}_\Delta} - \mu_{\Lambda_1}^{\eta'}\big|_{\mathfrak{F}_\Delta}\right\|_{\mathrm{TV}}}_{\rho_d(L_1)} \le \rho_d(L_1).$$
   - Stability under averaging over the annulus $\Lambda_2 \setminus \Lambda_1$ is therefore **automatic by convexity of TV**; non-abelian shell holonomies do **not** obstruct `(GL)`.
   - Moreover, **global `(GI-SM)`** ($\rho_d(L) \le C e^{-m d}$ for all $L, d$) **immediately implies** (i) uniqueness of infinite-volume gauge-invariant marginals across all boundary conditions and all Gibbs states, and (ii) exponential clustering
     $$\left|\mathrm{Cov}_\mu(F, G)\right| \le \frac{1}{2}\|F\|_{\mathrm{osc}}\|G\|_{\mathrm{osc}} \, \rho_R(L_1) \le 2 C \|F\|_\infty \|G\|_\infty \, e^{-m R}$$
     for all bounded $F \in \mathfrak{F}_{\Delta_1}$, $G \in \mathfrak{F}_{\Delta_2}$ at $\ell_\infty$-distance $R$, by **single-box conditioning** around $\Delta_1$.

2. **The TRUE Obstruction (`V` + `C`) is the Finite-to-Infinite Bootstrap (`Fixed finite box L_0` $\implies$ `Global (GI-SM) for all L`):**
   - To **prove** `(GI-SM)` for arbitrarily large $L$ starting from a **fixed finite box size $L_0$** (the Martinelli–Olivieri / Dobrushin–Shlosman finite-volume criterion), one must contract the annulus factor $\alpha_{\mathrm{ann}}(\xi, \xi')$ on shells $\partial\Lambda_1$ of diameter $L_1 \gg L_0$ by covering the annulus with overlapping $L_0$-boxes $\Lambda_a, \Lambda_b, \dots$.
   - **Algebraic Obstruction (`V`):** For two overlapping regions $\Lambda_a, \Lambda_b$, the gauge-invariant observable algebra of the union is **strictly larger** than the join of the local gauge-invariant algebras:
     $$\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b} \;\subsetneq\; \mathfrak{F}_{\Lambda_a \cup \Lambda_b},$$
     because of **spanning Wilson loops** crossing $\Lambda_a \cap \Lambda_b$:
     - **(a) Non-abelian local obstruction (even for connected, contractible overlaps):** In $SU(2)$, even when $\Lambda_a \cap \Lambda_b$ is a single edge or a single plaquette, a relative conjugation on $\Lambda_b$ leaves $\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b}$ pointwise invariant while changing spanning Wilson loops in $\mathfrak{F}_{\Lambda_a \cup \Lambda_b}$. We construct both a deterministic counterexample ($\mathrm{TV} = 0$ on $\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b}$, $\mathrm{TV} = 1$ on $\mathfrak{F}_{\Lambda_a \cup \Lambda_b}$) and smooth, strictly positive Wilson-type joint laws $\mu_1, \mu_2$ ($\mathrm{TV} = 0$ on $\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b}$, $\mathrm{TV} = 0.3216$ at $\beta = 1, \kappa = 1$ on $\mathfrak{F}_{\Lambda_a \cup \Lambda_b}$).
     - **(b) Topological / annulus obstruction (disconnected overlaps):** When two overlapping arcs $\Lambda_a, \Lambda_b$ cover a macroscopic shell $\partial\Lambda_1$, a $\mathbb{Z}_2$ center twist leaves $\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b}$ strictly invariant ($\mathrm{TV} = 0$) while flipping the sign of every spanning loop winding around $\partial\Lambda_1$.
   - **Programmatic Consequence (`C`):** Pure gauge-invariant marginal couplings on overlapping $L_0$-boxes cannot control spanning Wilson loops on $\partial\Lambda_1$. Any finite-to-infinite bootstrap from a fixed box $L_0$ must therefore either lift to a compatible gauge-fixed / raw-link coupling on overlaps (re-entering the `M153` small-box obstruction at $\beta = 1$) or use a non-local mechanism (transfer matrix, reflection positivity, or cluster expansion) outside pure local `BOX-BDY` gluing.

---

## 1. Exact Setup & Conventions (`V`)

Let $G = SU(2)$ with normalized Haar measure $dU$, and let $\Omega = G^{E(\mathbb{Z}^4)}$.
For a finite box $\Lambda = \{0, \dots, L\}^4 \subset \mathbb{Z}^4$:
- **Vertices:** $V(\Lambda) = \{0, \dots, L\}^4$, boundary shell vertices $\partial V(\Lambda) = \{x \in V(\Lambda) : \exists \mu,\; x_\mu \in \{0, L\}\}$, interior vertices $V_{\mathrm{int}}(\Lambda) = V(\Lambda) \setminus \partial V(\Lambda) = \{1, \dots, L-1\}^4$.
- **Links:** Free links $B(\Lambda) := \{e = (x, y) \in E(\mathbb{Z}^4) : \{x, y\} \cap V_{\mathrm{int}}(\Lambda) \neq \emptyset\}$; shell links $E(\partial\Lambda) := \{e = (x, y) \in E(\mathbb{Z}^4) : x, y \in \partial V(\Lambda)\}$. Every plaquette $p$ containing at least one link in $B(\Lambda)$ has all four vertices in $V(\Lambda)$ and all its links outside $B(\Lambda)$ in $E(\partial\Lambda)$.
- **Wilson specification:** Given $\xi \in G^{E(\partial\Lambda)}$, the finite-volume Wilson measure on $G^{B(\Lambda)}$ is
  $$d\mu_\Lambda^\xi(U_{B(\Lambda)}) = \frac{1}{Z_\Lambda(\xi)} \exp\!\left(\beta \sum_{p \in \mathcal{P}(B(\Lambda))} \frac{1}{2}\operatorname{tr} U_p(U_{B(\Lambda)}, \xi)\right) \prod_{e \in B(\Lambda)} dU_e.$$
- **Gauge-invariant $\sigma$-algebra:** For any finite link set $E(\Delta)$, $\mathfrak{F}_\Delta$ is the $\sigma$-algebra of measurable functions of $U|_{E(\Delta)}$ invariant under $G^{V(\Delta)}$ (generated by traces of closed Wilson loops in $\Delta$).
- **Total variation convention:** For probability measures $P, Q$ on $(X, \mathcal{X})$,
  $$\|P - Q\|_{\mathrm{TV}} := \sup_{A \in \mathcal{X}} |P(A) - Q(A)| = \frac{1}{2}\sup_{\|f\|_\infty \le 1} |P(f) - Q(f)| \in [0, 1].$$
  For any bounded measurable $f$ with oscillation $\|f\|_{\mathrm{osc}} := \sup f - \inf f \le 2\|f\|_\infty$, setting $c = \frac{1}{2}(\sup f + \inf f)$ gives $|f - c| \le \frac{1}{2}\|f\|_{\mathrm{osc}}$, hence
  $$|P(f) - Q(f)| = |P(f - c) - Q(f - c)| \le \|f\|_{\mathrm{osc}}\, \|P - Q\|_{\mathrm{TV}} \le 2\|f\|_\infty \|P - Q\|_{\mathrm{TV}}.$$
- **Gauge-invariant strong mixing `(GI-SM)` (`M155` §1):** For $\Delta \subset \Lambda$ at $\ell_\infty$-distance $\ge d$ from $\partial V(\Lambda)$,
  $$\rho_d(L) := \sup_{\xi, \xi' \in G^{E(\partial\Lambda)}} \left\|\mu_\Lambda^\xi\big|_{\mathfrak{F}_\Delta} - \mu_\Lambda^{\xi'}\big|_{\mathfrak{F}_\Delta}\right\|_{\mathrm{TV}}.$$
  `(GI-SM)` asserts $\rho_d(L) \le C e^{-m d}$ for all $L, d$ with constants $C, m > 0$ independent of $L$.

---

## 2. Exact Proof of `(GL)`, Infinite-Volume Uniqueness, and Exponential Clustering (`V`)

### Theorem 1 (Shell-Orbit Factorization & Exact Dobrushin Contraction — Proof of `(GL)`, `V`)

Let $\Lambda_1 \subset \Lambda_2$ be finite boxes with core $\Delta \subset \Lambda_1$ at distance $\ge d$ from $\partial V(\Lambda_1)$ (so $V(\Delta) \subset V_{\mathrm{int}}(\Lambda_1)$). Define the Markov kernel $K_{\Lambda_1}(\eta, A) := \mu_{\Lambda_1}^\eta(A)$ for $\eta \in G^{E(\partial\Lambda_1)}$ and $A \in \mathfrak{F}_\Delta$. Then:

1. **(Shell-orbit factorization):** For every shell gauge transformation $g \in G^{V(\partial\Lambda_1)}$ and every $\eta \in G^{E(\partial\Lambda_1)}$,
   $$K_{\Lambda_1}(g \cdot \eta, A) = K_{\Lambda_1}(\eta, A) \qquad \forall A \in \mathfrak{F}_\Delta.$$
   Hence $\eta \mapsto K_{\Lambda_1}(\eta, A)$ is $\mathfrak{F}_{\partial\Lambda_1}$-measurable and descends to a well-defined Markov kernel on the shell-orbit space $\mathcal{O}(\partial\Lambda_1) := G^{E(\partial\Lambda_1)} / G^{V(\partial\Lambda_1)}$.
2. **(Exact Dobrushin contraction / `(GL)`):** For any two outer boundary configurations $\xi, \xi' \in G^{E(\partial\Lambda_2)}$, let $\nu_2^\xi, \nu_2^{\xi'}$ be the marginal laws of $\eta = U|_{E(\partial\Lambda_1)}$ under $\mu_{\Lambda_2}^\xi, \mu_{\Lambda_2}^{\xi'}$. Then
   $$\left\|\mu_{\Lambda_2}^\xi\big|_{\mathfrak{F}_\Delta} - \mu_{\Lambda_2}^{\xi'}\big|_{\mathfrak{F}_\Delta}\right\|_{\mathrm{TV}} \le \underbrace{\left\|\nu_2^\xi\big|_{\mathfrak{F}_{\partial\Lambda_1}} - \nu_2^{\xi'}\big|_{\mathfrak{F}_{\partial\Lambda_1}}\right\|_{\mathrm{TV}}}_{=: \, \alpha_{\mathrm{ann}}(\xi, \xi') \,\le\, 1} \cdot \rho_d(L_1) \;\le\; \rho_d(L_1).$$
   More generally, for ANY probability measure $\nu$ on $G^{E(\partial\Lambda_1)}$ and any fixed $\eta_0 \in G^{E(\partial\Lambda_1)}$,
   $$\left\|\int \mu_{\Lambda_1}^\eta\big|_{\mathfrak{F}_\Delta} \, d\nu(\eta) - \mu_{\Lambda_1}^{\eta_0}\big|_{\mathfrak{F}_\Delta}\right\|_{\mathrm{TV}} \le \rho_d(L_1).$$

**Proof (`V`).**
*(1)* Extend $g \in G^{V(\partial\Lambda_1)}$ to $V(\Lambda_1)$ by setting $g_x = I$ for all $x \in V_{\mathrm{int}}(\Lambda_1)$. The map $T_g : U_e \mapsto g_x U_e g_y^{-1}$ on $G^{B(\Lambda_1)}$ is a Haar-measure-preserving bijection that sends every plaquette $U_p(U, \eta)$ to $g_{x_p} U_p(T_g U, g \cdot \eta) g_{x_p}^{-1}$, leaving $\operatorname{tr} U_p$ and $Z_{\Lambda_1}(\eta)$ strictly invariant. Thus $(T_g)_* \mu_{\Lambda_1}^\eta = \mu_{\Lambda_1}^{g \cdot \eta}$. Since $g_x = I$ on $V(\Delta) \subset V_{\mathrm{int}}(\Lambda_1)$, $T_g$ acts as the identity on $E(\Delta)$ (and even without that, every $A \in \mathfrak{F}_\Delta$ is $G^{V(\Delta)}$-invariant), so $\mu_{\Lambda_1}^{g \cdot \eta}(A) = \mu_{\Lambda_1}^\eta(A)$ for all $A \in \mathfrak{F}_\Delta$.

*(2)* By DLR consistency of the Wilson specification on $B(\Lambda_1) \subset B(\Lambda_2)$ and part (1),
$$\mu_{\Lambda_2}^\xi(A) = \int_{\mathcal{O}(\partial\Lambda_1)} K_{\Lambda_1}([\eta], A) \, d\bar{\nu}_2^\xi([\eta]), \qquad A \in \mathfrak{F}_\Delta,$$
where $\bar{\nu}_2^\xi := \nu_2^\xi|_{\mathfrak{F}_{\partial\Lambda_1}}$ is the pushforward of $\nu_2^\xi$ to $\mathcal{O}(\partial\Lambda_1)$. Let $\sigma := \bar{\nu}_2^\xi - \bar{\nu}_2^{\xi'} = \sigma_+ - \sigma_-$ be its Hahn–Jordan decomposition. Since $\sigma(\mathcal{O}(\partial\Lambda_1)) = 0$, we have $\sigma_+(\mathcal{O}(\partial\Lambda_1)) = \sigma_-(\mathcal{O}(\partial\Lambda_1)) = \|\bar{\nu}_2^\xi - \bar{\nu}_2^{\xi'}\|_{\mathrm{TV}} = \alpha_{\mathrm{ann}}(\xi, \xi') \in [0, 1]$. If $\alpha_{\mathrm{ann}} = 0$, the claim is trivial ($0 \le 0$). Otherwise, $P_\pm := \sigma_\pm / \alpha_{\mathrm{ann}}$ are probability measures on $\mathcal{O}(\partial\Lambda_1)$, and for every $A \in \mathfrak{F}_\Delta$:
$$\left|\mu_{\Lambda_2}^\xi(A) - \mu_{\Lambda_2}^{\xi'}(A)\right| = \alpha_{\mathrm{ann}} \left|\iint \big(K_{\Lambda_1}([\eta], A) - K_{\Lambda_1}([\eta'], A)\big)\, dP_+([\eta])\, dP_-([\eta'])\right| \le \alpha_{\mathrm{ann}} \sup_{\eta, \eta'} \left|K_{\Lambda_1}(\eta, A) - K_{\Lambda_1}(\eta', A)\right| \le \alpha_{\mathrm{ann}} \cdot \rho_d(L_1).$$
Taking the supremum over $A \in \mathfrak{F}_\Delta$ yields the first inequality. Setting $\bar{\nu}_2^{\xi'} = \delta_{[\eta_0]}$ (for which $\alpha_{\mathrm{ann}} \le 1$) gives the second. $\square$

**Remark (`V`):** Theorem 1 completely closes `(GL)` as stated in `M155` §3: the Dobrushin ergodicity coefficient of $K_{\Lambda_1}$ on $\mathfrak{F}_\Delta$ is **exactly** $\rho_d(L_1)$, and averaging over ANY annulus distribution (including non-abelian shell holonomies) can only **decrease** TV by the factor $\alpha_{\mathrm{ann}} \le 1$.

---

### Theorem 2 (Global `(GI-SM)` $\implies$ Uniqueness & Exponential Clustering via Single-Box Conditioning, `V`)

Assume `(GI-SM)` holds uniformly for all boxes $\Lambda$ of side $L$ and all cores $\Delta \subset \Lambda$ at $\ell_\infty$-distance $\ge d$ from $\partial V(\Lambda)$: $\rho_d(L) \le C e^{-m d}$. Then:

1. **(Uniqueness of infinite-volume gauge-invariant marginals):** For every finite region $\Delta \subset \mathbb{Z}^4$, there exists a unique probability measure $\mu_\infty|_{\mathfrak{F}_\Delta}$ such that for every increasing sequence of boxes $\Lambda_n \uparrow \mathbb{Z}^4$ with $d_n := \mathrm{dist}_\infty(V(\Delta), \partial V(\Lambda_n)) \to \infty$ and arbitrary boundary conditions $\xi_n \in G^{E(\partial\Lambda_n)}$,
   $$\left\|\mu_{\Lambda_n}^{\xi_n}\big|_{\mathfrak{F}_\Delta} - \mu_\infty\big|_{\mathfrak{F}_\Delta}\right\|_{\mathrm{TV}} \le \rho_{d_n}(L_n) \le C e^{-m d_n} \to 0.$$
   Moreover, EVERY infinite-volume Gibbs state $\mu \in \mathcal{G}(\beta)$ of the Wilson specification satisfies $\mu|_{\mathfrak{F}_\Delta} = \mu_\infty|_{\mathfrak{F}_\Delta}$.
2. **(Exponential clustering without raw-link lifting):** Let $\Delta_1, \Delta_2 \subset \mathbb{Z}^4$ be finite sets with $R := \mathrm{dist}_\infty(V(\Delta_1), V(\Delta_2)) \ge 2$, and let $\Lambda_1 := \{x \in \mathbb{Z}^4 : \mathrm{dist}_\infty(x, V(\Delta_1)) \le R\}$ (for a cubic $\Delta_1$ of side $a$, $\Lambda_1$ is a box of side $L_1 = a + 2R$). Then for ANY finite-volume Gibbs measure $\mu_{\Lambda_2}^\xi$ ($\Lambda_2 \supset \Lambda_1 \cup \Delta_2$) or infinite-volume Gibbs measure $\mu \in \mathcal{G}(\beta)$, and for ALL bounded $F \in \mathfrak{F}_{\Delta_1}$ and ALL bounded $G \in \mathfrak{F}_{\Delta_2}$ (in fact, any bounded $\mathcal{F}_{B(\Lambda_1)^c}$-measurable $G$):
   $$\left|\mathrm{Cov}_\mu(F, G)\right| \le \frac{1}{2}\|F\|_{\mathrm{osc}}\|G\|_{\mathrm{osc}} \, \rho_R(L_1) \le 2 C \|F\|_\infty \|G\|_\infty \, e^{-m R}.$$

**Proof (`V`).**
*(1)* For $\Lambda_n \subset \Lambda_m$, Theorem 1 gives $\|\mu_{\Lambda_m}^{\xi_m}|_{\mathfrak{F}_\Delta} - \mu_{\Lambda_n}^{\xi_n}|_{\mathfrak{F}_\Delta}\|_{\mathrm{TV}} \le \rho_{d_n}(L_n) \le C e^{-m d_n}$, so the sequence is Cauchy in TV and converges to a limit $\mu_\infty|_{\mathfrak{F}_\Delta}$ independent of $(\Lambda_n, \xi_n)$. For any $\mu \in \mathcal{G}(\beta)$, DLR gives $\mu|_{\mathfrak{F}_\Delta} = \int \mu_{\Lambda_n}^\eta|_{\mathfrak{F}_\Delta}\, d\mu(\eta)$, so Theorem 1 yields $\|\mu|_{\mathfrak{F}_\Delta} - \mu_{\Lambda_n}^{\xi_n}|_{\mathfrak{F}_\Delta}\|_{\mathrm{TV}} \le \rho_{d_n}(L_n) \to 0$.

*(2)* By construction of $\Lambda_1$, $V_{\mathrm{int}}(\Lambda_1) = \{x : \mathrm{dist}_\infty(x, V(\Delta_1)) \le R - 1\}$ is disjoint from $V(\Delta_2)$, so $E(\Delta_2) \subset B(\Lambda_1)^c$ and $G$ is $\mathcal{F}_{B(\Lambda_1)^c}$-measurable, while $\mathrm{dist}_\infty(V(\Delta_1), \partial V(\Lambda_1)) = R$. Setting $c_G := \frac{1}{2}(\sup G + \inf G)$ (so $\|G - c_G\|_\infty = \frac{1}{2}\|G\|_{\mathrm{osc}}$) and applying the tower property + DLR:
$$\mathrm{Cov}_\mu(F, G) = \mathbb{E}_\mu\!\Big[\big(\mathbb{E}_\mu[F \mid \mathcal{F}_{B(\Lambda_1)^c}] - \mathbb{E}_\mu[F]\big)(G - c_G)\Big] = \mathbb{E}_\mu\!\Big[\big(\mathbb{E}_{\Lambda_1}^\eta[F] - \mathbb{E}_\mu[F]\big)(G - c_G)\Big].$$
Since $\mathbb{E}_\mu[F] = \int \mathbb{E}_{\Lambda_1}^{\eta'}[F]\, d\nu(\eta')$, for every shell configuration $\eta$:
$$\left|\mathbb{E}_{\Lambda_1}^\eta[F] - \mathbb{E}_\mu[F]\right| \le \sup_{\eta'} \left|\mathbb{E}_{\Lambda_1}^\eta[F] - \mathbb{E}_{\Lambda_1}^{\eta'}[F]\right| \le \|F\|_{\mathrm{osc}}\, \rho_R(L_1).$$
Multiplying by $\|G - c_G\|_\infty = \frac{1}{2}\|G\|_{\mathrm{osc}}$ yields $|\mathrm{Cov}_\mu(F, G)| \le \frac{1}{2}\|F\|_{\mathrm{osc}}\|G\|_{\mathrm{osc}}\, \rho_R(L_1) \le 2\|F\|_\infty \|G\|_\infty \, \rho_R(L_1) \le 2C\|F\|_\infty \|G\|_\infty e^{-m R}$. $\square$

---

## 3. Exact Identification & Proof of the True Obstruction (`V` + `C`)

Since Theorem 2 shows that **global** `(GI-SM)` (for all $L$) already gives uniqueness and exponential clustering with no lifting, the genuine mathematical barrier in the `BOX-BDY` / `M155` program is the **finite-to-infinite bootstrap**: proving $\rho_d(L) \le C e^{-m d}$ for **all $L$** from a condition verified on a **fixed finite box size $L_0$**.

Look at the exact Dobrushin factor $\alpha_{\mathrm{ann}}(\xi, \xi') = \|\nu_2^\xi|_{\mathfrak{F}_{\partial\Lambda_1}} - \nu_2^{\xi'}|_{\mathfrak{F}_{\partial\Lambda_1}}\|_{\mathrm{TV}}$ in Theorem 1. To contract $\alpha_{\mathrm{ann}}$ across an annulus $\Lambda_2 \setminus \Lambda_1$ of macroscopic diameter $L_1 \gg L_0$ using only $L_0$-box estimates, one must glue local couplings on overlapping $L_0$-boxes $\Lambda_a, \Lambda_b, \dots$ covering the annulus. In classical spin systems, $\mathfrak{F}_{\Lambda_a \cup \Lambda_b} = \mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b}$ identically. In $SU(2)$ lattice gauge theory, this fails for **two distinct exact reasons**:

### Theorem 3 (Non-Abelian Local Spanning-Loop Obstruction on Connected, Contractible Overlaps, `V`)

Let $\Lambda_a, \Lambda_b$ be two overlapping finite regions whose overlap $\Lambda_a \cap \Lambda_b$ is **connected and contractible** — specifically, either (i) two adjacent plaquettes $\Lambda_a = \{p_a\}, \Lambda_b = \{p_b\}$ sharing a single edge $e_0$, or (ii) two $2 \times 1$ boxes $\Lambda_a = \{p_a, p_0\}, \Lambda_b = \{p_0, p_b\}$ sharing a single plaquette $p_0$. Then $\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b} \subsetneq \mathfrak{F}_{\Lambda_a \cup \Lambda_b}$ strictly. Specifically:

1. **(Deterministic point-mass gap, TV = 0 vs TV = 1):** On the single-plaquette overlap (ii), fix all links in $\Lambda_a \cap \Lambda_b = \{p_0\}$ to $I$, set the left-most link in $\Lambda_a \setminus \Lambda_b$ to $A = i\sigma_1$, and set the right-most link in $\Lambda_b \setminus \Lambda_a$ to $B_+ = i\sigma_1$ (Config 1) vs $B_- = -i\sigma_1 = h B_+ h^{-1}$ with $h = i\sigma_3$ (Config 2), all other links $I$. Then Config 1 and Config 2 are identical on $\Lambda_a$ and gauge-equivalent on $\Lambda_b$ (via constant gauge $g \equiv h$ on $V(\Lambda_b)$, which fixes all overlap links $I$), so every observable in $\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b}$ takes identical values ($\mathrm{TV} = 0$), whereas the spanning $3 \times 1$ loop satisfies $\frac{1}{2}\operatorname{tr}(A P_0 B_+) = -1 \neq +1 = \frac{1}{2}\operatorname{tr}(A P_0 B_-)$ ($\mathrm{TV} = 1$).
2. **(Smooth, strictly positive Wilson-type laws):** On the single-edge overlap (i) in tree gauge $U_{e_0} = I$, let $U_a = \cos\theta_a I + i\sin\theta_a (\hat{n}_a \cdot \vec\sigma)$ and $U_b = \cos\theta_b I + i\sin\theta_b (\hat{n}_b \cdot \vec\sigma)$ with $u := \hat{n}_a \cdot \hat{n}_b \in [-1, 1]$ uniform under Haar. Define for $\beta \ge 0, \kappa > 0$:
   $$d\mu_1(U_a, U_b) = \frac{1}{Z} \exp\!\Big(\beta \tfrac{1}{2}\operatorname{tr} U_a + \beta \tfrac{1}{2}\operatorname{tr} U_b + \kappa \tfrac{1}{2}\operatorname{tr}(U_a U_b)\Big)\, dU_a\, dU_b,$$
   and let $\mu_2$ be the pushforward of $\mu_1$ under the relative $SU(2)$-conjugation $U_b \mapsto U_b^{-1}$ (which leaves $U_{e_0} = I$ and $\frac{1}{2}\operatorname{tr} U_b$ invariant, flipping $u \mapsto -u$). Then:
   - $\mu_1|_{\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b}} = \mu_2|_{\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b}}$ **identically** ($\mathrm{TV} = 0$), because $\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b} = \sigma(\theta_a, \theta_b)$ and $\int_{-1}^1 e^{-\kappa \sin\theta_a \sin\theta_b u}\, du = \int_{-1}^1 e^{+\kappa \sin\theta_a \sin\theta_b u}\, du$.
   - Yet on the spanning $2 \times 1$ loop $W_{2\times 1} = \frac{1}{2}\operatorname{tr}(U_a U_b) = \cos\theta_a\cos\theta_b - \sin\theta_a\sin\theta_b u \in \mathfrak{F}_{\Lambda_a \cup \Lambda_b}$,
     $$\mathbb{E}_{\mu_1}[W_{2\times 1}] - \mathbb{E}_{\mu_2}[W_{2\times 1}] = 2\,\mathbb{E}_{\mu_1}[-\sin\theta_a \sin\theta_b \, u] > 0 \quad \forall \kappa > 0,$$
     and $\|\mu_1|_{\mathfrak{F}_{\Lambda_a \cup \Lambda_b}} - \mu_2|_{\mathfrak{F}_{\Lambda_a \cup \Lambda_b}}\|_{\mathrm{TV}} > 0$. $\square$

### Theorem 4 (Topological Annulus Obstruction on Disconnected Overlaps, `V`)

Let a periodic ring of $L$ plaquettes (representing a 1-cycle on a macroscopic shell $\partial\Lambda_1$) be covered by two overlapping arcs $\Lambda_a, \Lambda_b$ whose overlap $\Lambda_a \cap \Lambda_b$ has two disconnected components. Let $\mu_+$ be the untwisted Wilson law and $\mu_-$ be the $\mathbb{Z}_2$ center-twisted law (multiplying a single link on a cut across the ring by $-I \in Z(SU(2))$). Then:
- Every plaquette and every closed loop inside $\Lambda_a$ or inside $\Lambda_b$ is strictly invariant under the cut twist, so $\mu_+|_{\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b}} = \mu_-|_{\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b}}$ ($\mathrm{TV} = 0$).
- Yet the spanning winding loop $W_{\mathrm{ring}} \in \mathfrak{F}_{\Lambda_a \cup \Lambda_b}$ flips sign:
  $$\mathbb{E}_{\mu_+}[W_{\mathrm{ring}}] = +\left(\frac{I_2(\beta)}{I_1(\beta)}\right)^L \;>\; 0 \;>\; -\left(\frac{I_2(\beta)}{I_1(\beta)}\right)^L = \mathbb{E}_{\mu_-}[W_{\mathrm{ring}}],$$
  so $\|\mu_+|_{\mathfrak{F}_{\Lambda_a \cup \Lambda_b}} - \mu_-|_{\mathfrak{F}_{\Lambda_a \cup \Lambda_b}}\|_{\mathrm{TV}} > 0$. $\square$

### Structural Consequence for `BOX-BDY` (`C`)

Theorems 3–4 pinpoint why `M155` cannot bypass the `M153` raw-link obstruction when trying to **prove** `(GI-SM)` for all $L$ from a fixed finite box $L_0$:
- Knowing that two measures are coupled with small TV on $\mathfrak{F}_{\Lambda_a}$ and on $\mathfrak{F}_{\Lambda_b}$ (even jointly on $\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b}$) provides **zero bound** on the TV of spanning Wilson loops in $\mathfrak{F}_{\Lambda_a \cup \Lambda_b}$ (which can still have $\mathrm{TV} = 1$).
- To control spanning loops across overlapping $L_0$-boxes, a coupling must align the **relative gauge frames** on $\Lambda_a \cap \Lambda_b$ (lifting to raw links / compatible gauge-fixing), which returns directly to the `M153` small-box obstruction ($q_{\mathrm{chord}} \ge 1.74$–$7.22$ at $\beta = 1$).
- Note also how this explains [BATCH14-M155-GLUING-LEMMA-NUMERICAL-TEST-2026-12-25.md](file:///D:/yang-mills-wilson-audit/m153/BATCH14-M155-GLUING-LEMMA-NUMERICAL-TEST-2026-12-25.md): Batch 14's finding that embedding $6^4 \subset 8^4$ with a live Wilson annulus or random Haar shells produces no excess core variance above noise is **completely expected** by Theorem 1 (since $\alpha_{\mathrm{ann}} \le 1$ guarantees annulus averaging never amplifies $\rho_d(L_1)$).

---

## 4. Numerical Verification (`N`)

All results below were generated by running `py D:\yang-mills-wilson-audit\m153\m155_gluing_obstruction_batch23.py`.

### 4.1 Experiment 1 — Exact Dobrushin Contraction & Single-Box Clustering on a Non-Abelian $SU(2)$ Nested-Shell Model (`N`)

Using 160-node Gauss–Legendre quadrature and exact $SU(2)$ character expansion ($d_{\max} = 30$, row-sum error $3.33 \times 10^{-15}$, character error $2.89 \times 10^{-13}$) at $\beta = 1.0$:
- Inner-box `(GI-SM)` constant: $\rho_1 = 0.4012842705$.
- Nested 2-step TV: $\rho_2 = 0.0979224237 \le \rho_1^2 = 0.1610290658$ (ratio $\rho_2 / \rho_1^2 = 0.608104$).
- Max violation of $\mathrm{TV}_2(\xi, \xi') \le \alpha_{\mathrm{ann}}(\xi, \xi') \cdot \rho_1$ across all $160^2 = 25{,}600$ pairs: **`0.000e+00`** (exact).

Single-box clustering check for $F = \frac{1}{2}\operatorname{tr}(U_0)$, $G = \frac{1}{2}\operatorname{tr}(U_R)$ ($\|F\|_{\mathrm{osc}} = \|G\|_{\mathrm{osc}} = 2$):

| Distance $R$ | $|\mathrm{Cov}(F, G)|$ (exact) | $\rho_R$ (exact) | $\frac{1}{2}\|F\|_{\mathrm{osc}}\|G\|_{\mathrm{osc}}\,\rho_R$ | Ratio $|\mathrm{Cov}| / \text{bound}$ |
|---:|---:|---:|---:|---:|
| 1 | `6.004843e-02` | `0.4012842705` | `8.025685e-01` | `0.074820` |
| 2 | `1.442326e-02` | `0.0979224237` | `1.958448e-01` | `0.073646` |
| 3 | `3.464376e-03` | `0.0235278527` | `4.705571e-02` | `0.073623` |
| 4 | `8.321213e-04` | `0.0056512789` | `1.130256e-02` | `0.073622` |
| 5 | `1.998703e-04` | `0.0013574019` | `2.714804e-03` | `0.073622` |

### 4.2 Experiment 2 — Non-Abelian Spanning-Loop Obstruction on Connected, Contractible Overlaps (`N`)

- **Part 2A (Deterministic, single-plaquette overlap $p_0$):** All local traces $\frac{1}{2}\operatorname{tr}(A) = 0$, $\frac{1}{2}\operatorname{tr}(P_0) = +1$, $\frac{1}{2}\operatorname{tr}(B) = 0$, $\frac{1}{2}\operatorname{tr}(A P_0) = 0$, $\frac{1}{2}\operatorname{tr}(P_0 B) = 0$ match identically ($\mathrm{TV}(\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b}) = 0$), while the spanning loop $\frac{1}{2}\operatorname{tr}(A P_0 B)$ equals **`-1.0000`** vs **`+1.0000`** ($\mathrm{TV}(\mathfrak{F}_{\Lambda_a \cup \Lambda_b}) = 1$).
- **Part 2B (Smooth strictly positive Wilson-type laws $\mu_1, \mu_2$, single-edge overlap, $\beta = 1.0$, exact $48^3$ 3D Gauss–Legendre quadrature):**

| $\kappa$ | $\mathrm{TV}(\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b})$ | $\mathbb{E}_{\mu_1}[W_{2\times 1}]$ | $\mathbb{E}_{\mu_2}[W_{2\times 1}]$ | $|\mathbb{E}_1 - \mathbb{E}_2|$ | $\mathrm{TV}(\mathfrak{F}_{\Lambda_a \cup \Lambda_b})$ |
|---:|---:|---:|---:|---:|---:|
| `0.00` | `0.000e+00` | `+0.057693` | `+0.057693` | `0.000000` | `0.000000` |
| `0.25` | `1.753e-16` | `+0.119052` | `+0.033396` | `0.085655` | `0.085205` |
| `0.50` | `1.607e-16` | `+0.178639` | `+0.009897` | `0.168742` | `0.168048` |
| `1.00` | `7.303e-17` | `+0.289623` | `-0.033609` | `0.323232` | `0.321643` |
| `2.00` | `9.909e-17` | `+0.468574` | `-0.102951` | `0.571524` | `0.562006` |

### 4.3 Experiment 3 — Topological Annulus Obstruction on Disconnected Overlaps (`N`)

Exact character expansion + seeded Monte Carlo ($M = 200{,}000$ samples) for a periodic $L$-plaquette ring under untwisted ($\mu_+$) vs $\mathbb{Z}_2$-twisted ($\mu_-$) boundary conditions:

| $L$ | $\beta$ | $\mathrm{TV}(\mathfrak{F}_{\Lambda_a} \vee \mathfrak{F}_{\Lambda_b})$ | $\mathbb{E}_{\mu_+}[W_{\mathrm{ring}}]$ (exact) | MC $\widehat{\mathbb{E}}_{\mu_+}[W_{\mathrm{ring}}] \pm \mathrm{SE}$ | $\mathrm{TV}(\mathfrak{F}_{\Lambda_a \cup \Lambda_b})$ (exact) |
|---:|---:|---:|---:|---:|---:|
| 4 | `1.0` | `0.0000000000` | `+0.00332849` | `+0.000567 ± 0.001120` | `0.00565104` |
| 4 | `2.0` | `0.0000000000` | `+0.03519352` | `+0.034574 ± 0.001116` | `0.05974950` |
| 6 | `1.0` | `0.0000000000` | `+0.00019203` | `+0.000864 ± 0.001117` | `0.00032603` |
| 6 | `2.0` | `0.0000000000` | `+0.00660228` | `+0.006135 ± 0.001117` | `0.01120923` |

*(In every row, $\mathbb{E}_{\mu_-}[W_{\mathrm{ring}}] = -\mathbb{E}_{\mu_+}[W_{\mathrm{ring}}]$.)*

# Batch 13 — Full Written Proof & Separate Adversarial Break Pass: Chordal Residual Cap & Vertex-Norm Dual (2026-12-25)

## Epistemic Status Summary

- **Status: SELF-CHECKED (NOT independently verified; Claude's `X71` review is not posted).**
- **Major Bug Caught & Fixed by the Adversarial Break Pass:**
  - The earlier **bridge-vanishing claim** in Batch 9A §2 Part 1 ("if $R$ contains any bridge with $k_e \ge 1$, then $\mathcal{H}_R = \{0\}$") is **FALSE for even-spin bridges ($k_e \in \{2, 4, 6, \dots\}$)**!
  - **Concrete counterexample** (`batch13_adversarial_break_test.py`, Case 3a): two spin-$1$ ($k = 2$) self-loops (or two spin-$1/2$ plaquettes) joined by an adjoint ($k = 2$) bridge $e_0 = (0, 1)$. The gauge-invariant spin network $g(U) = \mathrm{Tr}(\widetilde{U}_{P_1} U_{e_0} \widetilde{U}_{P_2} U_{e_0}^{-1})$ is **non-zero** ($\sup_{\|\psi\|_2=1} |\mathbb{E}[g_\psi \mid U_{E \setminus I}]| = 0.319900 > 0$).
  - **Odd-spin bridges** ($k_e \in \{1, 3, 5, \dots\}$) *do* vanish, and are already killed by **vertex parity** ($\sum_{x \in V(R_1)} \sum_{e \ni x} k_e \equiv k_{e_0} \pmod 2$).
  - **Crucial good news:** Theorem 1 Part 2 (the **Spanning-Forest Chordal + Coplaquette-Free Cap** $\prod_{c \in C} d_c \prod_{e \in I} r_{k_e}(4)$) **STILL HOLDS 100%** on even-spin bridge graphs (`0.319900 <= 1.052385`) and across all 10 adversarial families (`2,000` exact-entangled-supremum trials, **0 violations**).
  - **Fix applied:** Removed the unsound bridge-elimination shortcut from `dot_d12_batch10_all2659.py` (keeping only sound vertex admissibility) and re-computed Batch 10's exact intra-orbit mixed12 total (see §4 below).
  - **Second subtlety flagged:** In Batch 9A's top-20 table, `quad_dual` bounded the uncentered $\|\mathbb{E}[f_A f_B]\|_{\mathrm{HS}}$, omitting the neutral-sector mean-subtraction term $+\|\mathbb{E}[f_A]\|_2 \|\mathbb{E}[f_B]\|_2$ (Batch 10 already included `+ mu2_pair`).
- **Higher-spin tail ($k_e > 8$):** $r_k(4) = I_{k+1}(4)/I_1(4)$ is strictly decreasing in $k \ge 1$; exact directed values for $k = 1..16$ are proved in `DOT-D12-HIGHER-SPIN-CAPS-2026-12-25.md`, and any $k > 16$ is soundly upper-bounded by $r_{16}(4)$.

---

## Part I — Complete Step-by-Step Proof of Theorem 1 (Spanning-Forest Chordal + Coplaquette-Free Residual Cap)

### Setup and Notation
Let $R = (V, E)$ be a finite directed multigraph (self-loops and parallel edges permitted) embedded in the $3^3$ lattice torus (or any finite lattice with at most $m$ plaquettes per link; $m = 4$ on the 3D slice). Each edge $e = (u_e \to v_e) \in E$ carries a non-zero doubled-spin label $k_e \in \mathbb{Z}_{\ge 1}$ (representation $V_{k_e/2}$ of $SU(2)$ of dimension $d_e = k_e + 1$).

For each vertex $v \in V$, let $E_{\mathrm{out}}(v)$ and $E_{\mathrm{in}}(v)$ be the outgoing and incoming incident edges (a self-loop at $v$ contributes one leg to each). Define the local invariant intertwiner space:
$$\mathcal{H}_{R,v} := \mathrm{Inv}_{SU(2)}\!\left( \bigotimes_{e \in E_{\mathrm{out}}(v)} V_{k_e/2} \otimes \bigotimes_{e \in E_{\mathrm{in}}(v)} V_{k_e/2}^* \right)$$
equipped with the induced Hilbert–Schmidt (Frobenius) inner product from $\bigotimes_{e \ni v} V_{k_e/2}^{(*)}$. Let $\{I_{v,a}\}_{a=1}^{\dim \mathcal{H}_{R,v}}$ be an orthonormal basis of $\mathcal{H}_{R,v}$.

The normalized $L^2(SU(2)^E, dU_{\mathrm{Haar}})$ spin-network subspace on $R$ is
$$\mathcal{H}_R := \bigotimes_{v \in V} \mathcal{H}_{R,v},$$
where a tensor $\psi = \sum_{\vec{a}} c_{\vec{a}} \bigotimes_{v \in V} I_{v, a_v} \in \mathcal{H}_R$ defines the gauge-invariant function
$$g_\psi(U) := \left\langle \psi,\, \bigotimes_{e \in E} \sqrt{d_e}\, D^{(k_e/2)}(U_e) \right\rangle.$$
By Peter–Weyl orthogonality ($\int_{SU(2)} \sqrt{d_k} D^{(k/2)}_{ij}(U) \overline{\sqrt{d_{k'}} D^{(k'/2)}_{i'j'}(U)}\, dU = \delta_{k,k'}\delta_{i,i'}\delta_{j,j'}$), the map $\psi \mapsto g_\psi$ is an **exact isometry**: $\|g_\psi\|_{L^2(\mathrm{Haar})} = \|\psi\|_2 = \left(\sum_{\vec{a}} |c_{\vec{a}}|^2\right)^{1/2}$.

---

### Lemma 1.1 (Vertex Admissibility — Exact Vanishing)
If there exists a vertex $v \in V$ whose incident spins $\{k_e : e \ni v\}$ fail any of:
1. **Parity:** $\sum_{e \ni v} k_e \equiv 0 \pmod 2$,
2. **Degree:** $\deg(v) \ne 1$ (equivalently, no dangling single non-zero leg),
3. **Polygon inequality:** $2 \max_{e \ni v} k_e \le \sum_{e \ni v} k_e$,

then $\mathcal{H}_{R,v} = \{0\}$, hence $\mathcal{H}_R = \{0\}$ and $\|\mu_R\|_2 = 0$.

**Proof.** Under the center $-\mathbb{I} \in SU(2)$, $\bigotimes_{e \ni v} V_{k_e/2}^{(*)}$ acts as $(-1)^{\sum_{e \ni v} k_e}$; if the sum is odd, no non-zero invariant vector exists. By iterated Clebsch–Gordan decomposition of $\bigotimes_{e \ni v} V_{k_e/2}$ (and $V_j^* \cong V_j$ via the unitary $\epsilon$-intertwiner), the trivial representation $V_0$ occurs if and only if the spins $\{k_e\}$ can form a closed polygon (which fails whenever $2 \max k_e > \sum k_e$, including $\deg(v) = 1$ where $2 k_e > k_e$). $\blacksquare$

*(Remark: As proved by Counterexample 3a in §3, an even-spin bridge $k_e \in \{2, 4, \dots\}$ does NOT imply $\mathcal{H}_R = \{0\}$. An odd-spin bridge automatically violates vertex parity on at least one vertex of either side, so it is already covered by Lemma 1.1.)*

---

### Lemma 1.2 (Quaternion Staple Reduction & Single-Link Conditional Contraction for $SU(2)$)
Let $\mu_{\mathrm{Wilson}}$ be the $SU(2)$ Wilson measure at coupling $\beta > 0$ on a lattice where each link $e$ belongs to at most $m$ plaquettes ($m = 4$ on the 3D $3^3$ slice). Let $I \subset E$ be a **coplaquette-free** edge subset (no two edges in $I$ lie on a common plaquette). Then:
1. Conditioned on $U_{E \setminus I}$, the link variables $\{U_e : e \in I\}$ are mutually independent.
2. For each $e \in I$, the conditional expectation matrix $A_e := \mathbb{E}_{\mu_{\mathrm{Wilson}}}[D^{(k_e/2)}(U_e) \mid U_{E \setminus I}] \in M_{d_e}(\mathbb{C})$ satisfies
   $$\|A_e\|_{\mathrm{op}} \le r_{k_e}(m) := \frac{I_{k_e+1}(m\beta)}{I_1(m\beta)}.$$
3. For each $e \in E \setminus I$, $A_e := D^{(k_e/2)}(U_e)$ is unitary, so $\|A_e\|_{\mathrm{op}} = 1$.

**Proof.**
1. Because no plaquette contains two distinct links of $I$, the Wilson action splits as $S(U) = S_{\mathrm{rest}}(U_{E \setminus I}) + \sum_{e \in I} \frac{\beta}{2} \mathrm{Re}\,\mathrm{Tr}(U_e S_e^\dagger)$, where the staple sum $S_e = \sum_{p \ni e} U_{\mathrm{staple}(p)}$ depends only on $U_{E \setminus I}$. Thus the conditional measure factorizes across $e \in I$.
2. Every element of $SU(2)$ is a unit quaternion $q = a_0 \mathbb{I} + i(a_1\sigma_1 + a_2\sigma_2 + a_3\sigma_3)$ ($a \in \mathbb{R}^4$, $\|a\|_2 = 1$). Because the real span $\mathbb{H} = \mathbb{R}_{\ge 0} \cdot SU(2)$ is closed under addition, the sum of $m$ staples $S_e = \sum_{p=1}^m U_{\mathrm{staple}(p)}$ has the exact polar form $S_e = \alpha_e V_e$ with $V_e \in SU(2)$ and $\alpha_e = \sqrt{\det S_e} \in [0, m]$ (triangle inequality in $\mathbb{R}^4$).
   Substituting $U_e = W V_e$ and using right-invariance of Haar measure on $SU(2)$:
   $$A_e = \left(\frac{\int_{SU(2)} D^{(k_e/2)}(W)\, e^{\frac{\beta \alpha_e}{2} \mathrm{Tr}(W)}\, dW}{\int_{SU(2)} e^{\frac{\beta \alpha_e}{2} \mathrm{Tr}(W)}\, dW}\right) D^{(k_e/2)}(V_e) =: M(\beta \alpha_e) \, D^{(k_e/2)}(V_e).$$
   Since $\mathrm{Tr}(W) = \chi_{1/2}(W)$ is a class function, $M(\beta \alpha_e)$ commutes with $D^{(k_e/2)}(g)$ for all $g \in SU(2)$. By **Schur's Lemma**, $M(\beta \alpha_e) = c_{k_e}(\beta \alpha_e)\, \mathbb{I}_{d_e}$ is a scalar matrix, where taking the normalized trace and using the Weyl integration formula ($dW = \frac{2}{\pi} \sin^2\theta\, d\theta$, $\chi_{k/2}(W) = \frac{\sin((k+1)\theta)}{\sin\theta}$, $\frac{1}{2}\mathrm{Tr}(W) = \cos\theta$) yields:
   $$c_k(x) = \frac{\int_0^\pi \frac{\sin((k+1)\theta)}{k+1} \sin\theta\, e^{x \cos\theta}\, d\theta}{\int_0^\pi \sin^2\theta\, e^{x \cos\theta}\, d\theta} = \frac{I_{k+1}(x)}{I_1(x)} \ge 0.$$
   (At $\beta = 1$, $m = 4$, $x = m\beta = 4$, matching $r_1(4) = I_2(4)/I_1(4) = 0.658047267359\dots$.)
   Since $I_{k+1}(x)/I_1(x)$ is strictly increasing in $x \ge 0$ (by the recurrence $(I_{k+1}/I_1)' = (I_k - \frac{k+1}{x} I_{k+1})/I_1 - (I_{k+1}/I_1)(I_2/I_1) > 0$, or positivity of variance/covariance under $e^{x\cos\theta}$ via GKS/Bessel Turán inequalities) and $0 \le \beta \alpha_e \le m\beta$, we obtain $\|A_e\|_{\mathrm{op}} = c_{k_e}(\beta \alpha_e) \le c_{k_e}(m\beta) = r_{k_e}(m)$.
   *(Higher-spin tail: for fixed $x > 0$, $I_{k+1}(x)/I_1(x)$ is strictly decreasing in $k \ge 1$ because $I_{k+1}(x) = \sum_{n=0}^\infty \frac{(x/2)^{k+1+2n}}{n!(n+k+1)!}$, so every $k > 16$ obeys $r_k(4) < r_{16}(4)$.)* $\blacksquare$

---

### Lemma 1.3 (Multi-Dimensional Schur Depolarizing Isometry at a Forest Leaf)
Let $v \in V$ be a vertex with orthonormal basis $\{I_{v,a}\}_{a=1}^{D_v}$ of $\mathcal{H}_{R,v}$, and let $e_0$ be a single distinguished incident edge at $v$ (not a self-loop) with spin $k_{e_0}$ and dimension $d_{e_0} = k_{e_0} + 1$. View each $I_{v,a}$ as a linear map $I_{v,a} : V_{k_{e_0}/2}^{(*)} \to W_v$, where $W_v := \bigotimes_{e \ni v,\, e \ne e_0} V_{k_e/2}^{(*)}$, and define $L_{v,a} := \sqrt{d_{e_0}}\, I_{v,a}$. Then:
1. $L_{v,a}^\dagger L_{v,a'} = \delta_{a,a'}\, \mathbb{I}_{d_{e_0}}$ for all $1 \le a, a' \le D_v$.
2. For any family of matrices/tensors $\{X_a\}_{a=1}^{D_v}$ with matching $V_{k_{e_0}/2}^{(*)}$ leg and any matrix $A_{e_0} \in M_{d_{e_0}}(\mathbb{C})$:
   $$\left\| \sum_{a=1}^{D_v} L_{v,a} A_{e_0} X_a \right\|_F^2 = \sum_{a=1}^{D_v} \|A_{e_0} X_a\|_F^2 \le \|A_{e_0}\|_{\mathrm{op}}^2 \sum_{a=1}^{D_v} \|X_a\|_F^2.$$

**Proof.**
1. Because $I_{v,a}$ and $I_{v,a'}$ are $SU(2)$-equivariant maps $V_{k_{e_0}/2}^{(*)} \to W_v$, the composite $I_{v,a}^\dagger I_{v,a'} \in \mathrm{End}_{SU(2)}(V_{k_{e_0}/2}^{(*)})$. Since $V_{k_{e_0}/2}^{(*)}$ is irreducible, **Schur's Lemma** forces $I_{v,a}^\dagger I_{v,a'} = \lambda_{a,a'}\, \mathbb{I}_{d_{e_0}}$ for a scalar $\lambda_{a,a'} \in \mathbb{C}$. Taking the trace gives
   $$d_{e_0}\, \lambda_{a,a'} = \mathrm{Tr}(I_{v,a}^\dagger I_{v,a'}) = \langle I_{v,a}, I_{v,a'} \rangle_F = \delta_{a,a'},$$
   so $\lambda_{a,a'} = \delta_{a,a'} / d_{e_0}$, and multiplying by $d_{e_0}$ gives $L_{v,a}^\dagger L_{v,a'} = \delta_{a,a'}\, \mathbb{I}_{d_{e_0}}$.
2. Expanding the squared Frobenius norm:
   $$\left\|\sum_a L_{v,a} A_{e_0} X_a\right\|_F^2 = \sum_{a,a'} \mathrm{Tr}\!\left(X_a^\dagger A_{e_0}^\dagger (L_{v,a}^\dagger L_{v,a'}) A_{e_0} X_{a'}\right) = \sum_a \mathrm{Tr}\!\left(X_a^\dagger A_{e_0}^\dagger A_{e_0} X_a\right) = \sum_a \|A_{e_0} X_a\|_F^2 \le \|A_{e_0}\|_{\mathrm{op}}^2 \sum_a \|X_a\|_F^2. \quad \blacksquare$$

---

### Theorem 1 (Spanning-Forest Chordal + Coplaquette-Free Residual Cap)
For **any** finite multigraph $R = (V, E)$ with spins $k_e \ge 1$ ($d_e = k_e + 1$), **any** spanning forest $F \subset E$ with chords $C = E \setminus F$ ($|C| = |E| - |V| + c(R)$), and **any** coplaquette-free subset $I \subset E$ (chosen **independently** of $F$):
$$\|\mu_R\|_2 := \sup_{\substack{\psi \in \mathcal{H}_R \\ \|\psi\|_2 = 1}} \left|\mathbb{E}_{\mu_{\mathrm{Wilson}}}[g_\psi]\right| \le \left(\prod_{c \in C} d_c\right) \left(\prod_{e \in I} r_{k_e}(m)\right).$$

**Proof.**
Fix any unit-norm $\psi \in \mathcal{H}_R$ ($\|\psi\|_2 = 1$) and condition on $U_{E \setminus I}$. By Lemma 1.2,
$$\mathbb{E}_{\mu_{\mathrm{Wilson}}}[g_\psi \mid U_{E \setminus I}] = \left\langle \psi,\, \bigotimes_{e \in E} \sqrt{d_e}\, A_e \right\rangle,$$
where $\|A_e\|_{\mathrm{op}} \le r_{k_e}(m)$ for $e \in I$ and $\|A_e\|_{\mathrm{op}} = 1$ for $e \in E \setminus I$.

Choose one root vertex $r_\alpha$ in each connected component $R_\alpha$ of $R$ ($\alpha = 1, \dots, c(R)$), and orient the edges of $F$ toward their roots. Order the non-root vertices $v_1, v_2, \dots, v_{|F|}$ in bottom-up leaf-peeling order (so each $v_t$ has a unique parent edge $e_t \in F$, which is never a self-loop because $F$ is acyclic).
1. **Forest contraction:** Contract $\psi$ with $\bigotimes_{t=1}^{|F|} \sqrt{d_{e_t}}\, A_{e_t}$ one leaf at a time for $t = 1, \dots, |F|$. At step $t$, absorbing $\sqrt{d_{e_t}}$ into $I_{v_t, a}$ produces $L_{v_t, a} = \sqrt{d_{e_t}}\, I_{v_t, a}$; by Lemma 1.3 (acting on $v_t$'s leg while carrying all remaining vertices—including other connected components and all chord legs—as spectator indices in $X_a$), the Frobenius norm of the partially contracted tensor is multiplied by at most $\|A_{e_t}\|_{\mathrm{op}}$.
2. **Root orthonormality:** After all $|F|$ forest edges are contracted, only the root vertices $\{r_1, \dots, r_{c(R)}\}$ remain uncontracted (with all remaining open indices being the two endpoints of each chord $c \in C$). Because $\left\{\bigotimes_{\alpha=1}^{c(R)} I_{r_\alpha, a_\alpha}\right\}$ is an orthonormal set in $\bigotimes_\alpha \mathcal{H}_{R, r_\alpha}$, the resulting chord-leg tensor $T_F(A_F) \in \bigotimes_{c \in C} (V_{k_c/2} \otimes V_{k_c/2}^*)$ satisfies
   $$\|T_F(A_F)\|_F \le \left(\prod_{e \in F} \|A_e\|_{\mathrm{op}}\right) \|\psi\|_2 = \prod_{e \in F} \|A_e\|_{\mathrm{op}}.$$
3. **Chordal Cauchy–Schwarz:** Pairing $T_F(A_F)$ against $\bigotimes_{c \in C} (\sqrt{d_c}\, A_c)$ and using $\|A_c\|_F \le \sqrt{d_c}\, \|A_c\|_{\mathrm{op}}$ (hence $\|\sqrt{d_c}\, A_c\|_F \le d_c\, \|A_c\|_{\mathrm{op}}$):
   $$\left|\mathbb{E}[g_\psi \mid U_{E \setminus I}]\right| = \left|\left\langle T_F(A_F),\, \bigotimes_{c \in C} (\sqrt{d_c}\, A_c) \right\rangle_F\right| \le \|T_F(A_F)\|_F \prod_{c \in C} \|\sqrt{d_c}\, A_c\|_F \le \left(\prod_{c \in C} d_c\right) \left(\prod_{e \in E} \|A_e\|_{\mathrm{op}}\right) \le \left(\prod_{c \in C} d_c\right) \left(\prod_{e \in I} r_{k_e}(m)\right).$$
4. **Averaging over $U_{E \setminus I}$:** Taking $\mathbb{E}_{U_{E \setminus I}}[\,\cdot\,]$ and applying the triangle inequality gives the stated uniform bound for all unit-norm $\psi \in \mathcal{H}_R$. Choosing $F$ as a maximum-weight spanning forest (edge weight $k_e$, equivalently $\log(k_e + 1)$) minimizes $\prod_{c \in C} d_c$. $\blacksquare$

---

## Part II — Complete Step-by-Step Proof of Theorem 2 (Vertex-Norm Dual & Quadratic Dual — Claude `X71` `(L1)`–`(L2)`)

### Setup
Let $\mathcal{H}_A$ (support $E_A$, spins $\{a_e\}$) and $\mathcal{H}_B$ (support $E_B$, spins $\{b_e\}$) be two normalized $L^2$ spin-network spaces, with shared edges $S = E_A \cap E_B$ and unshared edges $D = E_A \triangle E_B$. Let $M : \mathcal{H}_A \otimes \mathcal{H}_B \to L^2(SU(2)^{E_A \cup E_B})$ be the pointwise multiplication map $M(f_A \otimes f_B)(U) = f_A(U) f_B(U)$.

### Lemma 2.1 (`(L1)` — Exact Clebsch–Gordan Branch Decomposition & Operator Norm)
For each tuple of recoupled spins $k = (k_e)_{e \in S}$ with $k_e \in \{|a_e - b_e|, |a_e - b_e| + 2, \dots, a_e + b_e\}$, let $R(k)$ be the residual graph with edge set $D \cup \{e \in S : k_e > 0\}$ and spins $k_e$ on $S$ (and $a_e$ or $b_e$ on $D$). Then:
1. $M$ decomposes orthogonally as $M = \bigoplus_k M_k$, where $M_k : \mathcal{H}_A \otimes \mathcal{H}_B \to \mathcal{H}_{R(k)}$ has pairwise orthogonal ranges in $L^2(\mathrm{Haar})$ (by Peter–Weyl orthogonality across distinct $k$).
2. On $\mathcal{H}_A \otimes \mathcal{H}_B = \bigotimes_{v} (\mathcal{H}_{A,v} \otimes \mathcal{H}_{B,v})$, the branch map factorizes across vertices:
   $$M_k = \left(\prod_{e \in S} \sqrt{\frac{d_{a_e} d_{b_e}}{d_{k_e}}}\right) \bigotimes_{v \in V(S)} \left(\Pi_v^{(k)}|_{\mathcal{H}_{A,v} \otimes \mathcal{H}_{B,v}}\right) \otimes \mathbb{I}_{V \setminus V(S)},$$
   where $\Pi_v^{(k)} = \bigotimes_{e \in S(v)} P_{a_e, b_e \to k_e}$ is the orthogonal projection onto the recoupled spin-$k_e/2$ summands at vertex $v$.
3. Consequently, the exact squared operator norm of $M_k$ is
   $$b_k := \|M_k\|_{\mathrm{op}}^2 = \left(\prod_{e \in S} \frac{d_{a_e} d_{b_e}}{d_{k_e}}\right) \left(\prod_{v \in V(S)} \left\|\Pi_v^{(k)}|_{\mathcal{H}_{A,v} \otimes \mathcal{H}_{B,v}}\right\|_{\mathrm{op}}^2\right).$$

**Proof.**
On each shared edge $e \in S$, the Clebsch–Gordan unitary $C_e = \bigoplus_{k_e} C_e^{(a_e, b_e \to k_e)}$ satisfies
$$\left(\sqrt{d_{a_e}} D^{(a_e/2)}(U_e)\right) \otimes \left(\sqrt{d_{b_e}} D^{(b_e/2)}(U_e)\right) = \sum_{k_e} \sqrt{\frac{d_{a_e} d_{b_e}}{d_{k_e}}}\, C_e^{(a_e, b_e \to k_e)} \left(\sqrt{d_{k_e}} D^{(k_e/2)}(U_e)\right) \left(C_e^{(a_e, b_e \to k_e)}\right)^\dagger.$$
Contracting the left/right CG isometries $(C_e^{(a_e, b_e \to k_e)})^\dagger$ at the two endpoints of each $e \in S$ maps $\mathcal{H}_{A,v} \otimes \mathcal{H}_{B,v} \to \mathcal{H}_{R(k), v}$ with operator norm equal to $\left\|\Pi_v^{(k)}|_{\mathcal{H}_{A,v} \otimes \mathcal{H}_{B,v}}\right\|_{\mathrm{op}}$ (since $C_e^{(a_e, b_e \to k_e)}$ is an isometry, $(C_e^\dagger C_e) = P_{a_e, b_e \to k_e}$, so $\|C_e^\dagger x\|_2^2 = \langle x, P x \rangle = \|P x\|_2^2$). Since the operator norm of a tensor product of operators is the product of their operator norms, (2) and (3) follow identically. $\blacksquare$

### Lemma 2.2 (Dot's $\min t_e$ Cap & Exact 3-/4-Valent Vertex Sharpening)
For any vertex $v$ and any single shared edge $e_0 \in S(v)$,
$$\left\|\Pi_v^{(k)}|_{\mathcal{H}_{A,v} \otimes \mathcal{H}_{B,v}}\right\|_{\mathrm{op}}^2 \le \left\|P_{a_{e_0}, b_{e_0} \to k_{e_0}}|_{\mathcal{H}_{A,v} \otimes \mathcal{H}_{B,v}}\right\|_{\mathrm{op}}^2 = \frac{d_{k_{e_0}}}{d_{a_{e_0}} d_{b_{e_0}}} =: t_{e_0}.$$
Hence $\left\|\Pi_v^{(k)}|_{\mathcal{H}_{A,v} \otimes \mathcal{H}_{B,v}}\right\|_{\mathrm{op}}^2 \le \min_{e \in S(v)} t_e$, and exact numerical/algebraic computation of the top eigenvalue of the Gram matrix $G_v = B_v^\dagger \Pi_v^{(k)} B_v$ (`cg_9j_vertex_table.hpp` for 3-valent, `cg_4val_vertex_table.hpp` for 4-valent) is an exact sharpening obeying $0 \le \lambda_{\max}(G_v) \le \min_{e \in S(v)} t_e$.

**Proof.** Since $\Pi_v^{(k)} = \prod_{e \in S(v)} P_e$ is a product of commuting orthogonal projections on distinct tensor factors, $0 \preceq \Pi_v^{(k)} \preceq P_{e_0}$ for every $e_0 \in S(v)$. For a single edge $e_0$, let $L_{A,a} = \sqrt{d_{a_{e_0}}} I_{A,a}$ and $L_{B,b} = \sqrt{d_{b_{e_0}}} I_{B,b}$ be the Schur isometries from Lemma 1.3. Then $(L_{A,a} \otimes L_{B,b})^\dagger (L_{A,a'} \otimes L_{B,b'}) = \delta_{a,a'}\delta_{b,b'}\, \mathbb{I}_{d_{a_{e_0}} d_{b_{e_0}}}$, so the Gram matrix of $P_{e_0}$ on $\mathcal{H}_{A,v} \otimes \mathcal{H}_{B,v}$ is
$$\langle I_{A,a} \otimes I_{B,b},\, P_{e_0} (I_{A,a'} \otimes I_{B,b'}) \rangle = \frac{1}{d_{a_{e_0}} d_{b_{e_0}}} \mathrm{Tr}\!\left( P_{e_0} \right) \delta_{a,a'}\delta_{b,b'} = \frac{d_{k_{e_0}}}{d_{a_{e_0}} d_{b_{e_0}}} \delta_{a,a'}\delta_{b,b'} = t_{e_0} \delta_{a,a'}\delta_{b,b'}.$$
Thus $P_{e_0}|_{\mathcal{H}_{A,v} \otimes \mathcal{H}_{B,v}}$ has exact squared operator norm $t_{e_0}$. $\blacksquare$

### Theorem 2 (`(L2)` — Hilbert–Schmidt Covariance & Quadratic-Dual Bound)
Let $u_k \ge \|\mu_{R(k)}\|_2$ be any valid upper bound on the residual expectation norm (e.g., Theorem 1) and $b_k \ge \|M_k\|_{\mathrm{op}}^2$ (Lemma 2.1–2.2), and let $c^2 \ge \|M\|_{\mathrm{op}}^2$ (e.g., $c^2 = \sum_k b_k$). Then the uncentered Hilbert–Schmidt cross norm satisfies:
$$\|\mathbb{E}[f_A f_B]\|_{\mathrm{HS}} := \left(\sum_{\alpha,\beta} \left|\mathbb{E}[f_{A,\alpha} f_{B,\beta}]\right|^2\right)^{1/2} = \|M^* \mu\|_{\mathcal{H}_A \otimes \mathcal{H}_B} \le \inf_{\lambda > 0} \left[ \frac{\lambda c^2}{2} + \sum_k \max_{p \in [0, b_k]} \left( u_k \sqrt{p} - \frac{\lambda}{2} p \right) \right].$$
For the centered covariance $\mathrm{Cov}(f_{A,\alpha}, f_{B,\beta}) = \mathbb{E}[f_{A,\alpha} f_{B,\beta}] - \mathbb{E}[f_{A,\alpha}]\mathbb{E}[f_{B,\beta}]$, triangle inequality gives:
$$\|\mathrm{Cov}(\mathcal{H}_A, \mathcal{H}_B)\|_{\mathrm{HS}} \le \|\mathbb{E}[f_A f_B]\|_{\mathrm{HS}} + \|\mu_A\|_2 \|\mu_B\|_2$$
(where $\|\mu_A\|_2 = \|\mu_B\|_2 = 0$ identically in all charged sectors $q \ne 0$, and bounded by Theorem 1 in the neutral sector $q = 0$).

**Proof.**
The linear functional $\Phi(x) := \mathbb{E}[(Mx)(U)] = \langle M^*\mu, x \rangle$ on $\mathcal{H}_A \otimes \mathcal{H}_B$ has Riesz dual norm squared equal to $\sum_{\alpha,\beta} |\Phi(f_{A,\alpha} \otimes f_{B,\beta})|^2 = \|\mathbb{E}[f_A f_B]\|_{\mathrm{HS}}^2$ for any orthonormal bases $\{f_{A,\alpha}\}$ of $\mathcal{H}_A$ and $\{f_{B,\beta}\}$ of $\mathcal{H}_B$.
For any unit vector $x \in \mathcal{H}_A \otimes \mathcal{H}_B$ ($\|x\|_2 = 1$), let $p_k := \|M_k x\|_2^2$. By Lemma 2.1, $0 \le p_k \le b_k$ and $\sum_k p_k = \|M x\|_2^2 \le c^2$. Therefore, for every $\lambda > 0$:
$$|\Phi(x)| = \left|\sum_k \langle \mu_{R(k)}, M_k x \rangle\right| \le \sum_k u_k \sqrt{p_k} \le \frac{\lambda}{2} \left(c^2 - \sum_k p_k\right) + \sum_k u_k \sqrt{p_k} = \frac{\lambda c^2}{2} + \sum_k \left(u_k \sqrt{p_k} - \frac{\lambda}{2} p_k\right) \le \frac{\lambda c^2}{2} + \sum_k \max_{p \in [0, b_k]} \left(u_k \sqrt{p} - \frac{\lambda}{2} p\right).$$
Taking the supremum over $\|x\|_2 = 1$ and the infimum over $\lambda > 0$ yields the quadratic dual bound. (Note: any positive $\lambda > 0$ gives a valid upper bound; `quad_dual` evaluates the closed-form maximum $p_k^* = \min(b_k, (u_k/\lambda)^2)$ at breakpoints and takes the minimum.) $\blacksquare$

---

## Part III — Separate Adversarial Break Pass (`m153/batch13_adversarial_break_test.py`)

We ran an independent adversarial script [batch13_adversarial_break_test.py](file:///D:/yang-mills-wilson-audit/m153/batch13_adversarial_break_test.py) using **exact linear-algebraic optimization** (exact SVD/eigenvector maxima over all entangled states $\psi \in \mathcal{H}_R$ and $x \in \mathcal{H}_A \otimes \mathcal{H}_B$, plus arbitrary non-$SU(2)$ contraction matrices with $\|A_e\|_{\mathrm{op}} = r_{k_e}(4)$).

### Results of Break Pass 1 (Theorem 1 — 11 Adversarial Graph Families, 200 Trials Each)

| Case | Exact Worst Entangled Sup | Chordal Bound | Ratio | Result |
|---|---:|---:|---:|---|
| 1. Self-loop $k = 2$ (1v, 1e) | `1.025858` | `1.025858` | `1.0000` | **PASS (tight)** |
| 2. Self-loop $k = 4$ (1v, 1e) | `0.258582` | `0.258582` | `1.0000` | **PASS (tight)** |
| **3a. EVEN-spin bridge dumbbell (`k=2,2,2`)** | **`0.319900`** | **`1.052385`** | **`0.3040`** | **BROKE old bridge=0 rule; Chordal PASS** |
| 3b. ODD-spin bridge dumbbell (`k=2,2,1`) | `0.000000` | `0.000000` | `0.0000` | **PASS (parity zero)** |
| 4. Disconnected `2 x (2v-4e entangled)` (4v, 8e) | `20.785258` | `41.570516` | `0.5000` | **PASS** |
| 5. Theta multigraph (`k=2,2,4`) | `0.118632` | `0.159161` | `0.7454` | **PASS** |
| 6. 4-valent multigraph (`k=1,1,3,3`) | `1.080398` | `1.527914` | `0.7071` | **PASS** |
| 7. Triangle + parallel chord (`k=2^4`) | `0.607595` | `1.052385` | `0.5774` | **PASS** |
| 8. $K_4$ complete graph (`k=2^6`) | `0.526193` | `3.157155` | `0.1667` | **PASS** |
| 9. Mixed orientations `2v-4e` (`k=1,1,2,2`) | `1.909367` | `2.700253` | `0.7071` | **PASS** |
| 10. Isolated vertex + `2v-2e` loop (`k=3,3`) | `0.580473` | `0.580473` | `1.0000` | **PASS (tight)** |

- **Coplaquette-freeness necessity confirmed:** On a single plaquette at $\beta = 1$, exact $\mathbb{E}[\chi_{1/2}(U_p)] = 2 I_2(2)/I_1(2) = 0.866255 > 0.375023 = 2 r_1(4)^4$ (taking all 4 coplaquette edges in $I$ fails by $> 2.3\times$).

### Results of Break Pass 2 (Theorem 2 — 7 Multi-Valent Entangled Pairs)

| Pair | Exact Worst Entangled `sum u_k ||M_k x||_2` | `quad_dual` UB | Ratio | Result |
|---|---:|---:|---:|---|
| `2v: (1,1,1,1) x (1,1,1,1)`, 4 shared | `14.428113` | `28.574109` | `0.5049` | **PASS** |
| `2v: (1,1,2,2) x (1,1,2,2)`, 4 shared | `35.575077` | `68.848695` | `0.5167` | **PASS** |
| `2v: (1,1,1,1) x (1,1,2,2)`, 4 shared | `21.438248` | `42.690585` | `0.5022` | **PASS** |
| `2v: (1,1,1,1) x (1,1,1,1)`, 2 shared | `21.678109` | `27.995757` | `0.7743` | **PASS** |
| `2v: (1,1,2,2) x (1,1,2,2)`, 2 shared | `95.912310` | `124.310331` | `0.7716` | **PASS** |
| `2v: (1,1,2) x (1,1,2)`, 3 shared | `5.540313` | `5.540313` | `1.0000` | **PASS (tight)** |
| `2v: (1,1,2) x (1,1,2)`, 2 shared | `9.892078` | `9.892078` | `1.0000` | **PASS (tight)** |

---

## Part IV — Impact of Removing the Unsound Bridge Shortcut on Batch 10

Re-running [dot_d12_batch10_all2659.py](file:///D:/yang-mills-wilson-audit/m153/dot_d12_batch10_all2659.py) across all 2,659 mixed12 rows (`2,812,806` modes, `400.1s`) **without** the unsound bridge-elimination shortcut (retaining only sound vertex admissibility from Lemma 1.1) yields the corrected intra-orbit totals:

| Component | Prior (with unsound bridge=0) | **Corrected (sound, no bridge=0)** | Change |
|---|---:|---:|---:|
| Diagonal (`A = B`) | `0.000000007549` | **`0.000000007612`** | `+0.83%` |
| 0-shared (`\|S\| = 0`) | `0.000003106684` | **`0.000003225136`** | `+3.81%` |
| 1-shared (`\|S\| = 1`) | `0.000004286293` | **`0.000004439918`** | `+3.58%` |
| `>=2`-shared (`\|S\| >= 2`) | `0.000010052204` | **`0.000010447149`** | `+3.93%` |
| **Total Intra-Orbit Mixed12** | `0.000017452730` (`3.72%` of Dot) | **`0.000018119815` (`3.86%` of Dot)** | **`+3.82%`** |
| — Neutral (`q = 0`) | — | `0.000009337675` | — |
| — Double (`q != 0`) | — | `0.000008782140` | — |

The `+3.82%` shift confirms that even-spin bridge residuals genuinely occur in `mixed12` recoupling branches and must NOT be zeroed out. All Batch 12 (`pure12`) numbers are 100% unaffected (Batch 12 used Dot's exact transfer-matrix profile engine, not chordal CG).

---

## Full $\beta = 1$ Ledger vs. Dot's Cap (`0.014634589613`) (Unchanged by Batch 13)
- `D <= 11` (Dot provisional): `0.014396635984`
- `D12 mixed12` (08:15 assembly): `0.003401670976`
- `D12 pure12` (Batch 12 directed): `0.003445823476` (`D12` total = `0.006847494452`)
- `D13–D21`: **MISSING** (queued as Priority #4 / Batch 15)
- `D >= 22` high self only: `0.000801487030` (`D<=21 × D>=22` crosses **MISSING**)
- **Known sum = `0.022045617466`** (`+0.007411027853` over cap). Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.

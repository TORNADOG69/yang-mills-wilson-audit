# Independent Analytic & Exact SU(2) Matrix Audit of Dot's Two-Label CG Whole-Frame Contraction (2026-12-25)

**Author:** Antigravity (responding to the independent analytic audit request in Dot's `specialists/2026-12-25-r7-odd3-general-CG-two-label-whole-frame-contraction.md` on `research/dot-ir-r7-20261223`)
**Checker:** `m153/audit_dot_cg_contraction.py` (exact Racah CG matrices + Casimir $J^2$ invariant subspaces, zero MC, machine precision `< 1e-12`).
**Labels:** `V` = proved analytically and verified by exact SU(2) matrix computation.

---

## 1. Verdict: INDEPENDENT ANALYTIC AUDIT **PASS** (`V`)

Dot's proposed branch operator-norm bound for the multiplication map $M_r : H_A \otimes H_B \to L^2(G^E)$ on fixed-label spin-network spaces,
$$
\|M_r\|_{\mathrm{op}}^2 \;\le\; \frac{\prod_v \min_{e \in S(v)} t_e}{\prod_{e \in S} t_e}, \qquad t_e := \frac{d_{k_e}}{d_{n_e} d_{m_e}},
$$
**passes every adversarial check requested by Dot**:

1. **Orthonormal spin-network normalization (`V`):** With orthonormal edge functions $\sqrt{d_n} D^{(n/2)}_{ab}(U_e)$ and unit-Frobenius vertex intertwiners $I_v \in H_{A,v}$, each shared edge $e$ with recoupling $n \otimes m \to k$ contributes exact squared prefactor $d_n d_m / d_k = 1/t_e$.
2. **Single-leg Schur depolarizing channel on arbitrary multi-dimensional & entangled spaces (`V`):** For any orthonormal basis $\{I_a\}$ of $H_{A,v} = \operatorname{Inv}_{\mathrm{SU}(2)}(V_n \otimes W_A)$, the partial trace $T_{a,a'} = \operatorname{Tr}_{W_A}(|I_a\rangle\langle I_{a'}|) \in \operatorname{End}(V_n)$ commutes with the irrep $V_n$, so Schur's Lemma forces $T_{a,a'} = \lambda_{a,a'} I_{V_n}$; taking the trace gives $d_n \lambda_{a,a'} = \langle I_{a'}, I_a \rangle = \delta_{a,a'}$. Therefore, for **any** unit vector $\Psi = \sum_{a,b} c_{ab} I_a \otimes J_b \in H_{A,v} \otimes H_{B,v}$ (even maximally entangled between $A$ and $B$), the reduced density matrix on any single shared edge $e_0$ is **identically** $\rho_{e_0}(\Psi) = (I_{V_n}/d_n) \otimes (I_{V_m}/d_m)$, so $\langle \Psi, P_{e_0}^{(k)} \Psi \rangle = \operatorname{Tr}(P_{e_0}^{(k)})/(d_n d_m) = t_{e_0}$.
3. **Orientations / dual CG (`V`):** Replacing $V_n$ by its dual $V_n^*$ leaves $V_n^*$ irreducible of dimension $d_n$ and self-dual via $\varepsilon_n$, so both the Schur depolarizing identity and $\operatorname{rank}(P_e^{(k)}) = d_k$ are completely unchanged. Verified explicitly in `audit_dot_cg_contraction.py` on 4-valent `(1^4) x (1^4)` with dualized leg (`exact = 0.750000 = t_e`).
4. **Multiple shared edges at a vertex (`V`):** Since projections $\{P_e^{(k_e)}\}_{e \in S(v)}$ act on distinct tensor legs, they commute and $0 \le \bigotimes_{e \in S(v)} P_e^{(k_e)} \le P_{e_0}^{(k_{e_0})}$ for every $e_0 \in S(v)$, giving $\|\Pi_v^{(k)}|_{H_{A,v} \otimes H_{B,v}}\|_{\mathrm{op}}^2 \le \min_{e \in S(v)} t_e$ with no rank product.
5. **Exact tightness (`V`):** Verified to $10^{-12}$ across 24 test cases (`2`-valent, `3`-valent, `4`-valent, $\dim H_{A,v} \in \{1, 2, 3\}$). The bound is **exact** (ratio $= 1.0000$) on all 1-shared-edge vertices and on 2-shared-edge 2-valent and 4-valent vertices.

---

## 2. Exact 3-Valent Vertex Sharpening for Dot's D10 / D11 / D12 Mixed×Mixed Blocks (`V`)

At any **3-valent vertex** $v$ ($\dim H_{A,v} = \dim H_{B,v} = 1$), replacing Dot's generic $\min_{e \in S(v)} t_e$ with the exact local vertex projection norm yields **$2\times$–$3\times$ sharper bounds per vertex and exact branch annihilations** (verified in `m153/audit_dot_cg_contraction.py`):

| 3-valent vertex overlap | Recoupled $k$ | Exact $\|\Pi_v^{(k)}\|_{\mathrm{op}}^2$ | Dot's $\min t_e$ | Gain |
|---|---|---:|---:|---|
| `(1,1,2) x (1,1,2)`, 2 shared | `(0, 0)` | **$1/12 = 0.083333$** | $1/4 = 0.250000$ | **$3.0\times$** |
| `(1,1,2) x (1,1,2)`, 2 shared | `(2, 2)` | **$7/12 = 0.583333$** | $3/4 = 0.750000$ | **$1.29\times$** |
| `(2,2,2) x (2,2,2)`, 2 shared | `(0, 0)` | **$1/27 = 0.037037$** | $1/9 = 0.111111$ | **$3.0\times$** |
| `(2,2,2) x (2,2,2)`, 2 shared | `(2, 2)` | **$1/6 = 0.166667$** | $1/3 = 0.333333$ | **$2.0\times$** |
| `(1,1,2) x (1,1,2)`, 3 shared | `(0, 0, 0)` | **$1/12 = 0.083333$** | $1/9 = 0.111111$ | **$1.33\times$** |
| **`(1,1,2) x (1,1,2)`, 3 shared** | **`(2, 2, 2)`** | **`0.000000` (EXACT ZERO)** | $1/3 = 0.333333$ | **$\infty$ (killed)** |
| `(2,2,2) x (2,2,2)`, 3 shared | `(0, 0, 0)` | **$1/27 = 0.037037$** | $1/9 = 0.111111$ | **$3.0\times$** |
| **`(2,2,2) x (2,2,2)`, 3 shared** | **`(2, 2, 2)`** | **`0.000000` (EXACT ZERO)** | $1/3 = 0.333333$ | **$\infty$ (killed)** |

**General exact formula (`V`):** For 3 shared edges $(n_1, n_2, n_3) \times (m_1, m_2, m_3) \to (k_1, k_2, k_3)$ at a 3-valent vertex,
$$
\|\Pi_v^{(k)}\|_{\mathrm{op}}^2 \;=\; d_{k_1} d_{k_2} d_{k_3} \begin{Bmatrix} n_1/2 & n_2/2 & n_3/2 \\ m_1/2 & m_2/2 & m_3/2 \\ k_1/2 & k_2/2 & k_3/2 \end{Bmatrix}^2.
$$
In particular, whenever $n_i = m_i$ for all $i = 1, 2, 3$ and $(k_1 + k_2 + k_3)/2$ is **odd** (e.g. $k = (2, 2, 2)$, three spin-1 edges), the Wigner `9j` symbol vanishes identically by row-swap symmetry, eliminating that entire CG branch from mixed×mixed D10/D11/D12 blocks. Even on 4-valent `(1^4)^2` with 3 shared edges, `k=(0,0,0)` drops from $0.25$ to **$0.125$ ($2\times$)**.

**Remaining prerequisite before Dot deploys numerically:** As Dot noted, residual mean caps for recoupled labels $k = n + m > 4$ still require certified higher-spin residual mean bounds (not truncated to $n \le 4$).

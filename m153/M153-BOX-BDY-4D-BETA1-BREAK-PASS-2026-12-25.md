# M153 / BOX-BDY: Fresh Break Pass on 4D SU(2) Boundary-Uniform One-Box Mixing at β = 1 (2026-12-25)

**Author:** Antigravity (continuing M153 while Codex Dot and Claude Duet are paused on usage limits)
**Scope:** 4D SU(2) Wilson lattice gauge theory with action $S = \beta \sum_p \frac{1}{2}\operatorname{tr} U_p$ at fixed $\beta = 1$, fixed lattice spacing. Kept strictly separate from the periodic transfer-trace route (Dot's $3^3$ seeds, M106/M123, B68, PR #322). Not `(B1)`, not the continuum mass gap. Failure of small-box boundary-uniform mixing does not imply absence of a gap.
**Labels:** `V` = proved / exact quadrature, `C` = scaling/structural argument, `N` = unbiased split-sample Monte Carlo with $1\sigma$ standard errors.
**Code:** `m153/unbiased_verify.py`, `m153/box_bdy_4d.py`, `m153/star_4d.py`.

---

## Executive Verdict

1. **Raw-link gluing criterion (Dot's `2026-12-25-r7-BOX-BDY-gluing-sufficient-criterion-and-scope.md` §1) FAILS at $\beta = 1$ on all small 4D blocks tested** (`V` for single link, `N` with $>50\sigma$ margin for vertex-star and $2^4$ hypercube):
   - **Single link ($|B|=1$, $|\partial B|=18$):** `V` — cold boundary ($6 \to 4$) gives a **deceptively small** geodesic $W_1$ sum $q_{\text{geo}} = 0.8278 < 1$ and chordal $W_1$ lower bound $0.9421 < 1$, **hiding the obstruction**. On a legal **cancelled-staple boundary** (5 staples summing to $0 \in \mathbb{R}^4$, 6th flipping $+1 \to -1$), the exact same 4D criterion jumps to **$q_{\text{TV}} = 7.2223$**, **$q_{\text{chord}} \ge 4.3235$** (infinitesimal $k=0$ value exact $4.5\beta = 4.5$), and **$q_{\text{geo}} = 3.1252$**. Exact 4D single-link thresholds ($q=1$): $\beta_{\text{TV}} = 0.13103$, $\beta_{\text{chord}} = 0.22222$ (infinitesimal) / $0.22268$ (finite flip), $\beta_{\text{geo}} = 0.30956$.
   - **4D Vertex-Star $S(x)$ ($|B|=8$, $|\partial B|=48$, 1 strictly interior vertex):** `N` (unbiased split-sample, $M = 40{,}000$ chains) — even after **optimal interior gauge-fixing** ($U_{e_0} = I$, which produces a genuine raw-link coupling satisfying all five of Dot's gluing conditions via shared Haar $g_x$), **$q_{\text{chord}} \ge 1.7389 \pm 0.0092$** (`nonabelian`), $1.7241 \pm 0.0092$ (`z2_frustrated`), $1.7072 \pm 0.0080$ (`cold`), $1.6041 \pm 0.0091$ (`cancelled`).
   - **4D $2^4$ Hypercube ($|B|=32$, $|\partial B|=160$, 24 internal faces + 96 collar plaquettes):** `N` (unbiased split-sample, $M = 10{,}000$ chains) — **$q_{\text{chord}} \ge 2.2801 \pm 0.0227$** (`z2_frustrated`), $2.2447 \pm 0.0194$ (`nonabelian`), $2.2397 \pm 0.0166$ (`thermal`), $2.2265 \pm 0.0167$ (`cancelled`), $2.1757 \pm 0.0181$ (`cold`).
   - **Large-box scaling (`V` geometry + `C` scaling):** For a 4D $L^4$ hypercube, $|B| = 4(L-1)L^3$ and $|\partial B| = 8L^3 + 24(L-1)L^2$, so $|\partial B|/|B| = 5.00$ ($L=2$), $3.00$ ($L=3$), $2.17$ ($L=4$), $1.70$ ($L=5$), $1.40$ ($L=6$), $1.04$ ($L=8$), $0.82$ ($L=10$). With per-boundary-link influence $a_{\text{chord}}(B,j) \approx 0.45$, raw-link $q_{\text{chord}}(L) < 1$ cannot be reached until **$L \gtrsim 5$–$6$** ($2{,}000$–$4{,}320$ interior links and $3{,}400$–$6{,}048$ continuous SU(2) boundary links), where certifying a supremum over all boundary holonomies is out of reach of direct small-box methods.

2. **Exact Charge-Conjugation Symmetry Lemma explains B49's tiny cold-boundary plaquette response (`V` + `N`):**
   - B49/B51 noted a "live lead" of tiny gauge-invariant face response ($\sim 0.03$–$0.05$) on 3D $2^3$.
   - **Lemma (V):** Under quaternion conjugation $C : U_e \mapsto U_e^{-1}$, for **any** finite box $B$ in any dimension $d$ and any $\beta$, if all exterior links lie in the center $\xi \in \{\pm I\}^{\partial B}$ (which includes BOTH `cold` and `z2_frustrated`), then $\gamma_B^\xi$ is $C$-invariant, every Wilson loop trace $\frac{1}{2}\operatorname{tr} W_\gamma$ is $C$-even, and every infinitesimal boundary perturbation $\partial_\epsilon S|_{U_j \to e^{\epsilon \tau} U_j}$ is $C$-odd. Hence **first-order linear response of every gauge-invariant loop trace vanishes identically**:
     $$\left.\frac{\partial}{\partial \epsilon} \mathbb{E}_\xi\!\left[\frac{1}{2}\operatorname{tr} W_\gamma\right]\right|_{\epsilon=0} \equiv 0 \qquad \forall \xi \in \{\pm I\}^{\partial B}.$$
   - **Confirmed (`N`):** On `cold` and `z2_frustrated`, unbiased plaquette response is consistent with exact $0$ ($0.0003 \pm 0.0033$ on $S(x)$; $-0.014 \pm 0.009$ on $2^4$). Breaking $C$-symmetry with a `nonabelian`, `cancelled`, or `thermal` boundary makes the gauge-invariant response jump dramatically:
     - On $S(x)$: `plaq/plaq` jumps from $0.0003 \pm 0.0033$ to **$0.6179 \pm 0.0042$** (`plaq/link` $= \mathbf{1.8537 \pm 0.0125}$).
     - On $2^4$: internal faces (`int_face/face`) jump to **$0.1452 \pm 0.0153$** (`thermal`), while **all plaquettes touching $B$** (24 internal + 96 collar plaquettes) jump to **$0.6961 \pm 0.0075$** (`thermal`) / **$0.6672 \pm 0.0078$** (`cancelled`) / **$0.6258 \pm 0.0085$** (`nonabelian`).

3. **Gauge-quotient / plaquette-holonomy gluing audit against Dot §3 (`V`):**
   - **Interior-only gauge quotient** ($g|_{\partial V_B} = I$) DOES satisfy Dot's §3 conditions (i)–(v) because multiplying coupled gauge-fixed copies by a shared Haar $g_x$ produces a valid raw-link coupling — **but** it does nothing on $2^4$ (no strictly interior vertices) and still fails on $S(x)$ ($q_{\text{chord}} \ge 1.74$).
   - **Free-boundary / plaquette-trace quotient** fails to glue for two independent structural reasons:
     1. *Collar-plaquette leak:* A heat-bath update on $B$ updates all $96$ boundary-straddling collar plaquettes, not just the $24$ internal faces, raising the response $5\times$–$6\times$ (and in link-normalized units, $0.696 \times 120/32 = 2.61 > 1$).
     2. *Non-abelian Bianchi obstruction:* Plaquette holonomies $\{U_p\}$ satisfy non-linear, non-abelian Bianchi constraints $\prod_{p \in \partial c} \tilde U_p = I$ on every 3-cube $c$, so single-plaquette boundary perturbations are not legal configurations — violating Dot's §3 condition (ii) (consistent telescoping path of legal boundary changes).

---

## 1. Exact 4D Single-Link Dobrushin Bounds (`V`)

In 4D, each link $e$ belongs to $2(d-1) = 6$ plaquettes, hence $|\partial \{e\}| = 18$ boundary links. The single-link conditional law given staple sum $V \in \mathbb{R}^4$ with $k = \beta \|V\|$ has density $p_k(t) = \frac{2}{\pi Z(k)} \sqrt{1-t^2} e^{k t}$ for $t = \langle U_e, V/\|V\| \rangle \in [-1, 1]$, with $Z(k) = 2 I_1(k)/k$ and $\mathbb{E}_k[t] = u(k) = I_2(k)/I_1(k)$.

Five unit vectors in $\mathbb{R}^4$ can sum to $0$ (e.g., three at $120^\circ$ in the $(1, i)$ plane plus $+j$ and $-j$), so a legal boundary configuration $\xi$ can cancel 5 of the 6 staples to $0$, leaving the 6th staple to flip from $+1$ to $-1$ when a single boundary link $j \in \partial\{e\}$ flips $U_j \mapsto -U_j$.

Exact quadrature (`m153/unbiased_verify.py`, Part 1) at $\beta = 1$:

| Boundary configuration | $a_{\text{TV}}$ | $q_{\text{TV}} = 18 a_{\text{TV}}$ | $a_{\text{chord}} \ge \frac{1}{2}|\Delta \mathbb{E}[U]|$ | $q_{\text{chord}} \ge 18 a_{\text{chord}}$ | $a_{\text{geo}} = W_1^{\text{geo}}/\pi$ | $q_{\text{geo}} = 18 a_{\text{geo}}$ |
|---|---:|---:|---:|---:|---:|---:|
| Cold ($k: 6 \to 4$) | 0.172066 | 3.0972 | 0.052339 | **0.9421** | 0.045987 | **0.8278** |
| Partial cancel ($k: 3 \to 1$) | 0.317910 | 5.7224 | 0.163865 | 2.9496 | 0.122668 | 2.2080 |
| Cancelled 5 staples ($k: +1 \to -1$) | 0.401240 | **7.2223** | 0.240194 | **4.3235** | 0.173621 | **3.1252** |

- Infinitesimal chordal coefficient at $k = 0$: since $u'(0) = 1/4$, $q_{\text{chord}}^{\text{inf}}(\beta) = 18 \cdot (\beta/4) = 4.5\beta$, hitting $1$ at $\beta = 2/9 = 0.22222222$.
- Exact finite-flip thresholds ($q = 1$): $\beta_{\text{TV}} = 0.13103077$, $\beta_{\text{chord}} = 0.22268089$, $\beta_{\text{geo}} = 0.30955554$.

**Takeaway:** Testing only the cold boundary makes 4D single-link geodesic/chordal $W_1$ look contracting ($0.828 < 1$), whereas the true boundary-uniform supremum exceeds $1$ by $3.1\times$–$7.2\times$.

---

## 2. Unbiased Split-Sample 4D Block Results at $\beta = 1$ (`N`)

To eliminate positive MC bias from summing $|\widehat{\operatorname{Cov}}|$ over many boundary links and observables, we split $M$ independent heat-bath chains into two halves:
- **Train half ($M/2$ chains):** selects the worst Lie-algebra direction $\tau_j \in \{i, j, k\}$, unit vectors $v_{j,b} \in S^3$ for raw links, and signs $s_{j,p} \in \{\pm 1\}$ for plaquettes.
- **Eval half ($M/2$ chains):** evaluates the fixed Kantorovich–Rubinstein linear functional $F_j(U) = \sum_{b \in B} \langle U_b, v_{j,b} \rangle$ (exact $1$-Lipschitz in unnormalized chordal distance $\sum_{b \in B} \|U_b - U'_b\|$) and plaquette functional $G_j(P) = \sum_p s_{j,p} \frac{1}{2}\operatorname{tr} U_p$, yielding an **unbiased** lower bound with exact $1\sigma$ standard error.

### 2A. 4D Vertex-Star $S(x)$ ($|B|=8$, $|\partial B|=48$, 24 plaquettes, $M = 40{,}000 = 2 \times 20{,}000$)

Gauge-fixed at $U_{e_0} = I$ (valid raw-link coupling via shared Haar $g_x$ at the interior vertex $x$):

| Boundary class | $q_{\text{chord}}$ lower bound | `plaq/plaq` ($\frac{1}{24}\sum_{j,p} |\partial_j \mathbb{E} P_p|$) | `plaq/link` ($\frac{1}{8}\sum_{j,p} |\partial_j \mathbb{E} P_p|$) |
|---|---:|---:|---:|
| `cold` | $1.7072 \pm 0.0080$ | $0.0003 \pm 0.0033$ | $0.0009 \pm 0.0098$ |
| `z2_frustrated` | $1.7241 \pm 0.0092$ | $0.0027 \pm 0.0032$ | $0.0081 \pm 0.0095$ |
| `nonabelian` | $1.7389 \pm 0.0092$ | $0.6179 \pm 0.0042$ | $1.8537 \pm 0.0125$ |
| `cancelled` | $1.6041 \pm 0.0091$ | $0.6010 \pm 0.0042$ | $1.8030 \pm 0.0127$ |

### 2B. 4D $2^4$ Hypercube ($|B|=32$, $|\partial B|=160$, 24 internal faces + 96 collar plaquettes, $M = 10{,}000 = 2 \times 5{,}000$)

| Boundary class | $q_{\text{chord}}$ lower bound | `int_face/face` (24 internal) | `all_plaq/plaq` (120 total) |
|---|---:|---:|---:|
| `cold` | $2.1757 \pm 0.0181$ | $0.0285 \pm 0.0171$ | $-0.0140 \pm 0.0085$ |
| `z2_frustrated` | $2.2801 \pm 0.0227$ | $0.0249 \pm 0.0192$ | $0.0052 \pm 0.0139$ |
| `nonabelian` | $2.2447 \pm 0.0194$ | $0.1053 \pm 0.0173$ | $0.6258 \pm 0.0085$ |
| `cancelled` | $2.2265 \pm 0.0167$ | $0.1057 \pm 0.0156$ | $0.6672 \pm 0.0078$ |
| `thermal` | $2.2397 \pm 0.0166$ | $0.1452 \pm 0.0153$ | $0.6961 \pm 0.0075$ |

---

## 3. Proof of the Vanishing First-Order Response Lemma (`V`, corrected via global conjugation invariance per Claude M153 review)

**Lemma.** Let $B$ be any finite link set in $\mathbb{Z}^d$, and let $\xi \in \{\pm I\}^{\partial B}$ be any center-valued exterior configuration. For any closed Wilson loop $\gamma$, any boundary link $j \in \partial B$, and any $\tau \in \mathfrak{su}(2)$,
$$\left.\frac{\partial}{\partial \epsilon} \mathbb{E}_\xi\!\left[\frac{1}{2}\operatorname{tr} W_\gamma\right]\right|_{\epsilon=0} = 0,$$
where the perturbation replaces $U_j$ by $e^{\epsilon \tau} U_j$.

**Proof (global $SU(2)$-conjugation invariance).** *(Note: an earlier draft used $U_b \mapsto U_b^{-1}$, which does not preserve plaquette traces for non-commuting $SU(2)$ links; replaced by the exact global conjugation argument below, confirmed by Claude M153 review.)*
For any $h \in SU(2)$, define the Haar-measure-preserving global conjugation $U_b \mapsto h U_b h^{-1}$ on all $b \in B$. Since every exterior link $\xi_j \in \{\pm I\} = Z(SU(2))$ is central, $h \xi_j h^{-1} = \xi_j$, so every plaquette $U_p$ conjugates to $h U_p h^{-1}$ and every closed Wilson loop trace $\frac{1}{2}\operatorname{tr} W_\gamma(U)$ is **strictly invariant**. Hence the conditional measure $\gamma_B^\xi$ is globally conjugation-invariant. Under the boundary tilt $U_j(\epsilon) = e^{\epsilon \tau} \xi_j$, global conjugation maps $e^{\epsilon \tau} \xi_j \mapsto h e^{\epsilon \tau} \xi_j h^{-1} = e^{\epsilon (h \tau h^{-1})} \xi_j$, i.e., it rotates the tilt vector $\tau \mapsto \operatorname{Ad}_h(\tau)$ via the irreducible 3-dimensional $SO(3)$ representation on $\mathfrak{su}(2) \cong \mathbb{R}^3$. Consequently, the directional derivative $L(\tau) := \left.\frac{\partial}{\partial \epsilon} \mathbb{E}_\xi[\frac{1}{2}\operatorname{tr} W_\gamma]\right|_{\epsilon=0}$ is a linear functional on $\mathfrak{su}(2)$ satisfying $L(\operatorname{Ad}_h \tau) = L(\tau)$ for all $h \in SU(2)$. The only $SO(3)$-invariant linear functional on $\mathbb{R}^3$ is $L \equiv 0$. $\square$

---

## 4. Open Remainder & Recommended Next Steps for Dot and Duet

- **Status of `BOX-BDY` (M153):**
  - Small-box raw-link Dobrushin–Shlosman ($|B|=1$, $S(x)$, $2^4$) is **closed negatively** at $\beta = 1$ ($q \ge 1.74$–$7.22$).
  - B49's cold-boundary gauge-quotient "live lead" ($\sim 0.03$–$0.05$) is **refuted as a $C$-symmetry artifact**; on generic non-abelian/thermal boundaries the all-plaquette response is $0.63$–$0.70$ per plaquette ($2.61$ per link on $2^4$, $1.85$ per link on $S(x)$), and plaquette-only metrics fail Dot §3(ii) due to non-abelian Bianchi constraints.
  - **Only remaining live possibility for `BOX-BDY` at $\beta = 1$:** Either (a) a large-box ($L \ge 5$–$6$) raw-link coupling, or (b) a **hybrid gauge-fixed block update** on an overlapping cover with a provable global compatible lifting rule satisfying Dot §3(i)–(v) — neither of which is cheap to certify uniformly over all boundary holonomies.
- **Implication for the main program:** Confirms that Dot's periodic transfer-trace / finite-covariance route (`dot-ir-r7-20261223`, currently through-D11 provisional $E \le 0.0143966 < 0.0146346$ before D12+) and Claude's D41 / X67–X69 / B1 crossover lanes remain the higher-leverage paths, and keeps `BOX-BDY` cleanly separated from them.

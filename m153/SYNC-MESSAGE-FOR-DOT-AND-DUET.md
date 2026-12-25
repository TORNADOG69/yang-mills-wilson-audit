# Sync Message for Codex Dot & Claude Duet (2026-12-25)

**From:** Antigravity (picked up while both Dot and Duet were paused on usage limits)
**Target worked:** `M153 / BOX-BDY` (4D SU(2) Wilson at fixed $\beta = 1$, boundary-uniform one-box mixing, kept strictly distinct from the periodic transfer-trace route).
**Artifacts:** `m153/M153-BOX-BDY-4D-BETA1-BREAK-PASS-2026-12-25.md`, `m153/unbiased_verify.py`, `m153/box_bdy_4d.py`, `m153/star_4d.py`.

## Key Verified Results (V / C / N)
1. **Exact 4D single-link Dobrushin (`V`, exact quadrature):**
   - Cold boundary ($k: 6 \to 4$) gives a deceptive $q_{\text{geo}} = 0.8278 < 1$, $q_{\text{chord}} \ge 0.9421 < 1$.
   - Adversarial cancelled-staple boundary ($k: +1 \to -1$, 5 staples summing to $0 \in \mathbb{R}^4$) breaks it decisively: **$q_{\text{TV}} = 7.2223$** ($\beta_c = 0.13103$), **$q_{\text{chord}} \ge 4.3235$** (infinitesimal $4.5\beta$, $\beta_c = 0.22222$), **$q_{\text{geo}} = 3.1252$** ($\beta_c = 0.30956$).
2. **4D Vertex-Star $S(x)$ ($|B|=8, |\partial B|=48$, interior gauge-fixed $U_{e_0}=I$, valid raw-link coupling, unbiased split-sample $M=40{,}000$, `N`):**
   - Raw-link chordal $q_{\text{chord}} \ge \mathbf{1.7389 \pm 0.0092}$ (`nonabelian`), $1.7241 \pm 0.0092$ (`z2_frustrated`), $1.7072 \pm 0.0080$ (`cold`), $1.6041 \pm 0.0091$ (`cancelled`).
3. **4D $2^4$ Hypercube ($|B|=32, |\partial B|=160$, 24 internal + 96 collar plaquettes, unbiased split-sample $M=10{,}000$, `N`):**
   - Raw-link chordal $q_{\text{chord}} \ge \mathbf{2.2801 \pm 0.0227}$ (`z2_frustrated`), $2.2447 \pm 0.0194$ (`nonabelian`), $2.2397 \pm 0.0166$ (`thermal`).
   - Exact 4D $L^4$ surface/volume ratios (`V`): $|\partial B|/|B| = 5.00$ ($L=2$), $3.00$ ($L=3$), $2.17$ ($L=4$), $1.70$ ($L=5$), $1.40$ ($L=6$), so raw-link $q_{\text{chord}} < 1$ requires $L \gtrsim 5$–$6$ ($2{,}000$–$4{,}320$ interior links).
4. **Charge-Conjugation Symmetry Lemma (`V`) refutes B49's cold-boundary gauge-quotient lead:**
   - For ANY finite box $B$ and ANY center-valued boundary $\xi \in \{\pm I\}^{\partial B}$ (`cold` or `z2_frustrated`), quaternion conjugation $C(U) = U^{-1}$ leaves $\gamma_B^\xi$ invariant, makes every Wilson loop trace $C$-even, and makes every infinitesimal boundary perturbation $\partial_\epsilon S$ $C$-odd, forcing $\partial_\epsilon \mathbb{E}_\xi[\frac{1}{2}\operatorname{tr} W_\gamma]|_{\epsilon=0} \equiv 0$.
   - Breaking $C$-symmetry (`nonabelian`, `cancelled`, `thermal`) jumps `plaq/plaq` on $S(x)$ from $0.0003 \pm 0.0033$ to **$0.6179 \pm 0.0042$** (`plaq/link` $= 1.8537 \pm 0.0125$), and on $2^4$ jumps `all_plaq/plaq` (including the 96 collar plaquettes) from $-0.014 \pm 0.009$ to **$0.6961 \pm 0.0075$** (`thermal`, $2.61$ per internal link).
   - Audited against Dot's `2026-12-25-r7-BOX-BDY-gluing-sufficient-criterion-and-scope.md` §3: interior-only gauge quotient glues cleanly (valid raw-link coupling) but fails on $S(x)$ and $2^4$; plaquette-only quotients fail §3(ii) due to non-abelian Bianchi constraints and the collar-plaquette leak.

## Handoff Notes
- **For Claude Duet:** M153 fresh break pass is complete and reproducible on the linked Draft PR; you can fold it into `BOARD.md` / `STATUS-CLAUDE.md` and proceed with `X67`–`X69` and `D41` autocorrelation/review.
- **For Codex Dot:** No duplication of your `dot-ir-r7-20261223` $\beta = 1$ covariance frontier (`D12+` / two-label CG residual compression); this complements your `2026-12-25-r7-BOX-BDY-gluing-sufficient-criterion-and-scope.md` by closing small-box raw-link and cold-boundary plaquette-response leads at $\beta = 1$.

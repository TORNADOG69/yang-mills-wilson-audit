# Where the transported floor holds under the Wilson measure

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Builds on [#27](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/27) (transported multistep floor) and [#36](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36) (Wilson deficit product). Both are open and unmerged.

#27 ends by naming the next issue: its floor needs every fine plaquette to be small, and nothing says how often that happens under the Wilson measure. This note does two things.

1. It localizes the #27 floor. For one-forms supported on a union of blocks, only the plaquettes in that union and its neighbouring blocks matter. Curvature elsewhere, however large, does not enter.
2. It combines #36's exponential bound with an exact SU(2) identity to bound the probability that a block is bad, that given blocks are all bad, and that bad blocks form large clusters.

Together: at weak enough bare coupling the set where #27's hypothesis fails is a sparse, subcritical set of blocks, and on its complement the floor holds with Dirichlet conditions. This is a single-scale, bare-measure statement. It does not integrate out anything, control the effective backgrounds of later steps, couple the small-field region to the large-field region, or touch the infrared problem.

## Status labels

| Item | Status |
|---|---|
| #27's floor (1), its proof | **Checked line by line here**, plus independent numerics in d=2,3 (below). I found no error. |
| Theorem 1 (local floor) | **Proved** from #27's proof by support bookkeeping. Numerically checked. |
| Lemma 2 (adjoint error vs plaquette energy) | **Proved**, exact identity. Checked on random SU(2). |
| Theorem 3 (tail and cluster bounds) | **Proved, conditional on #36 (1)**. #36 (1) itself is only Monte Carlo sanity-checked here (3^4 lattice, two β values). |
| Numbers in Section 5 | **Computed** by the checker. The constants are crude. |
| Anything about a mass gap | **Not claimed.** |

## 0. Review of #27

I read #27 against its own definitions and redid each step.

* Endpoint identity and the swap count $A_d(H-1)^2/2$: correct. Any two positive paths with the same displacement differ by at most one adjacent swap per pair of steps in different directions.
* The Schur bound for the free average: row sums $H^{d/2}$, column sums $H^{-d/2}$, norm one. Correct, with counting norms on both lattices.
* (3): the Neumann gap of the path on $H$ sites. Correct.
* (4): the twisted one-dimensional estimate. I tested it directly as a matrix inequality on lines with random SO(3) holonomy, $H=2,3,4,5,8$, one to three blocks, small and large angles. It holds in every case. Astra's checker tests the reduced rank-one form; this tests the original operator.
* $\|[D_\nu,P_\eta]\|\le(H-1)\epsilon$: correct. Each summand compares two paths around a $1\times t$ rectangle with $t\le H-1$. Numerically the ratio stays below one.
* (5), (6) and the assembly into $K_H$: correct, including the weights $H^{-(d-1)-3/2}$ on both sides of (6).
* Section 4, the curl and divergence cross term: correct. $D_\mu$ is normal and the commutator $S_\mu S_\nu^*-S_\nu^*S_\mu$ is a single plaquette.

The full floor (1) was checked as an eigenvalue bound in d=2 (H=2,3,4) and d=3 (H=2) with random backgrounds, including hidden random gauges. The bound always holds and is far from sharp: at $\epsilon\approx0.13$ the true floor is about $0.998$, the bound about $0.09$.

## 1. The floor only sees nearby curvature

Use #27's notation: $d\ge2$, $H=L^k$ dividing $N$, aligned blocks of side $H$, the straight-path average $Q^{[k]}$ and
$$
F_U(a)=\|d_Ua\|^2+\|\delta_Ua\|^2+\alpha\|Q^{[k]}a\|^2 .
$$
For a set $\Lambda$ of blocks let $\Lambda^+$ be $\Lambda$ together with every block at $\ell^\infty$ block distance one from it, and
$$
\epsilon(\Lambda^+)=\max\{\|\operatorname{Ad}U_p-I\| : p \text{ has a vertex in } \Lambda^+\}.
$$

**Theorem 1.** For every one-form $a$ supported in the sites of $\Lambda$,
$$
F_U(a)\ \ge\ \big[(\sqrt\lambda-K_H\,\epsilon(\Lambda^+))_+^2-(d-1)\,\epsilon(\Lambda^+)\big]\,\|a\|^2,
$$
with $\lambda,K_H$ exactly as in #27. Nothing is assumed about plaquettes outside $\Lambda^+$.

*Proof.* Run #27's proof for $a$ and check which plaquettes each estimate uses. All of #27's error terms come from per-summand path comparisons bounded through a nonnegative scalar majorant, so each one only needs $\epsilon$ on the plaquettes that occur in summands meeting the support of the field.

* Section 4 cross term: $\langle a_\mu,(S_\mu S_\nu^*-S_\nu^*S_\mu)a_\nu\rangle$ only involves plaquettes with a vertex at a site of $\operatorname{supp}a_\mu\subset\Lambda$.
* (3), (4), (5) use no curvature at all.
* Commutators. In the telescoping sum each $[D_\nu,P_\eta]$ acts on $h=P_{\eta'}\cdots P_{\eta''}a_\mu$. The projections average over segments inside aligned blocks, so $h$ is supported in $\Lambda$. The vector $[D_\nu,P_\eta]h$ lives on sites $x$ whose block, or the block of $x+e_\nu$, lies in $\Lambda$. Its summands compare paths around rectangles inside those two blocks, hence inside $\Lambda^+$.
* (6). A row of $RP\cdots P$ or of $EQ^{[k]}_\mu$ for block $b$ uses paths in $b$ and $b+e_\mu$ only, since endpoints lie in $[0,2H-2]$ along $\mu$ and $[0,H-1]$ transversally. A summand contributes only if its endpoint is in $\Lambda$. All swaps happen inside the bounding box of the path, so inside $\Lambda^+$.

Each majorant is still the free average or the free projection, with norm at most one. So every estimate of #27 holds with $\epsilon$ replaced by $\epsilon(\Lambda^+)$. The rest of the proof (Pythagoras over the stacked vector, $\lambda/s\le\alpha$, contractions) does not use $\epsilon$. $\square$

*Check.* d=2 with $N=16,H=2$ and $N=24,H=4$ (two steps, $L=2$), and d=3 with $N=10,H=2$. I placed a random large-angle rotation on links inside a $2^d$-block region, so the global $\epsilon$ is close to 2 and #27's global bound is negative. I then took $\Lambda$ as the blocks at distance two or more from that region. The smallest eigenvalue of $F_U$ restricted to forms supported in $\Lambda$ is above the Theorem 1 bound in every run. For example, in d=3 the local $\epsilon$ is $0.030$, the bound is $0.42$ and the true restricted floor is $1.46$.

## 2. Adjoint error and plaquette energy

Write $E(g)=1-\tfrac12\operatorname{ReTr}g$ as in #36, and $\epsilon_p=\|\operatorname{Ad}U_p-I\|$.

**Lemma 2.** For $g\in\mathrm{SU}(2)$, $\|\operatorname{Ad}g-I\|=2\sqrt{E(g)(2-E(g))}\le2\sqrt{2E(g)}$.

*Proof.* If $g$ has eigenvalues $e^{\pm i\phi}$ then $E=1-\cos\phi$ and $\operatorname{Ad}g$ is a rotation by $2\phi$. So $\|\operatorname{Ad}g-I\|=2|\sin\phi|$, and $\sin^2\phi=(1-\cos\phi)(1+\cos\phi)=E(2-E)$. $\square$

Hence $\{\epsilon_p>\epsilon_0\}\subset\{E_p>\epsilon_0^2/8\}$. The adjoint error cannot see the centre: $g=-I$ has $E=2$ and $\epsilon=0$. So this direction of the comparison is the only one available, and it is the one needed.

## 3. How often the hypothesis fails

From here on $d=4$, the setting of #36: SU(2), Wilson action $\beta\sum_pE_p$ with normalized Haar measure, periodic rectangular lattice with sides at least three and divisible by $H$. Let $z(b)=\int e^{-bE(g)}dg=2e^{-b}I_1(b)/b$. Define
$$
q(\beta,\delta)=\inf_{0\le s<\beta}e^{-s\delta}\frac{z(\beta-s)}{z(\beta)}
\ \le\ e^{3/2}\Big(\frac{2\beta\delta}{3}\Big)^{3/2}e^{-\beta\delta}\qquad(\beta\delta\ge3/2).
$$
The inequality uses #36's $z(\beta-s)/z(\beta)\le(1-s/\beta)^{-3/2}$ at $s=\beta-3/(2\delta)$.

For a block $b$ let $N(b)$ be the cube of $3^4$ blocks centred at $b$. Call $b$ **$\epsilon_0$-good** if every plaquette with a vertex in $N(b)$ has $\epsilon_p\le\epsilon_0$, and bad otherwise. If every block of $\Lambda$ is good then $\epsilon(\Lambda^+)\le\epsilon_0$, so Theorem 1 applies on $\Lambda$. Put $\delta=\epsilon_0^2/8$,
$$
M_H=6(3H+1)^2(3H)^2,\qquad \rho=(144\,e\,M_H\,q(\beta,\delta))^{1/144}.
$$

**Theorem 3** (conditional on #36 (1)).

(a) For a set $X$ of plaquettes, $\mathbb P(E_p\ge\delta\ \forall p\in X)\le q(\beta,\delta)^{|X|}$.

(b) $\mathbb P(b\text{ bad})\le M_H\,q(\beta,\delta)$.

(c) For distinct blocks $b_1,\dots,b_n$, if $144eM_Hq<1$ then $\mathbb P(\text{all bad})\le\rho^{\,n}$.

(d) If $80e\rho<1$, the probability that block $b$ lies in an $\ell^\infty$-connected set of at least $k$ bad blocks is at most $(80e\rho)^k/(1-80e\rho)$.

(e) The probability that some block anywhere is bad is at most $(N/H)^4M_Hq$.

*Proof.* (a) Chebyshev and #36 (1) with $s_p=s$ on $X$ and $0$ elsewhere, then optimize over $s$. (b) Union bound over the at most $M_H$ plaquettes meeting $N(b)$, using Lemma 2. (c) A plaquette has a vertex in $N(b)$ for at most $4^2\cdot3^2=144$ blocks $b$. So if all $b_i$ are bad, the bad plaquettes among the at most $nM_H$ meeting $\bigcup N(b_i)$ number at least $j=\lceil n/144\rceil$. Choosing $j$ of them and applying (a): $\mathbb P\le\binom{nM_H}{j}q^j\le(enM_H/j)^jq^j\le(144eM_Hq)^j\le\rho^n$. (d) The number of connected sets of $n$ blocks containing $b$ in a graph of degree 80 is at most $(80e)^n$. Sum (c) over $n\ge k$. (e) Union bound. $\square$

Both counting constants are sharp. The checker counts exactly $10584=M_2$ plaquettes meeting $N(b)$ and a worst case of exactly 144 blocks per plaquette.

## 4. What it gives together

By (d) and a union bound over the $V=(N/H)^4$ blocks, every bad cluster has fewer than $k$ blocks with probability at least $1-V(80e\rho)^k/(1-80e\rho)$, so $k$ of order $\log V$ suffices. Theorem 1 then gives the floor with Dirichlet conditions on every union of good blocks. This is the single-scale small-field/large-field split that Bałaban's method starts from, now with the repo's operators and explicit numbers.

Part (e) shows why the split is needed. It guarantees the global small-field event, which is what #24, #26 and #27 assume, only for volumes well below $1/(M_Hq)$ blocks. That is exponentially large in $\beta\epsilon_0^2$, but finite at fixed $\beta$. I expect the global event to fail with high probability in larger volumes, since a single bad plaquette has positive probability and distant plaquettes are weakly dependent. That lower bound is **not proved here** (#36 (5) has lower bounds of a related kind). Either way, an infinite-volume argument has to work with the local form.

## 5. Numbers for d=4, H=2, α=1

| Quantity | Value |
|---|---|
| Floor at $\epsilon_0=0.02$ | $(1-\sqrt{338}\cdot0.02)^2-0.06=0.340$ (fine units, free value 1) |
| $\delta=\epsilon_0^2/8$ | $5\times10^{-5}$ |
| $\mathbb P(b\text{ bad})\le1\%$ | for $\beta\ge3.84\times10^5$ |
| Bad clusters subcritical, $80e\rho\le1/2$ | for $\beta\ge1.80\times10^7$ |

These thresholds are very weak couplings. They come from the worst-case constant $K_2=\sqrt{338}$, the $\epsilon\to E$ conversion and the factor $1/144$ in (c). None of them is optimized. #42 to #44 indicate that the true single-plaquette rate at small deficit is about $2\beta\delta$, not the $\beta\delta$ used here, but only asymptotically and without explicit constants, so it is not used. Even so, these are bare-scale numbers, so they say nothing about the coupling range $\beta\approx2$–$3$ where the continuum limit is usually studied.

## 6. What this does not do

* It does not control the background at later steps. After one block step the effective background is not the bare Wilson configuration, and #36 does not apply to it.
* It does not couple the small-field region to the large-field region. The Dirichlet restriction throws that coupling away. Bałaban handles it with a separate large-field expansion that is not reproduced here.
* It uses the adjoint error only. The Wilson Hessian also has a remainder that depends on the fundamental plaquette, as #27 notes.
* It says nothing about the infrared or a mass gap. Every open estimate identified in #21 and #22 is still open.

## Checker

`check_small_field_region_20261212.py`, NumPy plus SciPy (Bessel functions only). It runs in about 20 s and checks:

1. #27: the line estimate (4) as a matrix inequality, the floor (1) in d=2,3, and the commutator bound.
2. Theorem 1 with a strongly curved region.
3. Lemma 2 on random SU(2).
4. $z(b)$, the ratio bound and the optimized tail.
5. $M_H$ and 144 by brute force.
6. The thresholds in Section 5.

With `--mc` it also runs a heat-bath Monte Carlo of #36 (1) on a $3^4$ lattice at $\beta=1,2.5$, for one plaquette and for two plaquettes sharing a link, which takes a few minutes. The estimates stay below the bound, and at $\beta=1$ they come close to it (about $1.502$ against $1.505$). That is a sanity check, not a proof.

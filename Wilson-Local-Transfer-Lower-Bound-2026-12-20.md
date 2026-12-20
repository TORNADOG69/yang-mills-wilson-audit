# A local lower bound for Wilson gradient transfer on growing tori

December 20, 2026. Base 9179cb5. Follow-up to [#238](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/238) and the transfer hypothesis in [#232](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/232). The fixed-box argument in #238 needed a density lower bound near one rare final configuration. A local phase test gives a volume-uniform version on typical target sets. It also tests a separate interpretation using measures restricted to small fields.

## Statement for the actual Wilson pushforward

Use four-dimensional periodic SU(2), counting product metrics in link units on each grid, $S=\sum_p(1-\operatorname{Re}U_p)$, law proportional to $e^{-\beta S}$ times Haar. Write $\mathcal B$ for the normalized sixteen-path comb, with coordinate-ordered teeth, two straight steps and the reversed translated tooth. Fix $m=2^j$, $j\ge1$. Take $X=\mathcal B^{(k)}U$, $Y=\mathcal B^{(j)}X=C X$, on compatible tori. Suppose that for all smooth gauge-invariant real $F$ one has
$$
 |\nabla_Y\mathbb E[F(X)\mid Y]|^2
 \le \tau_{k,j}\mathbb E[|\nabla_X F|^2\mid Y] .                     \tag{1}
$$
Use either differentiable versions or local weak first derivatives with the ordinary product rule on an open region of targets. Require (1) almost everywhere on a measurable subset of that region of pushforward probability at least $p>0$. The set is common to the tests, modulo null sets. For weak derivatives the conditional versions must obey the conditional multiplication identities as Lebesgue classes where used. For the full law this follows locally a.e. on positive-density sets by locality of weak gradients, as explained below.

Let $\beta\to\infty$ and let the shortest side in $Y$ units tend to infinity. Write $l=2^k$. If
$$
                       l^8\log\beta/\beta\ \longrightarrow\ 0,
$$
then
$$
             \liminf \tau_{k,j}\ \ge\ \frac{3m^2}{1+2/m^2}.         \tag{2}
$$
In particular this gives 8 per doubling. It holds uniformly over index ranges satisfying the two limits uniformly. The choice of $p$ can be arbitrarily small but fixed. Neither an expansion of the Wilson measure nor a rate for the continuum tuning is used.

For example, if $K\to\infty$ steps fit with shortest remaining side tending to infinity and $2^{8K}\log\beta=o(\beta)$, then $\tau_{k,1}\ge7$ simultaneously for $0\le k<K$ eventually. A bound $4e^{\epsilon_k}$ for these constants would require $\sum_{k<K}\epsilon_k\ge K\log(7/4)$. Along any sequence with $\beta$ and shortest original side both tending to infinity one can choose such a diverging initial range if there are enough compatible doublings. This rules out the summable per-step overhead in the full-law version of MBE-3 even when the coupling and volume cannot be selected independently. The cost in (2) for a single fixed long step is of order $m^2$, consistent with a bounded overhead for direct blocking.

## 1. An exact flat calculation with a finite patch

Let $B_m=dC_I$, $A_m$ its straight part. In the flat derivative every tooth contributes a final gradient because the later steps send gradients to gradients of restricted site fields. Thus $B_m^* w=A_m^*w$ for $d^*w=0$. The straight part samples at spacing $m$ after summing $m$ shifts in the link direction and averaging over a cube of side $m$, as follows by grouping the binary digits of shifts and offsets separately. For the ordinary forward difference $\partial_\mu$ in target units,
$$
 \|A_m^*w\|^2=
 m^{-2}\left(\|w\|^2-\frac{1-m^{-2}}6
                   \sum_\mu\|\partial_\mu w_\mu\|^2\right).        \tag{3}
$$
To check, in direction $\mu$ each line has triangular weights $m-|s|$ for $|s|<m$, centered at $m-1$ from the cube origin. Adjacent translates have overlap $\sum_{r=1}^{m-1}r(m-r)=m(m^2-1)/6$, more distant translates have none. Multiply by $m^3/m^8$ from transverse copies and squared normalization. The row sum is $m^{-2}$, proving (3) by expansion.

On an embedded $R^4$ target cube, take $f_{12}(z)=(-1)^{z_1+z_2}$ and zero elsewhere, supported on plaquettes with base in the cube, with all other components zero. Set $w=d^* f$. The direction 1 component is up to sign a backward difference in direction 2 and conversely. On a length $R$ alternating interval extended by zero, the squared difference norm is $4R-2$. Consequently
$$
 \|w\|^2=2(4R-2)R^3,\qquad
 \sum_\mu\|\partial_\mu w_\mu\|^2=2(4R-2)^2R^2 .
$$
This is a compact divergence-free test and
$$
 a_{m,R}:=\frac{\|B_m^*w\|^2}{\|w\|^2}
       =\frac{1+2/m^2+(1-m^{-2})/R}{3m^2}.                        \tag{4}
$$
In fact the $R\to\infty$ value is the infimum over compact flat transverse inputs by (3) and $\|\partial_\mu\|\le2$.

## 2. A scalar gauge-invariant test without directional tuning

Parallel transport each target plaquette $Y_p$ in the sum to one root along fixed coordinate paths in the patch. Write
$$
 G(Y)=\sum_p f_p\,\operatorname{Im}(T_pY_p T_p^{-1}),
                  \qquad h(Y)=|G(Y)|^2/2.
$$
Only the squared norm is a gauge-invariant scalar. At identity $dG$ contracts ordinary curl with $f$ because the transport derivatives cancel. Hence $(dG_I)^*v=w\otimes v$ for every color $v$. On a slightly enlarged contractible patch containing all paths and all comb dependencies, small $X$ plaquettes permit a tree gauge with all relevant links near identity. The resulting $Y$ is near identity there in the induced frame. By continuity of fixed finite matrices, for any $\delta>0$ one can choose a local cap, depending only on $R,m,\delta$, such that throughout it
$$
 \|dC_X^*\nabla h(Y)\|^2\le (a_{m,R}+\delta)|\nabla h(Y)|^2 .        \tag{5}
$$
Indeed the relative estimate holds first with $(dG_Y)^*v$ in place of $\nabla h$ for every unit $v$, by compactness of the color sphere and $\|w\|>0$. Use $v$ along $G$ when nonzero. There is no division by the possibly tiny observed curvature. The estimate is invariant under returning to the original gauge. Only the local part of $C$ touched by the test needs to be smooth.

The function $h$ is real analytic on the target product, with nonzero quadratic term at identity. Thus $\nabla h\ne0$ almost everywhere under Haar. For example use a nonzero analytic component of the derivative, whose zero set is null by one-variable isolation and induction with Fubini in coordinate boxes. For the full law all the pushforwards are absolutely continuous. For one step, fixing nonpivot links, each mean before normalization has the form $a+2U_t P$ up to a constant, with one private midpoint pivot $P$ and unit $U_t$. Only offsets $0,e_\mu$ use this pivot after canceling backtracks. The radial projection is regular except on the Haar-null equation $2+\langle a,U_tP\rangle=0$ or at a zero mean, and the pivot derivative is block diagonal. Local changes of variables and iteration give the assertion, as in #238.

## 3. Removing the derivative of a conditional cutoff

Choose a smooth gauge-invariant cutoff $0\le\chi(X)\le1$ supported inside the cap of §2, equal to one in a smaller cap, for instance by products of plaquette cutoffs. Define the two tests
$$
 F_1=\chi\cos(n h(C X)),\qquad F_2=\chi\sin(n h(C X)),
 \qquad n=1,2,\ldots
$$
using only the local output coordinates and extending by zero off the support neighborhood. These are globally smooth on the $X$ space even if the rest of the lattice contains singular means. Put $b(Y)=\mathbb E[\chi\mid Y]$. The forecasts are $b\cos(nh)$ and $b\sin(nh)$. These equalities hold a.e. for the pushforward. For weak gradients, take versions locally in $W^{1,1}$ with respect to Riemannian volume for all three tests. On the set where the target density is positive the equalities hold volume-a.e. there. Weak gradients agree a.e. on a measurable equality set, by absolute continuity along almost every coordinate line and vanishing of the derivative at density points of the line equality set where differentiable. The same argument applies to ordinary differentiable versions. Summing (1) for both tests gives exactly
$$
 |\nabla b|^2+n^2 b^2|\nabla h|^2
 \le \tau_{k,j}\left(
 \mathbb E[|\nabla\chi|^2\mid Y]+
 n^2\mathbb E[\chi^2|dC^*\nabla h|^2\mid Y]\right).
$$
In this expression the second term on the right is defined as zero off the cutoff support. Cross terms cancel on both sides. Use the countable intersection of the full-measure test sets. For finite $\tau_{k,j}$, divide by $n^2$, send $n$ to infinity **at this fixed lattice and target**, and apply (5) and $\chi^2\le\chi$. Wherever $b>0$ and $|\nabla h|>0$ this gives
$$
                         b(Y)\le\tau_{k,j}(a_{m,R}+\delta).        \tag{6}
$$
The cutoff derivative is bounded for each fixed test patch. No rate in the oscillation frequency relative to the lattice spacing is needed.

**Restricted-law variant.** For a different posterior supported entirely in the smaller cap on this patch, $b=1$. If the forecasts are genuine conditional expectations under a joint law with $Y=C X$, with absolutely continuous target marginal and the stated derivative hypothesis there, (6) gives $\tau_{k,j}\ge1/(a_{m,R}+\delta)$ on any target test set of positive marginal measure, however small. The same follows directly from $F=\chi h(CX)$ when the support condition holds throughout the test set. Thus a restriction that forces local flatness on the patch cannot restore the factor four for unrestricted invariant tests. A different metric, test class, or transfer with extra derivative costs would require its own analysis.

## 4. Why the cutoff is usually one in the actual law

Let $V$ count original sites and normalize Haar to probability. Confining all links to angle at most $\beta^{-1/2}$ gives $\log Z_\beta\ge-C V\log\beta$ for $\beta\ge2$ by the single-link ball volume and the plaquette triangle inequality. Since $\log Z_0=0$ and $-\partial_\beta\log Z_\beta=\mathbb E_\beta S$ decreases,
$$
 \mathbb E_\beta S\le C V\log\beta/\beta .
$$
Translation symmetry, nonnegativity and $1-\cos t\ge 2t^2/\pi^2$ on $[0,\pi]$ give the same bound without $V$ for the expected squared angle on each specified plaquette, even on a rectangular torus.

The patch at level $k$ has a dependency box of side at most $C_{m,R} l$ in original units including buffers for tree gauges. If all original plaquette angles there are at most $\rho/l^2$ for sufficiently small fixed $\rho=\rho(m,R,\delta)>0$, then $\chi(X)=1$. Indeed the tree gauge gives original link angles at most $C_{m,R}\rho/l$ by sliding each link across the later tree segments. The log chart iteration of [#222 §2](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/222) gives level-$k$ links of size at most $C'_{m,R}\rho$ there. To recall the estimate, straight prefixes have sup norm at most $2^i$ and the propagated tooth terms sum to $O(2^i)$ since only their gradients on the final grid survive. Thus the flat prefix has norm $O(2^i)$. The one-step nonlinear remainder is quadratic. Induction using $\sum_{h<i}2^{i-h}(2^h/l)^2\le C(2^i/l)^2$ closes at small $\rho$ with one uniform constant. One can extend the original log field by zero outside the buffered box for this argument. All boxes embed eventually for fixed $m,R$ by the side assumption.

The union bound now gives
$$
 \mathbb E[1-b(Y)]\le C_{m,R,\delta}\, l^8\log\beta/\beta .
$$
Hence on a positive-probability portion of every test set of probability at least $p$, $b$ is arbitrarily close to one eventually. Apply (6) there. Take the lower limit first, then $\delta\downarrow0$ and $R\to\infty$ to prove (2). All choices before the lower limit are independent of volume and $k$. The argument uses only local near-flatness in probability on a fixed target patch. It never requires a smooth gauge on a whole large torus.

## Checkpoint

This obstructs multiplying universal gradient transfer bounds. The high-frequency phases used in the proof are freely chosen tests. They do not represent the selected shear. The remaining Wilson question is a source-specific contraction or a different estimate that keeps the signed conditional contribution at **both** readings relative to the same earlier filtered reading, as in [#237](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/237). No part of the test supplies a positive physical mass or changes the mesh, period and phase order of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) and [#210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210).

# Translated coarse squares under the bare Wilson measure

13 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Addresses [#45](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/45) and the translated hypothesis of [#27](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/27)

For straight coarse links one can prove a cluster bound on *all translated origins and scales at once*. In four dimensions there is a useful improvement over filling each square with its own planar disk. Average over disks displaced along many paths. The large-deviation term then costs only a perimeter factor. The onset of this estimate still has an area factor. A separate obstruction shows that control by straight products must ultimately fail.

## 1. Single-square and joint inequalities

Work on a rectangular four-dimensional periodic lattice at isotropic Wilson coupling $\beta>0$. Use only the original fine law. Write $E_p=1-\operatorname{Tr} U_p/2$. For any coordinate square of side $h\ge1$ anchored at a fine site $x$, write $C$ for its oriented boundary and set $e_C=\|\operatorname{Ad}U_C-I\|_{\rm op}$. Assume every side of the torus is at least $3h$. A coarse square made from straight products is exactly this loop.

For each $C$ there are deterministic nonnegative weights $w_{Cp}$ on fine faces in the cube $x+[0,2h]^4$ (periodically interpreted) satisfying

$$
 e_C\le \sqrt8\sum_p w_{Cp}\sqrt{E_p},\qquad
 \sum_p w_{Cp}\le9h^2,\qquad
 \sum_p w_{Cp}^2\le625h . \tag{1}
$$

Consequently define

$$
 A_h=36h^2,\qquad
 q_h(\varepsilon)=
 \exp\left[-\frac{(\sqrt{\beta/8}\,\varepsilon-A_h)_+^2}{1250h}\right].
$$

For any prescribed list of squares with disjoint supporting cubes,

$$
 \Pr_\beta\{e_C>\varepsilon_C\text{ for all of them}\}
 \le\prod_C q_{h_C}(\varepsilon_C). \tag{2}
$$

No independence of the loops is needed. Each single square also admits the bound from planar filling obtained by replacing $36h^2$ by $4h^2$ and $1250h$ by $2h^2$. This can be better at small sizes. The main gain of (1) is the exponent of $h$ for large squares sufficiently deep in the tail.

### Proof of the filling estimate

Translate $C$ by one positive coordinate step and close the resulting cylinder with the translated copy. Comparing its holonomy with that of the old boundary, up to conjugation by the base step, costs the sum of the adjoint errors on the swept unit faces. Indeed insert a step and its inverse at each successive vertex of the old loop. Replacing a single edge by the step, translated edge and reverse step costs the plaquette norm by orthogonality. On an edge parallel to the step the replacement is exact by cancellation. This proof also handles negatively oriented sides. The same cancellation or a row-by-row sweep bounds the final translated boundary by its planar disk. Each fine error is at most $\sqrt{8E_p}$ by the SU(2) angle formula.

Choose a random vector $v$ uniform in $[0,1)^4$ purely to construct a deterministic average. Set $z_t=\lfloor tv\rfloor$, $0\le t\le h$. Move the whole square from $x+z_t$ to $x+z_{t+1}$ advancing the changed coordinates one at a time in fixed order. Finally fill the square at $x+z_h$ in its own plane. Define $w_{Cp}$ by the expected number of occurrences of face $p$ in this construction. The single-step inequalities add by the triangle inequality and are valid for **each** translation path, so taking this average is legitimate on any background.

Each stage moves in at most four directions. Each move sweeps at most $4h$ faces, but in the two in-plane directions it sweeps at most $2h$ each. For the mass bound we need the expected number of moves. For each direction $\mathbb E(z_h)_j=(h-1)/2$. Thus the mean total sweep area is at most $8h(h-1)$ even using $4h$ for every move. The last disk adds $h^2$.

For the squared norm, consider stage $t\ge1$ and a single move direction $j$. For any one side along $i\ne j$, a given swept face fixes the three translation coordinates other than $i$ up to the known corner offset. Each such translation coordinate is either $\lfloor t v_l\rfloor$ or $\lfloor(t+1)v_l\rfloor$ according to the fixed order. They are independent with maximum atom at most $1/t$. Discarding the requirement that the move actually occurs only increases this probability. The side contributes a given face at most once. Hence its expected incidence vector has maximum entry at most $t^{-3}$ and mass at most $h$. Its Euclidean norm is at most $\sqrt h\,t^{-3/2}$. There are at most twelve nonparallel side-direction pairs per stage. The first stage $t=0$ has no moves. The sum over $t\ge1$ of $t^{-3/2}$ is at most three. For a sharper count note that for a fixed $j$ at most two sides of **each** of the two possible side directions contribute, and the two opposite sides give disjoint face sets at this stage for a given direction, since their transverse offsets differ by $h$ while the translation coordinates range over at most $h$ positions. Different side directions yield different face orientations. Therefore for this $j$ the maximum entry is still at most $t^{-3}$ and the mass at most $4h$. Its norm is at most $2\sqrt h\,t^{-3/2}$. Using four directions and summing gives at most $24\sqrt h$. The final disk has expected incidence at most $h^{-2}$ per face because its two transverse coordinates are uniform on $h$ positions each. Its mass is $h^2$, so its norm is at most one. Minkowski proves (1).

### From weights to a tail

For any nonnegative weights $a_p$, [#36, equation (1)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36) implies

$$
 \log\mathbb E_\beta e^{\sum_p a_p\sqrt{\beta E_p}}
 \le 4\sum_p a_p+\tfrac12\sum_p a_p^2. \tag{3}
$$

Indeed choose $s_p=\min(a_p,1/2)$ on positive entries and majorize each exponent by $s_p\beta E_p+a_p^2/(4s_p)$. The product comparison charges at most $-(3/2)\log(1-s_p)\le3s_p$. This gives (3) in both ranges. Apply (3) with $a_p=\sum_C l_C w_{Cp}$, $l_C\ge0$. For disjoint supports the squared norm adds. Optimizing each exponential Markov bound at $l_C=(\sqrt{\beta/8}\,\varepsilon_C-36h_C^2)_+/(625h_C)$ proves (2). For overlap multiplicity at most $m$ one can instead divide the total exponent by $m$, using pointwise Cauchy–Schwarz in the squared norm and reducing the optimizing tilts by $m$.

## 2. Simultaneous translated scales and clusters

Fix $L\ge2$, $H=L^k$ dividing each side, with at least three $H$-blocks per direction. For each block $b$ inspect every square of side $h_i=L^i$, $0\le i\le k$, in every positive coordinate plane at **every fine origin** in the block and its one-block sup collar. Call the block bad if at least one such square has $e_C>\varepsilon_i$. Starting at translated vertices covers the other orientations by inversion and conjugation when the corresponding lower origins are in the inspected set. Expand the collar if further origins are desired.

Set

$$
 q=\min\left(1,486 H^4\sum_{i=0}^k q_{h_i}(\varepsilon_i)\right),
 \qquad D_0=9^4,\qquad \rho=q^{1/D_0}.
$$

Then for any prescribed $m$ distinct blocks,

$$
 \Pr(\text{all bad})\le \rho^m . \tag{4}
$$

Each block inspects at most $6(3H)^4$ squares per scale. Every supporting cube lies inside the five-block-wide box with relative block indices $-1,\ldots,3$ in each direction. This includes the outer endpoint because the last allowed base site is at relative coordinate $2H-1$. Select greedily from the prescribed blocks at periodic block sup distance at least five, removing at most $9^4$ per choice. Their enlarged boxes are disjoint. Use (2) for a choice of witnesses on this predetermined subset and sum the product bound over their possible positions, planes and scales. This proves (4).

In particular for the graph joining sup neighbors, of degree at most 80, the probability that a fixed block belongs to a bad component of at least $m$ vertices is at most $80^{2(m-1)}\rho^m$. A connected set of at least that size contains a connected subset of exactly that size through the root. Walk around a spanning tree to count the possible subsets. The cluster bound is summable once $6400\rho<1$.

For a common threshold $\varepsilon$, a concrete sufficient condition for $6400\rho\le1/2$ is

$$
 \sqrt{\beta/8}\,\varepsilon\ \ge\
 36H^2+\sqrt{1250H\left(\log(486H^4(k+1))+9^4\log(12800)\right)} . \tag{5}
$$

For a scale-dependent test it suffices to impose the corresponding bound at each $h_i$ with the same logarithmic factor. In particular for fixed $L$ the test works if $\beta\varepsilon^2/H^4\to\infty$. The constants are crude. For a fixed tolerance in the composition estimate (2) of #27 one may take $\varepsilon=c_L/H$ with a suitably small constant, giving the sufficient regime $\beta/H^6\to\infty$. For the separate fine derivative floor in coarse units one also needs fine curvature of order $H^{-2}$ with a small coefficient. Impose that smaller threshold at $h_0=1$ in (5) with $H$ replaced by one **only outside the logarithm**. The regime $\beta/H^6\to\infty$ still suffices.

These are local assertions. To apply a deterministic path comparison to a specified support, all origins it uses must be among the inspected ones. For #27 the positive coordinate paths stay in the home block and its longitudinal neighbor, and elementary swaps use the bounding rectangles. The block test therefore includes all lower anchors needed by a home row. Global control requires a union bound over all blocks and cannot be inferred in arbitrary volume.

## Scope

The incoming coarse links were defined as straight products of the original fine links. No comparison of an effective coarse action with a Wilson action is made. The estimate addresses the bare probability question of #45, including a perimeter improvement for large deviations. It leaves open the intermediate fluctuation regime between typical small fine fields and large straight loops, coupling to exceptional regions in the action integral, and the physical decay of centered renormalized observables. In particular (5) does not license iteration to arbitrarily large $H$ at a fixed bare coupling.

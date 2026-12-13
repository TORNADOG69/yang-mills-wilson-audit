# Removing the fine-field restriction at one Wilson blocking step

13 December 2026 · [Audit base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Uses [#66](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/66) and [#68](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/68)

Here the constrained integral includes **all fine links and all sheets**. We still require small **coarse** plaquettes. The estimates are for one factor-two step, uniformly in the side of the torus. In the comparison of second derivatives there is an exponentially small in $\beta$ error **per entry**. No spatial summability of this additional error is proved.

## 1. Claims and variables

Keep the notation and hypotheses of #68. Let $Z(V)$ be the unnormalized density, relative to product coarse Haar, of the pushforward of $e^{-\beta S}$ times product fine Haar by the normalized comb average. Write $Z_g(V)$ for the positive-sheet integral over the product of small balls in #68, **including** the same Haar constants. Put $F=-\log Z$, $F_g=-\log Z_g$, and $n$ equal to the number of coarse sites. There are positive constants $c,C,\delta$ and finite $\beta_0$ such that for $\max_p |V_p-1|\le\delta$ and $\beta\ge\beta_0$,

$$
 0\le F_g-F\le Cn e^{-c\beta},\qquad
 |\partial_e(F-F_g)|+|\partial_f\partial_e(F-F_g)|\le C e^{-c\beta}. \tag{1}
$$

Use unit coordinate directions in individual coarse exponential charts, allowing repeated edges. Constants depend on the fixed chart radius of #68 and the blocking geometry. Constants and exponential rates may change between bounds. The smallness and large-$\beta$ conditions can be taken with slack.

Consequently the expansion of #68 applies to the full density with first derivative remainder $O(1/\beta)$ and second derivative remainder

$$
           O(\beta^{-1}e^{-\kappa d(e,f)}) + O(e^{-c\beta}).
$$

The proof also gives exponentially rare specified sets of bad blocks conditionally on $V$. In particular we never assume the entire lattice is good with high probability.

Work in the disjoint comb tree gauge. The basic independent Haar variables before imposing the Wilson weight are 17 internal links per site and eight crossing links per coarse edge. The bundle from $Y$ to $Y+\hat\mu$ (coarse lattice units) has eight transverse offsets $j$. At each offset the two paths reduce to $A_j X_j$ and $X_j B_j$, where $X_j$ is the crossing and $A_j,B_j$ are the corresponding internal $\mu$ links in the two blocks. Each internal link is either fixed at identity by the tree or is an independent Haar variable. Its status is the same at both ends. The coarse link is the direction of

$$
        M=\sum_{j=1}^8 T_j X_j,\qquad T_j X=(A_j X+X B_j)/2.         \tag{2}
$$

At transverse offset zero $T_j=I$. A free internal link occurs in just two bundles, one incoming and one outgoing in the same direction. All operators in (2) are real linear on quaternions. Internal and crossing variables below always refer to this gauge.

## 2. Integrating the singular projection

Fix a set $\Lambda$ of coarse sites. Integrate the internal variables there and **all** crossing bundles incident on them, keeping the other fine variables fixed. Only the incident outputs change. If there are $m$ such edges and $a$ is a smooth amplitude, the angular density of this integral and any of its first two derivatives in the incident outputs are bounded by

$$
        C^m \max_{\mathcal D}\|\mathcal D a\|_\infty .               \tag{3}
$$

The maximum uses at most one unit tangent differentiation in each individual crossing variable, in arbitrary subsets of the $8m$ variables, including the empty set. One may equivalently take fixed orthonormal invariant vector fields with a change in $C$. No internal derivatives enter. Importantly the bound is uniform in the outside links.

First take the Fourier transform for the unrestricted vector outputs $M_e\in\mathbb R^4$. Conditional on the internal variables, a crossing factor with frequency $p_e$ gives decay $(1+|T_j^*p_e|)^{-1}$. To see the estimate with amplitude, rotate the frequency to the pole and use $X=(u,\sqrt{1-u^2}\,\omega)$ on the three-sphere. The density in $u$ is proportional to $\sqrt{1-u^2}$. Integrate by parts once for frequencies of size above one. The derivative of the density is integrable, and the speed of the parametrized point cancels the square-root weight in the amplitude derivative. The boundary term vanishes. Iterating in the independent crossings costs $C^{8m}$ times the mixed derivative maximum and gives the product of these factors.

For each bundle the $L^2$ norm in the internal variables being integrated of this product of eight factors is at most $C^8(1+|p_e|)^{-8}$. Within a bundle different free pairs use disjoint variables. For a free pair at least one end is integrated, so for unit $p$, $T_j^*p$ is half the sum of a uniform sphere point and a fixed unit vector, conditionally on the other end. The inverse square of its norm is integrable uniformly by the three-dimensional sphere cap bound. Tree pairs give the factor directly. To multiply the $L^2$ estimates across bundles use that each independent internal variable occurs at most twice. Integrate one variable at a time by Cauchy–Schwarz on its two factors, replacing each by its conditional square mean to power $1/2$. For a lone factor use the same argument against one. Iteration gives the product of the separate $L^2$ norms.

Thus the transform is bounded by the right side of (3) times $\prod_e(1+|p_e|)^{-8}$. Fourier inversion in four real dimensions per output allows up to two derivatives with a uniform bound. Passing to directions integrates each radius from 0 to 8 against a constant times $\rho^3 d\rho$, and angular differentiation costs bounded factors. This proves (3), including continuity. Applied to the entire torus it supplies a $C^2$ version of $Z$. It avoids taking absolute values of differentiated inverse square-root sheet singularities.

## 3. Local energy and repair

Use the nonnegative smooth defect at a site $Y$

$$
 g_Y=\sum_{U\ {\rm internal\ at}\ Y}|U-1|^2+
       \sum_{e\ {\rm outgoing\ at}\ Y}\ \sum_{j<k}|X_{ej}-X_{ek}|^2 .
$$

The first sum is over internal links of the block. These defects are bounded by a fixed $G_{\max}$. Small $g$ at both endpoints implies that the bundle paths all lie within $C\sqrt{\max g}$ of each crossing. Consequently $M$ is nonzero, the pivot is on the positive sheet, and every crossing is within $C\sqrt{\max g}$ of the prescribed direction. The analogous internal bound follows directly. These assertions require no comparison of different root frames.

Let $A$ be any nonempty set of sites, $k=|A|$, and let $N_l$ denote its closed $l$-neighborhood in the coarse nearest-neighbor graph. Put $G_l=\sum_{Y\in N_l}g_Y$. Take $\Lambda=N_l$ with $l\ge1$. Denote by $S_{\rm in}$ the sum of all fine plaquette costs touching any of the integration variables of Section 2, including plaquettes containing tree links when another edge is integrated. Other costs are unchanged. For some absolute $b_0>0$,

$$
                         S_{\rm in}\ge b_0 G_{l-1}.                 \tag{4}
$$

Indeed each internal link is within the sum of at most three internal plaquette chords of identity by sorting the comb. A pair of adjacent parallel crossings differs by at most the straddling plaquette chord plus two internal link deviations from identity. Three transverse steps suffice between crossings. Square the resulting finite sums, using $|U_p-1|^2=2S_p$, and sum with bounded overlap. All these faces for $N_{l-1}$ are counted because the neighboring blocks are in $N_l$. Faces consisting entirely of tree edges would cost zero. This inequality holds **off the constraint** as well.

Suppose the exterior blocks in $N_{l+2}\setminus N_l$ have small internal deviations and small diameters of their unchanged outgoing bundles. Write $G_{\rm ext}$ for the part of their defect sum using only those internal links and unchanged bundles. In particular $G_{\rm ext}\le G_{l+2}-G_{l-1}$. At fixed exterior and fixed output, integrate instead over internal and nonpivot variables in $\Lambda$ and on incident edges within log radius $s$ of their reference values $1,V_e$ respectively. Use the plus root for each incident pivot. For sufficiently small exterior bounds and $s$, these roots exist smoothly with the Jacobian bounded below by a positive constant per edge. This follows by the formula of #66 at $R=7V_e$ and compactness. In this integral

$$
 S_{\rm in}^{\rm new}\le C_0\big((s^2+\delta^2)|\Lambda|+G_{\rm ext}\big).    \tag{5}
$$

Indeed each new pivot differs from its reference by at most a constant times $s$ plus the adjacent exterior internal deviations. An unchanged crossing needed in a touching face is close to its output by its diameter and the internal deviations at both endpoints. Every needed block is within two coarse steps of $\Lambda$ since the fine face spans at most two coarse directions. With all links replaced by references the face is identity or a coarse plaquette. Telescoping the unit products, squaring and using bounded overlap proves (5). The new integration volume with its Jacobians is at least $e^{-C_s|\Lambda|}$. Take $s$ smaller than the ball radius of #68. If every unchanged portion outside $\Lambda$ was in the good chart, then this repair is in the good chart globally. No unchanged bundle uses a changed internal link.

## 4. Selecting a collar at bounded cost

Fix a small threshold $a>0$ so that $g_Y\le 2a$ in a region puts its internal variables and bundles with both endpoints there strictly inside the balls of #68 with positive pivots, and allows (5). Below, defects will be marked by smooth factors. The sets $A$ will have $G_0\ge b k$ for a fixed $b>0$ depending on $a$.

Choose $\eta>0$ so $2 C_0\eta<b_0/4$. Among $l=1,4,7,\ldots,L$ there is a choice with

$$
                  G_{l+2}-G_{l-1}\le\eta G_{l-1}.                  \tag{6}
$$

Otherwise $G_{l+2}$ grows at least geometrically from $bk$, whereas $G_j\le G_{\max} k(2j+1)^4$. Thus $L$ is a constant independent of $A$ and volume. We will ensure the exterior in (5) is good for every such choice. Since $|\Lambda|\le C_L k$, fix $s,\delta$ sufficiently small that $C_0(s^2+\delta^2)C_L<b_0 b/4$. Even with $2\eta$ in (6), on this support (4) exceeds the bound in (5) by at least $b_0 b k/2$.

For the use of (3) choose a smooth splitting among these finitely many radii. Specifically test

$$
       t_l=(G_{l+2}-(1+\eta)G_{l-1})/k
$$

by a cutoff equal to one at $t_l\le0$ and zero at $t_l\ge\eta b$. Multiply each cutoff by the complementary factors at preceding radii. The sum is one on the required support, and every term used satisfies the relaxed (6). The cutoff may depend on $k$. Through order $C_1 k$ its scalar derivatives of order $j$ can be bounded by $(C_2 k)^j$, taking $C_1$ larger than the maximum number of integrated crossings per $k$. Convolve a translated step with $\lceil C_1 k\rceil+1$ normalized intervals of widths proportional to $1/k$ and a smooth probability bump, with total support width less than the transition width. Differentiate different interval factors to obtain the bound.

Consequently each splitting factor has mixed derivatives of the type in (3) bounded by $C^k$. In the chain rule, each differentiated inner sum contributes $1/k$ and has only local interactions within a single bundle. A nonzero partition into groups of differentiated variables must group only within those fixed-size bundles, giving at most $C^k$ possibilities. The $k$ factors from the scalar derivative bounds cancel. The same exponential counting applies to products of bounded smooth factors of bounded range and overlap, and to derivatives of $e^{-\beta S_{\rm in}}$, which additionally cost at most $(1+\beta)^{C k}$ times the exponential at the point. For the latter claim group derivatives hitting the same local action term. Each variable touches a bounded number of terms and each term contains a bounded number of variables. This avoids a factorial loss.


## 5. Uniform suppression, including differentiated densities

We detail three uses of the same comparison.

**A single term.** Take an amplitude consisting of marking factors, a radius splitting factor from Section 4 and possibly a fixed local smooth cutoff. Suppose its support has the stated lower bound on $G_0$ and the good exterior bounds. All such factors will be functions of the original fine variables alone. The marking cost in mixed derivatives is at most $C^k$ by bounded overlap. Fix the unchanged exterior. Apply (3) to the amplitude times $e^{-\beta S_{\rm in}}$, optionally differentiating in at most two incident outputs. If the support is nonempty, every point of it satisfies

$$
 S_{\rm in}\ \ge\ C_0((s^2+\delta^2)|\Lambda|+G_{\rm ext})+ b_0 b k/2.
$$

The same bound holds on the derivative support. The first term on the right is independent of the integrated variables. Thus (3) and the lower integral of (5) bound the resulting absolute density or derivative by

$$
 e^{C k}(1+\beta)^{Ck} e^{-\beta b_0 b k/2}
       \ \le\ e^{-c\beta k}                                      \tag{7}
$$

**times** the unrestricted integral with the same fixed exterior. When the repair is globally good one may use the restricted integral instead. Here $C$ absorbs $C_s C_L$. Exterior outputs and exterior-only Wilson factors are independent of the integrated variables. More precisely, only the bundles *not* incident on $\Lambda$ are exterior outputs. Disintegrate in those outputs and integrate the unchanged positive factors. No derivative in (7) is taken on these exterior factors. This comparison can first be made almost everywhere by testing the exterior outputs, with incident derivatives transferred to the conditional density of Section 2. The resulting full densities and their derivatives in question are continuous by (3) on the full lattice, and $Z_g$ is smooth on this coarse neighborhood. Bounds between them extend by continuity with slack in $\delta$.

**All marks.** Use a smooth marking probability $p(g)$ equal to zero at $g\le a/2$ and one at $g\ge a$. Expand the product of $p+(1-p)$ over sites. For a nonempty marked set $A$ use $b\le a/2$. Its exterior is good, and the repaired integral is globally good since all unchanged exterior sites are unmarked. In the term with no marks the entire configuration already belongs to the good chart. Each term is nonnegative. Summing (7) and absorbing the finite number of radii gives

$$
                  Z_g\le Z\le Z_g(1+e^{-c\beta})^n .               \tag{8}
$$

This proves the value estimate. In particular the two densities are strictly positive here.

**Rooted marks.** To avoid a volume factor in local estimates, join sites at coarse distance at most $L+3$. Given a prescribed nonempty set of roots where $g\ge a$, these sites must be marked. Retain the union $A$ of the marked components meeting the roots. All sites in its exterior graph boundary are unmarked. Summing the marking factors on all farther sites gives exactly one. This grouping gives a nonnegative majorant of the prescribed event by summing over sets containing the roots with every component meeting a root. All required exterior collars are good. The number of sets of size $k$ is at most $C^k$ even for many prescribed roots. Partition a spanning forest into rooted trees with one prescribed root per tree, and record the tree sizes in fixed root order and depth-first traversal walks of total length at most $2k$ on a bounded-degree graph. Applying (7) against the unrestricted denominator and summing proves

$$
 \mathbb P_V(g_Y\ge a\ \text{at every prescribed site})\le
                e^{-c\beta\,\#\text{prescribed sites}}.            \tag{9}
$$

Here and below conditional statements can be used almost everywhere in $V$. The same result holds at any smaller fixed positive threshold upon adjusting the constants.

For derivatives let $I$ be the endpoints of the one or two edges to be differentiated. Choose a smooth $\psi$ of the defects on $I$, equal to one when all are at most $a$ and zero if any is at least $2a$. For a fine amplitude $u$ write $Z[u]$ for the full pushforward with this factor. We claim for the specified derivatives, including order zero,

$$
            |\partial^\alpha Z[1-\psi]|\le C e^{-c\beta} Z .        \tag{10}
$$

Expand the marking factors on the support of $1-\psi$. Include all of $I$ in $A$ as artificial roots, then adjoin all marked components adjacent to or meeting $I$ in the graph above. Retain the marks or nonmarks on the roots, require marks elsewhere in $A$, and impose nonmarks on its exterior graph boundary. This sums exactly as before. At least one root is marked on every contributing term, and at most four sites of $A$ are artificial. Thus $G_0\ge bk$ with, for example, $b=a/10$ in all uses of Section 4. Every differentiated edge is incident on the repair region, even if just one of two distant neighborhoods has a defect. The fine cutoff has no explicit coarse dependence. The comparison (7), followed by the rooted count, proves (10). This argument does not differentiate a probability inequality.

## 6. Comparison of local expectations

For any fixed number of bounded-radius stencils, smooth bounded tests in their good coordinates with uniformly bounded first derivatives have full and restricted conditional expectations differing by $O(e^{-c\beta})$. Use any bounded extension agreeing when the stencils and a fixed halo are good. The estimate holds also for separated stencils, with no dependence on their mutual distances. A polynomial in $\beta$ in the test bounds can be absorbed by decreasing $c$.

Here are the details. Use the pivot disintegration of #66, with nonpivot links and sheet signs as variables, disregarding null sets. Let $T$ be the union of radius $\lceil\beta\rceil$ neighborhoods of the stencils. Condition the full integral on chart membership in $T$ and a fixed collar wider than twice the interaction range. This means product ball bounds on the internal and nonpivot coordinates there and plus signs on the bundles there, assigning bundles to their tails. By (9) and the small-defect implication the discarded probability is at most $C(1+\beta)^4 e^{-c\beta}$. If the ball covers a whole torus the same cardinality bound still applies.

Fix the exterior coordinates and sheets outside $T$. On this event the conditional integral inside $T$ is precisely the restricted product-ball Gibbs law with the given good boundary data. In fact all roots whose formulas depend on the inside are regular positive roots throughout the whole product domain, since the collar is in the chart. The other sheet constraints depend only on the exterior. All action and log-Jacobian terms involving interior variables are the same local formulas used in #68. In particular the event does **not** impose any further shape cutoff on defects inside $T$.

Compare two such conditional expectations for arbitrary good boundary values by interpolating the boundary coordinates along straight segments within the balls. Interior Hessian bounds and the covariance estimate (4) of #68 apply with the same constants, by restriction to principal submatrices and extension of the good boundary by arbitrary good data. The interpolating source is a sum on the boundary layer with first derivatives $O(1+\beta)$ per coordinate. Differentiation of the normalized expectation gives the negative covariance with this source. Summing the exponential bound across the layer gives $C(1+\beta)^C e^{-\kappa\lceil\beta\rceil}$ because every boundary term is far from every tested stencil. If there is no boundary the conditional laws coincide. Average over the two exterior distributions and restore the discarded probability. This proves the comparison.

## 7. Coarse derivatives

For $\psi$ in Section 5, integrate in the one or two corresponding pivot variables first. On its support both endpoints are good, the relevant positive roots are regular with fixed margin, and at fixed nonpivots and internals the other outputs are independent of these pivots. In the angular density each varied pivot therefore contributes its local factor $s^3/c$. Differentiating the conditional formula up to order two gives

$$
             \partial^\alpha Z[\psi]/Z=\mathbb E_V U_\alpha .
$$

Here $U_\alpha$ is obtained by differentiating $\psi e^{-\beta S}\prod_{e\ {\rm varied}}(s_e^3/c_e)$ at fixed other links, dividing by that same weight **without** $\psi$, and setting the result to zero away from the support. Each distinct pivot is counted once. All derivatives are confined to the fixed neighborhoods of the varied edges. The function and its first derivatives in good coordinates are bounded by a polynomial in $1+\beta$ by uniform regularity. One may insert smooth cutoffs to the regular root neighborhoods before differentiation since the support stays a fixed distance from their boundaries. This justifies differentiation even when other bundles have singular sheets.

For the restricted law the differentiation is instead at fixed nonpivot **logarithms**, with a moving physical domain for the nonpivot crossings. To compare formulas, apply the same pivot calculation first to the restricted integral *with* $\psi$. For each varied edge its nonpivot crossing logs on the support are strictly inside the balls by the choice of $a$. Thus changing integration variables on those edges back to the actual crossing links produces no moving-boundary terms. All other domain restrictions are independent of these coarse coordinates at fixed other links in the good chart. It follows that $\partial^\alpha Z_g[\psi]/Z_g=\mathbb E_{g,V} U_\alpha$ with the same function.

The complementary restricted integral is exponentially small after differentiation as well. In fixed log coordinates a derivative of its integrand divided by the uncut density is bounded by a polynomial in $1+\beta$ on a fixed set of stencils, and vanishes unless some defect there is at least $a$. At zero logs all defects vanish. By uniform smoothness and the bound $\|z_*\|_\infty\le C\delta$ of #68, shrink $\delta$ so such a defect requires a fixed positive deviation from the minimum on one of these stencils. The moment proof in Section 4 of #68 gives an exponential tail here. Specifically for $Q=\|W^{1/2}\sqrt\beta(z-z_*)\|^2$ its divergence argument gives $\mathbb E_g Q^{j+1}\le C(1+j)\mathbb E_g Q^j$ with $C$ independent of $j$, hence $\mathbb E_g e^{Q/(2C)}\le2$. Center the weight at each needed site. This proves the restricted counterpart of (10).

By Section 6 and (10), the normalized derivatives $\partial^\alpha Z/Z$ and $\partial^\alpha Z_g/Z_g$ differ by $O(e^{-c\beta})$. The first derivatives in this normalization are polynomially bounded. Passing to log derivatives therefore proves (1).

## 8. Checkpoint and limitations

This removes the fine restriction in the **single-step value and entrywise derivative comparison**, including the fold in the pivot substitution. A spatially constant error of size $e^{-c\beta}$ can accumulate over arbitrarily many entries. The proof does not establish an exponentially local full Hessian or close a renormalization group iteration. It also does not bound the long-distance propagation of the coarse variables themselves. In particular [the ordered physical ratio of #64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) still has no proved positive decay exponent.

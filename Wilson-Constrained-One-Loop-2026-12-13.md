# A constrained Wilson integral through one loop on the small-field region

13 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Uses [the pivot coordinates of #66](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/66) for [the averaged links of #59](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/59)

The statement here concerns one exact **restricted** factor-two integration at large lattice $\beta$. We retain the Haar constraint Jacobian. On an explicit type of fiber neighborhood, the Wilson Hessian is uniformly positive in the remaining coordinates. The first two coarse derivatives of the logarithmic integral admit a one-loop expansion with a volume-independent error. The second derivative error decays exponentially in coarse distance. The proof does not require a global gauge with small links.

This concerns the conditional fluctuations at fixed coarse links. It gives no positive spectral edge for the coarse variables. The restriction, the iteration and the infrared estimate of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) remain real issues.

## 1. Coordinates and statement

Use a four-dimensional periodic grid of even side $N\ge6$ and the same unit quaternion paths as #66. Use chord distance. The Wilson energy is $S=\sum_p(1-\Re U_p)$, with density proportional to $e^{-\beta S}$. In each disjoint block of 16 sites gauge the comb tree to identity, leaving the root frame unchanged. This eliminates 15 links by Haar invariance. Explicitly take as gauge variables the ordered products from the root, one per nonroot site. Successive change of each tree link given its predecessor preserves Haar. Transforming the remaining links at fixed tree variables also preserves Haar. Gauge covariance at the roots keeps all coarse links unchanged.

Write $V$ for the normalized averages. A crossing link leaves one block for the next. The 32 internal positive links per block leave 17 nontree variables. The 32 outward crossing links leave 28 nonpivot variables after choosing the straight pivot on each coarse edge. For internal nontree links use $U=\exp z_i$. For nonpivot crossings on coarse edge $e$ use $U=\exp(z_i)V_e$. Each $z_i$ is imaginary quaternion, assigned to the tail block. Use the positive sheet of #66 for the four pivots. In this gauge the first link on each straight product is a tree link, so its second link is $X$ itself. In particular, writing $R$ for half the sum of the other fourteen paths, on each edge

$$
 X=sV_e-R,\quad s=R\cdot V_e+\sqrt{1-|R|^2+(R\cdot V_e)^2},\quad c=X\cdot V_e.
$$

At $z=0$, every path equals $V_e$, $R=7V_e$, $s=8$ and $c=1$. All formulas are consequently smooth on a fixed product neighborhood, uniformly in $V$, by compactness on each finite stencil. The reference density relative to Lebesgue in $z$ and product Haar in $V$ has logarithm, up to constants,

$$
 L(z,V)=\sum_i 2\log\frac{\sin |z_i|}{|z_i|}
                +\sum_e(3\log s_e-\log c_e).
$$

The first term follows from polar coordinates on the unit three-sphere and the second from the normalized projection Jacobian in #66. Both $L$ and $S$ are sums of bounded-range terms with bounded derivatives of any fixed order on a sufficiently small closed neighborhood. In particular bounds on their Hessian operator norms follow from bounded row and column sums. The constants in these assertions are independent of $N$.

Define $D=\prod_i\{|z_i|\le r\}$ for a sufficiently small **fixed** $r>0$ and set

$$
 F(V)=-\log\int_D e^{-\beta S(z,V)+L(z,V)}\,dz.
$$

This is the density calculation for the fine region defined by this chart and cutoff. The balls are invariant under changes of root frames. All sufficiently small fine plaquettes lie in the chart with these ball bounds. Indeed in tree gauge all internal links are within $3\epsilon$ of identity by ordering the steps with at most three swaps, where $\epsilon=\max |U_p-1|$. Two crossings on the same coarse edge one transverse step apart differ by at most $7\epsilon$ by the straddling plaquette and the two internal edges. Every crossing then differs from the pivot by at most $21\epsilon$. Each of the 16 paths reduces to a crossing and one internal step, so the mean differs from the pivot by at most $24\epsilon$. Normalization costs at most a factor two in this estimate. Thus $c>0$ and all logarithms fit for small enough $\epsilon$ depending on $r$. The coarse plaquettes are also small then by comparison to the straight $2\times2$ loop. This inclusion gives no probability estimate for the complement.

**Theorem.** For fixed sufficiently small $r$, there are $\delta>0,\beta_0<\infty,C<\infty,\kappa>0$, independent of $N$, such that if $\max |V_p-1|\le\delta$ and $\beta\ge\beta_0$, the minimizer $z_*(V)$ of $S$ on $D$ is unique and interior. Put $H=S_{zz}(z_*,V)$ and

$$
 \mathcal R=F-\beta S(z_*,V)+L(z_*,V)-\tfrac12\log\det H.
$$

For derivatives in unit exponential coordinates on individual coarse links $e,f$ at the given $V$,

$$
 |\partial_e\mathcal R|\le C/\beta,\qquad
 |\partial_f\partial_e\mathcal R|\le (C/\beta)e^{-\kappa d(e,f)},   \tag{1}
$$

where $d$ is periodic graph distance between tail blocks. The theorem only bounds derivatives. Extensive constants in the free energy, including the Gaussian normalization, drop out. Constants may depend on the fixed radius, block geometry and derivative order. No assertion of uniformity under repetition is made.

## 2. A direct Hessian floor in comb gauge

First work at $z=0$ with $V$ flat, allowing nontrivial holonomy. For a tangent in the remaining variables the full fine left tangent $a$ is zero on tree links. The Hessian of $S$ on this fiber is exactly the sum of squared left plaquette differentials since $1-\Re U_p=|U_p-1|^2/2$. At this background internal links are identity and every crossing in a bundle is $V_e$.

In a given block, each internal $a_i$ has norm at most three times the maximum internal curl there. Complete the link to a path from the root with a comb prefix, then sort the added step by at most three transpositions. The sorted path is on the tree. This proves the claim by telescoping at identity. For a bundle of crossings from block $Y$ in direction $\mu$, let $M$ be the maximum plaquette differential on the two blocks internally and on their straddling faces in that direction. A straddling plaquette bounds the difference of the left tangents on adjacent parallel crossings by $M+2\cdot3M=7M$, since the internal terms may be conjugated by $V_e$ without changing norm. Thus the diameter of the eight crossing tangents is at most $21M$.

The tangent of the coarse link is zero. At the common path value, normalization differentiates as the identity on tangent vectors. Each crossing occurs twice and each path has at most one internal link left after tree fixing. The norm of the average of the eight crossing tangents is therefore at most $3M$. Each has norm at most $24M$. This controls all nonpivot coordinates too, because their derivatives at zero are the left tangents.

Taking the maximum over the four bundles per block and summing squares gives

$$
                 H\ge h_0 I,\qquad h_0=(45\cdot24^2\cdot9)^{-1}.
$$

Indeed a block needs only its internal faces, those in its four forward neighbors and the intervening straddling faces. Multiplicity nine is conservative. This argument actually used only the internal and single-crossing plaquettes. Their Hessian at zero has the same lower bound for **any** $V$. The remaining plaquettes have values equal to coarse plaquettes at zero. By differentiating $|U_p-1|^2/2$ twice, their Hessian is a nonnegative form plus a term of norm $O(\delta)$ after summation, by bounded local derivatives and overlap. Likewise $\|S_z(0,V)\|_\infty\le C\delta$.

Choose $r$ and then $\delta$ small enough. On the product of coordinate cubes $[-r,r]^3$ containing the balls, for some fixed $h>0$ and $K<\infty$,

$$
             hI\le S_{zz}\le KI,\qquad
             (\beta S-L)_{zz}\ge \beta h I/2                      \tag{2}
$$

for all sufficiently large $\beta$, by the bounded local derivatives. Take these choices with slack.

## 3. Local inverses and moving minimum

Distances for scalar coordinates use their block. Any symmetric matrix $A$ of the range and bounds in (2) for $S_{zz}$, including averages along segments, has an inverse with entries bounded by $C e^{-c_0 d(i,j)}$. Expand $K^{-1}\sum_{n\ge0}(I-A/K)^n$. A power vanishes beyond $n$ times the range and its norm decays geometrically. Row sums of these exponential bounds are uniformly finite by polynomial growth of balls on the tori.

For clarity, solve $S_z(z,V)=0$ by the map $z\mapsto z-S_{zz}(0,V)^{-1}S_z(z,V)$ in maximum norm. Its Lipschitz constant on a small ball is $O(r)$ by local third derivatives and the inverse row bound. It moves zero by $O(\delta)$. Shrinking $r,\delta$ in that order gives a fixed point with $\max_i |z_{*,i}|\le r/4$. Strict convexity proves uniqueness. The implicit function theorem gives smoothness. Differentiating the stationary equation and using the inverse bound gives, with constants allowed to decrease in exponential rates,

$$
 |z_{*,e}(i)|\le C e^{-c_0 d(i,e)},\qquad
 |z_{*,ef}(i)|\le C e^{-c_0(d(i,e)+d(i,f))}.                       \tag{3}
$$

Here subscripts after a comma denote derivatives. For the second inequality the source is a sum of local mixed derivatives with both external indices nearby, one nearby and the other accompanied by a first derivative, or two first derivatives on a common bounded stencil. Convolution by the inverse gives the result by the triangle inequality, reserving half of each exponent for summation. The same reasoning applies to total derivatives of $H$ and of the local terms in $L(z_*,V)$.

## 4. Two estimates for the restricted law

Use $\mathbb E$ for the density proportional to $e^{-B}$ on $D$, $B=\beta S-L$, and $y=\sqrt\beta(z-z_*)$.

**Moments.** Every fixed moment of a single $y_i$ is bounded independently of $N,\beta,V$. For the second moment use the vector field $W(z-z_*)$ with scalar block weights $w_i=e^{-\alpha d(i,i_0)}$ on its diagonal. Outward flux is nonnegative on each boundary face because the minimum is inside each ball. Thus

$$
 \mathbb E\,(z-z_*)^T W B_z \le \operatorname{tr} W.
$$

For $A$ the averaged $S_{zz}$ along the segment from the minimum, the symmetric part of $W^{1/2} A W^{-1/2}$ is at least $hI/2$ for small fixed $\alpha>0$. On every nonzero entry the weight ratio differs from one by $O(\alpha)$, with bounded row and column sums of the error. The $L_z$ term costs at most $(\beta h/4)\|W^{1/2}(z-z_*)\|^2+C\operatorname{tr} W/\beta$ by bounded components. This proves the claim since $\operatorname{tr}W$ is bounded independently of the chosen center. Multiplying the same vector field by $\|W^{1/2}y\|^{2k}$ adds at most $2k\|W^{1/2}y\|^{2k}$ to its weighted divergence apart from the trace term. Induction gives every fixed moment. Products are controlled by Hölder. In particular the probability of any specified coordinate leaving the inner half-ball is $O_j(\beta^{-j})$ for every fixed $j$, with no union bound over the torus.

**Covariances.** For smooth functions $g,k$,

$$
 |\operatorname{Cov}(g,k)|\le\frac C\beta\sum_{i,j}
  e^{-c_0 d(i,j)}
  \|\partial_{z_i}g\|_{L^2}\|\partial_{z_j}k\|_{L^2}.              \tag{4}
$$

Here one can count coordinate triples and use Euclidean gradients. We give details to account for the hard cutoff. First use the enclosing cube with smooth convex penalties $n\sum_i (|z_i|^2-r^2)_+^4$ (three continuous derivatives suffice). These add only positive diagonal **blocks** to the Hessian. Write $B_n$ for the penalized potential. Solve the weighted Neumann equation

$$
 (-\Delta+\nabla B_n\cdot\nabla)u=k-\mathbb E_n k.
$$

For each finite cube the positive bounded density gives existence modulo constants by ordinary Poincaré and the energy form. The solution is $H^2$ by moving the drift to the right and using the cosine basis for the Neumann Laplacian. With $v=\nabla u$, the differentiated form is

$$
 \int (\nabla v:\nabla w+w^T B_n''v)\,d\mu_n
       =\int w\cdot\nabla k\,d\mu_n
$$

for $H^1$ vectors $w$ of zero normal component on each face. Indeed approximate $u$ in $H^2$ by Neumann cosine sums. For each sum integrate the differentiated operator by parts. Tangential derivatives have zero normal derivative and the normal test component vanishes. On the right transfer the derivative of the scalar operator to the test by parts before taking the $H^2$ limit. This gives the identity without corner regularity assumptions.

In this vector equation split the source into triples supported at one index $j$ at a time, using coercivity for the separate solves. For that source test by $w=W^2 v$ with $w_i^{\rm diag}=\exp(\alpha d(i,j))$ the scalar weights of $W$. Conjugating the Hessian by $W$ leaves the penalty blocks unchanged and costs at most $C\alpha\beta$ in the other terms by finite range. Thus $\|Wv\|_{L^2}\le C\|\partial_{z_j} k\|_{L^2}/\beta$ for that solve. Sum and use $\operatorname{Cov}_n(g,k)=\mathbb E_n \nabla g\cdot\nabla u$. Letting $n\to\infty$ by dominated convergence on each finite cube proves (4).

## 5. Wick comparison with a spatial error bound

Let $\tau=\beta^{-1/2}$ and write subscript $0$ for the centered Gaussian with covariance $G=H^{-1}$ in $y$. For any monomial of fixed degree its expectation differs from the Gaussian one by $O(\tau)$, improved to $O(\tau^2)$ for even degree. For monomials $P,Q$ of fixed positive degrees the corresponding **covariance** error is

$$
 C\tau\,e^{-c_0 d(I,J)},\quad
 \text{improved to }C\tau^2 e^{-c_0 d(I,J)}
      \text{ for even total degree},                             \tag{5}
$$

as an upper bound in absolute value. $I,J$ are the respective sets of indices. For constants the covariance vanishes. These estimates have no dimension factor.

Here is a direct recursion. Choose a smooth scalar $\chi_j(z_j)$ on each triple equal to one on the half-ball and zero near its boundary. In scalar coordinates $j$ within that triple, integration by parts gives

$$
 \mathbb E[(Hy)_j P]=\mathbb E[\chi_j\partial_{y_j}P]
                              +\mathbb E[T_j P],\qquad
 T_j=(Hy)_j-\chi_j\partial_{y_j}B+\partial_{y_j}\chi_j .
$$

Taylor expansion at the minimum gives $T_j=\tau A_j(y)+\tau^2 E_j(y)$, where $A_j$ is a local polynomial of even parity (constant and quadratic). The remainder and its first $y$ derivatives have all fixed $L^p$ norms bounded uniformly. Indeed off the cutoff tails this follows by the local derivative bounds and Section 4. The discarded tails cost arbitrary powers by the moment estimate, also after differentiating. These functions depend only on a fixed stencil. The same tail observation applies to $1-\chi_j$.

Multiply by $G_{ij}$ and sum in $j$ to remove a factor $y_i$ from a monomial. The derivative term with $\chi_j$ replaced by one is the Gaussian recursion. Its expectation error uses degree two lower. The $T_j$ term costs $O(\tau)$ directly by the moments and the inverse row bound. This proves the first expectation comparison by induction. For even degree the remaining monomial after removing one factor is odd. Its product with $A_j$ is odd, so the first comparison makes this term $O(\tau^2)$, proving the improvement by a second induction.

For the covariance remove a factor from the first argument. The exact identity is

$$
 \operatorname{Cov}(y_iP,Q)=\sum_j G_{ij}\left[
 \operatorname{Cov}(\chi_j\partial_{y_j}P,Q)
 +\mathbb E(\chi_j P\partial_{y_j}Q)
 +\operatorname{Cov}(T_j P,Q)\right].
$$

In $y$ coordinates (4) has no factor $1/\beta$. It bounds the last covariance by $C\tau$ times an exponential in the distance from the union of the first support and the stencil at $j$ to the second support. Multiplication by $G_{ij}$ and summation preserve exponential separation from the **original** first support since $i$ belonged to it. Terms with a derivative on $Q$ already contain a connecting $G_{ij}$, so the expectation comparison suffices there. The derivative on $P$ uses lower degree and cutoff tails have arbitrary powers by (4) and Hölder. This proves the first bound of (5) by induction. For even total degree, the covariance involving $A_j P,Q$ has odd total parity, so its Gaussian value vanishes. Apply the first bound to it and (4) to the remainder for the second induction. Only finitely many rate decreases are needed for any fixed degrees. This proves (5).

## 6. Differentiating without a large linear fluctuation

Use the moving vector field on the integration coordinates

$$
 X_e(i)=\chi_i(z_i)z_{*,e}(i),\quad
 D_e=\partial_e+X_e\cdot\nabla_z,\quad
 T_e^{\rm sc}=D_e B-\operatorname{div}_z X_e .
$$

The cutoffs here are per triple. They keep the domain fixed with no boundary term. Differentiating the integral and integrating by parts gives exactly

$$
 F_e=\mathbb E T_e^{\rm sc},\qquad
 F_{ef}=\mathbb E D_f T_e^{\rm sc}
           -\operatorname{Cov}(T_e^{\rm sc},T_f^{\rm sc}).
$$

Near the minimum the total derivatives are ordinary coarse derivatives at fixed $y$, since the coordinate change there is translation by $z_*$. In particular the linear term of the differentiated classical energy vanishes by the **differentiated** stationary equation. Use superscript $*$ for evaluating at the moving minimum, with subscripts below denoting total derivatives. Write $H_e,H_{ef}$ for the corresponding derivatives of $H$. Taylor expansion gives

$$
 \begin{aligned}
 T_e^{\rm sc}&=\beta S^*_e-L^*_e+\tfrac12 y^T H_e y
                  +\tau P_e^{\rm odd}+\tau^2 R_e,\\
 D_f T_e^{\rm sc}&=\beta S^*_{ef}-L^*_{ef}+\tfrac12 y^T H_{ef}y
                  +\tau P_{ef}^{\rm odd}+\tau^2 R_{ef}.
 \end{aligned}                                                     \tag{6}
$$

We specify uniformity of these expansions. Split $S,L$ into local summands and the divergence into triple terms. For a summand based at $i$, each first coarse derivative either hits an explicit nearby link or contributes a factor of $z_{*,e}$ on its stencil. For two derivatives the possibilities also include $z_{*,ef}$ and products of the first derivatives. By (3) these bound all the resulting coefficients by $C e^{-c_0 d(i,e)}$ and $C e^{-c_0(d(i,e)+d(i,f))}$ respectively. This includes differentiated cutoffs. Within each stencil we can discard terms containing derivatives of cutoffs or $1-\chi$ at arbitrary powers in all fixed $L^p$ norms, including one $y$ derivative, by Section 4. This is a local argument even when the probability that some cutoff is active anywhere is close to one. With cutoffs replaced by one, expand at fixed $y$ through cubic order in the classical energy and linear order in $L$. The summed linear classical term vanishes identically. The odd polynomials have degrees one and three. Their local coefficients, and the fixed $L^p$ norms of each local remainder and its first $y$ derivatives, obey the preceding exponential bounds. Taylor remainders use only bounded derivatives on the enclosing cube.

Consequently the expectation of each line of (6) is its constant plus the Gaussian quadratic expectation up to $O(\tau^2)$, with an extra $e^{-c_0 d(e,f)}$ for the second line, by Section 5 and summation. In the covariance, constants drop, the quadratic pair uses the even case of (5), and the order-$\tau$ cross pairs have zero Gaussian value by parity. All other pairs cost $O(\tau^2)$ by (4) in $y$ variables. Every covariance error retains an exponential in $d(e,f)$ by convolving the local bounds with (4) or (5). Thus the surviving fluctuation terms in the first and second derivatives respectively are

$$
 \tfrac12\operatorname{Tr}(G H_e),\qquad
 \tfrac12\operatorname{Tr}(G H_{ef})-\tfrac12\operatorname{Tr}(G H_e G H_f).
$$

These are precisely the derivatives of $\tfrac12\log\det H$, proving (1). In particular the Haar term in the effective action has sign $-L^*$ and the covariance term in the second derivative has a minus sign.

## 7. Remaining steps

The localized covariance estimate is for the fine fluctuations conditional on fixed coarse links in a restricted chart. The coarse effective action retains gauge invariance and its long wavelength behavior has to be determined separately. The proof covers the original Wilson action at one step. It does not give stability of its hypotheses for the induced action on successive scales. In particular, neither dropping the other sheets and large-field regions in the physical measure nor multiplying the one-step decay rates is justified. The bound on the ordered macroscopic shear ratio in #64 is unresolved.

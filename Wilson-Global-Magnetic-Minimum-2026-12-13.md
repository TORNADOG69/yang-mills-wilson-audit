# Global magnetic minimum through any number of Wilson blocking steps

13 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

For the two prescribed outputs of [#82](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/82) the stationary configurations used there are global minimizers, unique modulo gauge transformations fixed at the terminal roots, for sufficiently large terminal side. This upgrades the localized one-loop calculation to the full integral **with large coupling taken first at each fixed lattice**. The argument below is deterministic until Section 6.

## 1. Conventions and statement

Use periodic sides $L=nH$, $H=2^k$, in four dimensions. One step takes each coarse link to the direction of the mean of 16 unit quaternions. From the common root $2Y$ go by increasing-coordinate comb to $2Y+r$ for each binary offset $r$, walk two steps in the link direction, then return by the inverse translated comb. Denote level $j$ by mesh factor $2^j$. Only configurations with defined means are needed. All bounds on these configurations are independent of the smallest nonzero mean length.

Use the oriented plaquette log $F_j$ based at the lower corner, in imaginary quaternion units with norm the angle in $[0,\pi]$. At the cut choose any log of length $\pi$. Put $f_j=|F_j|$ componentwise on the six orientations. Use counting norms, and $S=\sum(1-\cos f_0)$.

Take $b=2\pi/L^2$, $b_j=4^jb$, and fix the terminal links to the magnetic output of #82. Specifically the reference fine links have phases
$$
 -Lb x_2\,{\bf1}_{x_1=L-1}+b(H-1)/2,\quad
 b x_1-b(H-1)/2,\quad \pi/(2L),\quad \pi/(2L)
$$
in a fixed circle with generator $i$, coordinates starting at zero. The target uses this formula at $(L,H)=(n,1)$ with $b$ replaced by $b_k$. The reference blocks to the target. Indeed shifting the two-step paths around a uniform abelian flux gives offsets $-2b_j r_2,2b_j r_1,0,0$ relative to straight products. Normalization adds phases $\mp b_j$ in the plane, including at the seam. This gives the formula at the next mesh by induction.

For all $n$ above an absolute threshold and **all** $k$ we prove
$$
                 S\ \ge\ S_* = L^4(1-\cos b).                     \tag{1}
$$
In fact the excess controls a squared curvature deviation defined in Section 4 with an absolute positive coefficient. The same assertions hold with zero flux, retaining the perpendicular periods. Constants denoted $C$ below can vary and depend only on the fixed local map and dimension. No optimization of the threshold is intended.

## 2. Local comparison and its linear part

For each output plaquette in directions $\mu,\nu$ its complete stencil fits in a rectangle of sites starting at $2Y$, with offsets $0,\dots,3$ in the two active directions and $0,1$ in the others. Use increasing-coordinate comb tree gauge on this rectangle with the frame fixed at the root. Write $O_{yx}$ for parallel transport of an input log into this frame, with $y$ the output plaquette and $x$ an input plaquette in the same orientation.

Define the nonnegative matrix $T$ on plaquette magnitudes, diagonal in orientation, with row
$$
       T_{yx}=m(r_\mu)m(r_\nu)/16,\qquad m=(1,2,1),
$$
for input lower corners at $2Y+r$ inside this rectangle. The inactive offsets are binary. Write $Q_{yx}=T_{yx} O_{yx}$ on vectors. Row sums of $T$ are four and column sums $1/4$. Thus both maps have two-norm at most one. There is a remainder
$$
 F_{j+1}=Q_jF_j+R_j,\qquad |R_j(y)|\le C\sum_{x\in W_y} f_j(x)^2,   \tag{2}
$$
where $W_y$ includes **all orientations** in the rectangle. Indeed in tree gauge each link is a product of a bounded number of plaquettes or inverses in that frame. To see this, for a nontree edge in direction $l$ strip the last nonzero coordinate $m>l$ of its starting point one unit at a time using the $lm$ square. The two $m$ edges are tree edges. Iterate until the remaining $l$ edge is on the tree. The link words are therefore analytic functions of the input logs near zero. At first order the two connectors give a gradient, which cancels on taking the curl. Each translated square of side two contributes its four unit squares, giving precisely $T$. Taylor's theorem proves (2) near zero and boundedness of the angles proves it elsewhere. The linear cancellation here is on actual link fields, which suffices for every Taylor estimate below.

We also need a relative estimate near plane flux. For the $12$ output and **any** unit vector $v$ in its frame, put
$$
 d_y^2(v)=\sum_{x\in W_y,\ 12}|O_{yx} F_j(x)-b_j v|^2+
                         \sum_{x\in W_y,\ {\rm other}} f_j(x)^2 .
$$
Then
$$
        |R_j(y)|\le C(b_j+d_y(v))d_y(v).                          \tag{3}
$$
In that local tree gauge compare with the constant abelian $12$ field of angle $b_j$ along $v$. Its remainder vanishes exactly by the path calculation in Section 1. The link words give distance at most $C d_y(v)$ to it. As a function of tree-gauge link coordinates the remainder vanishes to second order at zero. Apply the mean value theorem along the segment of link logs. Outside a fixed small ball the estimate follows from boundedness when $b_k$ is sufficiently small.

For an output in any other orientation put $g_y^2=\sum_{x\in W_y,\ {\rm other}}f_j(x)^2$. Then
$$
               |R_j(y)|\le C g_y \left(\sum_{W_y} f_j^2\right)^{1/2} \tag{4}
$$
in the small ball. Indeed, in the same tree gauge retain the links of the $12$ slice at transverse offset zero, copy them unchanged to all transverse positions, and set links 3 and 4 to one. The stripping construction bounds the change by $C g_y$, since stripping indices above two uses only other orientations. The copied field has zero remainder in the indicated output. Its blocked plane links are independent of transverse position and its transverse links are one. Apply the same derivative bound as in (3). We use (4) only near zero.

## 3. An all-scale bound without smallness

For the linear product of $l$ consecutive scalar maps starting at any level, denote the product by $T^{[l]}$. For any number $m$ of available steps,
$$
 \left(\sum_{l=0}^m\|T^{[l]}u\|_4^2\right)^{1/2}\le C\|u\|_2.       \tag{5}
$$
It suffices to treat one orientation and $|u|$. At stride $h=2^l$ the weights are the two triangular counts for sums of two offsets in $[0,h-1]$, divided in product by $h^4$, with single uniform counts in the inactive coordinates. This follows by expansion in binary digits with carries. Thus every weight is at most $h^{-2}$ and the support is covered by a fixed number of neighboring aligned cells of side $h$. With $A_l$ averaging on those cells and measured on the starting lattice,
$$
 \|T^{[l]}u\|_4 \le C 2^l\|A_l |u|\|_4.
$$
Decompose $A_l|u|=\sum_{r=l}^m d_r$ by successive differences $A_r-A_{r+1}$, ending with $A_m$. The terms are orthogonal and $\|d_r\|_4\le2^{-r}\|d_r\|_2$ since each is constant on $2^{4r}$ sites per cell. Convolution on the scale index with the summable sequence $2^{l-r}$ proves (5).

For a nonnegative recursion $u_{j+1}\le T_j u_j+e_j$, expansion, (5) and the triangle inequality give
$$
 \sup_{j\le m}\|u_j\|_2+
 \left(\sum_{j\le m}\|u_j\|_4^2\right)^{1/2}
 \le C\left(\|u_0\|_2+\sum_{j<m}\|e_j\|_2\right).                 \tag{6}
$$
For $u=f$ use $e_j=|R_j|$, of norm at most $C\|f_j\|_4^2$ by (2) and bounded overlap. Thus for $\|f_0\|_2\le\eta$ with $\eta$ an absolute small constant the left side is at most $2C\|f_0\|_2$. This follows by induction on $m$, since only the previous partial sum occurs on the right.

For arbitrary inputs we still have
$$
                        \|f_j\|_2\le C\|f_0\|_2                    \tag{7}
$$
at each level. For each individual output retain its entire backwards dependency cone using all $W_y$, setting the other magnitudes to zero at each level. The scalar recursion with the quadratic majorant still holds, including for zeroed outputs. On a cone whose initial norm is at most $\eta$ use the small-data estimate. Otherwise use $\pi\le(\pi/\eta)\|f_0\|_{2,\rm cone}$. The initial cones at any **one** terminal level have bounded overlap because their side lengths are $O(2^j)$ and their roots are spaced by $2^j$. Sum the squares. This does not assert a global small-field condition in the Wilson distribution.

## 4. Transporting the target backwards

Set $u_k=i$ on the terminal $12$ plaquettes. In this section $u_j$ is a vector field on that orientation only. Recursively put $u_j=4Q_j^*u_{j+1}$ there. Column sums give $|u_j|\le1$. Equivalently each output has a probability distribution of unit vectors with this mean. Start with a point mass and at each input $x$ mix the backwards transports $O_{yx}^{-1}v_y$ with probabilities $4T_{yx}$. Only one-point distributions matter.

Define $\delta_j$ on $12$ by
$$
 \delta_j(x)^2=|F_j(x)|^2+b_j^2-2b_j u_j(x)\cdot F_j(x),
$$
the mean square distance to the transported target. On other orientations put $\delta_j=f_j$. Write $D_j=\|\delta_j\|_2$, and put $p_j=(f_j-b_j)_+$ on $12$, $p_j=f_j$ elsewhere. Then $p_j\le\delta_j\le p_j+2b_j$ pointwise.

Taking root mean squares at each output in the identity
$$
 F_{j+1}(y)-4b_j v_y
 =\sum_x T_{yx}(O_{yx}F_j(x)-b_j v_y)+R_j(y)
$$
and summing gives
$$
 D_{j+1}\le D_j+\|R_j\|_2,\qquad p_{j+1}\le T_jp_j+|R_j|.          \tag{8}
$$
Indeed weighted Cauchy gives factor four in the square, exactly the mixture weights after summation. On other orientations simply use the contraction. The positive part estimate uses the ordinary triangle inequality.

With $A_j=\sum_{12}(u_j\cdot F_j-b_j)$ the identity $b_j u_j=b_{j+1}Q_j^*u_{j+1}$ and the volume scaling give
$$
  b A_0=-\sum_{j<k} b_{j+1}\sum_{12}u_{j+1}\cdot R_j              \tag{9}
$$
because $A_k=0$. The key improvement over (3) is
$$
                  |v\cdot R_j(y)|\le C d_y(v)^2\qquad(y\text{ in }12). \tag{10}
$$
To check the derivative at the constant abelian field, split arbitrary link variations into parallel and perpendicular parts. The perpendicular derivative in the scalar projection vanishes by conjugation symmetry around $v$. For parallel variations the phase derivative of the normalized mean assigns weight $\cos(\theta_r-\bar\theta)/|\text{mean}|$ times $1/16$ to each path. The two offset phases are equidistant from the mean for each link by Section 1, so all weights are $1/16$. Thus the abelian differential is exactly the averaged curl. This holds in the chosen tree gauge also, since abelian transports act trivially on the parallel components. The scalar remainder and its derivative vanish. Uniform second derivatives on this fixed rectangle and boundedness elsewhere prove (10).

Every $12$ face in its rectangle occurs in the row with weight at least $1/16$. Consequently summing expectations of $d_y^2$ costs at most $C D_j^2$ by the mixture rule and bounded overlap for other orientations. Equations (9) and (10) imply
$$
                      |b A_0|\le C\sum_{j<k} b_{j+1}D_j^2.         \tag{11}
$$

## 5. Closing the comparison

For all sufficiently small $b$ the Wilson cost satisfies
$$
 S-S_*\ \ge\ (\sin b) A_0+cD_0^2.                                \tag{12}
$$
Indeed the function $1-\cos|X|$ lies above its tangent at $bv$ by $c|X-bv|^2$ throughout $|X|\le\pi$. Use positive Hessian near zero and compactness away from zero, first at $b=0$. Average over $v$. Use the zero tangent on the other orientations.

First suppose $S\le 2S_*$. Then $\|f_0\|_2\le C$ since $S_*\le2\pi^2$. By (7) and $b_j(L/2^j)^2=2\pi$ we have $D_j\le C$. Thus (11) bounds the tangent loss by $C b_k$. For $D_0$ above a fixed small threshold this is absorbed by half the last term of (12) on choosing $n$ sufficiently large.

If $D_0$ is small we prove $\sup_j D_j\le C D_0$. Whenever $D_j$ and $b_k$ are sufficiently small, all stencils are in the small ball since $f_j\le p_j+b_j$. We have
$$
                  \|R_j\|_2\le C(\|p_j\|_4^2+b_j D_j).            \tag{13}
$$
For (3), use $d_y(v)\le C b_j+\sum_{W_y}p_j$, so its square is bounded by $C\sum_{W_y}p_j^2+C b_j d_y(v)$ (split at twice the first term of the preceding bound). Average and use the mixture rule in (10)'s summation. For (4) use $g_y\le\sum_{W_y}p_j$ and the same local bounds. This proves (13).

Let $X_m=\sup_{j\le m}D_j+(\sum_{j\le m}\|p_j\|_4^2)^{1/2}$. Equations (6), (8) and (13) give
$$
 X_m\le C_0D_0+C_1(X_{m-1}^2+b_k X_{m-1}).
$$
Choose $C_0\ge2$, then choose the small threshold for $D_0$ and an upper bound for $b_k$ so induction gives $X_m\le2C_0D_0$ inside the small ball. Now (11) bounds the tangent loss by $C b_k D_0^2$. This proves $S-S_*\ge c' D_0^2$ after decreasing $b_k$ once more. If $S>2S_*$ use $D_0^2\le C(S+S_*)$ and $S-S_*>S/2$ directly. All thresholds are independent of $k$.

**Equality.** In the magnetic case $D_0=0$ implies $D_j=0$ for all $j$ by the induction. Thus all $12$ logs have length $b_j$ and their directions are transported exactly within every $12$ rectangle by the mixture rule. In its tree gauge all these logs are equal, and every other plaquette is trivial. The link stripping formula shows that every link inside the rectangle belongs to the same circle in this gauge. Hence the directions of adjacent $12$ faces are parallel along every in-plane step (the rectangles overlap on one face in each active direction). They are parallel along every transverse step by the elementary cube identity with all side faces trivial, including across transverse block boundaries. This yields a covariantly constant unit direction at all fine sites. At the coarse roots it equals $i$ by following the zero offsets to the prescribed output. Bring it to $i$ everywhere by a gauge fixed at those roots. All links are now abelian and their ratio to the reference is flat. The ratio of the blocked outputs is its straight stride product since the flat multiplier is the same on every translated path with connectors. This holds recursively. Its terminal products are one, so all periods are trivial and the flat ratio is a gauge fixed at the terminal roots. This proves uniqueness. For zero flux a minimizer is flat from the outset. All path averages then reduce to straight transports. Equality of terminal links fixes the periods as based group elements and all transports between roots, giving the same gauge uniqueness by path transport.

## 6. From a local contribution to the unrestricted integral

For each fixed $n,k$ the exact terminal output density for any continuous input weight has a continuous version. Indeed the single-step estimate of [#70, Section 2](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/70) with amplitude one bounds the pushforward of Haar. For smooth weights it gives continuity, so the positive pushforward extends by uniform approximation as a bounded map of continuous functions, with sup norm at most the Haar bound. Compose finitely many such maps. This argument gives **no uniform bound** on that norm as $k$ grows.

At either target, outside any open neighborhood of the minimizing rooted gauge orbit there is an action penalty $\epsilon_{n,k}>0$ even for outputs sufficiently close to the target. To check compactness in the presence of undefined means, take any sequence of defined inputs with outputs tending to target and action tending to or below $S_*$. The proof of (11) acquires just $|b_k A_k|=o(1)$ with $u_k=i$ unchanged. All other estimates persist, hence $D_0\to0$ and $D_j\to0$ at every level. For zero flux use (7). All plaquettes at each level are then small, so the local tree gauge ensures the next mean lengths are bounded away from zero. A convergent subsequence has defined output and is a minimizer, a contradiction to staying outside. This argument is at fixed lattice.

Take the smooth invariant local cutoff of #82 between zero and one, equal to one near the orbit. The complementary density near target is therefore at most $C_{n,k}\exp[-\beta(S_*+\epsilon_{n,k})]$ by domination by the Haar pushforward there, first almost everywhere and then by continuity. The localized integral has a positive leading coefficient times $e^{-\beta S_*}$ times a fixed power of $\beta$ by the submersion and Hessian calculation of #82. The relative complement is exponentially small for each fixed lattice.

Consequently the stationary expansion of [#81](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/81) and [#82](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/82), with their determinant computation, now applies to the **full** negative log density difference at these outputs,
$$
   F_{\rm mag}-F_{\rm flat}=\beta L^4(1-\cos b)+\gamma_{n,H}
                 +O_{n,H}(\beta^{-1}),\qquad
   \gamma_{n,H}=-\tfrac{22}{3}\log H+O_n(1).
$$
The second estimate is on the coefficient obtained by taking $\beta\to\infty$ first. Neither a uniform Laplace remainder at running coupling nor an infrared bound follows. In particular (7) on a configuration of extensive bare action is too weak to give the small coarse plaquette probabilities needed under the interacting measure. The centered physical shear estimate [#64, (6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) in the selected order of limits remains unresolved.

# Sharp strip, parity and size of the flat Wilson harmonic curvature

13 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

This answers the handoffs in [#78](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/78) and [#79](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/79), using the comb and pivot conventions of [#75](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/75) and [#80](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/80). The calculation is for the flat one-step fluctuation determinant. All lengths below count coarse lattice steps.

Let $h(k)$ be the one-color 45-coordinate symbol, $k=(k_0,p)$ with real $p$ in the three-torus. Write $\rho=3+2\sqrt2$. Then

* The determinant has no zeros in $|\Im k_0|<\log\rho$. On the boundary the real part of $k_0$ must be $\pi$ modulo $2\pi$, and $p$ must lie on a coordinate axis or be a corner (coordinates zero or $\pi$). All such points are attained.
* For the charged twist of [#75](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/75), the total one-loop curvature on the coarse $n^4$ torus satisfies
$$
 C(n)=4\sum_{k\in(2\pi/n)\mathbb Z_n^4}\partial_0^2\log\det h(k),
 \qquad (-1)^n C(n)>0\quad(n\ge3),\qquad
 |C(n)|\asymp n^4\rho^{-n}.                                      \tag{1}
$$
The sign for seven small odd sides uses the companion integer interval certificate **check_wilson_strip_20261213.py**. The strip and the two-sided order need no computation. The factor four comes from the two adjoint charges $\pm2$ and the determinant factor $1/2$.

## 1. Reduction to a three-dimensional matrix

Put $t=\sin^2(k_0/2)$, $s_i=\sin(p_i/2)$ for $1\le i\le3$. For each of the eight independent transverse choices take

$$
 x_i\in\{\sin^2(p_i/4),\cos^2(p_i/4)\},\quad
 a=\sum_i x_i,\quad B=\operatorname{diag}(1-x_i),\quad
 w=\det B,\quad b=4a(a+1).
$$

Always count choices with multiplicity. Thus $\sum w=1$ and $s_i^2=4x_i(1-x_i)$. Define

$$
 c_0=\sum w\frac{4(a+1)-(2a+3)t}{t+b},\qquad
 c_i=\sum w B_{ii}\frac{4(a+1)-2t}{t+b},\qquad
 D(t)=\operatorname{diag}(c_1,c_2,c_3)+\frac{c_0}{t}ss^T .
$$

The exact determinant formula is
$$
 \det h=2^{46} P(t),\qquad P(t)=t\prod_{\rm choices}(t+b)^2\det D(t). \tag{2}
$$
Apparent singularities on the right are removed by continuation.

Here is a derivation including the gauge factors. Work initially at a generic real Bloch momentum in one complex cell, with Euclidean Hermitian metrics. Use squared absolute Jacobians (real volume on complex variables). There are 64 fine links. The 15 internal comb-tree differences and the four full linearized blocked links $Y$ together with the 45 free links parametrize them. In tree gauge the pivot coefficient in each $Y$ is $2/16$. More precisely use the 15 rooted gauge parameters to restore the tree from zero, after parametrizing the slice by the 45 free links and $Y$. The tree incidence minor has determinant of modulus one and the rooted gauge change preserves $Y$. Thus the volume factor is $8^8$. Integration with $Y$ fixed at zero per unit rooted gauge volume gives $8^8\pi^{45}/\det h$ for the exponential of minus the squared fine curl.

Alternatively split the fine link into the orthogonal complement of gradients and a gradient $d\phi$. The volume factor is $\prod_q\Delta_q$ for the 16 aliases $2q=k\bmod 2\pi$, $\Delta_q=4\sum_\mu\sin^2(q_\mu/2)$. The transverse fine Gaussian integral is $\pi^{48}\prod_q\Delta_q^{-3}$ since the curl square on that complement is $\Delta_q$. In $\phi$ use the root value and the other 15 values, discarding the latter gauge volume as before. The root value maps to a coarse gradient in $Y$ and its integration against the longitudinal delta contributes $1/\Delta_c$, $\Delta_c=4(t+|s|^2)$.

The two comb tangents in the path average differ by a coarse gradient, so vanish on transverse projection. The remaining average of straight two-link sums takes fine gradients to coarse gradients too. Thus for the projected covariance one may include all fine polarizations with multiplier $\Delta_q^{-1}$. In the unitary cell Fourier basis the squared averaging multiplier in direction $\mu$ is
$$
  \frac4{16}\cos^2(q_\mu/2)\prod_\nu\cos^2(q_\nu/2).
$$
Adding the two temporal aliases $u=\sin^2(q_0/2),1-u$ with $u(1-u)=t/4$ gives exactly $\operatorname{diag}(c_0,c_1,c_2,c_3)/16$ before projection. Write $G$ for its compression to the three-dimensional coarse transverse space. Its density at zero contributes $\pi^{-3}/\det G$. Equating the integrals gives
$$
 \det h=8^8\left(\prod_q\Delta_q\right)^2\Delta_c\det G.
$$
The product of each temporal pair of Laplacians is $4(t+b)$. The cofactor formula along the coarse gradient gives
$$
 \Delta_c\det G=\frac4{16^3}\Big(t c_1c_2c_3+c_0\sum_i s_i^2\prod_{j\ne i}c_j\Big)
 =\frac4{16^3}t\det D.
$$
This proves (2). The Laurent determinant on the left uses reversed phases on the transpose factor, as in #80. Equality on the real torus continues as a rational identity. In particular every finite pole in $t$ is removable since $t=(2-z-z^{-1})/4$ takes every finite value for some nonzero $z=e^{ik_0}$. The degree is 17 because $D(\infty)=-2\sum w B$ is negative definite.

## 2. Reality of all roots and the positive endpoint

When $p=0$ the polynomial simplifies to
$$
 P=8(2-t)^3\prod_{a>0}(t+b)^2.
$$
Otherwise every $a>0$. Discard terms of zero weight in $D$, retaining all factors in (2). Set
$$
 R=B-\frac{ss^T}{4a},\qquad
 D(t)=\sum w\left[-2B+\frac{ss^T}{a t}
                   +\frac{4(a+1)(2a+1)}{t+b}R\right].             \tag{3}
$$
Here $B>0$ on the contributing terms and $s^TB^{-1}s=4a$, hence $R$ is positive of rank two on its range with null line $B^{-1}s$. Formula (3) is partial fractions. Together the two residues in any one summand are positive definite in sum. Thus the imaginary part of $D$ is definite for nonreal $t$, and $D'(t)<0$ between real poles. At zero the $c_i$ are strictly positive, including $c_0$, so $P(0)>0$ by the cofactor expression.

At $t=2$,
$$
 D(2)=\sum w\,\frac{4a}{2+b} R\ \ge0.
$$
Consequently exactly three roots counted with multiplicity occur on the positive half-line, all at or above two. Indeed the three ordered eigenvalues decrease strictly to negative limits and every crossing is transverse on its kernel. The other fourteen roots are negative.

Equality at two requires a common null line. If just one coordinate of $p$ is active (nonzero modulo $2\pi$), this holds. With at least two active coordinates, flipping one alias keeps another nonzero component of $B^{-1}s$ fixed. Thus every active coordinate must have two identical choices, i.e. be $\pi$. These cases suffice as well. The root is simple except at the origin, where it is triple.

## 3. Excluding the negative roots from a larger interval

In fact there are no roots at $t=-d$ for $0<d\le15/8$. Let $A$ be the smallest $a$, obtained by taking every $x_i\le1/2$, and use subscript $*$ for this choice. Let $r$ satisfy $4r(r+1)=d$, so $r<7/20$. We may assume $p\ne0$.

If $A>r$, the diagonal part in the definition of $D$ is positive. On $v=B_*^{-1}s$ the form is strictly negative. In fact $B\le B_*$ and $(s^Tv)^2=4A\,v^TB_*v$. The required scalar comparison in each numerator follows from
$$
 \frac{d(4a+4+2d)}{4a+4+(2a+3)d}
 \ \le\ \frac{d(4r+4+2d)}{4r+4+(2r+3)d}=4r<4A.
$$
The fraction decreases with $a$. Hence the rank-one subtraction gives precisely one negative eigenvalue and two positive ones.

If $A<r$, only the minimizing alias is below the pole threshold. Its unweighted matrix in the $B_*$ metric has two eigenvalues $(4A+4+2d)/(4A(A+1)-d)$ and the third $-2-4/d$ by (3). All are at most $-4$. Its weight is at least $1-A>13/20$. Every remaining alias has $a\ge1-A>13/20$ and its unweighted matrix is bounded above by
$$
 \frac{4a+4+2d}{4a(a+1)-d}\,I \le \frac{9}{2}I.
$$
The scalar decreases with $a$ and increases with $d$. Thus $D$ is strictly negative since $4(13/20)^2>(9/2)(7/20)$.

At $A=r$ there is a unique pole term, of rank two. Its regular part on $v$ has strictly negative form by (3), and all other terms have nonpositive form there by the first comparison. The double pole of $\det D$ therefore has nonzero coefficient and cancels exactly with the squared factor in (2).

It follows that $z$-roots associated to positive $t$ are negative real with outer modulus at least $\rho$, whereas those for negative $t$ are positive real with outer modulus greater than $(19+\sqrt{345})/4>9.38$. Each has a reciprocal partner. This proves the sharp strip including its boundary classification.

## 4. Sign on the finite periodic grid

For each transverse grid point and each of its 17 roots take the signed inner $z$-root $q$ of modulus less than one, repeated by multiplicity. The corresponding factor for real $k_0$ is proportional to $1-2q\cos k_0+q^2$. Its product on a grid shifted by $\alpha$ is $1-2q^n\cos(n\alpha)+q^{2n}$. Thus
$$
 C(n)=8n^2\sum_{p,q}\frac{q^n}{(1-q^n)^2}.                        \tag{4}
$$
Even sides are immediate. On odd sides the three axes supply $3n$ copies of $q=-1/\rho$ counting the triple origin. The ratio of the opposing contribution to these copies alone is bounded by
$$
 \frac{14 n^2}{3}\left(\frac{5.83}{9.38}\right)^n
 \frac{(1+5^{-n})^2}{(1-9^{-n})^2}.
$$
It is below one at 17 and decreasing thereafter by the successive ratio. This proves the sign for all remaining odd sides except $3,5,7,9,11,13,15$.

For these seven sides run **python check_wilson_strip_20261213.py** using Python 3.10 or newer. It certifies strict negativity by closed intervals on the integer grid of spacing $2^{-128}$, rounding products and reciprocals outwards. Machin's formula with alternating series encloses $\pi$. The degree-62 cosine expansion through the zero term of degree 63 has error at most $4^{64}/64!<2^{-128}$ on the arguments used. Reflection and transverse permutation reduce the grid by exact multiplicities. The code differentiates the cofactor expression and the squared factors in (2), using
$$
 4\partial_0^2\log P=4t(1-t)(\log P)''+2(1-2t)(\log P)'.
$$
It treats the transverse origin separately and tests positivity of every interval divisor. The enclosure widths are below $10^{-18}$, with the rational curvature of #75 inside the first. The four additional exact Laurent evaluations test normalization only.

## 5. Size of the curvature

The following bounds give the power of $n$ in (1). Write $u_i=s_i^2/4$ and absorb signs of $s_i$ in the coordinate basis. Order $u_1\ge u_2\ge u_3$. Since $2\le2+b\le50$, $D(2)$ is comparable as a quadratic form to $\sum w(aB-ss^T/4)$, including the origin by continuity. Its form on real vectors is
$$
 \sum_{i<j}(\sqrt{u_j}v_i-\sqrt{u_i}v_j)^2
 +\sum_i (1-4u_i)\sum_{j\ne i}u_j\, v_i^2.                        \tag{5}
$$
Indeed under the weights $w$ the independent $x_i$ have means $2u_i$ and $x_i(1-x_i)=u_i$ identically.

For $u_2\le1/8$ the minimum eigenvalue is comparable to $u_2$. The upper bound tests $e_1$. The second sum controls $u_1(v_2^2+v_3^2)/2$, and the first pair then controls $u_2v_1^2$ by the triangle inequality. For $u_2\ge1/8$ the minimum is bounded below by a constant times $\sum_i u_i(1-4u_i)$. Indeed the first sum controls the squared distance to the line spanned by $(\sqrt{u_i})_i$ since $\sum u_i\ge1/4$. The second sum controls $\sum(1-4u_i)v_i^2/8$. Project onto that line and use the triangle inequality in this last weighted norm to get the bound on the line component, then add the perpendicular bound.

The first positive root minus two is comparable to this minimum eigenvalue. Near two this follows from upper and strictly positive lower bounds on $-D'$ by compactness, using the original formula at the transverse origin. Away from two use continuity and the uniform negative limit at infinity. The same comparison holds for the excess of the smallest positive-root decay exponent $\operatorname{arcosh}(2t-1)$ over $\log\rho$.

Thus in the first region summing the positive-$t$ contributions in absolute value costs at most a constant times $\rho^{-n}$ times a Gaussian sum around three axes. Each free direction contributes $n$ and each confined direction $O(\sqrt n)$, giving $O(n^2)$. In the second region $u_i(1-4u_i)=\sin^2(p_i)/16$, so the corresponding corner sum is $O(n^{3/2})$. These estimates follow by bounding sine below by a constant times distance to its zero set and comparing the grid sum with an integral. Conversely, along a fixed axis with its axial coordinate in $[1,2]$, take both transverse deviations at most $n^{-1/2}$. There are at least $c n^2$ grid points for large $n$, each with one exponent at most $\log\rho+O(1/n)$. All positive-$t$ terms have the same sign. Negative-$t$ terms sum to $O(n^3\,9.38^{-n})$ before the factor $8n^2$. Equation (4) proves (1). All comparison constants here are absolute for the stated one-step map.

## Scope and next estimate

This gives the exact rate of a winding correction in a flat Gaussian determinant. It is not a physical mass. For each fixed side in the range of the one-step expansion, an $O_n(\beta^{-1})$ curvature error gives the same sign at sufficiently large $\beta$ depending on $n$. Such an error alone cannot preserve the exponentially small signal uniformly in $n$. Even a sharp interacting winding bound would still require control across scales and a physical-time estimate on the centered observable of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64), equation (6), with the UV, volume and selection limits in that order.

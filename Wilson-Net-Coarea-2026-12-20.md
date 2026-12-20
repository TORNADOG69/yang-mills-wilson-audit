# Net constrained Wilson density on a horizontal long wave

20 December 2026. Base 9179cb5. Follow-up to [#59](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/59), [#173](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/173), [#222](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/222) and the MBE hypotheses in [#232](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/232). This is an exact finite Wilson test. It distinguishes the density in one concrete chart, the density relative to quotient Riemannian volume, and the Bakry–Émery tensor.

Use unit quaternions with angle norm, so $[X,Y]=2X\times Y$ and $S=\sum_p(1-\operatorname{Re}U_p)$ once per positive square. The weight is $e^{-\beta S}$. A change to the metric $-\mathrm{Tr}(X^2)$ doubles squared lengths. All directional derivatives below use the displayed velocities.

## 1. One actual fiber

Block an $L^4$ periodic torus, $L=2^n\ge 8$, to one site by the **iterated** normalized mean of sixteen paths. Each goes from a block origin to its offset in order $1,2,3,4$, advances two in the link direction, and reverses the translated path. Write $C$ for the final four links and $J=dC$ in frames $\dot U=uU$. Work locally at identity in $F=C^{-1}(I)$, using the coarea disintegration on the regular patch. No assertion that all other preimages are regular is necessary. The gauge group divided out is pinned at the final vertex 0. Residual global conjugation is retained.

Take a unit imaginary quaternion $T$ and
$$
 v_1(x)=T\cos(2\pi x_2/L)/L,\quad v_{\mu\ne1}=0,\qquad U(t)=\exp(tv).
$$
Then $C(U(t))=I$ exactly near zero. Indeed if the commuting angle profiles along directions 1 and 2 are $a(s),b(s)$ at transverse coordinate $s=x_2$, one step gives
$$
 a'(j)=a(2j)+a(2j+1),\qquad
 b'(j)=b(2j)+b(2j+1)+(a(2j)-a(2j+2))/2.
$$
For the first direction the two phases $2a(2j),2a(2j+1)$ have normalized mean at their midpoint. For direction 2, the outward and return segments in direction 1 contribute the indicated difference when the first bit is one. The bit in direction 2 merely shifts the intermediate straight segment within a telescoping path. Other outputs are identity. Each profile sum is preserved and initially zero. Midpoints are on the positive branch for small $t$.

This is a product geodesic, horizontal for the pinned action at every $t$ by commuting covariant divergence zero. Thus it is a geodesic in the fiber and in its Riemannian quotient. At zero $J$ is $L$ times the link mean in each direction: the teeth are final gradients, zero at a single periodic site, and the straight product averages a full cube followed by an independent interval. Hence $JJ^*=L^{-2} I_{12}$ there. The constrained action has zero multiplier here since $dS=0$ and $J$ is onto. Its full second derivative is
$$
 W=S''(0)=\|dv\|^2=2L^2\sin^2(\pi/L),\qquad
 N=\|v\|^2=L^2/2.                                                  \tag{1}
$$
Here and below $d$ denotes the ordinary forward lattice exterior derivative. The tangent is nonzero after removing gauge modes.

## 2. A single chart with all determinant terms

Use link logarithms $X$, impose $d^*X=0$ (omit the redundant equation at 0), and write $X=z+m/L$ with $z$ mean zero on that linear slice and $m$ constant per direction. Use Lebesgue volume on $z$ in an orthonormal basis. The equation $G(z,m)=\log C(\exp X)=0$ determines $m$ locally since $G_m(0,0)=I$. On the test line $z=tv$ it gives $m=0$. In this convention the negative log of the fiber density up to a constant is
$$
 V_{\rm chart}=\beta S-2\sum_e\log(\sin|X_e|/|X_e|)
              -\log|\det M(X)|+\log|\det G_m| .                    \tag{2}
$$
Here $M$ is the derivative of the gauge condition along the pinned gauge group. To see the signs, insert the local gauge delta function times its orbit derivative determinant into Haar integration, then eliminate the linear gauge rows. The latter linear elimination has a constant Jacobian. The remaining target delta function eliminates $m$ with factor $1/|\det G_m|$, since target Haar in log coordinates at zero is a constant. The first product is exactly link Haar in log coordinates. No other induced volume determinant is to be multiplied into (2).

Use the gauge convention $g_x^{-1}U_{xy}g_y$. With $\Sigma\chi=\chi_y+\chi_x$, the two Baker–Campbell–Hausdorff differentials give
$$
 M(tv)=d^*\left(d+\tfrac t2\operatorname{ad}_v\Sigma+
                    \tfrac{t^2}{12}\operatorname{ad}_v^2 d\right)_{\rm pin}+O(t^3).
$$
The row restriction to nonroot sites is understood. Indeed the initial and final endpoint variations in log coordinates are $-\chi_x+\tfrac12[X,\chi_x]-\tfrac1{12}[X,[X,\chi_x]]$ and $\chi_y+\tfrac12[X,\chi_y]+\tfrac1{12}[X,[X,\chi_y]]$ through second order. Thus $M_0$ is the positive pinned Laplacian, $M'_0$ is symmetric (off-diagonal blocks are transposes and the skew diagonal vanishes by $d^*v=0$), and $M''_0\le0$. In particular
$$
 V_{\rm chart}''(0)=\beta W+\tfrac23 N+
 \operatorname{tr}[(M_0^{-1/2}M'_0 M_0^{-1/2})^2]
 -\operatorname{tr}(M_0^{-1}M''_0)+(\log|\det G_m|)''(0)
 \ \ge\ \beta W+\tfrac23 N-O(1).                                 \tag{3}
$$
For the bounded term, the local log block map has linearization $B$ and a quadratic analytic remainder in supremum norm, uniformly for complex inputs near identity. Normalize by the analytic square root of the bilinear quaternion norm. The bound $\|B^j\|_{\infty\to\infty}\le c2^j$ follows by expanding at the first tooth as in #222 (5). A straight prefix of length $i$ costs $2^i$, and all later steps on its tooth gradient just restrict the scalar. Thus initial logs bounded by $\rho/L$ give level-$j$ logs at most $c'\rho 2^j/L$ for small absolute $\rho$: the propagated quadratic errors sum to at most $c(c')^2\rho^2(2^j/L)^2$. Apply Cauchy on a fixed complex ball in $(t,m)$ to $G(tv,m)$ and use $G_m(0,0)=I$. This proves the bound, including differentiation of the full iterated mean.

**Chart obstruction.** A bound $|V_{\rm chart}''-\beta W|\le c\beta W$ with constant uniform in $L,\beta$ fails if $L^2/\beta\to\infty$. This is already a failure at weight zero in an exponential-weight norm. The sign in (3) alone would help a lower bound.

## 3. Intrinsic quotient calculation, with a different reference volume

We now use the quotient Riemannian volume on $F/\mathcal G_{\rm pin}$, without any of the chart factors from (2). The negative log density is
$$
 V_Q=\beta S+\tfrac12\log\det(JJ^*)-
                 \tfrac12\log\det(\nabla_U^*\nabla_U)_{\rm pin}.     \tag{4}
$$
Indeed the coarea divisor on $F$ is $\sqrt{\det JJ^*}$, and the volume of a pinned orbit is a constant times the square root of the displayed gauge Gram determinant. Pinned action is free by connectivity. $\nabla_U\chi=\operatorname{Ad}(U_{xy})\chi_y-\chi_x$. This calculation and (2) use two explicitly different base volumes. Their logarithmic Hessians cannot be added.

The second derivative of the middle term is $O(1)$. Here is a uniform estimate including derivatives in directions other than $v$ in the rows of $J$. Start any terminal unit covector and pull back through the transposed single-step differentials. At the final identity every covector has zero covariant divergence, and this persists at every step by endpoint covariance. At level $j$ the differential is
$$
 A-\nabla_{j+1} h + O(|t|2^j/L)
$$
in each bounded stencil, by the analytic estimate of §2. Here $A$ is the flat straight part, and $h$ is the flat scalar average along the outward teeth. Using the output covariant gradient instead of the flat gradient changes the error by the indicated order. Its transpose gradient drops out. The straight adjoint costs $2/16$ in link supremum norm because each slot uses one translated tiling of the cube. Hence each pulled-back column has supremum at most
$$
 \prod_{j<n}(1/8+c|t|2^j/L)\le c' L^{-3}.
$$
The proof holds in a fixed complex disk by analytic continuation of covariance and use of bilinear transposes. Thus each of the twelve columns has counting norm $O(1/L)$ there and so do the first two derivatives at zero. Since $L^2 JJ^T=I$ at zero this proves the stated bound.

### The pinned orbit determinant

The color along $T$ contributes a constant. The other two real colors give the realification of one complex magnetic Laplacian $H(t)$ with phases $e^{it a_x}$ on direction 1 and
$$
 a_x=2\cos(2\pi x_2/L)/L,\qquad A_2=\sum_x a_x^2=2L^2.
$$
Consequently half the real log determinant in (4) is $\log\det H_{\rm pin}$ plus a constant. Let $G$ now denote the convolution kernel of the mean-zero inverse of the scalar ordinary Laplacian on the full torus. In Fourier variables $k=2\pi m/L$ its multiplier is $1/\ell_k$ for $k\ne0$, zero at 0, where $\ell_k=4\sum_i\sin^2(k_i/2)$. The pinned Green kernel, extended by zero through the root, is
$$
 P(x,y)=G(x-y)-G(x)-G(y)+G(0).
$$
This follows by applying the Laplacian away from the root and checking zero boundary values. Write $H',H''$ for the unpinned derivatives at zero. With $T_\pm$ the two shifts in direction 1, $H'=-i a_x(T_+-T_-)$ and $H''=a_x^2(T_++T_-)$. They give
$$
\begin{aligned}
 (\log\det H_{\rm pin})''&=\operatorname{tr}(P H'')-
                              \operatorname{tr}(P H' P H'),\\
 \operatorname{tr}(P H'')&=2(G(0)+G(e_1))A_2-4\sum_x a_x^2 G(x).
\end{aligned}
$$
The last sum is $2/(L^2\ell_{2p})=O(1)$ with $p=(2\pi/L)e_2$. In the quadratic trace all rank corrections to $G$ drop since $H'$ kills constants on both sides. In the orthonormal Fourier basis $H'$ shifts by $\pm p$ with coefficients $2\sin k_1/L$. Thus the quadratic trace is
$$
 \frac4{L^2}\sum_{k,\pm}^{\prime}
 \frac{\sin^2 k_1}{\ell_k\ell_{k\pm p}}
 \le \frac8{L^2}\sum_{k\ne0}\frac{\sin^2 k_1}{\ell_k^2}
 \le G(0)A_2 .
$$
The prime omits zero denominators. Use the arithmetic mean of the two reciprocal squares, translation preserving $k_1$, then coordinate symmetry and $\sum_i\sin^2 k_i\le\ell_k$. Finally $G(0)-G(e_1)=(1-L^{-4})/8$ and $G(0)\ge (1-L^{-4})^2/8$ by Cauchy–Schwarz. Thus $G(0)+2G(e_1)\ge 1/10$ for the sizes considered. In particular
$$
 \operatorname{Hess}V_Q[v,v]\le \beta W-A_2/10+O(1).               \tag{5}
$$
Dropping the pin correction would change the leading answer.

**Intrinsic obstruction.** For $L^2/\beta\to\infty$ this refutes even a nonnegative uncorrected lower bound for the intrinsic quotient potential Hessian. It does not refute the Bakry–Émery hypothesis. There is no sign paradox between (3) and (5): the quotient volume density in linear chart coordinates is not constant.

## 4. Why this mode does not defeat the Ricci-corrected test

In fact on this direction the corrected tensor is bounded **below** by $\beta W+2N-O(1)$. To see this, first stay on $F$ with its induced metric and $V_F=\beta S+\frac12\log\det JJ^*$. The ambient product of unit three-spheres has Ricci $2N$ on $v$. Removing the twelve normal directions from the sectional sum costs at most $12\|v\|_\infty^2$ by the product curvature formula. At identity the mean curvature vector of $F$ vanishes by global conjugation symmetry: the normal space is four copies of the adjoint representation with no invariant vector. In the Gauss equation the other loss is $\sum_j\|\mathrm{II}(v,e_j)\|^2$ for an orthonormal fiber basis. Differentiating the constraint shows this is at most $L^2\|\nabla_v J\|_{\rm HS}^2$ since the nonzero singular values at zero are $1/L$. The column estimates of §3 give $O(1)$ after this multiplication: changing the input frames to parallel ones contributes at most $O(\|v\|_\infty/L)$ per column, and the output field is constant on the curve.

For completeness, the weighted Laplacian on $F$ with drift $-\nabla V_F$ takes lifted quotient functions to lifts of the quotient weighted Laplacian with (4). This follows by testing against invariant functions, integrating along orbits, and using horizontality of their gradients. Apply the Bochner identity on both spaces to a local quotient function of gradient $v$ and vanishing Hessian at the point. The left sides, formed from the weighted Laplacian and gradient pairings, agree. On $F$ the squared norm of the lifted Hessian is nonnegative. Hence the corrected quotient tensor dominates the corrected tensor upstairs on this direction. Equations (1) and §3 give the claimed bound. This argument concerns one direction at one field. It gives neither a uniform fiber curvature bound nor its weighted version on all admissible fields.

## Unresolved step

The example computes net density Hessians, including constraint elimination, exactly up to bounded terms controlled analytically, on a nonlinear one-block family. It excludes treating all Jacobians together as a uniformly small perturbation in these ordinary Hessian comparisons. It does not establish a failure of the filtered shear inequality. In particular a proof for the registered source needs estimates on the two conditional covariances relative to the same filtered denominator at fixed physical step, and the ordered mesh, period and phase arguments of #64 and #210.

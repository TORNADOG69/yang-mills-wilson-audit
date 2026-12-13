# A Wilson magnetic determinant with an explicit logarithmic coefficient

13 December 2026 · [Audit base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

This calculation takes a large-box limit of the **Gaussian fluctuation determinant** at two stationary points of the actual periodic isotropic Wilson action. The background is chosen to avoid negative charged modes. We obtain the logarithm directly from the lattice link Hessian and the area of a random walk bridge. No beta function or continuum heat coefficient is assumed.

## 1. Stationary points and claim

On a periodic four-torus of side $L$ in lattice steps take $S=\sum_p(1-\Re U_p)$ for unit quaternions. In axes 1 and 2 use the links

$$
 U_2(x)=e^{i b x_1},\qquad U_1(x)=
 \begin{cases}
 e^{-i L b x_2},& x_1=L-1,\\
 1,&\text{else},
 \end{cases}
 \qquad b=2\pi/L^2.
$$

Here $i$ is a fixed quaternion unit. Both other link directions have constant value $e^{i\pi/(2L)}$. Compare with $b=0$ keeping these last two directions. The $(1,2)$ plaquettes all equal $e^{i b}$, including at the double seam. All others are one. The backgrounds are stationary. The first variation along $i$ telescopes by constant flux, and perpendicular variations have zero real trace in each plaquette. The action difference is $L^4(1-\cos b)=2\pi^2+O(L^{-4})$.

Write $\phi=2b$ for the charged angle. Identify the transverse colors $j,k$ with one complex coordinate by $u j+v k\leftrightarrow u+iv$. Let $T_l$ denote forward translation by one with parallel transport in this color plane. Thus $T_1T_2=e^{i\phi}T_2T_1$ and other pairs commute. In directions 3 and 4 the charged holonomies are both $-1$. All links themselves are periodic SU(2) links. Write

$$
 D_l=T_l-I,\quad D=(D_l)_l,\quad \Delta=D^*D,\quad
 M=S''_{\rm ch}+DD^* ,
$$

where $S''_{\rm ch}$ is the Hessian in charged left-link coordinates (ordinary second derivative, without $\beta$). Subscript zero denotes the comparison at zero magnetic field.

For large enough $L$, $M$ is positive with $c\Delta I_4\le M\le C\Delta I_4$. With complex determinants on charged spaces,

$$
 \mathcal D_L=
  \log\frac{\det M}{\det M_0}
 -2\log\frac{\det\Delta}{\det\Delta_0}
                 =-\frac{22}{3}\log L+O(1).                       \tag{1}
$$

The neutral color contributes only $O(1)$ to the difference with its common zero modes removed. The constants are uniform in $L$ along this sequence. The two twists are part of the comparison. Removing them can affect stability.

To see the determinant powers, in charged variables $D$ is injective and gauge invariance at stationarity gives $S''_{\rm ch}D=0$. Integrating on the orthogonal complement of the gauge orbit gives a factor inverse to the complex transverse determinant. Dividing the tangential Lebesgue element by the Haar Lie-algebra element gives $\det\Delta$ in these two real colors. Finally $DD^*$ on the gauge range has determinant $\det\Delta$. Thus the negative log fluctuation factor is $\log\det M-2\log\det\Delta$ up to common constants. The constrained calculation must still account for the coarse density.

## 2. Exact Wilson quadratic form

Only the charged $(1,2)$ face needs special treatment. Write $u,v$ for the two link components and $z=e^{i\phi}$. In the product of four varied links, move the exponentials to the left. Their successive tangent fields are

$$
       x=(u,T_1 v,-z T_2 u,-z v).
$$

Use the complex inner product conjugate-linear in the first variable and sum over sites. Direct multiplication of quaternions gives the face contribution

$$
 \cos b\,\left\|\sum x_l\right\|^2
       +2\sin b\sum_{l<m}\Im\langle x_l,x_m\rangle .              \tag{2}
$$

Indeed the $i$ component of the product of two transverse imaginary quaternions is the imaginary part of the conjugate product in this identification. Other faces give $\|D_l a_m-D_m a_l\|^2$. On neutral colors the only change from zero field is the factor $\cos b$ on this face. Thus on the neutral transverse space excluding harmonics the absolute log determinant change is bounded by $C L^4 b^2=O(1)$.

Set $\mathcal L=\Delta I_4$, $Q=M-\mathcal L$. Define the constant Hermitian spin matrix $J$ by $J_{12}=-2i\phi,\ J_{21}=2i\phi$, all other entries zero. We use

$$
 \|Q\|\le C\phi,\qquad \|(Q-J)a\|\le
 C\phi\|\mathcal L^{1/2}a\|+C\phi^2\|a\| .                        \tag{3}
$$

For the ordinary covariant curl squared plus $DD^*$, the off-diagonal block $(1,2)$ is $[D_1,D_2^*]=(e^{-i\phi}-1)T_2^*T_1$, yielding $-i\phi$ to leading order with the stated error. To pass to (2), the change in the sum of the four $x_l$ is $-(z-1)(T_2 u+v)$. Its linear cross term with the ordinary curl has at least one difference operator. In the sine term putting $z=1,T_1=T_2=I$ in the coefficient gives $4\sin b\,\Im\langle u,v\rangle$, another off-diagonal $-i\phi$ to first order. Every discarded shift in the order-$\phi$ coefficients costs a difference by telescoping a bounded product of unitaries ($\|D_l^*w\|=\|D_l w\|$). The cosine correction is $O(\phi^2)$. These expansions prove (3) at the operator level.

We will also need the diagonal parts of $Q$. For $u$ alone (2) is $2\cos b\|u\|^2-2\Re(e^{ib}\langle u,T_2u\rangle)$, and for $v$ alone replace the inner product by $\langle T_1 v,v\rangle$. Subtract the corresponding zero-angle forms **with these same transports**. Thus the diagonal correction is $(\cos b-1)D_l^* D_l$ plus a signed $2\sin b$ times $(T_l-T_l^*)/(2i)$ for $l=2,1$ respectively. The latter has zero trace against $\Delta^{-1}$. Indeed reversing both plane axes preserves the uniform flux and the elementary holonomies at the origin, so the pulled-back abelian connection differs by a periodic gauge. To check this, divide the two abelian link systems. The quotient is flat with trivial periods, so path products give the required gauge. This unitary symmetry preserves $\Delta$ and interchanges $T_l,T_l^*$ for both plane axes. Consequently

$$
           |\operatorname{Tr}(\mathcal L^{-1} Q)|\le C L^4 b^2.    \tag{4}
$$

## 3. Stability

The perpendicular directions alone give $\Delta\ge8\sin^2(\pi/(2L))$. In addition a normalized scalar vector with $h=\|D_1 w\|^2+\|D_2 w\|^2$ satisfies

$$
 h\ge|\langle w,[D_1,D_2]w\rangle|
   \ge 2\sin(\phi/2)(1-\sqrt{2h}).
$$

The first inequality is Cauchy–Schwarz with the adjoint norm equality. The second uses the magnetic commutator and $\|(T_2T_1-I)w\|\le\sqrt{2h}$. Splitting at $h=2\phi$ gives $h\ge\phi-O(\phi^{3/2})$. Hence

$$
 \Delta\ge (2\pi^2+4\pi-o(1))L^{-2},\qquad
                 \|J\|=8\pi L^{-2}.
$$

Since $2\pi^2>4\pi$, the spin term is strictly below the scalar floor with uniform relative margin for large $L$. The form error in (3) divided by $\langle a,\mathcal L a\rangle$ is $O(L^{-1})$. This proves the comparison in Section 1.

## 4. Scalar heat traces and the bridge area

We derive the required estimates with $t$ in lattice units. The scalar semigroup is the continuous-time nearest-neighbor walk, rate one in each signed direction, weighted by its parallel transport. This follows by expanding $e^{-8t}\exp(t\sum_l(T_l+T_l^*))$. In the trace lift the walks to $\mathbb Z^4$. Those with zero displacement have magnetic phase $\exp(i\phi A)$, where $A$ is the signed projected area $\sum X_1\,\Delta X_2$ along the walk. This follows by peeling off elementary squares, or by the axial gauge on the cover. The perpendicular twists drop out of these paths.

Let $p_t$ be the one-axis return probability on the line. For $1\le t\le L^2$ the contribution of all nonzero windings to either trace in absolute value is at most

$$
                C L^4 t^{-2} e^{-L/\sqrt t}.                       \tag{5}
$$

Indeed in the one-dimensional Fourier integral with multiplier $e^{-2t(1-\cos k)}$ shift the contour by $\pm i/\sqrt t$ for displacement $m$, gaining $e^{-|m|/\sqrt t}$ at cost bounded by a constant times the Gaussian integral $t^{-1/2}$. Multiply in four directions and sum the nonzero period vectors. For $0<t<1$ a winding needs at least $L$ jumps, so the Poisson series gives an integrated $O(1)$ error even with weight $L^4/t$. For $t\ge L^2$ both traces are bounded by $C e^{-c(t-L^2)/L^2}$ by the gap of the perpendicular directions and the return bound at $L^2$.

The Fourier integral also gives $p_t=(4\pi t)^{-1/2}(1+O(t^{-1}))$ for $t\ge1$, and the probability at displacement one differs by $O(t^{-3/2})$. For the first estimate replace $2(1-\cos k)$ on $[-\pi,\pi]$ by $k^2$ with integrated error at most $Ct\int k^4e^{-ct k^2}dk$. For the second insert $1-\cos k$.

Condition on zero displacement. Let $m,n$ be the numbers of horizontal and vertical jumps in the first two axes. These are independent even counts. Conditional on them each axis has uniformly permuted balanced signs and the two streams interleave uniformly. Then

$$
              \mathbb E(A^2\mid m,n)=mn/12,\qquad
              \mathbb E(A^4\mid m,n)\le C m^2 n^2.                \tag{6}
$$

To verify the second moment, take the horizontal bridge heights $H_r$ after $r=0,\ldots,m$ horizontal steps and let the vertical steps occupy the $m+1$ gaps. For fixed heights $h_j$ at the $n$ vertical jumps, averaging their signs gives $\sum_{j<k}(h_j-h_k)^2/(n-1)$ for $n>1$. A uniformly chosen pair of distinct vertical steps has unordered gap indices uniform on $0\le r\le s\le m$ by deleting the other vertical steps. The mean squared horizontal increment is $(s-r)(m-s+r)/(m-1)$ for $m>1$ by the balanced signs. Its average over these pairs is $m/6$, by summing over $s-r$. This gives (6), including zero counts separately. For the fourth moment generate balanced signs by a uniform pairing with independent opposite signs in each pair. A linear combination with coefficients $h_j$ then has fourth moment at most $12(\sum h_j^2)^2$ by expanding independent signs. Apply this first to vertical signs and then to the horizontal heights to get the claimed bound.

The conditional horizontal count has mean $2t\,p_t(1)/p_t$ by distinguishing a jump in the Poisson expansion, where $p_t(1)$ denotes displacement one. Its second factorial moment is bounded by $(2t)^2$ by distinguishing two jumps and using that the return probability dominates all transition probabilities in the Fourier integral. Thus on the bridge $\mathbb E A^2=t^2/3+O(t)$ and $\mathbb E A^4\le C t^4$ for $t\ge1$. At $t<1$, the second moment is $O(t^2)$ by the same count bound.

Writing $P_\phi(t)=\operatorname{Tr}e^{-t\Delta}$, symmetry and the cosine Taylor remainder now give on $[1,L^2]$

$$
 P_\phi(t)-P_0(t)=
  L^4 p_t^4[-\phi^2 t^2/6+O(\phi^2 t+\phi^4 t^4)]
                 +O(L^4t^{-2} e^{-L/\sqrt t}).
$$

Integrate the negative difference against $dt/t$ for the log ratio, and integrate $P_\phi(t)t\,dt$ for the inverse square trace. In the latter the magnetic correction is $O(L^4)$ since $\phi L^2$ is fixed. The short-time, winding and large-time estimates above control both endpoints. This proves

$$
 \log\frac{\det\Delta}{\det\Delta_0}
    =\frac{L^4\phi^2}{48\pi^2}\log L+O(1),\qquad
 \operatorname{Tr}\Delta^{-2}=\frac{L^4}{8\pi^2}\log L+O(L^4).
$$

Likewise integrating $P_\phi(t)t^{s-1}/\Gamma(s)$ gives $O(L^4)$ for $s=1,3/2$ and $O(L^6)$ for $s=3$.

## 5. Vector determinant

Set $X=\mathcal L^{-1/2}Q\mathcal L^{-1/2}$. Its spectrum stays in a compact subset of $(-1,\infty)$ by Section 3. Thus the error in $\operatorname{Tr}\log(1+X)$ after the quadratic term is bounded by $C\operatorname{Tr}|X|^3=O(1)$. Indeed $-C\phi\mathcal L^{-1}\le X\le C\phi\mathcal L^{-1}$ bounds positive and negative eigenvalue lists separately by min-max, and $\phi^3 \operatorname{Tr}\Delta^{-3}=O(1)$. The linear term is bounded by (4).

In the quadratic trace replace $Q$ by $J$. For $E=Q-J$ we have $\|E\mathcal L^{-1/2}\|\le C\phi$ by (3) and the scalar floor. The term with two errors is bounded by $C\phi^2\operatorname{Tr}\mathcal L^{-1}$. The cross term is bounded by $C\phi^2\operatorname{Tr}\mathcal L^{-3/2}$ by cyclicity and commutation of $J$ with $\mathcal L$. Both are $O(1)$. Since the color-plane spin block has eigenvalues $\pm2\phi$,

$$
 \log\det M=4\log\det\Delta -4\phi^2\operatorname{Tr}\Delta^{-2}+O(1).
$$

At zero field $M_0=\Delta_0 I_4$ exactly. Combining gives (1), since $L^4\phi^2=16\pi^2$ and $2/48-4/8=-11/24$.

## 6. Scope

This is a statement about the large-$L$ behavior of the quadratic stationary contribution. Relative to the classical cost $2\pi^2$, the logarithmic correction is $-11/(3\pi^2)$ per unit of $\log L$. The calculation does not identify the full partition integral with that contribution at the running physical coupling. It supplies no infrared decay bound or mass gap.

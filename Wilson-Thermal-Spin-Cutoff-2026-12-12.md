# A spin cutoff for periodic Wilson traces with controlled relative error

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

This estimate concerns the **original Haar spin decomposition of states on a time slice**, including the two spatial half weights. It does not cut off just the diagonal temporal convolution. It permits a finite-dimensional compression of centered periodic transfer words before taking any vacuum limit. There is no statement that the resulting finite matrices have a uniform mass gap.

## 1. Joint spin estimate

Consider isotropic $\mathrm{SU}(2)$ Wilson coupling $\beta>0$ on a periodic four-dimensional rectangular lattice, with each spatial side at least three. Let $V$ be the number of spatial sites, $d=3V$ the number of spatial links. On the full spatial Haar space write $A$ for the physical transfer extended by zero off gauge invariants. It has the spatial half weights, the temporal product convolution and the commuting projection induced by integrating over time links. Normalize $T=A/\kappa$ by its largest eigenvalue. Its kernel is pointwise positive, and the operator is positive semidefinite and trace class by the Wilson character expansion. The Schatten norms below use unnormalized traces.

Let $m_e$ be twice link spin, with multiplicity $(m_e+1)^2$ in the single-link Haar space. For distinct links $e\in S$ take positive integer thresholds $r_e$ and let $Q_S$ project onto $m_e\ge r_e$ simultaneously on $S$. All spin-label projections commute with gauge transformations and spatial center twists. The results below use the **full periodic trace** with no twist. Define

$$
 I_\beta(r)=\sup_{t\ge0}\{rt-2\beta(\cosh(4t)-1)\}
 =\frac r4\operatorname{arsinh}\frac r{8\beta}
 -2\beta\left(\sqrt{1+\left(\frac r{8\beta}\right)^2}-1\right).
$$

For every integer $n\ge1$ and also $n=\infty$,

$$
 \boxed{\displaystyle
 \|T^{1/2} Q_S T^{1/2}\|_n
 \le \|T\|_n\prod_{e\in S}\min(1,4e^{-I_\beta(r_e)}).} \tag{1}
$$

An elementary version is $I_\beta(r)\ge\min(r^2/(128\beta),r/8)$, by using $t=\min(r/(64\beta),1/4)$ and $\cosh u-1\le u^2$ for $0\le u\le1$. The constants in (1) have no dependence on side lengths, $n$ or a spectral threshold. The estimate at infinity gives the bound on $\langle f,Q_S f\rangle$ for unit vectors of energy at most $\Lambda$ after multiplying the product by $e^{a\Lambda}$, via inversion of $T^{1/2}$ on that window. It applies there also to a neutral subspace or any superposition inside the window. For finite $n$, Hölder against $T^{n-1}$ gives the same product bound on $\operatorname{Tr}(Q_S T^n)/\operatorname{Tr} T^n$ without the cutoff factor.

## 2. Imaginary left rotations

Choose a real unit color axis $v_e$ and $t_e\ge0$ on each link, zero parameter off $S$. Use the real left rotation on a link by $\exp(i\theta v_e\cdot\sigma)$. The weights in spin $m/2$ are $-m,-m+2,\ldots,m$ for this convention. Write $L$ for the product of the imaginary rotations with eigenvalues $e^{t_e j_e}$ on the corresponding weight spaces. It is a positive unbounded operator when some $t_e>0$.

On finite representation polynomials the matrix elements of $LTL$ are those of a continuous kernel $B$. Obtain it by replacing the two arguments of the kernel of $T$ by opposite imaginary left rotations, with the same axes. Indeed for real rotations the operator with a rotation on each side has these opposite changes of variables by Haar invariance. Continue the matrix elements analytically, using that every plaquette has holomorphic weight
$\exp[-b(1-\operatorname{Tr}U_p/2)]$ on determinant-one complex matrices with $b=\beta$ or $\beta/2$. On the compact integration domain at bounded imaginary shifts the integrands are uniformly bounded. The real defining trace of $\mathrm{SU}(2)$ requires no conjugate variable in this extension. This argument establishes the kernel identity as a form on finite polynomials. It does not require that $L$ preserve physical states.

The comparison with the original positive kernel is

$$
 |B(x,y)|\le e^{C(t)}T(x,y),\qquad
 C(t)=\beta\sum_e\{\cosh(4t_e)-1+\cosh(2t_e)-1\}. \tag{2}
$$

For a given face, multiply every imaginary parameter by a common complex number $z$. Its normalized trace as a function of $z$ is of the form $\sum_j c_j e^{b_j z}$, with real $|b_j|\le s$, where $s$ is the sum of the participating rotation magnitudes, counted with multiplicity. For imaginary $z$ the face is unitary. More precisely the absolute change in the **real part** of the normalized trace from $z=0$ to $z=1$ is at most $\cosh s-1$. To prove it, expand the ordered product of the exponentials and the fixed unitary factors in powers of $z$. The absolute value of the coefficient of degree $k$ after normalized trace is bounded by $s^k/k!$ by the multinomial formula and operator norms. Odd coefficients are purely imaginary because the trace is real for imaginary $z$. This proves the difference estimate, including when the original trace is negative.

A temporal face has $s=2t_e$, including the two rotations on its corresponding spatial link, irrespective of the gauge variables integrated over. For a spatial face use
$\cosh(\sum_{e\in p} t_e)-1\le\frac14\sum_{e\in p}(\cosh(4t_e)-1)$.
Each spatial link meets four spatial faces and there are two half weights. Summing proves (2) before integrating out the time links and hence afterwards.

The kernel $B$ defines a positive semidefinite operator by the finite-polynomial form and density. It is trace class by continuity and positivity on the compact space (Mercer's theorem). Hence by the trace integral for each positive integer $n$,

$$
 \|B\|_n\le e^{C(t)}\|T\|_n .
$$

This follows by taking absolute values around the cyclic product. For $n=1$ use the diagonal integral, and for $n=\infty$ take the limit or use pointwise domination.

## 3. Averaging and the placement of the projection

Let $R$ cut off every spin label at a common finite value $M$. It commutes with $L$. The two positive operators

$$
 T^{1/2} R L^2 R T^{1/2},\qquad R B R
$$

have the same nonzero eigenvalues, by the two product orders of $R L T^{1/2}$ and its adjoint. Thus the first has Schatten norm at most $e^{C(t)}\|T\|_n$. Average it over the independent uniform color axes. By irreducibility the average replaces $L^2$ within $R$ by the multiplier $\prod_e w_{m_e}(t_e)$ where

$$
 w_m(t)=\frac1{m+1}\sum_{j=-m,-m+2,\ldots,m} e^{2tj}
 \ge \tfrac14 e^{tm}.
$$

At least $(m+1)/4$ weights are at least $m/2$. Also $w_m\ge1$ by convexity. The same norm bound holds for the average by the triangle inequality. Comparing positive operators on $Q_S R$ and using eigenvalue monotonicity gives

$$
 \|T^{1/2}Q_S R T^{1/2}\|_n\le
 4^{|S|}e^{C(t)-\sum_{e\in S} t_e r_e}\|T\|_n .
$$

The limit $M\to\infty$ is justified even in trace norm since $T^{1/2}$ is Hilbert–Schmidt. Now $C(t)\le2\beta\sum_e(\cosh(4t_e)-1)$. Optimize separately on each link and discard any constraints with cost exceeding one by inclusion of projections. This proves (1). Neither the unbounded rotations nor noninvariant states occur in the final inequality.

## 4. A finite matrix at fixed physical time

Let $P$ retain $m_e<r$ everywhere, $Q=I-P$ and $\delta=\min(1,4d e^{-I_\beta(r)})$. By the union bound for commuting projections and (1),

$$
 \|T^{1/2}Q T^{1/2}\|_n\le\delta\|T\|_n,\qquad
 \|QT^{1/2}\|_{2n}\le\sqrt\delta\,\|T\|_n^{1/2}. \tag{3}
$$

Use $n$ time steps. Let $F_1,\ldots,F_n$ be bounded physical slice operators extended to the full space by zero or by a bounded extension of the same norm preserving the physical space and its orthogonal complement. For identities take the full identity. Define

$$
 W=\frac{\operatorname{Tr}\prod_{j=1}^n(T F_j)}{Z},\quad Z=\operatorname{Tr}T^n,\qquad
 W_P=\frac{\operatorname{Tr}_P\prod_{j=1}^n((PTP)(P F_jP))}{Z_P},\quad
 Z_P=\operatorname{Tr}_P(PTP)^n .
$$

The compression can equivalently be taken on the physical part of $P$. The denominator is positive since the constant is retained. If $k$ slots carry insertions, all other $F_j=I$, then

$$
 0\le 1-Z_P/Z\le n\delta,\qquad
 \boxed{\displaystyle
 |W-W_P|\le [2n\delta+2k\sqrt\delta]\prod_j\|F_j\| .} \tag{4}
$$

Indeed the numerators are traces of products with respective factors $T^{1/2}F_jT^{1/2}$ and $T^{1/2}P F_j P T^{1/2}$ by cyclicity. Each has Schatten $n$ norm at most $\|F_j\|\|T\|_n$. For an identity the difference costs $\delta\|T\|_n$ by (3). For a general insertion use $F-PFP=QF+PFQ$ and Schatten Hölder at $2n$ to get $2\sqrt\delta\,\|F\|\|T\|_n$. Telescoping and dividing by $Z$ proves the numerator comparison. Apply the identity-only bound to the denominator, using also $0\le T^{1/2}PT^{1/2}\le T$. Finally $|W_P|\le\prod_j\|F_j\|$ by trace Hölder on the compressed space, giving (4) without a small-denominator hypothesis. A scalar renormalization of $PTP$ cancels in $W_P$.

For two disjoint groups of insertions $A,B$ with a total of $k$ marked slots the connected expectation $W(AB)-W(A)W(B)$ differs from the analog with **its own** compressed means by at most

$$
 (6n\delta+4k\sqrt\delta)\prod_{j\text{ marked}}\|F_j\|.
$$

Use (4) three times and the norm bounds on each expectation. This compares centered periodic quantities directly without a trace-to-vacuum interchange. A finite linear combination of such words pays the corresponding sum of absolute coefficient-weighted bounds. A general function of an entire path need not have a convenient decomposition of this kind.

For instance, with $0<\epsilon<1$ and $B_0=\max(1,\prod_{j\text{ marked}}\|F_j\|)$, choose

$$
 L=\log\big(4d [10(n+k)B_0/\epsilon]^2\big),\qquad
 r=\left\lceil\max(\sqrt{128\beta L},8 L)\right\rceil .
$$

Then the connected error is at most $\epsilon$. This applies to any prescribed $n$ including $n$ of order a fixed physical period divided by the mesh. It requires no relation between $\beta$ and that mesh. The constants allow cutoff-dependent bounded insertions if their norms are included. The rank on the physical space is at most

$$
 \left(\sum_{m=0}^{r-1}(m+1)^2\right)^{2V+1}.
$$

Indeed restriction to identity on a spanning tree is injective on invariant finite representation polynomials, by the gauge action and continuity. The remaining $3V-(V-1)$ links retain the degree bound. This dimension can be very large.

## 5. What a spectral calculation would still need

On the full physical space $\|T-PTP\|\le2\sqrt\delta$, but for ordered eigenvalues there is a better comparison. The nonzero eigenvalues of $PTP$ are those of $T^{1/2}PT^{1/2}$ and the latter differs from $T$ by a positive operator of norm at most $\delta$. Thus every ordered eigenvalue, padding by zeros, decreases by at most $\delta$. The same holds sector by sector. After dividing the compression by its largest eigenvalue, each changes relative to the original list by at most $\delta$ in absolute value, since the renormalization increases each compressed value by at most the loss of its top eigenvalue (use the common full-space normalization for sectors). The strictly positive original vacuum lies in the neutral sector. For ordinary energies in a fixed window $\lambda\ge e^{-a\Lambda}$, the physical log-energy error is therefore bounded by $\delta/[a(e^{-a\Lambda}-\delta)]$ if the denominator is positive.

These are error controls for a potentially very large finite matrix. They do not supply its first neutral excitation energy or guarantee a bound independent of the volume. In particular, convergence with a fixed list of spins does not follow. Nor does (4) show that the centered words of the selected theory have exponential decay. One would still need a fixed-physical-unit estimate on a generating family at physical separations, with the necessary control of representatives, first in the actual periodic refinement and then in the infrared sequence and chosen phase. No such estimate has been deduced.

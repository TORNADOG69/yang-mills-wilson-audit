# A single fixed bare shear test for the isotropic Wilson theory

13 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Uses the [stress threshold transfer in #55](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/55)

**Reduction.** In the fundamental $\mathrm{SU}(2)$ construction the remaining two-point estimate can use one fixed real polynomial on a finite link stencil, with no renormalization matrices, trace subtraction or vacuum fit in the test. The polynomial is specified by the actual degree-four local section of the family. Replacing that section by an arbitrary discretization of curvature would require another argument.

Write time as 0 and the spatial directions as 1,2,3. Denote the selected positive energy edge by $m$, and by $m_{ab}$ the positive spectral edge of a singleton of the translation tensor $J_{ab}$ inserted one physical unit into the OS future. As in #55 the infima include zero for accumulation and infinity for empty positive support. We first show

$$
          m_{12}=m_{11},\qquad m_{12}/2\le m\le m_{12}.             \tag{1}
$$

This lets us use the one-dimensional signed symmetry type of a shear in the raw label space. Section 3 cancels its scalar normalization **before** any limits.

## 1. Recovering diagonal stress from shear

Use the selected OS, spectrum, Euclidean covariance, tensor and derivative hypotheses of #55. Say a component $A$ has property $G_M$ if its singleton has no spectral weight in $(0,M)$, for $0<M<\infty$. This property is preserved by any finite linear combination of such fields, spatial rotations and positive-time changes of insertion height by injectivity of heat.

Here is an additional stability fact. Let $K_\epsilon$ be any Euclidean plane rotation, including one tilting time, and $B$ the derivative at zero of its action on the **label** $A$ in the tensor multiplet. Then

$$
                         G_M(A)\implies G_M(B).
$$

To prove it, pair the singleton at $z=(1+s)e_0$ with the fixed OS bra of $B$ at height one. In the Euclidean two-point formula the other insertion is the reflected conjugate of $B$ at $-e_0$. Rotate both points and labels by $K_\epsilon$. The expectation is constant. The first point remains strictly negative in time near zero angle. Its differentiated contribution is a fixed bra $\langle b'|$ including the derivative of the reflected label and position, independent of $s$. These norm derivatives exist by heat smoothing and the cone at positive margin, or by smoothness of the separated Gram kernel. Write $a,b$ for the original height-one vectors of $A,B$, and $\xi=(\dot K_0 e_0)_{\rm space}$. The positive point has zero first-order time motion. With spatial generators defined by $U(x)=\exp(iP\cdot x)$ the differentiated identity reads

$$
 \langle b,e^{-sH} b\rangle
 =-\langle b',e^{-sH} a\rangle
   -(1+s)\langle b,e^{-sH}iP\cdot\xi\,a\rangle .                    \tag{2}
$$

This is differentiation of separated Euclidean correlations. It never supposes that tilted rotations act unitarily in the OS chamber. The vector $P\cdot\xi\,a$ is finite by the heat margin and its ground part is zero by the cone. On subtracting the $s\to\infty$ limit of (2), the right side is $O((1+s)e^{-Ms})$ under $G_M(A)$. The left side is the Laplace transform of a positive measure on positive energies. Restricting to compact intervals inside $(0,M)$ proves the implication, including at continuous spectrum.

Starting with $J_{12}$ we thus get all off-diagonals and diagonal differences. For instance rotating 1 toward 0 gives $J_{02}$ and rotating 0 toward 2 in that field gives $J_{22}-J_{00}$. Spatial permutations and rotations give the other components. Apply the projection onto $(0,M)$ to the singleton conservation law for column 0. Every spatial derivative there vanishes after projection. The remaining time derivative is $-H$ times the projected $J_{00}$ vector, hence that vector vanishes too. This proves $G_M(J_{11})$. The converse follows from spatial polarization. Now (1) follows from #55.

In particular the selected shear singleton must have positive-energy weight. Otherwise (1) excludes all finite positive energies. The heat operators would be the identity and by uniqueness the chamber would be just the vacuum line. That contradicts the nonzero separated centered trace correlation at short distance in [the leading trace and OS clauses](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean). Equivalently one can use any nonconstant reflected two-point function in the selected theory. This argument gives no lower bound on the location of the weight.

## 2. Identifying a one-dimensional raw subspace

Use [radial jets](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Labels/Jet.lean), [polynomial labels](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Labels/Polynomial.lean) and their [action](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Labels/Action.lean). A linear radial potential has the form $A_i(z)=\sum_j B_{ij} z_j$ with $B_{ij}=-B_{ji}$ by the radial constraint. These six color vectors are free coordinates on the first jet. This choice fixes a harmless overall factor relative to curvature. Define the real polynomial

$$
      q(B)= B_{10}\cdot B_{20}+ B_{13}\cdot B_{23},                 \tag{3}
$$

with the invariant Euclidean color metric. We also write $q$ for its [frame coordinates](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Labels/Reference.lean) at degree four.

Let $D$ be the signed subgroup generated by all coordinate sign changes and the two swaps $(12),(03)$. Use the character $\eta$ equal to $\epsilon_1\epsilon_2$ on sign changes and $+1$ on both swaps. Its eigenspace on **all** raw labels through engineering degree four is precisely $\mathbb C q$.

Indeed, jet $j$ has weight $j+2$. Besides constants and linear terms the only possibility is quadratic in jet zero. Linear invariant terms vanish because every jet is a sum of color copies, with the radial and symmetry constraints acting on geometry alone. The adjoint image for $\mathrm{SU}(2)$ is the rotation group on three colors, with no fixed vector and invariant bilinear forms spanned by the dot product. This last assertion also follows by the half-turns killing off-diagonal entries and rotations interchanging the axes. The sign character rules out constants. For a dot product of two edge variables the indices of odd multiplicity must be exactly 1 and 2. Thus the edges have common endpoint 0 or 3. The first swap preserves the two products written in (3), and the second exchanges them. This proves the claim over the complex numbers as well.

In the common quotient, $J_{12}$ transforms by this same character by signed tensoriality. Take any raw lift and average its transforms against $\eta$ over $D$. Signed covariance of the quotient map makes this another lift. Hence $J_{12}$ is a scalar multiple of the class of $q$. The scalar and the class are nonzero by Section 1. This argument uses only the signed group on raw representatives. Continuous rotations in (2) act on the physical quotient.

## 3. Exact cancellation at the two endpoints

Fix the same accepted family and extraction as in #55. Let $P_q(o,U)$ be the placement of the [fixed local section](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Local.lean) on $q$ at site $o$. This is a fixed polynomial in link entries and conjugates at finitely many offsets, wrapped to the torus. It is gauge invariant and real. The coordinate-one reflection makes it odd, and time reflection makes it even. Thus its one-point mean is exactly zero by reflecting about its anchor, even at finite periodic volume. The quotient singleton has zero mean in each covariant phase as well.

At $N\ge\mathrm{ref}(4)$, the [terminal map](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Insertion.lean) is real and invertible and commutes with the signed group by [the calibrated family hypotheses](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Construction.lean). Its inverse therefore takes $q$ to $c_{N,p}q$ with $c_{N,p}$ real and nonzero. The frame scaling on the pure bidegree $(4,2)$ multiplies by the square of the scale parameter. Denoting the positive clock threshold by $t_N$, the mesh by $a_N$ and the period index by $p$, the *exact* registered insertion is

$$
                 O_{N,p}(q)=a_N^{-4}t_N^{-2}c_{N,p} P_q .
$$

No size estimate on $c_{N,p}$ enters.

Let $h$ be the mass-one radial bump shifted to $2e_0$ as in #55, supported within $1/4$ of that point. With $x_o$ the physical site position and $\theta$ time reflection set

$$
 B_{N,p}(n)=\sum_{o,r}h(\theta x_o)\,h(x_r-ne_0)
    \mathbb E_{N,p}[P_q(o,U)P_q(r,U)] .
$$

Use the actual periodic isotropic Wilson expectation. The registered arity-two [public smear](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/PublicWilson.lean) equals

$$
                A_{N,p}(n)=t_N^{-4}c_{N,p}^2 B_{N,p}(n).            \tag{4}
$$

The mesh weight $a_N^8$ has canceled. In particular the ratio to the $n=0$ expression uses no terminal map, and $n=0$ still has separated supports on opposite sides of the plane.

## 4. Ordered normalized test

For each integer $n\ge0$ define

$$
 R(n)=\lim_{k\to\infty}\lim_{N\to\infty}
           \frac{B_{N,p_k}(n)}{B_{N,p_k}(0)} .                    \tag{5}
$$

This ratio exists on the eventual tail of the extracted periods. To see this, first apply full mesh convergence to both **registered** smears at every fixed suitable period, then the prescribed period extraction. Denote the mixed limits by $A(n)$. In each phase the smeared vector $v_i$ for $q$ gives the moment $\langle v_i,e^{-nH_i}v_i\rangle$. It is continuous in the character by the compact separated slab argument of #55. Its phase average is $A(n)$. The selected vector is nonzero by Sections 1–2 and the nonvanishing radial multiplier of #55. Full support implies $A(0)>0$. Therefore for all sufficiently late extracted periods the registered denominator has strictly positive mesh limit, and for each such period it is positive for all sufficiently fine meshes. Equation (4) gives (5) and $R(n)=A(n)/A(0)$. No claim of convergence for the individual bare sums is needed.

A sufficient remaining inequality, for any $M>0$ and some $K<\infty$, is

$$
                   R(n_j)\le K e^{-Mn_j},\qquad n_j\to\infty .      \tag{6}
$$

Indeed, if the selected smear has weight below $M$, a continuous nonnegative spectral test of $e^{-H_i}$ supported in $(e^{-M},1]$ has strictly positive expectation at the selected character. The expectation is continuous by polynomial approximation from the moments, uniformly bounded at order zero on the compact character space. Taking the test bounded by one and supported on $[l,1]$ with $l>e^{-M}$ forces $R(n)\ge c l^n$ by full support and positivity. This contradicts (6). Thus $m_{12}\ge M$ and (1) gives $m\ge M/2$ in fixed physical units. This argument never equates the mixture with the selected character.

The stronger finite statement with $B_{N,p_k}(n_j)\le K e^{-Mn_j} B_{N,p_k}(0)$ for each $j$, all sufficiently late $k$ depending on $j$ and sufficiently fine $N$ depending on both, would suffice. Conversely (6) implies that eventual statement with $K$ increased by one by the two successive limits. There is no simultaneous box and mesh limit.

**Unresolved.** Estimate (6) for this polynomial remains open. It is a relative estimate between two macroscopic separations. Bounding the absolute fluctuation of a microscopic polynomial, or obtaining a Gaussian comparison with a separation-independent additive error, need not control this ratio. The reduction uses no extrapolation in anisotropic coupling and supplies no positive physical exponent on its own.

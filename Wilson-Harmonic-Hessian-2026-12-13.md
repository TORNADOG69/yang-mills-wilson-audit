# A negative harmonic Hessian in the blocked isotropic Wilson law

13 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

The full one-step negative log density cannot obey an absolute Hessian bound by the coarse curl alone on **all** one-forms, even at identity. A constant harmonic direction on the $6^4$ fine torus has a strictly negative second derivative at sufficiently large $\beta$. The leading term can be computed as a rational number.

Use the actual periodic isotropic SU(2) law with the factor-two averaged links of [#59](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/59), comb tree gauge and the pivot convention of [#66](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/66). Write $F$ for the negative log density on the $3^4$ coarse torus relative to product coarse Haar. Take $V_0(x)=\exp(\theta T)$ everywhere for a unit imaginary quaternion $T$, other coarse links one. Then

$$
 \left.\frac{d^2}{d\theta^2}F(V(\theta))\right|_0
 =-\frac{163476895464581247869910535657}{12868734285624906066606228000}
       +O(\beta^{-1}).                                             \tag{1}
$$

This is for the total action, varying all 81 parallel coarse links together. The unnormalized tangent has squared norm 81 and zero ordinary curl. The remainder for fixed volume uses the derivative conclusion of [#68](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/68) and [#70](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/70), including all fine configurations. There is no physical energy eigenvalue calculation here.

## 1. Reduction to the 45-dimensional symbol

The background is flat. At zero free coordinates the internal fine links are one and every crossing in an edge bundle equals its prescribed $V$. Each fine plaquette is one and the constraint holds exactly. Thus $S^*=0$, the minimizing coordinates are zero, and the Haar and constraint term $L^*$ is constant ($s=8,c=1$ on every pivot). Only the log determinant contributes through order one. Using the entrywise remainder is sufficient because the volume is fixed.

Trivialize the flat connection on the cover by a frame constant in each block. In these frames all links are one. The neutral color has ordinary periodic boundary conditions and the other two complex colors have opposite adjoint twists. The adjoint rotation angle per coarse step in direction 0 is $2\theta$. The frame transformation of each free coordinate is an orthogonal color rotation. Hence after complexification the spectrum is the one-color symbol at momenta $k$, $k+2\theta e_0$ and $k-2\theta e_0$ for $k\in(2\pi/3)\{0,1,2\}^4$. Equivalently one can carry out the calculation directly with covariant translations of the block records. The complex determinant of the complexification equals the original real determinant.

Write $z_j=\exp(i k_j)$ and let $a_{rj}$ be the fine tangent at offset $r\in\{0,1\}^4$ in direction $j$ in these frames. Set the comb tree links to zero. They have $r_j=0$ and $r_l=0$ for $l>j$. For $r_j=1$ the pivot is at $r=e_j$. There are 45 independent entries after the 15 tree and four pivot omissions. The constraint in a fixed coarse fiber reads

$$
   2\sum_{r_j=1}a_{rj}+(1+z_j)\sum_{r_j=0}a_{rj}=0.
$$

Indeed the two paths for each transverse offset traverse the same crossing twice in total and the internal links in each adjacent block once. The linearization of unit normalization on the common path tangent is identity. This fixes each pivot. For a forward difference from $r$ in direction $i$, the new offset $r^i$ flips bit $i$ and one advances a block if $r_i=1$. Define the $96\times45$ matrix $C$ by

$$
 (Ca)_{rij}=2(a_{ri}+z_i^{r_i}a_{r^i j}-a_{rj}-z_j^{r_j}a_{r^j i}),\quad i<j,
$$

where the input consists of the 45 independent coordinates with the above substitutions. The factor two clears all halves. At flat background the constrained Hessian is $C^*C/4$, since the first derivative of the fine Wilson energy vanishes and each plaquette costs half the squared chord.

## 2. Exact differentiation

For each mode replace $z_0$ by $z_0 e^t$ to obtain a vector $z(t)$, leaving the other components fixed. Define

$$
 D(t)=\det\big(C(z(t)^{-1})^T C(z(t))\big).
$$

The inverse is entrywise on the four phases. The analytic continuation uses a transpose and reversed exponent on the first factor. At $t=0$, $D$ is positive by the fiber floor. The neutral color is independent of $\theta$. The two charged colors cancel the factor $1/2$ of the log determinant, and each second derivative introduces $(\pm2i)^2=-4$. Thus the desired leading coefficient is

$$
            -4\sum_k\frac{D(0)D''(0)-D'(0)^2}{D(0)^2}.             \tag{2}
$$

The constant $4^{-45}$ in each determinant disappears. For computation write the matrix inside the determinant as $H_0+tH_1+t^2H_2+O(t^3)$. Each summand before the factor $-4$ is

$$
           \operatorname{Tr}(2 H_0^{-1}H_2-(H_0^{-1}H_1)^2).
$$

## 3. Integer certificate

Run **check_flat_harmonic_hessian_20261213.py** with Python and NumPy. The certificate uses integer arithmetic for the sign and exact value. Its final floating-point check is ancillary.

Let $\omega$ be a primitive cube root of unity. Entries of $C$ are integer Laurent polynomials. At these phases $D(0)$ and the derivatives belong to $\mathbb Z[\omega]$ because the exponents differentiated in $t$ are integers. Conjugating coefficients exchanges $t$ and $-t$ after transposing the matrix product. Thus $d=D(0)$ and $a=D(0)D''(0)-D'(0)^2$ are fixed by conjugation and are ordinary integers. Opposite modes have identical $(d,a)$.

The following crude reconstruction bound avoids a floating-point determinant estimate. On $|t|=1$ each phase or inverse has modulus at most $e<3$. For a single independent input column each doubled fine entry is bounded by four after pivot elimination. Each curl row has four terms with at most a further factor three per term, so the entries of both rectangular matrices have modulus at most 48. Cauchy–Binet, Cauchy–Schwarz on minors and Hadamard's inequality on their Gram matrices imply

$$
              |D(t)|\le B=(96\cdot48^2)^{45}.
$$

Cauchy's derivative bounds give $0<d\le B$ and $|a|\le 3B^2$.

The script uses primes $p\equiv1\bmod3$ below one million, substitutes a primitive cube root in the prime field and computes the formal jets through order two. It skips any prime where a required matrix is singular. Elimination gives $d$ modulo $p$ and the trace formula multiplied by $d^2$ gives $a$ modulo $p$. Matrix products of reduced residues have inner dimension at most 96. Even sums of three such products and the subsequent traces fit signed 64-bit integers. Reductions precede further products. The growing Chinese remainder modulus and rational sum use Python integers.

With 81 accepted primes the product exceeds $6B^2$, so the centered reconstruction of $a$ and positive reconstruction of $d$ are unique. Summing (2) gives (1). As additional residues of the rational answer, the script obtains 707 modulo 1009 and 1136 modulo 10009. The complex numerical trace gives approximately $-12.70341681$ and the extrapolated finite difference approximately $-12.70341656$.

## 4. What this rules out

The negative curvature concerns a periodic holonomy direction of a blocked density. A curl-only Hessian estimate including this mode fails for every sufficiently large $\beta$ on this torus. Dropping the harmonic direction or retaining a finite-size term avoids this particular contradiction. The result neither excludes a positive continuum mass gap nor establishes one. The ordered shear estimate of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) remains open.

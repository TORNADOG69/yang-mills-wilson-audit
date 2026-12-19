# A quantitative loss at every fixed filtered Wilson comparison

18 December 2026 · [Audit base](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Uses [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64), [#209](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/209) and [#210 at e454e14](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210).

## Result

Keep the family, extraction, physical units, actual bare polynomial, reflected **radial** smear and ordered limits of #64. Assume its stated continuum interfaces in [#55](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/55) and #64, including the stress identification. No perturbative approximation to the interacting measure enters. The construction and that identification are inputs here.

Write $B(n)$ for the finite periodic reading, suppressing the two indices. Fix an admissible positive integer physical step $b$. Set
$$
 F_b(n)=B(n-b)+B(n+b)-2B(n),\qquad
 G_b(n)=R(n-b)+R(n+b)-2R(n),
$$
where $R$ is the ordered ratio to $B(0)$. For $n\ge b$, $d\ge0$ on the physical grid put $t=n+4$, the distance between the two centers, and $r=t/(t+d)$. Then
$$
 0<\frac{G_b(n+d)}{G_b(n)}
 \le \min\left\{r^{29/4},\,\frac{45}{4}r^8\right\}.                \tag{1}
$$
For the unfiltered signal, for $n\ge0$,
$$
 0<\frac{R(n+d)}{R(n)}
 \le \min\left\{r^{16/3},\,\frac{45}{4}r^6\right\}.                \tag{2}
$$

In particular for **each** $n=b+kb$ the actual Wilson measurements satisfy $F_b(n)>0$ and
$$
 \frac{F_b(n+b)}{F_b(n)}
 \le \frac12\left[1+\left(\frac{n+4}{n+4+b}\right)^{29/4}\right]    \tag{3}
$$
on all sufficiently late extracted periods depending on $n,b$, then all sufficiently fine meshes depending also on the period. Use valid buffers throughout. The constants in (1)–(3) are numerical. The onset indices are ineffective. For $d\ge n+4$ the limiting filtered ratio is at most $2^{-29/4}$ uniformly in $n$. This last comparison uses a **growing** time step. For the fixed step in (3) the guaranteed loss tends to zero. It does not establish the uniform hypothesis of #210.

## 1. Why mass shells apply to these readings

We spell this out because a positive measure of time energies alone admits no bound like (3). In each phase use the symmetric real conserved tensor $J$ of the common quotient. Its $12$ component is proportional to the raw line in #64 with the same proportionality across phases. Signed reflection gives mean zero. The [selection certificate](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Phase/Mixture.lean) retains the null spaces, calculus and rotation covariance. The [tensor identities](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Euclid/Stress.lean) and [every-phase realization and almost-everywhere unique heat ground](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Pack.lean) are used here. Equivalently work phase by phase on the full-measure set with unique ground and then integrate the **unnormalized** inequalities. Thus there is no zero-energy shear atom. The argument allows positive energies to accumulate at zero.

Here are details of the spectral decomposition, in the conventions needed below. For background on the timelike decomposition see [Karateev, Section 3](https://arxiv.org/abs/2012.08538). Use joint positive-energy translation spectral measures of the singleton vectors at height $h>0$, with the heat factors removed by multiplying by $e^{2hE}$. They agree for different $h$ by the heat law. The resulting positive matrix measure on symmetric tensor indices is locally finite and integrable against every $e^{-sE}$ for $s>0$. The Euclidean two-point matrix at displacement $(s,x)$ differs from its Laplace–Fourier transform by the reflection sign on the first pair of indices. Use exponent $-sE-i p\cdot x$, reversing the spatial spectral variable if necessary. Multiplying **each** Euclidean time index by $i$ changes the signs into conjugate factors on the two pairs, preserving positivity. Denote the resulting measure by $W$. Its support lies in $E\ge |p|$.

For clarity, a rotation in the $0j$ plane with matrix rows $(\cos z,-\sin z),(\sin z,\cos z)$ continues locally to $z=i u$. This follows by dominated holomorphy for positive time and small imaginary displacement using the cone. After conjugation by $\operatorname{diag}(i,1)$ the matrix becomes the real boost with positive off-diagonal $\sinh u$. Substituting the rotated displacement in the exponent acts on $(E,p)$ by the inverse boost. Hence $W(\Lambda A)=\Lambda^{\otimes4}W(A)$ for boosts as well as rotations. Indeed equality of transforms on an open real set implies equality by continuation in the tube and Fourier uniqueness after positive time damping. One can first take a bounded open set around $(1,0)$ and small $u$, then compose boosts. Conservation becomes contraction by $(E,-p)$ equal to zero on either pair. This uses separated points only.

Disintegrate away from the origin by $m^2=E^2-|p|^2$. On each orbit the measure has a covariant matrix density against $d^3p/(2E)$, with a positive multiplicity measure in $m^2$. One justification is to disintegrate the finite trace after exponential damping and undo the damping. Since the group preserves $m^2$, uniqueness of disintegration gives the covariance of the conditional matrix measures first on a countable dense subgroup and countable set of compactly supported tests, then by continuity. For a fixed orbit, average the covariance identity over the group against a smooth compactly supported probability density. The orbit map is a submersion, so this expresses the measure with a smooth matrix density relative to invariant shell volume. Locally the integrand uses only a compact part of the orbit. Its value at one momentum is invariant under that momentum's stabilizer. This reasoning permits atoms and singular measures of invariant mass.

For $m>0$ conservation in the rest frame leaves a spatial symmetric tensor. Rotation invariance splits its positive matrix into nonnegative multiples of the trace and symmetric traceless projections. Write $k=|p|$ and $P_{ij}=\delta_{ij}+p_i p_j/m^2$ for spatial indices. The spin-two $12,12$ entry after boosting is
$$
 \tfrac12 P_{11}P_{22}+\tfrac16 P_{12}^2.
$$
The scalar entry is proportional to $P_{12}^2$. Angular averages use $\overline{p_i^2}=k^2/3$, $\overline{p_1^2p_2^2}=k^4/15$. Since the shell volume after angular integration is proportional to $k\,dE$, the two possible energy densities, up to positive factors depending only on mass, are
$$
 w_2(E,m)=k\left(m^4+\tfrac23 m^2 k^2+\tfrac4{45}k^4\right),
 \qquad w_0(E,m)=k^5,\qquad E\ge m.                                \tag{4}
$$

On the nonzero null orbit positivity is important. The range of the positive density is invariant under the little group, which acts unitarily there for the metric given by the inverse density on its range. The null translations act unipotently in the tensor representation, hence trivially on that range. By conservation both indices belong to the null vector's orthogonal complement, spanned by the null vector and two transverse vectors. Null translations add arbitrary multiples of the null vector to the two transverse basis vectors. In their symmetric square only the null vector squared is fixed by every such translation. Thus the shear weight is proportional to $p_1^2 p_2^2$ before angular averaging and gives $E^5\,dE$ after it. This is covered by (4) at zero mass.

The radial smear contributes the square of a strictly positive function of $m^2$ only, by the power series argument of #55, Section 5. It may therefore be absorbed into the measures of invariant mass. Translations of the centers contribute $e^{-tE}$. In particular the unnormalized ordered signal is a positive sum or integral of kernels
$$
 C_m(t)=\int_m^\infty e^{-tE}w(E,m)\,dE,                           \tag{5}
$$
where $w$ is one of (4). The fixed smear radius $1/4$ leaves ample heat margin to differentiate at $t\ge4$. Phase integration is justified by the separated cap bounds or by positivity of the individual contributions. Nontriviality of the averaged positive-energy signal follows from #64 and #210. The formula does not assume absolutely continuous invariant **mass**.

## 2. A scale-dependent slope bound with constant one in the ratio

For every shell the following functions are decreasing:
$$
                 t^{16/3} C_m(t),\qquad t^{29/4} C_m''(t).        \tag{6}
$$
For the scalar, $w_0/E^5$ extended by zero below threshold is increasing. Weighting the Gamma density $E^{5+j} e^{-tE}$ by that function can only increase its mean energy, by pairing two independent draws. Thus the negative logarithmic slope times $t$ for $j=0,2$ is at least $6+j$. The null case is immediate.

For the massive spin-two term set $x=mt$ and $K_l=K_l(x)$ for the modified Bessel functions. By the [integral representation](https://dlmf.nist.gov/10.32.E8), (5) is $m^6 V(x)/3$ with
$$
 V(x)=3K_1/x+6K_2/x^2+4K_3/x^3 .
$$
We prove $(-d x\,\partial_x-a)V^{(j)}>0$ for $(j,a,d)=(0,16,3),(2,29,4)$. Here $d$ is just a denominator. Multiply the expression by $x^{4+j}$ and write it as $A K_2+B K_1$. In the two cases the polynomials are respectively
$$
\begin{aligned}
 A&=9x^4-12x^2+32,& B&=-30x^3+8x,\\
 A&=12x^6-59x^4-148x^2+2016,& B&=-27x^5-58x^3+504x .
\end{aligned}
$$
This uses $K_0'=-K_1$, $K_1'=-K_0-K_1/x$ and $K_{l+1}=K_{l-1}+2l K_l/x$, also obtained by integration by parts.

We have $K_2/K_1\ge 2/x+(8x-1)/(8x+3)$. Indeed in the same integral representation, after substituting $s=1+y/x$, the ratio of $K_l$ to $\sqrt{\pi/(2x)}e^{-x}$ is the expectation of $(1+y/(2x))^{l-1/2}$ with $y$ Gamma of shape $l+1/2$, rate one. Tangent lines at zero bound the $l=0$ expression below by $1-1/(8x)$ and the $l=1$ expression above by $1+3/(8x)$. When the former is negative use positivity. Now apply the recurrence.

In both cases $A$ and
$$
             (8x^2+15x+6)A+x(8x+3)B
$$
are strictly positive for $x\ge0$. An exact finite certificate is included in **check_shear_shell_loss_20261218.py** on the companion branch **codex/check-shear-shell-loss**. For each polynomial $P$ of degree $l$ it verifies all coefficients positive in $(8+8y)^l P((j+(j+1)y)/(8+8y))$ for $j=0,\dots,63$ and in $P(8+y)$. Taking $y\ge0$ covers the half-line. This proves (6).

For a fixed shell the filter is the triangular average
$$
       \int_{-b}^b(b-|u|)C_m''(t+u)\,du .                          \tag{7}
$$
For $\gamma=29/4$, the ratio of this average at $t+d$ to that at $t$ is at most the expectation of $((t+u)/(t+d+u))^\gamma$ with weights $(b-|u|)C_m''(t+u)$. The integrand increases in $u$. Replacing $C_m''(t+u)$ by $(t+u)^{-\gamma}$ increases this expectation by (6) and the same two-draw comparison. The result is the ratio of the triangular averages of the pure power. That ratio is at most $r^\gamma$, since the triangular average of $(t+u)^{-\gamma}$ times $t^\gamma$ is a series with nonnegative coefficients in $(b/t)^2$ by symmetry. Here $t>b$. This proves the constant-one bounds in (1) and (2) by positive integration.

## 3. Stronger powers for large separation changes

For spin two put $z=m^2/E^2$. Then
$$
 w_2= E^5\sqrt{1-z}\,(4+22z+19z^2)/45.
$$
The last factor is between $4/45$ and one. The square root, extended by zero, is increasing in $E$. Thus under the probability proportional to $E^j w_2 e^{-tE}$, $j=0,2$, the expectation of **any nonnegative decreasing function** is at most $45/4$ times its expectation under $\operatorname{Gamma}(6+j,t)$ in shape-rate notation. This follows by bounding the last factor in numerator and denominator, then removing the increasing factor. The scalar needs only constant one. The same comparison for the filtered weight uses $j=2$ and the additional increasing multiplier $2(\cosh(bE)-1)/E^2$. Taking the test $e^{-dE}$ proves the remaining bounds. This argument also gives cumulative energy bounds by taking an indicator of a lower interval.

## 4. Order of passage and remaining issue

At fixed offsets, divide the finite readings forming $F_b$ by the same $B(0)$. By #64 their mesh limits at suitable periods and then their extracted-period limits give exactly $G_b$. Positivity at every fixed offset follows from (4)–(5) and nonzero positive-energy weight. Hence at all sufficiently late periods the inner limit of the normalized denominator is strictly positive, and the same is true on sufficiently fine meshes at each such period. This proves (3) by the strict slack there. No step takes a continuum limit at a moving offset or assumes a rate of convergence uniform in that offset.

For clarity, the shape and support information used in this proof alone allow the scalar shell $w_0(E,0)=E^5$. Its filtered signal is proportional to $(t-b)^{-6}+(t+b)^{-6}-2t^{-6}$, asymptotic to $42 b^2 t^{-8}$. Its fixed-step ratio tends to one. This is a spectral control example only. It makes no assertion that the interacting Wilson stress has that shell. Excluding **all** weight arbitrarily near zero, including continuous invariant masses, still requires a dynamical estimate. Equation (3) supplies no positive lower bound in fixed physical energy units.

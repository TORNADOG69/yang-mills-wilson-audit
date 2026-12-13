# Winding selection in the flat Wilson one-loop determinant

13 December 2026. Follows [the averaged-link map (#59)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/59), [the fiber Hessian estimate (#68)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/68), [the quadratic locality estimates (#74)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/74) and [the finite harmonic obstruction (#75)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/75). This note concerns the flat one-loop term and an exact center symmetry of the blocking, not continuum decay.

**Result.** On the rectangular periodic coarse torus with lengths \(n_i\), write a constant commuting flat field as \(V_i=\exp(\theta_iT)\), with \(T\) a unit imaginary quaternion. Put \(\phi_i=2n_i\theta_i\), the charged adjoint twist around direction \(i\), and \(V=\prod_i n_i\). The one-loop holonomy-dependent action is a Fourier series in \(\phi\) with the coefficient of \(m\ne0\) equal to \(V\widehat g(n_0m_0,\ldots,n_3m_3)\), where \(g(k)=\log\det(C(k)^*C(k)/4)\) is the one-color symbol from #75. A derivative in two distinct twist directions forces a winding in both directions. For any fixed multi-index \(\alpha\), there are \(a>0\) and \(D_\alpha<\infty\) independent of the torus and angles such that
\[
 \left|\partial_\phi^\alpha [\Gamma(\phi)-\Gamma(0)]\right|
 \le D_\alpha V \exp[-a \sum_{i:\alpha_i>0} n_i]\qquad (|\alpha|>0).
\]
For order zero the bound is \(D_0 V\sum_i e^{-a n_i}\). For link-angle derivatives, multiply the derivative bound by \(\prod_i(2n_i)^{\alpha_i}\). These statements do not control the full coupling-dependent remainder in the same winding-resolved norm.

## Exact center symmetry before expanding

Choose a seam of fine links in a direction, on a block boundary normal to that direction, and multiply each crossing link by \(-1\). Every fine plaquette has zero or two seam links, so its Wilson weight is unchanged, and product Haar is unchanged. Each of the paths in a coarse average crosses this seam once if and only if its coarse edge crosses the corresponding coarse seam: transverse displacements remain inside the incident blocks and the path crosses their common boundary through the designated bundle. Thus the path sum gains precisely the coarse edge's center sign, which commutes with quaternion normalization. This proves invariance of the blocked measure under each coarse seam flip. Gauge invariance then identifies the flat seam-flipped background with its constant representative at \(\theta_i+\pi/n_i\): distribute the sign around that periodic direction using a site-dependent gauge rotation by successive multiples of \(\pi T/n_i\). The normalized blocked density, where it is continuous as in the flat neighborhood of #68 and #70, inherits \(\phi_i\mapsto\phi_i+2\pi\) exactly. This symmetry alone does not bound its Fourier coefficients uniformly in coupling or volume.

## Winding-resolved one-loop bound

As in #75 the flat minimizer has zero Wilson action, and the local Haar/constraint term is flat-angle independent. On the cover the adjoint action splits into one neutral real direction and two conjugate charged directions. The charged momenta are \(k\pm\phi/n\), dividing coordinatewise by \(n\); the neutral part cancels in \(\Gamma(\phi)-\Gamma(0)\). The factor \(1/2\) in the Gaussian determinant averages the two charged contributions. Let \(K_n\) be the ordinary unshifted grid of momenta. Then
\[
 \Gamma(\phi)-\Gamma(0)=\tfrac12\sum_{k\in K_n}
 [g(k+\phi/n)+g(k-\phi/n)-2g(k)].
\]
The finite Laurent matrix in #75 has real coefficients in the variables \(z_j=e^{ik_j}\), so \(g(-k)=g(k)\). Averaging a Fourier character over \(K_n\) selects exactly the indices divisible by \(n_i\) in every coordinate. Consequently the preceding expression equals
\[
 V\sum_{m\ne0}\widehat g(nm)(e^{im\cdot\phi}-1).
\]
There is no approximation in this selection rule.

For the quantitative bound, the symbol of the fiber Hessian is positive definite for real \(k\). One can use the uniform flat fiber floor of #68 on periodic boxes and approximate arbitrary real \(k\) by periodic momenta on growing boxes. Continue the determinant by using \(C(z^{-1})^\mathsf{T} C(z)/4\). It is a periodic holomorphic function of complex \(k\), with strictly positive real values bounded away from zero on the compact real torus. By compactness and periodicity its real part stays positive throughout a sufficiently thin fixed complex strip. The principal logarithm is therefore periodic, holomorphic and bounded on a closed smaller strip. Shifting the Fourier contour separately in each coordinate implies
\[
 |\widehat g(l)|\le D e^{-a|l|_1}.
\]
In the derivative series a contributing index has \(|m_i|\ge1\) for every differentiated direction. For each such direction,
\(\sum_{s\ne0}|s|^{r} e^{-a n_i|s|}\le c_r e^{-a n_i}\) uniformly for \(n_i\ge1\), by factoring out \(e^{-a n_i}\) and summing at \(n_i=1\). The undifferentiated directions give bounded geometric sums. The order-zero estimate follows by a union bound over a nonzero coordinate, using \(|e^{im\cdot\phi}-1|\le2\).

## Verification and limit

Run **check_wilson_holonomy_windings_20261213.py** (NumPy). It checks the winding selection exactly in a finite field and, separately, evaluates the 45-coordinate real-momentum symbol at several twists. The finite-difference check reproduces the harmonic curvature in #75 on the \(3^4\) coarse box to numerical tolerance. Neither is a proof of the infinite-volume analytic estimate; that is the strip argument above. In particular the finite-volume negative curvature is compatible with exponential suppression by winding length at one loop. The next unresolved estimate is an interacting, cutoff-uniform relative decay bound for the fixed bare shear observable in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64).

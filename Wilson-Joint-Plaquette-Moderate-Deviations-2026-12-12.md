# Joint small-angle deviations for two SU(2) Wilson plaquettes

12 December 2026. Original isotropic four-dimensional periodic Wilson measure. Conditional on the inhomogeneous source comparison in [#36, Eq. (1)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36). This extends the single-face argument of [#43](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/43), which sharpened [#42](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/42).

Let \(A_p(t)=\{\vartheta(U_p)\ge t\}\), \(\vartheta(U)=\arccos(\operatorname{ReTr}U/2)\). Let \(P\) be the orthogonal projection in counting-measure \(\ell^2\) face cochains on \(\mathbb Z^4\) onto the closure of compactly supported link curls. Fix two distinct (positively oriented) faces \(p,q\) up to common translation, and identify them in the growing tori. Jointly as the minimum torus side tends to infinity, \(t\downarrow0\) and \(\beta t^2\to\infty\),
$$
 \frac{-\log \mathbb P_\beta(A_p(t)\cap A_q(t))}{\beta t^2}
 \longrightarrow \frac{1}{1/2+|P_{pq}|}.
$$
If instead the minimum-image separation tends to infinity on the tori, the limit is \(2\), without any further scale relation. In both statements one unit is the single-plaquette rate of #43, not its bare action.

## Joint minimization

Write \(b=P_{pq}\) and \(a=P_{pp}=P_{qq}=1/2\), as in #43: in Fourier variables \(d=z\wedge\), \(z_j=e^{ik_j}-1\); closed equals closure of exact off the measure-zero point \(z=0\), and the projection has rank 3 on 6 orientations. The two face evaluation representers \(Pe_p,Pe_q\) are independent: a compact one-edge link cochain on an edge of \(p\) not in \(q\) has a nonzero curl at \(p\) and zero curl at \(q\); swap \(p,q\) for the other witness. Thus \(|b|<a\). The minimum of \(\|F\|_2^2/2\) on closed three-color fields with \(F_p=u,F_q=v\) is the Gram inverse energy
$$
 \frac{a(\|u\|^2+\|v\|^2)-2b\,u\cdot v}{2(a^2-b^2)} .
$$
Indeed each scalar minimizer lies in the span of the two representers, with coefficients given by the inverse of their Gram matrix. On \(\|u\|,\|v\|\ge1\), the numerator is bounded below by
$$
 (a-|b|)(\|u\|^2+\|v\|^2) + |b|(\|u\|-\|v\|)^2\ \ge\ 2(a-|b|).
$$
Equality holds for unit vectors along one color axis with relative sign \(\operatorname{sign}(b)\) (either sign for \(b=0\)). Let \(m=(a+|b|)^{-1}\). A scalar minimizing face field therefore suffices. Approximate it by compactly supported real curls, and correct both evaluations to the exact prescribed signed unit values with the two one-edge witnesses above. The corrections vanish in norm.

On each fixed contractible exhausting cube \(B\), the infimum \(m_B\) of the open-box quadratic energy with the two norm constraints increases to \(m\). Restriction of the infinite extremizer gives \(m_B\le m\), since closed fields are exact on cubes. For the reverse inequality, weakly compact zero extensions of bounded box face minimizers have closed limits, because every fixed cube equation eventually lies in the box. Each of the two evaluations converges in finite-dimensional norm, so both constraints pass to the weak limit. Lower semicontinuity gives the required limit.

## Nonlinear probability: both inequalities

On fixed \(B\), set its spanning tree to identity. Each remaining edge is a tree-cycle holonomy, bounded in angle by \(C_B\) times the largest box face angle, using the finitely many elementary face moves filling its cycle. The nonlinear minimum \(I_B(t)\) on the joint event is \(O_B(t^2)\): take the signed unit trial prescribed above, scale with a fixed slack factor, and exponentiate in one color. A minimum exists on the compact configuration space. At a minimizer every angle is \(O_B(t)\), so tree-gauge edge logs divided by \(t\) are bounded. As in #43, expansion at fixed \(B\) gives scaled face logs \(da+O_B(t)\) and scaled energy \(\|da\|_2^2/2+O_B(t)\). Both constraints are at least \(1-O_B(t)\); a common scalar rescaling restores both. Hence \(\liminf I_B(t)/t^2\ge m_B\).

For fixed \(\delta\in(0,1)\), tilt the sum of all box face deficits by \((1-\delta)\beta\). The #36 moment bound is \(\delta^{-3|B_2|/2}\). The joint probability is at most that constant times \(\exp[-(1-\delta)\beta I_B(t)]\). Take the sequence limit with \(B,\delta\) fixed, exhaust the boxes, then send \(\delta\downarrow0\). This proves \(\liminf\) of the normalized cost is at least \(m\), without a \(\log\beta\) loss.

For the converse choose a compact scalar trial of energy \(\le m+\varepsilon\) with the two exact signed evaluations, and enclose its support strictly in a fixed cube. The boundary-root tree construction of #43 removes all tree amplitudes by a gradient zero on every boundary vertex. The modified support affects no face outside the cube. Condition on the unchanged links, including the tree, so the tree gauge is fixed. On the good set \(G\) on which all local face angles are \(\le \eta t\), the tree-gauge edge angles are \(\le C_B\eta t\); #36 and a finite union bound give \(\mathbb P_\beta(G)\to1\). Shift each nonzero link in tree gauge by left multiplication by \(\exp((1+\kappa)t a_e X)\) for a fixed unit Lie-algebra generator \(X\). The transformation is bijective and Haar preserving, conditional on unchanged links. Each new face angle differs from the corresponding commuting-trial angle by at most \(4C_B\eta t\); choose \(\eta<\kappa/(4C_B)\) so both inequalities hold. The action increase is bounded above by
$$
 \frac{t^2}{2}\sum_{f\subset B}\big((1+\kappa)|da_f|+4C_B\eta\big)^2,
$$
since the old affected action is nonnegative. Change variables on \(G\), then take the sequence limit before sending \(\eta,\kappa,\varepsilon\) to zero in that order. This proves \(\limsup\le m\).

If the torus separation diverges, use two isometric copies of a fixed one-face cube, disjoint on the torus. For the probability upper bound, tilt the union at once with #36, using an additive lower bound for the two box actions. For the reverse bound, put two translated or rotated compact one-face trials on disjoint cubes, condition on both trees simultaneously and apply the product conditional Haar shift. The same good-set and action estimates use only twice the fixed number of faces. The two one-face constants add to \(2\). No conditioning independence of Wilson plaquette events is assumed.

## Concrete orientation effect

At a common base vertex, the \(12,13\) entry of the Fourier projector is \(z_2\bar z_3/\sum_j |z_j|^2\), from \((z\wedge)\iota_{\bar z}/|z|^2\). Integrating out the odd parts in \(k_2,k_3\) gives
$$
 b=\int_{[-\pi,\pi]^4}\frac{(1-\cos k_2)(1-\cos k_3)}
                   {2\sum_j(1-\cos k_j)}\frac{dk}{(2\pi)^4}>0.
$$
For orientations \(12,34\), the multiplier is identically zero, at any displacement, because every term in that matrix entry contracts an index shared by the two orientations. The rate is then \(2\) even at a common base vertex. For the \(12,13\) example the joint probability exceeds the product of marginals by a factor exponential in \(\beta t^2\), on this scale only: the logarithm of this ratio divided by \(\beta t^2\) tends to \(2-m>0\).

The checker compares Fourier quadrature with independently assembled open and compact-support sparse curl projections for the two examples. These are floating-point checks only. When the joint rate is \(2\), the result gives no estimate on the ratio itself, much less cancellation in the centered covariance. At fixed displacement the rate takes \(t\to0\) with \(\beta t^2\to\infty\), not the typical fluctuation scale or fixed physical separation; no spectral or continuum gap follows. A next useful test is a genuinely centered signed source or a quantitative comparison of normalized joint and marginal laws with uniform physical-time and cutoff errors, not another uncentered exponential rate.

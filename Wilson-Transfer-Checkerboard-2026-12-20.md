# A checkerboard obstruction for the actual Wilson transfer

December 20, 2026. Test of [#232, MBE-3](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/232) for the [normalized sixteen-path comb](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/d43ff24cd829faef53a4569e1ba31bf3f32608bd/Fiber-Pivot-Analyticity-2026-12-13.md). Base 9179cb5. The first calculation rechecks a Gaussian handoff. The second is a different lower bound from a different test, valid with the interacting Wilson input in a specified regime.

## Two distinct mode tests

At identity let $B=d\mathcal B$ for one step, with unitary Fourier transforms and counting norm on links at both levels. For a parent wave $k$, children $p=k/2+\pi l$ with $l\in\{0,1\}^4$, its matrices are $\beta(p)/4$. On pairing with a transverse parent the teeth drop and
$$
 \beta(p)\rightsquigarrow 2\left(\prod_i e_i\right)\operatorname{diag}(e_j),
 \qquad e_i=(1+e^{ip_i})/2 .
$$
Averaging the two straight links gives this expression, and the two endpoint teeth are one coarse gradient. See [#173](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/173). The common scalar convention for the color metric cancels in all transfer ratios.

* **Gaussian conditional lift.** At $k=(2\pi/3,0,0,0)$ in a perpendicular polarization only two straight aliases contribute. Their absolute blocking coefficients are $\sqrt3/4,1/4$, and the fine curl energies are $1,3$. Choosing polarization 2, the other directions of the momentum are zero on both aliases. Thus the fields are transverse and the constrained minimization on the quotient is scalar. For coefficients $b_i$ and energies $w_i$, the minimum-energy lift of unit data has squared norm
$$
 \frac{\sum_i |b_i|^2/w_i^2}{(\sum_i |b_i|^2/w_i)^2}=112/25.
$$
This is the derivative of the Gaussian conditional mean on that component, by completing the square. It is a lower bound on the worst lift norm squared, not a statement about composing the same maximizing vector at successive levels.
* **Pullback test.** At $k=(\pi,\pi,\pi,\pi)$ take $w_\mu(X)=(-1)^{\sum X_i} c_\mu T$, $c=(1,-1,0,0)$ and $T$ a unit color. Then $w$ is transverse. Every child has $|e_i|^2=1/2$ and $\prod_i|e_i|^2=1/16$. Consequently
$$
 \|B^* w\|^2=\tfrac18\|w\|^2.                                   \tag{1}
$$
This concerns the **adjoint** on the specified vector. It does not require $BB^*w=w/8$. The checkerboard oscillates in all four directions.

## Full conditional inequality

Fix $k\ge0$ and an original finite torus with every side divisible by $2^{k+1}$ and resulting sides even and at least four. Now $k$ denotes a step index. Start with the isotropic Wilson probability proportional to $e^{-\beta S}$ times product Haar and put $X=\mathcal B^{(k)}U$, $Y=\mathcal B X$. Write $\tau_k$ for any common constant such that every smooth gauge-invariant $F$ of $X$ has a conditional forecast with weak gradient and
$$
 |\nabla_Y \mathbb E[F(X)\mid Y]|^2
 \le\tau_k\,\mathbb E[|\nabla_X F|^2\mid Y]                        \tag{2}
$$
almost everywhere on the test neighborhood below. Gradients are the full product group gradients in level units. This is the full-law version, without changing the gradient metric or adding an error term.

For any fixed small $\alpha>0$ it suffices that the neighborhood include all $Y=\exp(\beta^{-1/2}z)$ with $z$ in an open Euclidean ball about $\alpha w$ of radius $r\alpha$ for a fixed $r>0$, all large $\beta$. One may take arbitrarily small subballs inside. Then
$$
                      \liminf_{\beta\to\infty}\tau_k\ \ge 8 .      \tag{3}
$$
Thresholds in this limit may depend on the torus, $k$ and test neighborhood. No thermodynamic uniformity of those thresholds is used.

### Regularity and concentration needed for this test

The block map is defined and a submersion almost everywhere under product Haar. For each output link its own pivot appears only in that mean and the unnormalized sum is $a+2U_tP$ with $a$ independent of the pivot. Indeed the pivot at the midpoint occurs only in the paths of offsets $0,e_\mu$ and the backtrack cancels. With other variables fixed the radial projection of this translated sphere has invertible differential except where the radius is tangent, or its argument vanishes. These conditions have Haar measure zero by the scalar equation $2+\langle a,U_tP\rangle=0$. The pivot differential is block diagonal. Thus pushforwards have densities by local changes of variables, and this iterates a finite number of times.

Work with unnormalized measure on original links. The image density under $Y$ dominates $c\,\beta^{-m/2}$ with respect to Haar on the indicated neighborhood, for some finite $m$. At identity each differential is onto by the same pivot test. Choose smooth local coordinates $(Y,\xi)$ on the original space by the submersion theorem, centered there. The density of the coordinate change is bounded below near the origin and $S\le C(|\log Y|^2+|\xi|^2)$. Integrate over $|\xi|\le\beta^{-1/2}$ with $m=\dim\xi$. This proves the claim without requiring regularity of the density from other sheets.

Every zero-action original field is flat. All paths in an elementary comb have the same transport at flatness by plaquette swaps and backtrack removal, so all iterates are smooth there and preserve flatness. If $X$ is flat and $Y=I$, then in a gauge fixed at all even sites $X$ is identity: the holonomies of all fundamental cycles at the root are products of the identity straight two-step links, and the parallel frame agrees at every even site. The gauge change is isometric on tangent vectors and leaves $Y$ fixed. Compactness and continuity now imply that for any $\eta>0$ there is $c_\eta>0$ so that, for sufficiently small $|\log Y|$, on $S(U)<c_\eta$ the field $X$ is within $\eta$ of identity in such a gauge. Otherwise a convergent subsequence tends to a flat configuration contradicting the assertion. This argument only uses continuity near the compact flat set.

Let $p_\beta(Y)$ be the posterior probability of $S(U)\ge c_\eta$. By the lower density estimate its integral in **rescaled** $z$ coordinates on the fixed ball is bounded by a polynomial in $\beta$ times $e^{-\beta c_\eta}$. Indeed the unnormalized mass of the exceptional set is at most that exponential and the volume rescaling costs another fixed power. In particular no pointwise upper bound on a singular coarea integral is needed.

### Smooth gauge-invariant test and weak passage

Let $h$ be the final Wilson action and let $F(X)=\chi(X) h(\mathcal B X)$, where $\chi$ is a smooth invariant cutoff equal to one near the flat set and supported where every unnormalized mean stays away from zero. For example use a smooth cutoff in the sum of plaquette deficits of $X$ with sufficiently small fixed support. Extend by zero outside. On this fixed lattice both $F$ and its gradient are bounded independently of $\beta$. On the good original fields of the previous paragraph $\chi=1$ for sufficiently small $\eta$. In a pinned gauge the derivative differs from $B$ by $O(\eta)$ in operator norm. At $Y=\exp(\rho z)$, $\rho=\beta^{-1/2}$,
$$
 \nabla h(Y)=\rho W z+O(\rho^2),\qquad W=d^*d
$$
where $d$ here is the linear curl. In the angle metric $Ww=16w$. Hence on any fixed test ball
$$
 \rho^{-2}\mathbb E[|\nabla F|^2\mid Y]\le
      |B^* W z|^2+O(\eta+\rho)+C\rho^{-2}p_\beta(Y).              \tag{4}
$$
Also $\rho^{-2}\mathbb E[F\mid\exp(\rho z)]$ converges in local $L^1(dz)$ to $\frac12\langle z,W z\rangle$ by the same exceptional probability estimate. With a different common metric the corresponding Riesz representatives change on both sides.

If the lower limit of the constants is finite, take a subsequence tending to it. Pull (2) back to the ball. The log coordinate metrics converge uniformly to the constant ones, and the squared gradient of the rescaled forecast has the factor $\rho^{-2}$ relative to the original gradient. Equations (2) and (4) give a local $L^2$ gradient bound. Distributional uniqueness and weak lower semicontinuity on every smaller ball $D$ imply
$$
 \int_D |Wz|^2 dz\le (\liminf\tau_k)
             \left(\int_D |B^*Wz|^2 dz+O(\eta)|D|\right).
$$
Take $\eta\downarrow0$ and shrink $D$ to $\alpha w$. Equation (1) proves (3).

## What fails

On any prescribed finite number $K$ of consecutive steps starting at zero one can choose the initial side so that all these tests fit, then take $\beta$ sufficiently large for all $K$ lower bounds, for example $\tau_j\ge7$. Thus a claim of (2) on these neighborhoods for all such tori and couplings with $\tau_j\le4e^{\epsilon_j}$ and uniformly bounded overhead sums would force $\sum_{j<K}\epsilon_j\ge K\log(7/4)$. This excludes that universal product comparison. It does not exclude a transfer in a different norm, one estimate for a long composition, an additive correction outside the test class, or a theorem restricted to a particular cutoff-volume relation to which the fixed-volume limits above do not apply. If the good-set law in #232 is a different conditional law, its treatment of the cutoff and of discarded fields must be specified before applying (3).

The test is gauge invariant but is **not** the shear polynomial. It says nothing adverse about the actual two-reading ratio in #210.

~~~python
from fractions import Fraction as Q
b2 = (Q(3,16), Q(1,16))
energies = (1,3)
lift = sum(b/w**2 for b,w in zip(b2,energies))/sum(b/w for b,w in zip(b2,energies))**2
adjoint = 16 * Q(1,16) * 4 * Q(1,2)**5
assert lift == Q(112,25) and adjoint == Q(1,8)
print("Gaussian lift and checkerboard adjoint", lift, adjoint)
~~~

# One stress two-point threshold controls all selected energies

13 December 2026 · [Wilson audit base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

**Conditional theorem.** Let $m$ be the infimum of the support of the selected energy PVM restricted to positive energies, allowing zero as a limit point and assigning $+\infty$ to empty support. Let $m_{11}$ be the same infimum for the spectral measure of the single Euclidean insertion $J_{11}$ one physical time unit into the future. Here $J$ is the translation stress tensor and 1 is one spatial direction. Then

$$
                   m_{11}/2\ \le\ m\ \le\ m_{11}.                  \tag{1}
$$

This needs no cyclicity of the stress tensor, scattering completeness or isolated first particle. The factor $1/2$ is sharp for the structural argument, as a massive free scalar illustrates. The missing Wilson input is $m_{11}>0$. Section 5 gives an ordered test at arity two with one fixed smooth profile. Energies are in inverse units of the reference length.

## 1. Precise inputs

Fix one family and witnesses as in the pinned [acceptance specification](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean). This is an implication from the following interfaces, without an independent audit of the construction. Relabel time as 0 and space as 1 through 3. The source puts time last.

* Use the selected phase at the specified character, with its Euclidean hierarchy, unique heat ground $\Omega$, quotient rotations, differentiation and translation Ward identity. Take $J_{ab}$ to be the degree-four field F.sector.energy in [Spec/Closed](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Spec/Closed.lean). It is real, symmetric, tensorial and conserved. The same quotient identities hold in this phase by [Selection.Certificate](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Phase/Mixture.lean). Use [the compact shell law](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Euclid/Stress.lean) at distinct points.
* In its OS chamber the distinct positive-time word vectors span densely. A blank interval acts by $e^{-sH}$. A word a positive distance inside a slab acts by a bounded operator. Concatenation is composition and transverse translation is unitary conjugation. See [Spread](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/OS/Slabs.lean). Its cap bound is uniform for fixed length, bounded raw labels of bounded degree and fixed positive lower bounds on mutual distances and boundary margins, independent of slab width. Use fixed raw representatives when reading quotient fields.
* In the joint spectral calculus spatial translations have characters $e^{i p\cdot x}$ and $H$ has value $E\ge |p|$. For identification with the physical theory use [the Almanac at the selected point](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Pack.lean) with its base equalities, [Attachment.measures and projections](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Next/BOUNDARY/Core.lean), [surjectivity and boltzmann](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Projection.lean) and the forward [cone](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Mink/Geometry.lean). The isometry onto the OS space and polarization give the stated calculus on all word vectors.

## 2. From one spatial component to every component

Assume $0<M<\infty$ and $Q={\bf1}_{(0,M)}(H)$ annihilates the singleton vector $j_{11}(1,0)$. Then $Qj_{11}(u,x)=0$ at every $u>0$. Translate spatially and apply heat, using injectivity to go backwards. Spatial rotations fixing time act unitarily by covariance of the reflected Gram form and commute with $H$. Thus the same holds for all $J_{nn}$ with $n$ a spatial unit vector and by polarization all spatial $J_{ij}$.

The vectors at time $u$ are smooth in position in norm. Start at $u/2$ and use exponential damping of all polynomial moments of $(E,p)$ by the cone bound. In pairings against arbitrary future words the differentiated singleton obeys conservation by the separated derivative and quotient laws. Hence this holds as a vector identity. For spatial $b$,

$$
 -H Q j_{0b}(u,x)=-\sum_{i=1}^3 \partial_i Q j_{ib}(u,x)=0.
$$

There is no kernel on the range of $Q$, even if its spectrum accumulates at zero. By symmetry and then the same equation with $b=0$, $Q$ annihilates the whole tensor. Consequently the centered singleton for every component, obtained by subtracting its phase mean times $\Omega$, is supported at $E\ge M$. This works after changing the Euclidean time direction by any signed coordinate permutation. Rotate the entire configuration back to ordinary time, under which the tensor transforms within this same list. A reflection sign for a mixed component is harmless for norms.

## 3. A complex variable estimate with two Euclidean time directions

Let $R,a>0$. Suppose $f$ is holomorphic on a neighborhood of the closed region

$$
 D=\{z=x+iy:\ |y|\le a\ \text{or}\ |x|\ge R\}.
$$

Suppose $|f|\le B$ on the horizontal strip and $|f|\le B e^{-M(|x|-R)}$ on the two outer half-planes. For all real $x$,

$$
 |f(x)|\le B\exp\{M(\sqrt{R^2+aR}-\sqrt{a^2+x^2})\}.              \tag{2}
$$

Use $w(z)=\sqrt{a^2+z^2}$ with the branch positive on the real axis. The slits from $\pm ia$ along the imaginary axis out to infinity lie outside the interior of $D$. With $u=\Re w$,

$$
 u^2=\tfrac12\big(a^2+x^2-y^2+\sqrt{(a^2+x^2-y^2)^2+4x^2y^2}\big).
$$

For fixed $x$, this is nonincreasing in $|y|$ by differentiation and $(a^2+x^2+y^2)^2-|a^2+z^2|^2=4a^2x^2$. Hence on the boundary $|x|\le R$, $|y|\ge a$ one has $u^2\le (R^2+R\sqrt{R^2+4a^2})/2\le R^2+aR$. On a large circle in $D$, $u=|x|+O(a^2/|z|)$ uniformly by expanding the square root near 1 after factoring $z^2$. There $|x|\ge R$ for sufficiently large radius. Apply maximum modulus to $f e^{Mw}$ on the cut-off region and take the circle to infinity for each fixed $a$. The square root extends continuously to the two tips with value zero. This proves (2).

### Application between distant words

Fix a nonempty future word $W$ of distinct points and vector $v$. Put $W_+$ at its original positions translated by $+t e_0$, and $W_-$ at the reflected conjugate positions translated by $-t e_0$. Write

$$
 F_{ab,t}(y)=\langle (J_{ab}(y)-\langle J_{ab}\rangle)\,W_-W_+\rangle .
$$

All expectations here use the chosen character. Constants may depend on the word, phase, tensor and $M$. They are uniform in sufficiently large $t$ and the stated insertion coordinates.

**Outside the words in a spatial direction.** Put $x=y_i$ for any spatial axis. Choose $R$ larger by at least four than all absolute spatial coordinates of the words. For $x\ge R$, permute that direction to time. Place a reflection plane at $R-2$. All word points lie on one side and the tensor on the other. The centered singleton at time one relative to the plane has bounded norm uniformly in its transverse location. Its remaining propagation has length $x-R+1$. The opposite word vector is uniformly bounded by the cap estimate applied after reflection, with a margin of one at its far end. Original time separations may grow, but mutual distances stay bounded below. For $x\le -R$ reverse the direction. This proves

$$
 |F_{ab,t}|\le B e^{-M(|x|-R)}
$$

and gives the identical bound for the **holomorphic extension** in $x$ on those half-planes, since the only variable factor there is heat with complex duration, whose imaginary part acts unitarily. Put the singleton in the ket. The plane and opposite word vector are independent of $x$. These extensions have room beyond the stated boundaries. No condition on $y_0$ was needed. Likewise when $y_0\ge 2t$ use original time and a plane a fixed distance beyond the last point of $W_+$. The same bound on the two-word vector applies in a slab whose width grows with $t$. Thus $|F_{ab,t}|\le B' e^{-Mt}$ there.

**Middle band.** Suppose $|y_0|\le1$. In the original time direction put the insertion in a slab of width two centered at $y_0$. Subtract its mean times the blank slab. The resulting bounded operator translated by $x$ is $U_i(x) A U_i(-x)$, with $\|A\|$ uniformly bounded in the other spatial coordinates. In the matrix element between the two words it has blank intervals of lengths $t+y_0-1$ and $t-y_0-1$ on its sides, using the original word planes at $\pm t$. For either sign,

$$
 \|e^{-dH}\exp(\pm iz P_i)\|\le1\qquad(|\Im z|\le d).
$$

This follows from the cone, and the product is holomorphic in the interior by the strictly positive remaining heat margin on compact subsets. Insert these two bounded products on either side of $A$ inside the matrix element. This gives the bounded holomorphic strip with $a=t-3$. It matches each transverse heat extension on a real interval and hence throughout its connected overlap. Applying (2) gives, uniformly throughout the band,

$$
 |F_{ab,t}(y)|\le B\exp[-M(t-3)+M\sqrt{R^2+(t-3)R}].             \tag{3}
$$

Only the singleton had a spectral hypothesis. Applying exponential clustering to the matrix element between the two arbitrary words here would be circular.

## 4. Ward flux and the factor of two

Let $C(s)=\langle v,e^{-sH}v\rangle$. Then $\langle W_-W_+\rangle=C(2t)$. Take a smooth compact cutoff $\chi$ equal to one around the positive cluster and zero around the negative one. It is a product of a time factor rising from 0 to 1 in $[-1,1]$ and falling to 0 in $[2t,3t]$, and spatial factors equal to one on $[-t,t]$ and zero outside $[-2t,2t]$, using fixed smooth profiles rescaled to the indicated intervals. For sufficiently large $t$,

$$
 C'(2t)=-\sum_{a=0}^3 \int \partial_a\chi(y)\,F_{a0,t}(y)\,d^4y.    \tag{4}
$$

Take disjoint small one-point windows around all but one positive point and subtract them from $\chi$. The remainder is an allowed one-point window at the last positive point. Sum the translation identities, permuting slots, with the cutoffs fixed. The resulting derivatives move just the positive cluster, so the derivative is in the separation variable without a factor two. The phase mean drops out since each integral of a cutoff derivative vanishes.

The spatial derivatives are supported where some $|y_i|\ge t$ and the time derivative on the two bands estimated above. The sum of their $L^1$ norms is $O(t^3)$. Equations (3) and (4) imply

$$
 0\le\int E e^{-2tE}\,d\mu_v(E)=-C'(2t)
       \le C_W t^3 \exp[-Mt+O_W(\sqrt t)] .
$$

Any positive mass on a compact interval $[b,c]\subset(0,M/2)$ gives a lower bound $b\,\mu_v([b,c])e^{-2tc}$, a contradiction. A countable exhaustion and density of the span of future words, including the vacuum, give $\mathbf 1_{(0,M/2)}(H)=0$. Taking all admissible $M$ proves the lower bound in (1). The upper bound follows by testing a single vector. No uniform control in word length enters. Lorentz covariance also gives the invariant mass bound, since a spectral point of smaller timelike mass can be boosted to rest and a nonzero null point can be boosted to arbitrarily small positive energy.

## 5. A fixed two-point test in the physical Wilson order

Take any fixed raw lift $q$ of $J_{11}$ in the common degree-four register. The lift exists by definition of the quotient. A version avoiding identification of its coefficients is given below. Take a nonnegative smooth radial bump $b$ on $\mathbb R^4$ of integral one supported in a ball of radius $1/4$ around zero. Set $h(u)=b(u-2e_0)$, write $\theta$ for reflection in time zero and $q^\dagger$ for the [reflected conjugate token](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Euclid/Register.lean).

For each integer $n\ge0$ use exactly the [public Wilson smear](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/PublicWilson.lean) with labels $(q^\dagger,q)$ and test

$$
      h(\theta u)\,h(v-ne_0).
$$

Thus, at mesh $a_N$ and period index $p$, the value $A_{N,p}(n)$ is $a_N^8$ times the sum over both sites of this test at their physical positions times the finite moment. Use the isotropic periodic law of the family and its prescribed insertions, including all reference normalizations. The trace convention for the LGT coupling divides the submission coupling by the representation dimension, two for the fundamental. These are compact separated tests.

For each fixed $n$ let

$$
 D(n)=\lim_{k\to\infty}\lim_{N\to\infty}
       [A_{N,p_k}(n)-A_{N,p_k}(n+1)],                              \tag{5}
$$

where $p_k$ is the given extracted order. The inner limits use all meshes at each fixed period suitable for both tests. Suitability holds eventually in $k$. Centering either product by the corresponding constant one-point term in a translation invariant state gives the same differences in the limit. At finite mesh use the displayed formula, which does not need a vacuum fit.

**Sufficient test.** For some $M>0$ and unbounded sequence of integers $n_j$, prove

$$
                      D(n_j)\le K e^{-Mn_j},\qquad K<\infty.        \tag{6}
$$

Then the physical gap is at least $M/2$. The constants need only be for this family, extraction and probe. One may instead use the sum of (5) over a fixed finite basis of the degree-four raw register. This stronger test avoids knowing the stress coefficients. Positivity is used after the ordered limit.

**Proof of the test.** In each character $i$ let $v_i$ be the OS vector of the token smeared with $h$, $L_i=e^{-H_i}$ and $\nu_i$ its finite positive vector measure on $[0,1]$ for $L_i$. These vector integrals exist by continuity of the separated Gram form. For each $n$ the moment $\int r^n\,d\nu_i$ is the corresponding reflected smear and is continuous in the character. Indeed, each distinct pair fits after a common shift in a fixed slab for this compact support. Character evaluation of its vacuum compression is continuous in the character. The unselected cap bound and contractivity of characters give uniform domination there. This also justifies integrating the separated barycenter. Thus

$$
 D(n)=\int \int r^n(1-r)\,d\nu_i(r)\,d\mu(i).
$$

The factor $1-r$ removes every heat-ground contribution even if phase means differ. For any continuous function of $r$ the inner integral is continuous in $i$ by polynomial approximation and the uniformly bounded zeroth moment. If at the specified character there were positive weight in $(e^{-M},1)$, a continuous nonnegative test bounded by one, supported in a compact subinterval $[l,u]$ there, would have positive integral on a neighborhood. Full support of the phase law then gives $D(n)\ge c(1-u)l^n$ for some $c>0$, contradicting (6). The basis version follows termwise by positivity and then linearity of the low-energy projection.

Finally, for the selected singleton the smear multiplies $j_{11}(1,0)$ by

$$
 e^{-E}\int b(s,x)\exp(-Es+i p\cdot x)\,ds\,d^3x .
$$

The integral is at least one on the forward cone. Expand the exponential on the compact ball. Odd moments vanish, and the even moment of a complex linear form with coefficient vector $z$ is $(\int b\,s^{2k})(\sum z_i^2)^k$ by real rotations and polynomial continuation. Here $\sum z_i^2=E^2-|p|^2\ge0$. Thus smearing loses no finite energy and Section 2 applies. This proves the test. In the selected phase alone the same smeared difference has exact decay exponent $m_{11}$, by upper bounding its positive-energy Laplace integral and lower bounding on compact intervals approaching its spectral edge. The mixed test can be stronger since other phases may contribute.

## 6. Checkpoint

The new step is to pass from **one** positive threshold to the entire selected Hilbert space at half that threshold. All constants in (2)–(4) are continuum bounds for fixed words. They yield no estimate on how fast the Wilson rows in (5) converge. The first unresolved dynamical step in this route is (6) or a selected-phase version using the actual character. A nonzero finite-distance observable in [TwoPointPhysicalObservable](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/TwoPointPhysicalObservable.lean) supplies no such large-distance upper bound. Nor does the finite-box Hamiltonian scaling give one along the isotropic sequence. No positive value of $M$ has been established.

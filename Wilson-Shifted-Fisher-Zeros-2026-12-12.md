# A winding zero and a local formula in terms of partition zeros

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · [Shifted partition comparison](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/18)

The finite calculation gives an exact order $4L$ at decoupling and an exponentially accurate formula for the physical shifted partition ratio using zeros in a shrinking complex neighborhood. In the opposite direction, nontriviality of the selected continuum theory forces a growing number of distinct partition zeros with unequal multiplicities for an auxiliary interpolation. A simple attempt to prove a gap by excluding all such zeros runs into this constraint.

Throughout, $L=P/a\ge5$ is the number of sites per side, $P>1$ the integer physical period and $a^{-1}$ the integer mesh refinement factor. Write $B>0$ for the actual bare Wilson coupling. Use probability Haar measures. $U$ translates by $a^{-1}$ sites in a fixed spatial direction. Subscripts $0,s$ on partition functions indicate ordinary and shifted closure in time. The spatial shift is one reference unit. At the physical endpoint set

$$
 D=1-Z_s(1)/Z_0(1),\qquad 0<D<1.
$$

Strict positivity follows from an injective positive transfer on physical states and a nontrivial shift, and the shifted trace is itself positive by the kernel representation. The earlier comparison gives a selected energy lower bound equal to the ordered upper exponential rate of $D$ in $P$. No assumption that this rate is positive is made here.

## 1. Two paths to the same Wilson ratio

Use $y$ as a complex parameter. The following paths have their physical endpoint at $y=1$.

* **Coupling path.** Use Wilson coupling $By$ on all faces. Use $\exp(By\,\operatorname{ReTr}g/2)$ per face to keep both integrals entire. These are the usual partition zeros in complex coupling, also called Fisher zeros.
* **Temporal interpolation.** Keep all spatial weights at $B$. On each temporal face use $1-y+y k_B(g)$ where $k_B$ is the positive Wilson face weight divided by its Haar integral. Equivalently interpolate the single-link convolution between Haar averaging and normalized Wilson convolution. This gives polynomials of degree at most $d=3L^4$. Their zeros need not be Fisher zeros of the first path. At the endpoint all scalar factors cancel in the ratio.

The distinction matters because the second path will have bounds independent of $B$. On the real segment both closures have positive integrals in either path. The ordinary transfer is positive semidefinite there. The time-gauge convolution is followed by gauge projection and sandwiched by the square root $M$ of the spatial weight. Since each convolution is central the transfer restricts to the gauge-invariant slice. The shifted integral is the trace with $U$ inserted, by the same composition of slabs. [Transfer normalization in the audit](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/9179cb5593f0142879f2ab711a8b5b726b520b69/Wilson-Centered-Link-Norm-2026-12-09.md)

**Exact order.** Put $K=4L$. For both paths $Z_0-Z_s$ vanishes to order exactly $K$ at zero. For the coupling path,

$$
 Z_0(y)-Z_s(y)=3L^3(By/4)^{4L}+O_{L,B}(y^{4L+1}). \tag{1}
$$

To prove this, work on the orthogonal complement of $\ker(I-U)$, which reduces the transfer. The omitted subspace contributes zero to the difference. In a spin network remove trivial links. No vertex of the remaining support can have degree one, by invariance. Each nonempty support therefore contains a cycle. The cubic torus of side at least five has girth four, and every four-cycle is an elementary plaquette. With four supported links all spins are the same by the bivalent constraint. For spin $1/2$ the gauge-invariant multiplicity on the loop is one. Its function is the fundamental plaquette character, unchanged by reversing orientation. The empty support is a constant and is absent in this restriction.

For the coupling path divide each temporal multiplier by the trivial multiplier locally near zero. The spin $m/2$ multiplier is $I_{m+1}(By)/I_1(By)$, of order $m$ and equal to $By/4+O(y^3)$ for $m=1$. This follows by the SU(2) class integral with density $(2/\pi)\sin^2 t$ and characters $\sin((m+1)t)/\sin t$, or by expanding the exponential there. The convolution is analytic in Hilbert–Schmidt norm near zero by its bounded analytic kernel. Hence its tensor product on the restricted physical space has zero coefficients through degree three, and coefficient $(B/4)^4$ times the restricted elementary fundamental plaquette projection at degree four. This uses completeness of the spin networks, so it includes all higher spins. $M(0)=I$ and the removed scalar is one at zero. Taking the $L$th power and tracing gives (1), since on the complete $3L^3$-dimensional plaquette space $U$ permutes plaquettes without fixed points. Inserting $I-U$ allows this trace to be taken on the complete space. Products of at least two Hilbert–Schmidt series justify the trace expansion.

For the temporal interpolation every nontrivial link contributes exactly one $y$, irrespective of spin. The coefficient before sandwiching at degree four is the sum of the positive diagonal contributions from **all** constant nonzero spins around elementary plaquettes. Call it $J$. On the restricted subspace the leading transfer coefficient is $MJM$, with $M$ invertible and commuting with $U$. It is positive, compact and nonzero there. The leading trace $\operatorname{Tr}((I-U)(MJM)^L)$ is strictly positive by taking the real part and using $I-\operatorname{Re}U>0$ on this subspace. All integrals are real for real $y$. This proves exact order also on the polynomial path. In both cases the common partition value at zero is positive.

## 2. A formula with a controlled error at the physical point

Choose $A\ge2$, and put

$$
 q=e^{-A},\quad r=1-q,\quad R=1-q/2,\quad R'=1-q/4,\qquad
 y(z)=-\log(1-z)/A .
$$

Use the principal logarithm. This is one-to-one on the disk and $y(r)=1$. Record the distinct zeros $\alpha$ of either partition function in $y(\{|z|<R'\})$ with signed multiplicities $n_\alpha=\operatorname{ord}_\alpha Z_s-\operatorname{ord}_\alpha Z_0\ne0$. Write $\zeta_\alpha=1-\exp(-A\alpha)$. The search region lies inside

$$
 -\log(2)/A < \operatorname{Re} y < 1+\log(4)/A,\qquad
 |\operatorname{Im} y|<\pi/(2A).
$$

In particular $\zeta_\alpha\ne0$ and none lies on $[0,r]$. Define

$$
 \Psi_K(v)=\log|1-v|+\operatorname{Re}\sum_{j=1}^{K-1}v^j/j,\qquad
 Q=\sum_\alpha n_\alpha\Psi_K(r/\zeta_\alpha),\qquad
 V=\begin{cases} L^4(1+B)&\text{coupling path},\\ L^4&\text{temporal interpolation}.\end{cases}
$$

There is an absolute constant $C$, allowed to increase below, such that

$$
 \left|\log(1-D)-Q\right|
 \le C V q^{-2} (r/R)^K
 \le C V q^{-2} e^{-2Lq}. \tag{2}
$$

This is a signed formula. Individual terms at $|\zeta_\alpha|<r$ can be extremely large. Direct floating-point subtraction of them may be unusable.

**Proof.** Form the logarithmic derivative

$$
 h(z)=\frac{d}{dz}\log\frac{Z_s(y(z))}{Z_0(y(z))}
     =\sum_\alpha \frac{n_\alpha}{z-\zeta_\alpha}+g(z).
$$

The regular part $g$ is analytic on $|z|<R'$ and satisfies $\sup_{|z|\le R}|g(z)|\le C V/q$. Here are explicit growth estimates for this assertion.

1. For the temporal polynomial take ordinary partial fractions in $y$ for the logarithmic derivatives. The total number of roots with multiplicity is at most $2d$. For the coupling path, each $Z(0)=1$ and $\log|Z(y)|\le 6L^4B |y|$. Jensen's formula on a circle of radius between eight and nine avoiding zeros bounds the number of roots in $|y|\le5$ by $C V$. In $|y|\le2$ the logarithmic derivative is the sum of the fractions for roots inside a zero-free circle of radius $b\in(4,5)$ plus a regular function bounded by $CV$. Indeed divide out the disk Blaschke factors $b(y-\alpha)/(b^2-\bar\alpha y)$ of these roots, including multiplicity. The resulting nonvanishing function has a holomorphic logarithm with real part at most $30L^4B$ by the boundary bound and nonnegative real part at the origin. The derivative is bounded by $C V$ on $|y|\le2$ by the disk Carathéodory estimate, or by the positive harmonic Poisson formula for $30L^4B$ minus this real part. The regular terms $\bar\alpha/(b^2-\bar\alpha y)$ from the factors also sum to at most $CV$. The image of $|z|\le R'$ is within $|y|<2$.
2. A root in the image contributes $y'(z)/(y(z)-\alpha)$. Subtract $1/(z-\zeta_\alpha)$. With $u=(z-\zeta_\alpha)/(1-z)$ the difference is
   $$
    (1-z)^{-1}\left(1/\log(1+u)-1/u\right).
   $$
   The log is the difference of the two branch logs since both arguments have positive real part. The parenthesis is bounded absolutely for $|u|\le1/2$ by the removable singularity. For $|u|>1/2$ use $|\log(1+u)|\ge\log(1+|u|)$, by the exponential series. Each error is at most $C/q$.
3. For any root outside the indicated image, if $|z|\le R$ then $|A(y(z)-\alpha)|\ge c q/|1-z|$ with an absolute $c>0$. Indeed if the left side were smaller, $\zeta=1-e^{-A\alpha}$ would have $|\zeta-z|<q/4$ by the exponential series, and the principal branch would give $y(\zeta)=\alpha$. Thus the contribution is at most $C/q$. The regular term from step 1 is multiplied by $y'(z)$, bounded by $2/(Aq)$.

By (1) and its polynomial counterpart $h$ has a zero of order $K-1$. Consequently the Taylor coefficients of $g$ through degree $K-2$ exactly cancel those of the pole sum. Along $[0,r]$ integrate each pole minus its Taylor polynomial of degree $K-2$ and take real parts. Its contribution per unit residue is precisely $\Psi_K(r/\zeta_\alpha)$, even when the Taylor series of the pole fails to converge at $r$. Only the **finite** polynomial has been subtracted. The remaining Taylor tail of $g$ integrates to at most $CV q^{-1} r(r/R)^{K-1}/(1-r/R)$ by Cauchy's estimate. This proves (2).

## 3. What nontriviality forces about the roots

Counting distinct roots with unequal multiplicities is easier than controlling their signed sum. Write $n$ for that count in the above image. There is a second, independent inequality for $n\le K-1$:

$$
 D\le \frac{CV}{q}\,(r/R)^{K-1}
                  \left(\frac{CV}{q r}\right)^n. \tag{3}
$$

In particular it does not cost a factor per copy of a multiple root. The proof handles roots close to the decoupling point.

First bound the distance from the real evaluation path to roots. On the coupling path for $y$ real, changing $y$ by $u$ changes either partition integral by at most $(e^{6L^4 B|u|}-1) Z(y)$ in modulus. Thus both have zero-free radius at least $c/V$ there.

For the polynomial path let $F(y)=1-Z_s(y)/Z_0(y)$ on $[0,1]$. Stop at the first $y_*$ where $F(y_*)=D/2$. It exists by continuity and $F(0)=0$. For either polynomial and $0<y\le y_*$ the distance to every root is at least $c y/V$. To see this, expand in the temporal faces, choosing for each either its normalized Wilson factor or 1. This writes the partition function in the form

$$
 Z(y)=\sum_{E\subseteq\{1,\ldots,d\}} c_E\, y^{|E|}(1-y)^{d-|E|},
 \qquad 0<c_E\le Z_0(1).
$$

For the upper bound on $c_E$, each slice transfer with some links Haar averaged is between zero and the full transfer in operator order. The single-link difference has nonnegative multipliers, tensor products preserve the order, and one sandwiches with $M$ and restricts to the physical space. The possibly different slice transfers have Schatten $L$-norm at most $Z_0(1)^{1/L}$ by min-max. Trace Hölder, including the unitary closure if present, proves the bound. Positivity of $c_E$ follows separately from its integral.

For $0<y\le 1/2$, a complex perturbation $u$ changes each term relatively by at most $e^{d |u|/y}-1$ by expanding the factors. For $1/2<y\le y_*$ write

$$
 p(v)= (1+2v)^d Z((y+v)/(1+2v)).
$$

As a polynomial in $v$ this has nonnegative coefficients by the subset expansion. At $v=1/d$ one has

$$
 p(1/d)\le e^2 Z_0(y)
$$

because $Z_s(x)\le Z_0(x)$ by the trace and $Z_0$ is nondecreasing on the real segment by the same transfer order. Hence for $0\le v\le 1/d$, $p(v)-p(0)\le dv\, e^2 Z_0(y)$ by convexity. The absolute perturbation for $|u|\le v$ is at most this difference by expanding each factor. Since $Z_s(y)\ge Z_0(y)/2$ up to the stopping point, taking $v=c/d$ proves the asserted radius.

Now multiply $h$ by $\prod_\alpha (z-\zeta_\alpha)/(1-\bar\zeta_\alpha z)$ over distinct unmatched roots. This product times $h$ is holomorphic on $|z|<R'$ and bounded by $CV/q$ on $|z|\le R$ by the partial fraction estimates above. Each pole is simple, and after its factor cancels it the denominator is at least $1-R$ in modulus. The zero of order $K-1$ at the origin gives the additional factor $(t/R)^{K-1}$ on $0<t\le r$ by Schwarz's lemma. For $y(t)\le y_*$ each Blaschke factor has modulus at least $c t q/V$ since

$$
 |y(t)-\alpha|\ge c y(t)/V\ge c t/(AV),\qquad
 |y(t)-y(\zeta_\alpha)|\le 4 |t-\zeta_\alpha|/(Aq).
$$

On the coupling path use the same stopping point or go all the way to $r$. Divide out the factors and use $t^{K-1-n}\le r^{K-1-n}$. Integration from zero to the stopping point gives (3) because $-\log(1-D/2)\ge D/2$.

## 4. Consequences along the specified isotropic sequence

The selected theory has some positive spectral weight at finite energy. Indeed the selected centered trace has zero one-point function and a strictly positive leading short-distance two-point coefficient. Its opposed-time kernel is a squared OS norm. At sufficiently small fixed positive separation the corresponding vector is nonzero and orthogonal to the vacuum. The selected heat ground space is the vacuum line and the attachment identifies the energy measure. This argument only uses nontriviality. It supplies no lower endpoint away from zero. [Centered trace and positive leading coefficient](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean#L60-L75) · [Leading asymptotic](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean#L129-L135) · [Opposed positions and Gram identity](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/TwoPointPhysicalObservable.lean#L36-L53) · [Every-phase heat transport](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Projection.lean#L20-L51)

By [the shifted comparison](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/18) there is therefore a finite $m^+>0$ such that

$$
 D\ge e^{-m^+P} \tag{4}
$$

for every sufficiently large extracted period and every sufficiently fine mesh at that period. Indeed take $m^+$ strictly above the energy of some bounded interval of nonzero spectral weight. A violation on arbitrarily fine meshes for arbitrarily large extracted periods would exclude that interval by the comparison. Its proof uses the ordinary periodic four-slab expectation to control the two indices in a thermal transition. The shifted integral does not serve as a field construction.

Take $0<\theta<1$ fixed and $A=\theta\log L$. For the **temporal interpolation** (3) and (4) imply, at each such fixed period,

$$
 \liminf_{N\to\infty}\frac{n\log L}{L^{1-\theta}}
 \ \ge\ \frac{2}{4+\theta}. \tag{5}
$$

Indeed $-\log(r/R)\ge q/2$, $\log(CV/(qr))=(4+\theta)\log L+O(1)$, and $m^+P$ is constant in this limit. If $n>K-1$ the lower bound on the count already holds. This proves the presence of many distinct unequal multiplicities in a tube of width $O_\theta(1/\log L)$ in the interpolation variable. It makes a sparse-pole proof of a positive gap by (3) at these scales impossible. For the coupling path the same computation keeps the explicit $\log(1+B)$ in both prefactors in (3). If $1+B\le C_P L^\nu$ eventually at a fixed period, the bound in (5) becomes $2/(4+\theta+\nu)$ in the **rescaled coupling** variable. No beta-function estimate is needed for the polynomial version.

In contrast, (2) retains the cancellations. With the temporal interpolation and the same $\theta$, the ordered upper rate of $D$ equals

$$
 \limsup_{\ell\to\infty}\limsup_{N\to\infty}
  -P^{-1}\log\big(\min(1,|Q|)\big). \tag{6}
$$

For each fixed large period the error in (2) tends to zero. By (4), $-\log(1-D)$ is bounded below by a positive period-dependent constant. Clipping this quantity at one gives a number between $D$ and $D/(1-e^{-1})$ by concavity of $1-e^{-x}$. Thus (2) changes the clipped logarithmic rate by a term tending to zero at fixed period, plus at most $-\log(1-e^{-1})/P$ for the comparison to $D$. The latter disappears in the outer limit. This also proves (6) if the logarithm of the ratio itself becomes arbitrarily large in absolute value.

**Checkpoint.** A sufficient Wilson estimate is $|Q|\le e^{-\sigma P}$ for one $\sigma>0$ at arbitrarily large extracted periods and arbitrarily fine meshes within each. Only the signed roots in the displayed shrinking neighborhood are needed. No proof of this cancellation is known here. The order $4L$ at zero gives no permission to evaluate a strong-coupling series at the physical point. The nontriviality argument gives the opposite side of the required inequality. These are mathematical reductions using the cited reconstruction, with no independent end-to-end proof of a gap.

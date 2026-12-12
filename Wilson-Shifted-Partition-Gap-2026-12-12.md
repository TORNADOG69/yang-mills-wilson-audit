# A single shifted Wilson partition ratio bounds the physical threshold

12 December 2026 · [Starting point 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

The criterion below uses **one scalar per periodic box**, with no field insertions in that scalar. It needs no estimate of the number of low levels, thermal entropy, Perron weight or renormalization matrices. In particular the bound survives an arbitrary thermal degeneracy at zero spatial momentum. The required exponential estimate on the scalar remains open.

## Statement

For the accepted SU(2) Wilson sequence take the gauge-invariant transfer $S$ through one physical reference unit. At cutoff $N$ this is the $a_N^{-1}$ power of the one-step transfer. Normalize its largest eigenvalue to one. Let $P$ be the physical period and let $U$ translate one spatial direction by **one physical reference unit**. Define

$$
 D_{N,p}=1-\frac{\operatorname{Tr}(S^P U)}{\operatorname{Tr} S^P},\qquad
 d_*=\limsup_{\ell\to\infty}\ \limsup_{N\to\infty}
        \frac{-\log D_{N,o.\mathrm{per}(\ell)}}{P_{o.\mathrm{per}(\ell)}} . \tag{1}
$$

Use $-\log 0=+\infty$. The trace in the numerator is the partition function with the last spatial slice identified with a translated first slice, using exactly the same plaquette weights. Both traces include every center sector. In particular the denominator is the original periodic partition function with the same normalization. The ratio is real and positive by integration of the positive transfer kernel with the translated endpoint. It is at most one by unitarity and positivity of $S^P$.

**Claim.** The infimum of positive energies in the selected relativistic theory is at least $d_*$, in inverse reference units. If (1) is infinite there are no positive energies. In particular it would suffice to find some $\sigma>0$ and arbitrarily large extracted periods at each of which arbitrarily fine meshes satisfy $D_{N,p}\le e^{-\sigma P_p}$. No periodic limit of the partition ratio itself is necessary.

The proof first bounds the mixed theory. It uses a thermal fourth moment of each fixed separated word. This moment is available from the actual convergence hypotheses. The shifted partition estimate is the only new dynamical input needed for positivity in this criterion.

## Finite trace estimate

Work in a joint orthonormal basis with $S$ eigenvalues $\lambda_i=e^{-E_i}>0$ and $U$ eigenvalues $z_i$ on the unit circle. The temporal SU(2) Wilson convolution has strictly positive character multipliers at positive coupling, and the spatial factors are invertible at fixed parameters. Restriction to physical states preserves injectivity. The finite-box transfer is compact with a bounded kernel. Write $Z=\operatorname{Tr}S^P$ and $\pi_i=\lambda_i^P/Z$. Thus

$$
 \sum_i\pi_i |1-z_i|^2=2D.
$$

For any fixed integer width $w\ge1$, let $W$ be a bounded insertion slab with the same scalar normalization as $S^w$. Set

$$
 v_i=\lambda_i^{-w}W e_i,\quad v_{ji}=\langle e_j,v_i\rangle,\quad
 B=\frac{\operatorname{Tr}\big(S^{P-4w}(W^*W)^2\big)}{Z},\qquad
 L=U W U^*-W .
$$

Here $e_i$ denotes a basis vector. Take $P>4w+2$. A diagonal estimate and a separate estimate for the outgoing index are

$$
 \sum_i\pi_i\|v_i\|^4\le B,\qquad
 \sum_j\left(\sum_i\sqrt{\pi_i}|v_{ji}|^2\right)^2\le B . \tag{2}
$$

For the first, keep diagonal squares in the trace. For the second, the displayed sum is bounded by the full squared Hilbert–Schmidt norm of $W S^{P/2-2w} W^*/\sqrt Z$. This squared norm is

$$
 Z^{-1}\sum_{i,l}(\lambda_i\lambda_l)^{P/2-2w}
          |(W^*W)_{il}|^2 \ \le\ B
$$

by arithmetic–geometric mean and symmetry in $i,l$. These steps use positive exponents and trace ideals at each fixed cutoff. No bounded inverse power of $S$ on the Hilbert space is assumed.

For $M>0$ restrict to $E_j-E_i<M$, allowing differences of either sign. Then $\pi_i\le e^{PM/2}\sqrt{\pi_i\pi_j}$. Consequently

$$
 \begin{aligned}
 R_M&=\sum_{E_j-E_i<M}\pi_i|v_{ji}|^2|z_j-z_i|^2\\
 &\le 2\sum_i\pi_i|1-z_i|^2\|v_i\|^2
   +2 e^{PM/2}\sum_j\sqrt{\pi_j}|1-z_j|^2
                       \sum_i\sqrt{\pi_i}|v_{ji}|^2\\
 &\le 2(1+e^{PM/2})\sqrt{8D B}. \tag{3}
 \end{aligned}
$$

In the last line use (2), Cauchy–Schwarz and $|1-z_i|^4\le4|1-z_i|^2$. The outgoing estimate matters when many initial states can feed the same final state. A dimension bound times the maximal matrix element would incur a multiplicity cost.

For fixed integers $n\ge1$, and eventually $P>2w+2n+2$, define

$$
 C_n=\operatorname{Tr}(S^{P-2w-n} L^* S^n L)/Z
    =\sum_{i,j}\pi_i |v_{ji}|^2 |z_j-z_i|^2 e^{-n(E_j-E_i)} .
$$

The same expression defines $C_0$. Split off $E_j-E_i\ge M$ and use Cauchy–Schwarz for the remaining positive sum. This gives the entirely periodic comparison

$$
 0\le C_n\le e^{-nM} C_0+\sqrt{R_M C_{2n}} . \tag{4}
$$

Reverse transitions have not been dropped or evaluated in a zero-temperature state.

## Passing through refinement and volume

Use any finite complex linear combination of registered word smears compactly supported at separated configurations in the interior of a fixed slab. Use the family's calibrated cylinders and the standard mesh power per letter. Pick the integer width $w$ after choosing the test. Each stencil then fits inside for fine enough meshes. The unshifted and translated insertions have the same width. Translation of the entire word gives $UWU^*$ up to the choice of spatial sign, which leaves $D$ unchanged.

Slab composition follows by splitting the spatial action in halves, integrating the common boundary and projecting onto gauge invariants. Reversal gives the adjoint by the actual reflection of labels and conjugation. Each term of $(W^*W)^2$ involves four word supports in disjoint consecutive slab interiors. A positive time margin separates them even with no additional gap. The traces $C_0,C_n,C_{2n}$ similarly use separated pairs. Each resulting term is a public separated test for all sufficiently large periods. The UV limit is along the full refinement at each suitable period. The IR limit is along the specified extraction afterwards. Thus $B$ has finite ordered limit and each $C_n$ has ordered limit

$$
 c_n=\langle (U_{\rm OS}-I)v,e^{-nH}(U_{\rm OS}-I)v\rangle
$$

in the mixed chamber, where $v$ is the OS vector of the word combination. The shifted identification in (1) has not been used as a construction of any field limit. Only the ordinary periodic law occurs in these tests. [Wilson source and stencils](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Construction.lean#L22-L119) · [Physical scale and convergence order](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean#L33-L57) · [Periodic tests](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/PublicWilson.lean) · [Slab representation](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/OS/Slabs.lean#L99-L160)

Take $0<M<\sigma<d_*$. For arbitrarily large extracted periods there are arbitrarily fine meshes with $D\le e^{-P\sigma}$. At each such period first take that mesh subsequence in (3)–(4). The three ordinary pairings and $B$ have their full row limits. Next take those periods to infinity. The factor $(1+e^{PM/2})e^{-P\sigma/2}$ tends to zero. For every fixed $n$ this yields

$$
 c_n\le e^{-nM}c_0 . \tag{5}
$$

The conclusion also holds with $M<\sigma$ if the displayed exponential inequality is directly assumed on those meshes. Constants in (2)–(4) are absolute. Bounds on the periodic tests can depend on the whole word combination, $w$, and $n$. None is needed uniformly as $n$ grows. In particular the procedure makes no exchange of long physical separations with the UV or volume limits.

## Why a single spatial direction suffices

From (5) the mixed projection on $0<H<M$ kills $(U_{\rm OS}-I)v$, by integrating the heat multiplier and taking $n$ arbitrarily large. Word smears are total by the word Gram construction and approximation to distinct point configurations using continuity there. The inequality also passes directly to every phase for this vector family. Indeed the nonnegative squared norm of the projection can be tested instead with continuous nonnegative functions of $e^{-H}$ supported in $(e^{-M},1)$. For polynomials the phase pairings of the translated differences are continuous with the stated barycenter by whole-word slot evaluation. They extend to continuous functions by uniform approximation since the phase norms are bounded on the compact character space. Full support forces these nonnegative pairings to vanish everywhere. Density now gives

$$
 \mathbf1_{(0,M)}(H_\alpha)(U_\alpha-I)=0
$$

in every character chamber. [Resolution and selected heat clause](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Phase/Mixture.lean#L65-L148) · [Every-phase attachments](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Pack.lean#L117-L202)

For the chosen relativistic realization the attachment identifies the heat and translation spectral measures. Its joint support at $0<p_0<M$ would therefore have to lie in $p_1\in2\pi\mathbb Z$ in the radian convention. By Poincaré covariance the support is Lorentz invariant. An arbitrarily small boost along that axis moves any such point off these planes while leaving energy strictly in the interval, since the derivative of $p_1$ in rapidity is $\pm p_0\ne0$. This contradiction removes the entire interval, including possible rest energies. The selected zero-energy space is the vacuum line. Taking $M$ up to $d_*$ proves the claim. [Projection transport](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Next/BOUNDARY/Core.lean#L198-L214) · [Heat and surjectivity](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Projection.lean#L20-L51) · [Boosts](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Mink/Boost.lean#L26-L105)

## A finite kernel formulation and checkpoint

When $P$ is even let $K$ be the kernel of $S^{P/2}$. Unitarity and the trace identity give

$$
 D=\frac{\|S^{P/2}(I-U)\|_{\rm HS}^2}{2\|S^{P/2}\|_{\rm HS}^2}
   =\frac{\int |K(X,Y)-K(X,UY)|^2\,dX\,dY}
          {2\int |K(X,Y)|^2\,dX\,dY}.
$$

For arbitrary periods one can use the spectral half power for the first equality. Also $D$ for a unit physical shift is bounded by $a_N^{-2}$ times the corresponding deficit for one mesh shift, by telescoping the translation in Hilbert–Schmidt norm.

**First missing step.** Prove an exponential upper bound with some fixed positive physical rate for this normalized displacement in the actual SU(2) isotropic Wilson boxes as specified in (1). Merely showing convergence of the ratio to one gives no positive $d_*$. The proof does not assume its converse, since the full trace can include states invisible to local physical fields. It supplies no unconditional positive lower bound and no independent verification of a mass gap.

# Trace-normalized one-sided bridge loss and signed Fisher-score reduction

**Scope.** These are conditional transfer identities and sufficient estimates. They do not establish a Wilson likelihood bound, a uniform thermal-excess bound, or the continuum Yang–Mills mass gap. In particular the displayed conditions below have not been verified for the registered Wilson stencil.

## 1. Transfer and endpoint conventions

Let $T$ be a real symmetric strictly positive-definite transfer operator, with strictly positive kernels for the integer powers used below. Work in finite dimension, or assume all displayed traces, Hilbert–Schmidt norms and kernel quotients are well defined. Normalize its Perron eigenvalue to one and put $Z_m=\operatorname{Tr}T^m$. Use the same underlying reference measure for all kernels. Write $a>0$ for the lattice spacing and $H=-a^{-1}\log T\geq0$ for the physical transfer energy; this notation does not presume a local Hamiltonian formula.

Let $A=A^*$ be a real elementary insertion of width $k$. For a time filter displacement $b>0$ and equal guard $g>0$, define the signed kernel
$$
N=T^g(T^b A-A T^b)T^g,\qquad L=2g+k+b.
$$
Thus $N^*=-N$, and $N$ occupies span $L$. One may equally start with any centered signed kernel of span $L$ for which the following bridge forecasts are valid. Assume $N\ne0$. For a temporal period $P=2L+2d$, $d\ge0$ integer, let
$$
h(x,y)=N(x,y)/T^L(x,y),\qquad
\mu_P(dxdy)=\frac{T^L(x,y)T^{P-L}(y,x)}{Z_P}\,dxdy.
$$
Write $D_{\rm near}=\int |h|^2d\mu_P$. Extending the right endpoint by $d$ gives the conditional forecast
$$
h_{\rm far}= (NT^d)/T^{L+d}.
$$
Both arcs now have span $P/2$, so its squared norm is
$$
D_{\rm far}= Z_P^{-1}\|NT^d\|_{\rm HS}^2.
$$
The bridge Markov property and conditional Jensen imply $0\le D_{\rm far}\le D_{\rm near}$. The expression for $h_{\rm far}$ is a kernel quotient, not an operator product with an inverse kernel.

At the shorter antipodal period $2L$, put
$$
\mu_0(dxdy)=\frac{T^L(x,y)^2}{Z_{2L}}dxdy,\quad
D_0=\|N\|_{\rm HS}^2/Z_{2L},\quad w=|h|^2/D_0,
\quad
R'=\frac{Z_{2L}}{Z_P}\frac{T^{P-L}(x,y)}{T^L(x,y)}.
$$
Both $w$ and $R'$ are nonnegative, with mean one under $\mu_0$. Direct kernel integration proves
$$
\frac{D_{\rm near}}{D_0}=\mathbb E_{\mu_0}[wR'].
$$

## 2. Exact cancellation of ordinary thermal energy

Use a real orthonormal transfer eigenbasis, $T\psi_n=\lambda_n\psi_n$, $0<\lambda_n\le1$. Define probability measures on the energy labels
$$
\pi_n=\frac{\sum_m|N_{mn}|^2}{\|N\|_{\rm HS}^2},\qquad
\tau_n=\lambda_n^{2L}/Z_{2L},\qquad E_n=-a^{-1}\log\lambda_n.
$$
For $s=2da\ge0$,
$$
\boxed{\frac{D_{\rm far}}{D_0}
=\frac{\mathbb E_\pi e^{-sE}}{\mathbb E_\tau e^{-sE}}.}
$$
Indeed the numerator is $\|NT^d\|_{\rm HS}^2/\|N\|_{\rm HS}^2$, and the denominator is $Z_P/Z_{2L}$. This retains the original period's trace normalization and cancels the ordinary thermal background exactly.

Let $\pi_t,\tau_t$ denote the respective exponentially tilted and renormalized probability measures at parameter $t$. Whenever the energy expectations exist (or by regularized monotone spectral integrals),
$$
\log(D_{\rm far}/D_0)
=-\int_0^s(\mathbb E_{\pi_t}E-\mathbb E_{\tau_t}E)\,dt.
$$
Define $J_+(s)=\int_0^s(\mathbb E_{\pi_t}E-\mathbb E_{\tau_t}E)_+\,dt$. If only the **one-sided** actual marked likelihood bound $\mathbb E_{\mu_0}(wR')\le1+\varepsilon$ holds, with $\varepsilon\ge0$, then
$$
\boxed{0\le1-\frac{D_{\rm far}}{D_{\rm near}}
\le1-\frac{e^{-J_+(s)}}{1+\varepsilon}
\le \varepsilon+J_+(s).}
$$
No lower likelihood bound or bare-source variance appears here. A proved geometric contraction with loss at least $\eta$ necessarily requires $\log(1+\varepsilon)+J_+(s)\ge -\log(1-\eta)$.

The common thermal-energy excess is not the energy **difference** transferred by the insertion. A time commutator suppresses equal-energy matrix elements but does not control the common energy carried by the pair. The required $J_+$ estimate is source-relative.

A weaker route to a likelihood bound follows from exact trace moments:
$$
\mathbb E_{\mu_0}(R')^2
=\frac{Z_{2L}Z_{2(P-L)}}{Z_P^2}=Q.
$$
The squared-likelihood tilted endpoint law is exactly ordinary antipodal period (2(P-L)). Consequently
$$
\mathbb E_{\mu_0}(wR')\le
\sqrt{Q\,\mathbb E_{\mu_{2(P-L)}}w}.
$$
The last expectation evaluates the *same short-period forecast mark* on the longer ordinary endpoint law, not the longer period's own registered forecast. Alternatively the bound is $\sqrt{Q\,\mathbb E_{\mu_0}w^2}$. These exact sufficient conditions do not require a pointwise kernel ratio. Neither a uniform cross-period forecast comparison nor a volume-uniform thermal trace ratio is proved here.

## 3. Signed Fisher score and high-order microscopic truncation

For a real spectral function $X=X(T)$ with finite thermal second moment define
$$
S_X(x,y)=\frac{(T^L X)(x,y)}{T^L(x,y)}-\mathbb E_\tau X.
$$
Hilbert–Schmidt integration gives an exact isometry,
$$
\mathbb E_{\mu_0}S_X=0,\qquad
\|S_X\|_{L^2(\mu_0)}^2=\operatorname{Var}_\tau(X).
$$
In particular $S_H$ (up to the sign of the period derivative) is the Fisher score for changing one arc of the short endpoint law. Its ordinary variance is the physical thermal-energy variance.

For integer $j\ge1$, $T^{L+j}/T^L$ is a microscopic added-layer likelihood before trace normalization. Set
$$
p_r(T)=a^{-1}\sum_{j=1}^r\frac{(1-T)^j}{j},\qquad r\ge1.
$$
For $x=aE\le1$, the logarithm series tail is bounded by $e x^{r+1}/(r+1)$; for $x\ge1$ it is at most $x\le x^{r+1}$. Thus
$$
|H-p_r(T)|\le C_r a^r H^{r+1}.
$$
By the isometry and Cauchy–Schwarz,
$$
|\mathbb E_{\mu_0}w(S_H-S_{p_r})|
\le C_r a^r(\mathbb E_{\mu_0}w^2)^{1/2}
(\mathbb E_\tau E^{2r+2})^{1/2}.
$$
Suppose the actual normalized mark has cap $w\le C a^{-9}$, and suppose a fixed earlier physical thermal trace ratio $Z_{2L-j_0}/Z_{2L}$ is uniformly bounded, with $a j_0$ bounded away from zero and $2L-j_0\ge0$. Then
$$
\mathbb E_\tau E^m\le
\left(\frac{m}{e a j_0}\right)^m \frac{Z_{2L-j_0}}{Z_{2L}}.
$$
Taking $r\ge5$ makes the marked score approximation error $O(a^{r-9/2})=o(1)$. This is conditional at fixed physical volume; the trace-ratio hypothesis is not established uniformly in the volume.

Expanding $p_r$ shows $S_{p_r}$ is a finite signed linear combination of
$$
\frac{T^{L+j}(x,y)}{T^L(x,y)}-\frac{Z_{2L+j}}{Z_{2L}},\qquad 1\le j\le r,
$$
with explicit coefficients of size $O_r(a^{-1})$. Thus the high-energy part of the physical Fisher score can be removed using the trace-ratio hypothesis, without assuming locality of $\log T$. The signed cancellation or local relaxation of the remaining microscopic layer scores is an additional problem; bounding their raw sup norms is not sufficient.

For a close physical increment $u\ge0$, define the signed functional
$$
\mathcal J(X)=\frac{\int W(x,y)(T^L X)(x,y)dxdy}{\|N\|_{\rm HS}^2},\qquad
W=|N|^2/T^L.
$$
At allowed integer increments, the exact near likelihood reading is
$$
D_{\rm near}(u)/D_0=\mathcal J(e^{-uH})/\mathbb E_\tau e^{-uE}.
$$
Where the continuous interpolation is positive and differentiable its log derivative is
$$
-\frac{\mathcal J(H e^{-uH})}{\mathcal J(e^{-uH})}+\mathbb E_{\tau_u}E.
$$
The same uncentered HS estimate, using $e^{-uH}\le1$, bounds the approximation of $\mathcal J(H e^{-uH})$ by $\mathcal J(p_r(T)e^{-uH})$ uniformly in $u\ge0$. Passing to the log derivative requires the likelihood denominator bounded below. No positivity assertion for arbitrary fractional-time kernels is needed for the integer-increment identities.

Importantly, $\mathcal J$ is not a positive spectral functional in general. Its spectral weights are
$$
\zeta_n=\frac{\lambda_n^L\langle\psi_n,W\psi_n\rangle}{\|N\|_{\rm HS}^2},\qquad
\sum_n\zeta_n=1,\qquad \sum_n|\zeta_n|\le(\mathbb E_{\mu_0}w^2)^{1/2}.
$$
The last inequality follows from Hilbert–Schmidt Cauchy–Schwarz. For a nonzero real skew $N$ on a discrete state space, $W$ has zero diagonal and nonzero off-diagonal entries, and is therefore not positive semidefinite. In finite dimension its spectral-basis diagonal entries cannot all be nonnegative (their sum is zero); hence the signed nature of the likelihood weights is genuine. No Jensen or positive spectral log convexity can be presumed for $\mathcal J$. This differs from the positive measures $\pi,\tau$ in Section 2.

## 4. Conditional dual fast-score estimate

Let $h$ be the actual forecast on any probability space, $D=\|h\|_2^2>0$, $w=h^2/D$. For a conditional redraw projection $P_B$, let $q,q'$ be iid redraws given the frozen exterior $B$, and $I=\mathbb E\operatorname{Var}(h|B)$. For a real score $G$, symmetry gives
$$
\langle h^2,(I-P_B)G\rangle
=\tfrac12\mathbb E[(h(q)-h(q'))(h(q)+h(q'))(G(q)-G(q'))].
$$
Consequently
$$
\frac{|\langle h^2,(I-P_B)G\rangle|}{D}
\le 2\sqrt{I/D}
\big(\mathbb E[wG^2]+\mathbb E[(P_Bw)G^2]\big)^{1/2}.
$$
The cross mark $P_Bw$ is essential. The inequality follows by Cauchy–Schwarz, $\mathbb E(h-h')^2=2I$, and expansion of the two remaining squares.

More generally let $U$ be a positive selfadjoint Markov contraction, and use its stationary $m$-step pair. Then
$$
\mathbb E(h(q)-h(q'))^2=2\langle h,(I-U^m)h\rangle
\le2m\langle h,(I-U)h\rangle.
$$
The same estimate holds with $I$ replaced by this form and cross mark $U^m w$. If a near-fixed forecast obeys $m\langle h,(I-U)h\rangle/D=o(1)$, both marked score moments are uniformly bounded, and $U^m G$ tends to zero in its pairing with $w$, then $\mathbb E[wG]=o(1)$. Spatial-translation-averaged Markov masks preserve the cap and spatial L1 translation modulus of a normalized nonnegative mark. This allows existing local marked-tail estimates to be used for the two marks when their hypotheses hold.

This is a **dual fast-score criterion**, not proof of shear relaxation. It would suffice to represent or approximate the physical period Fisher score by rapidly relaxing local Wilson scores with a dimension-free, source-relative remainder. Such a representation has not been proved.

## 5. Remaining Wilson inputs and limitations

The likelihood defect and positive common-energy excess in Section 2 are independent. A commuting unitary auxiliary transfer factor can leave the physical filtered trace and the insertion/ordinary energy excess unchanged while amplifying the near-cut likelihood. Conversely a positive near-identity finite-state fast-path transfer with a bounded filtered multiplication source can have likelihood tending to one and an unbounded near/antipodal ratio due to common-energy excess. Such comparators do not use the actual additive local Wilson stencil and do not refute Yang–Mills.

A cutoff-uniform relative fourth moment of the full-cut forecast, cross-period second-moment comparison, or dual fast-score representation would furnish stronger likelihood control than the currently available polynomial marked cap. A global thermal trace ratio may itself grow with spatial physical volume; it cannot simply be presumed volume uniform. The actual source-excess integral also requires a separate local thermal-response estimate. Neither finite-width lattice transfer-gap theorems nor the present conditional identities prove these continuum inputs.

No scalar Langevin gap, full source-relative contraction, uniform joint-cut normalization, or continuum mass gap is claimed.

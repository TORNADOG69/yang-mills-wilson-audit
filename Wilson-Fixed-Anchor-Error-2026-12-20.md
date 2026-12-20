# Filter errors against a fixed physical anchor

December 20, 2026. Base 9179cb5. A conditional simplification of [#237](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/237) for the actual finite-period question in [#210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210). The useful change is that a covariance estimate with **any strictly positive physical decay rate** can pay for the two error terms using a fixed earlier normalization. The rate need not beat the putative mass. We also give a sharp limitation on relaxing that rate.

## 1. One ring, two late readings, one fixed anchor

Use the same reflected, registered shear slab, including the fixed separation offset of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64). Write $b$ for the fixed positive integer physical step, $B(t)$ for the raw two-point reading in the shifted separation convention of #64, and
$$
 D_i=B(ib)+B((i+2)b)-2B((i+1)b),\qquad i\ge0 .
$$
Here $D_0$ is the **fixed early** filtered reading at $b$, distinct from the notation for the moving baseline in #237. Retain valid buffers and compare $D_i,D_{i+1}$ on the decreasing side of the true midpoint. At each cutoff and period take a common positive anchor $A$, either $D_0$ or the raw reflected reference $B(0)$ at the #64 separation. There is no coincident field product in this convention.

Suppose for some fixed $r\in[0,1)$, $0<\rho<1$, $C<\infty$ one can certify
$$
                       D_{i+1}-rD_i\le C \rho^i A .               \tag{1}
$$
Only an upper bound is needed. Assume $C\ge0$ and the positive case of [#209](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/209). At any earlier $s\le i$ let $x=D_{s+1}/D_s$. Then
$$
              (x-r)_+ x^{i-s}\le C\rho^i A/D_s .                  \tag{2}
$$
Indeed if $x>r$, finite-ring log convexity gives $D_{i+1}\ge x D_i$ and $D_i\ge x^{i-s} D_s$. This proves (2). Thus the upper root on $[r,\infty)$ of the corresponding equality gives a finite certificate for the earlier ratio (take $r$ for zero budget). One can instead test any proposed $q>r$ by direct substitution. A single exponential sequence attains equality in the two log-convexity steps. Thermal backward propagation is already included in the log convexity.

**How to pay for (1).** For the exact conditional forecast split $D_j=\widehat D_j+c_j$ of #237, suppose
$$
 \widehat D_{i+1}\le r\widehat D_i,\qquad
 c_{i+1}-r c_i\le C\rho^i A .                                    \tag{3}
$$
The two sides are evaluated on one ring using the same normalization. These inequalities imply (1) with no positivity assumption on the forecasts. For instance, in the two-cut collar construction of #237, the bounds
$$
 \sqrt{V_j(L_j)V_j(R_j)}\le C_0 \rho^j A,\qquad j=i,i+1
$$
suffice with $C=C_0(\rho+r)$. Here $L_j,R_j$ are the signed slab differences placed to give $D_j$, and $V_j(X)$ is the squared two-norm of the change in the forecast of $X$ when the separating collars are added to the retained variables. Given both collars, no interaction or retained footprint may connect the two open interiors, with the sources on their respective sides. Then conditional independence makes $c_j$ the inner product of the two changes, so Cauchy–Schwarz gives the displayed implication. Shorter fixed buffers or polynomial factors in $i$ can be absorbed by increasing $\rho$ arbitrarily slightly below one. A prefactor diverging as the mesh vanishes at a fixed period cannot be absorbed this way.

## 2. Moving watchpoints with the original order of limits

Assume (1) at some $i\ge K$ for every requested $K$, on all sufficiently late extracted periods depending on $K$ and all sufficiently fine meshes at each such period. The index may vary with both. Under the ordered convergence and spectral hypotheses of #64 and #210 this gives
$$
  \lim_{\rm period}\lim_{\rm mesh}D_{s+1}/D_s
   \le q_*:=\max(r,\rho)\quad\text{for each fixed }s\ge0.          \tag{4}
$$
To see this, the ordered limit of $D_s/B(0)$ is
$$
       \int_{[0,1]} \lambda^{sb}(1-\lambda^b)^2\,d\nu(\lambda)>0.
$$
Here $\nu$ is the averaged probability of #64. Positivity follows from the selected positive finite-energy weight and phase continuity and full support, as in #210. Therefore $D_s/A$ has a positive eventual lower bound $a_s$ for this fixed $s$, with the same order of thresholds. For any $q_*<q<1$, if $x\ge q$ then (2) forces
$$
             (q-r)a_s q^{-s}\le C (\rho/q)^i .
$$
Choose $K\ge s$ large enough to contradict this for every $i\ge K$. Take the ordered limits of the **fixed** readings at $s,s+1$ and then let $q$ decrease to $q_*$. This proves (4) without a limit of any moving reading. Equivalently one can obtain the original #210 watchpoints with factor $q$ at each desired fixed lateness $s$ by asking for a later (1).

Telescoping (4) bounds the limiting filtered moments by their initial value times $q_*^s$. Positive selected weight in $0<E<-\log(q_*)/b$ would give a continuous test on a compact subinterval of $q_*^{1/b}<\lambda<1$ with positive selected expectation, hence positive averaged expectation. The filter is bounded below there and these moments would exceed the upper bound eventually. Under the additional shear-to-full-spectrum comparison of #64 this gives the **conditional** physical bound
$$
                    m_{\rm selected}\ge -\log(q_*)/(2b).
$$
For $\rho=e^{-\mu b}$ the rate contributed by the error is $\mu/2$. No separate exponential lower estimate on the late denominator with a prescribed exponent is required.

## 3. Why even a fast subexponential envelope is insufficient in this argument

Fix any positive sequence $e_i$ with $e_i^{1/i}\to1$ as $i\to\infty$, for instance $e^{-\sqrt i}$. There is a positive-transfer example with a contracting forecast and both errors bounded by $e_i$ times the early filtered anchor, yet the limiting full ratio tends to one. This tests an inference from (3) with a weakened envelope. It is a Gaussian comparison example, without a Wilson or registered-source identification.

Take step one and true center separation $d+i+1$ with fixed integer $d\ge1$. At even period $P$ use independent scalar chains of parameter $z\in(0,1)$ with covariance
$$
 K_z(t)=(z^t+z^{P-t})/(1-z^P),\quad 0\le t\le P .
$$
This follows by summing the line covariance over images, equivalently inverting the circle precision of the density proportional to $\exp[-\sum_t(x_{t+1}-z x_t)^2/(2(1-z^2))]$. The symmetric transfer kernel is a product of positive endpoint factors times $\exp(zxy/(1-z^2))$, positive by the power series. The filtered reading per unit squared source coefficient is
$$
 H_z(i)=(1-z)^2\frac{z^{d+i}+z^{P-d-i-2}}{1-z^P}.
$$
Before the true midpoint it is bounded by $2 z^i$ since $1-z^P\ge1-z$. Its ratio to the next reading in the sense $H_z(i+1)/H_z(i)$ is at most $2z$ when **both** centers are at or before the midpoint, by comparing the numerator to twice its forward term and the denominator to its forward term.

Retain the whole chain of parameter $z_0=1/4$ and give it source coefficient one. Then $r=1/2$ works on the indicated pairs and $D_0\ge a=(1-z_0)^2 z_0^d$. Discard chains of parameters $z_j=1-2^{-j}$, $1\le j\le N$, and give them positive squared source coefficients
$$
 t_j=a\,2^{-2j-2}\min(1,\inf_{i\ge0} e_i z_j^{-i}) .
$$
Each infimum is positive since $e_i z_j^{-i}\to\infty$. Take the source to be the linear combination of the chains at one time with these coefficients squared as specified. Independence gives $0\le c_i=\sum_{j=1}^N t_j H_{z_j}(i)\le e_i D_0$ throughout the valid range. Also $c_{i+1}\le e_i D_0$ when both centers are valid by the same bound with $z_j^{i+1}\le z_j^i$.

First take $N\to\infty$ at fixed period, then $P\to\infty$ at fixed separation. The raw series is dominated by $\sum_j 2t_j/(1-z_j)<\infty$. The limiting filtered sequence is a finite positive mixture in total weight of $z^i$ with atoms approaching one and no atom at one. Its successive ratio tends to one because for every threshold below one the contribution from atoms below it becomes negligible compared to a fixed atom above it. Thus even simultaneous bounds at every pair with an arbitrarily prescribed subexponential envelope cannot substitute for positive exponential rate in this general argument.

## Exact unresolved step

For the selected Wilson readings neither (1) nor the two inputs (3) have been established with uniform constants. In particular a smooth stationary branch or a Gaussian inverse estimate does not bound the connected conditional contribution in units of $B(0)$ at fixed physical separation. The hypothesis requires the actual normalized law including rough fields, and the same filtered source and reflected placements throughout. No mass-gap conclusion is claimed.

# Smooth backgrounds cannot simply be assumed on Wilson blocks

December 19, 2026. Base 9179cb5. Failure record for applying the deterministic curvature hypothesis of Fiber-Curved-Wilson-Hessian-2026-12-19.md to the original isotropic fields. This test concerns raw links, before minimization, smoothing or integration over any scales.

## Uniform conditional estimate

Let a cube of $L$ fine spacings in each direction fit in the four-dimensional periodic lattice, with $L\ge4$ and $\beta\ge0$. Let $A$ require all its interior plaquettes to have angle at most $\delta\in[0,1/2]$. Choose disjoint unit plaquettes in directions 1 and 2 with base coordinates $1,4,7,\ldots$ at most $L-2$ in each direction and mark the first positive 1-link on each. There are $m=\lfloor L/3\rfloor^4$ marks. No plaquette contains two marked links, including across the period. Condition on all other links. The marked variables are independent and each has density on $S^3$ proportional to
$$
 e^{\kappa v\cdot x},\qquad 0\le\kappa\le 6\beta,\quad |v|=1,
$$
because the Wilson weight is the exponential of $\beta$ times the sum of real parts and the six staples contribute unit real linear forms. At zero resultant take any $v$. The selected plaquette condition for this variable is a cap of angular radius $\delta$ with a center fixed by the conditioning. It is most probable at $v$ by integrating nested superlevel caps, since intersection volume is at most the smaller volume. A centered cap's probability increases with $\kappa$ by the covariance of two increasing functions of $v\cdot x$. Thus each conditional success probability $p_i$ is at most
$$
 p=\frac{\int_0^\delta \sin^2 t\, e^{-6\beta(1-\cos t)}\,dt}
          {\int_0^\pi \sin^2 t\, e^{-6\beta(1-\cos t)}\,dt}.
$$
Only a subset of the required caps has been used.

## Even a sum of many local probes

Let $f$ be any square-integrable observable which, conditionally on the unmarked links, is a sum of functions each depending on at most $D$ marked links. A polynomial of fixed total degree in link entries and conjugates qualifies irrespective of coefficients, cancellations, lattice size, or number of translates. One may also center by any constant. For $0\le D<m$,
$$
 \mathbb E[{\bf1}_A |f|^2]\le
 \Pr\{\operatorname{Bin}(m,1-p)\le D\}\ \mathbb E[|f|^2].            \tag{1}
$$

To see this, in the conditional product Hilbert space let $P_i$ be multiplication by the cap indicator and $Q_i$ projection on constants in coordinate $i$. Then $P=\bigotimes P_i$ bounds the indicator of $A$. Let $Q$ project onto functions involving at most $D$ nonconstant factors, the sum of the mutually orthogonal tensor projections using $I-Q_i$ in at most $D$ slots and $Q_i$ elsewhere. Then $Qf=f$. The optimal bound for the selected caps is $\|PQ\|^2=\|PQP\|$. On the range of $P$ all terms of $PQP$ split into products of $T_i=P_i Q_i P_i$ and $I-T_i$ in the individual cap spaces. Each $T_i$ has rank at most one with only possible nonzero eigenvalue $p_i$. In the joint eigenbasis the eigenvalue of $PQP$ is therefore the probability of at most $D$ failures in independent trials with success probabilities in $\{0,p_i\}$. This increases in each success probability by coupling with uniforms, so it is bounded by the right side of (1) with the norm factor removed. A zero-measure cap makes the conclusion immediate. Integrate over the conditioning. The operators $P_i,Q_i$ on the **same** slot need not commute.

For two such insertions the contribution on $A$ to $\mathbb E[\bar f g]$ is at most the same binomial factor times $\|f\|_2\|g\|_2$ by Cauchy-Schwarz. This is an absolute estimate. It supplies no comparison to a possibly much smaller connected correlator. In particular a signed second difference of readings is not itself a square reweighting.

## Size at the curvature scale

There are absolute constants $c,C>0$ such that
$$
 p\le C\delta^3(1+\beta)^{3/2},\qquad
 1-p\ge c\exp(-6\beta\delta^2).
$$
For the first use $\sin t\le t$ and integrate the denominator at least up to $h=(1+\beta)^{-1/2}$ with $\sin t\ge2t/\pi$ and $1-\cos t\le t^2/2$. For the second integrate the complementary numerator on $[\delta+h/4,\delta+h/2]\subset[0,1]$. There $\sin t\ge h/(2\pi)$ and $3\beta t^2\le 6\beta\delta^2+3/2$. The denominator is at most $C h^3$ by $1-\cos t\ge2t^2/\pi^2$ on $[0,\pi]$ and the trivial bound for $\beta\le1$.

At $\delta=\epsilon/L^2$ for fixed $\epsilon>0$, put $M=m(1-p)$. The binomial factor is at most $\exp(D-(1-e^{-1})M)$ by applying Markov to the exponential of minus the failure count. Thus if $\beta=o(L^4\log L)$ the fraction in (1) tends to zero for fixed $D$, with $M\ge L^{4-o(1)}$ up to a fixed constant. If $\beta=o(L^4)$ even a single marked cap has conditional probability tending to zero. Conversely, for (1)'s left-to-right norm ratio to stay bounded below at fixed $D$ one needs
$$
 6\epsilon^2\beta/L^4\ge 4\log L-O(1).
$$
This is only a necessary condition for that event. It does not fix a physical scale or posit a relation of the selected mesh to $\beta$.

**Checkpoint.** Uniform inverse decay on these smooth raw blocks cannot be promoted to a typical-background proof just by conditioning on smoothness in the regime above. A different use could instead involve a regular block minimizer and control of fluctuations around it. The argument gives no obstruction to that possibility, and no bound on the late ratio in #210.

## Small exact check

For binary factors with cap probability $p_i$ the cap space is one-dimensional. Squaring the projections of its unit vector onto the low-order product basis must give the same sum as counting failures directly.

~~~python
from fractions import Fraction as F
from itertools import product
from math import comb, prod
for m in range(1, 8):
    ps = [F(j+1, m+2) for j in range(m)]
    for D in range(m):
        # Canonical vector of the all-success atom, expanded in
        # constants and normalized centered Bernoulli variables.
        norm = prod(ps)*sum(prod((1-p)/p for p,s in zip(ps,S) if s)
                             for S in product((0,1), repeat=m) if sum(S)<=D)
        mass = sum(prod(p if bit else 1-p for p,bit in zip(ps,S))
                   for S in product((0,1), repeat=m) if sum(S)>=m-D)
        p = max(ps)
        upper = sum(comb(m,j)*(1-p)**j*p**(m-j) for j in range(D+1))
        assert norm == mass <= upper
print("28 rational cap comparisons passed")
~~~

# The open estimates in PRs #12, #15, #17 and #18 are each the mass gap restated

12 December 2026. Follow-up to [PR #21](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/21), which did this for PR #18. No mass gap is proved here, and nothing here says those PRs are wrong. The point is narrower. Each of them ends with one open Wilson estimate, and in each case that estimate is equivalent to a lower bound on the spectrum, not a weaker or more tractable statement.

## Summary

| PR | Open estimate | Equivalent to | Status |
|---|---|---|---|
| #12 | (3): $\liminf_n q^{-n}R_n(w)<\infty$ for every word | every phase has $m_\alpha\ge-\log(q)/r$ | **Proved**, from PR #12's own (4) and barycenter identity |
| #15 | a saving $\delta>0$ below $M^3/(6\pi^2)$ | mixed $m\ge M\sqrt{1-(1-\delta)^{2/3}}$ | **Proved**, from PR #15's identity (1); checked on a grid |
| #17 | covering probability of the annulus tends to 0 | every phase has $m_\alpha\ge\sqrt{M^2-b^2}$ | **Proved for the free scalar** (the test is exactly sharp); **heuristic** for interacting theories |
| #18 | $D\le e^{-\sigma P}$ | low-temperature pressure $\le e^{-\sigma/T}$ | **Proved for the free scalar**, heuristic in general (PR #21) |

So no route in these four PRs reduces the problem. Each needs a non-perturbative, cutoff-uniform bound on the low-energy spectrum or the low-temperature thermodynamics, which is the original problem.

## 1. PR #12 (proved)

PR #12 shows, from its formula (4), that (3) for a word $w$ is equivalent to $\nu_w((q,1))=0$ for the mixed heat operator. Its phase argument then gives $\mathbf 1_{(q,1)}(T_i)=0$ in every phase.

For the converse, suppose every phase has no spectrum in $(0,m_*)$, with $q=e^{-rm_*}$. For $g(x)=(1-x)(x-q)_+$, the mixed reading of $g(T)$ on $w$ is the $\mu$-integral of the phase readings, by PR #12's barycenter identity. Each phase reading is zero. So $\nu_w((q,1))=0$ in the mixed chamber, and (3) holds by (4). Hence

$$(3)\ \text{for all } w\iff m_\alpha\ge m_*\ \text{for every phase }\alpha.$$

The localized variant in PR #12 is equivalent in the same way to $m_{i_*}\ge m_*$ for the designated phase.

## 2. PR #15 (proved)

PR #15's identity (1) gives $\mathcal L(M)=(M^2-m^2)_+^{3/2}/(6\pi^2)$ exactly. A uniform saving $\mathcal L(M)\le(1-\delta)M^3/(6\pi^2)$ therefore holds if and only if $(1-m^2/M^2)^{3/2}\le1-\delta$, that is $m\ge M\sqrt{1-(1-\delta)^{2/3}}$. The open step is the mixed mass bound itself, with no slack. PR #15 states the forward direction, and the converse is the same line read backwards. Its suggested route (4) is stronger still.

## 3. PR #17 (proved for the free field)

Take a free real scalar of mass $m$ in a periodic box of side $P$, with momenta $k=2\pi n/P$ and $\omega(k)=\sqrt{m^2+|k|^2}$. Sample a Fock state $i$ thermally and form PR #17's set $\mathcal K_i$ of momentum differences $P_j-P_i$ over states with $a/2<E_j-E_i<M$. Since $M<\pi$, all relevant momenta have $|k|<\pi$ and nothing wraps on the torus.

**Light side, $m<\sqrt{M^2-b^2}$.** Adding one particle of momentum $k$ is a transition from **every** state $i$, with energy change $\omega(k)$ and momentum change $k$. So every grid point with $a/2<\omega(k)<M$ is in $\mathcal K_i$. These include all grid points with $a\le|k|<\sqrt{M^2-m^2}$, and that range contains the annulus $D$ with room to spare. So $r_i\le\sqrt3\,\pi/P$ for every $i$, and the covering probability is exactly 1 once $\sqrt3\,\pi/P<\eta$.

**Gapped side, $m>\sqrt{M^2-b^2}$.** From the vacuum, a state of $n\ge1$ particles with total momentum $K$ has energy at least $\sqrt{n^2m^2+|K|^2}$. So every state with energy below $M$ has $|K|<\sqrt{M^2-m^2}<b$, and the vacuum's radius is $r_0\ge b-\sqrt{M^2-m^2}>0$. For $\eta$ below that number,

$$\Pr(r_i<\eta)\le1-\Pr(\text{vacuum})=1-\prod_k\bigl(1-e^{-P\omega(k)}\bigr)\to0.$$

So for the free field the left side of PR #17's (1) is exactly $\mathbf 1\{m<\sqrt{M^2-b^2}\}$, which is its right side. The criterion is sharp and loses nothing.

**Interacting case (heuristic).** The gapped-side argument uses two facts. First, starting from the vacuum, finite-volume states below $M$ have momenta inside the ball of radius $\sqrt{M^2-m^2}$, up to finite-size corrections. Second, a thermal state at temperature $1/P$ in volume $P^3$ is the vacuum with probability tending to 1. The second fact is the exponential low-temperature bound of PR #21 again. The first is the spectral gap with relativistic dispersion in finite volume. Proving PR #17's estimate in Yang–Mills needs both, uniformly in the cutoff.

## 4. Ways this could be wrong

- Sections 1 and 2 only re-read identities proved in PRs #12 and #15. If those identities are wrong, so is this.
- Section 3 uses a free scalar, which has no center sectors. In SU(2), electric flux sectors cost about $\sigma_{\rm string}P^2$ in thermal weight, and PR #17 only uses neutral differences, so they should not matter. This is not checked.
- "Equivalent" means the estimate holds exactly when the gap does. It does not rule out a clever proof of one of these estimates that never mentions the gap. It does show that any such proof proves the gap, and that perturbation theory, which predicts massless gluons, cannot supply it.

## Reproduce

Run `python3 check_open_estimates_are_the_gap_20261212.py` (NumPy, SciPy; about 4 s). It enumerates every free-field Fock state below $M$ to confirm the vacuum radius bound for $m=0.9$ and $0.95$ at $P=8$ to $64$, computes $1-\Pr(\text{vacuum})$ (down to $10^{-24}$ at $P=64$), checks the light-side covering for $m=0$, $0.5$ and $0.7$, and checks the PR #15 equivalence on a grid of $\delta$ and $m$.

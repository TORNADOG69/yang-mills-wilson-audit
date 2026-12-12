# A uniform relative insertion estimate can miss a gapless limit

12 December 2026 · [Base calculation](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/9179cb5593f0142879f2ab711a8b5b726b520b69/Wilson-Signed-Line-Pressure-2026-12-12.md)

The following time-transfer family tests a possible shortcut in the SU(2) argument. It has a uniform relative bound for the entire excited compression of a centered bare insertion, a uniform quadratic centered pressure bound with no additive error, and a good periodic-to-vacuum limit for the displayed renormalized observable. The limiting observable still sees arbitrarily small positive energies. This is a finite-state model with a growing number of internal variables. It has no four-dimensional Wilson geometry, Gauss law or Yang–Mills field identification. It rules out an inference from the stated estimates alone.

## Transfer and exact vacuum subtraction

Let $N\ge1$, $a=2^{-N}$ in fixed reference units and $P=2^p$ the physical time period, with $P/a$ steps. Use uniform measure on $N$ independent signs $\sigma_j$ and tensor the symmetric two-state transition matrices

$$
 T_j=\tfrac12\begin{pmatrix}1+z_j&1-z_j\\1-z_j&1+z_j\end{pmatrix},
 \qquad z_j=e^{-a m_j},\quad m_j=2^{-j},\quad 1\le j\le N .
$$

The transfer $T$ has strictly positive entries and a unique unit constant vacuum. Sign monomials diagonalize it with physical energies $\sum_{j\in I}m_j$. Thus $H=-a^{-1}\log T$ has smallest positive eigenvalue $a$, and $I-T$ has smallest positive eigenvalue $g=1-e^{-a^2}\ge a^2/2$.

Set $F_N=\sum_{j=1}^N m_j\sigma_j$ and use the bounded nonnegative slab source

$$
 Q(\sigma,\sigma')=1+\frac{a^2}{2}[F_N(\sigma)+F_N(\sigma')].
$$

Global sign flip gives mean one both in the stationary state and on every periodic trace. Tilt entries by $e^{tQ}$ and divide by the new Perron eigenvalue. Its logarithmic derivative at zero is one for the eigenvalue before division. The normalized transfer derivative is exactly

$$
 B=\frac{a^2}{2}(M_{F_N}T+TM_{F_N}).
$$

Since $\|F_N\|_\infty\le1$, $\|B\|\le a^2$. For all $f\perp1$,

$$
 |\langle f,Bf\rangle|\le 2\langle f,(I-T)f\rangle .
$$

The analogous bound against $aH$ has constant one. This argument controls arbitrary superpositions. There is also vacuum mixing, since $B1=a^2(F_N+TF_N)/2$ is nonzero.

## Centered pressure

After removing $e^t$ the tilted transfer is $U_t=e^{t a^2 M_{F_N}/2}T e^{t a^2 M_{F_N}/2}$. For $|t|\le1$ the norm of $U_t-T-tB$ is at most $C t^2 a^4$ by the exponential series. Write a unit vector as $c1+v$ with $v\perp1$, $y=\|v\|$. Its Rayleigh quotient is at most

$$
 1-gy^2+|t|a^2(2y+y^2)+Ct^2a^4
 \le 1+C' t^2 a^2
$$

for $|t|\le1/4$, by $g\ge a^2/2$ and completion of the square. For $1/4\le |t|\le1$ use $\|U_t\|\le e^{|t|a^2}$. The vacuum test and Jensen give $\|U_t\|\ge1$. Hence $0\le\log\|U_t\|\le C''t^2 a^2$. Even this stronger small pressure cost coexists with the failure below.

## Periodic correlators in the two limits

Use the renormalized slab observable $a^{-2}(Q-1)$. For a single spin, multiplication by its sign exchanges its constant and odd eigenvectors. For $0\le t\le P$ on the mesh, direct evaluation of the periodic trace therefore gives the slice covariance

$$
 C_{N,P}(t)=\sum_{j=1}^N m_j^2
 \frac{e^{-m_j t}+e^{-m_j(P-t)}}{1+e^{-m_jP}} .
$$

The other factors' partition functions cancel and mixed terms vanish by flipping one sign. For the slab observable the covariance is $[2C_{N,P}(t)+C_{N,P}(t-a)+C_{N,P}(t+a)]/4$ by periodicity. At fixed $P$, take mesh separations tending to a fixed interior physical $t$. The ratio in each summand is at most one, since $(1-e^{-m_j t})(1-e^{-m_j(P-t)})\ge0$. Dominated convergence gives the infinite sum and removes the slab averaging. Only now send $P\to\infty$. A second dominated convergence gives

$$
 C(t)=\sum_{j\ge1}4^{-j}e^{-2^{-j}t}.
$$

The same limits exist for all finite time words in this observable. Truncating $F_N$ at $J\le N$ costs at most $2^{-J}$ in supremum norm and hence at most $k2^{-J}$ in a length-$k$ product. For fixed $J$ the unused thermal factors cancel exactly. The remaining finite matrices have continuous physical-time semigroups and a simple ground state, so the two successive limits exist. The truncation estimate then removes $J$. This also identifies the limiting vacuum correlations on the infinite product of uniform signs, with heat acting diagonally on finite sign monomials by the above sums of energies. These monomials span a dense subspace by cylinder approximation. The constant is the sole zero-energy vector.

In particular the positive spectral measure of the displayed vector has mass $4^{-j}$ at $2^{-j}$ for every $j$. Restriction to the cyclic sector of the observable retains this measure. For every proposed $m>0$, one term with $2^{-j}<m$ already precludes $C(t)\le C_0 e^{-mt}$ for all large times. Equivalently the consecutive differences at any physical step $r>0$ obey $(C((n+1)r)-C((n+2)r))/(C(nr)-C((n+1)r))\to1$. Indeed this is the mean of $x$ under weights $x^n(1-x)4^{-j}$ with $x=e^{-r2^{-j}}$ accumulating at one. For any $b<1$ the total normalized weight on $x\le b$ vanishes by comparison to a single atom above $b$.

**Failed step.** The bare coefficient $a^2$ can suppress the entire insertion on exactly the scale of the smallest dimensionless excitation. Field normalization reverses that suppression. The temporal correlation then detects every positive scale in the tower. To use a relative Wilson estimate for a continuum claim one still needs a quantitative bound on the physical-time spectral content of the actual renormalized field words. The example settles neither the relative Wilson estimate nor that spectral question.

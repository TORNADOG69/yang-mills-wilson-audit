# A two-sided obstruction to keeping a small spin space

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

At isotropic weak coupling, cutting off the **slice state** at link spins $m/2$ with $m<r=o(\sqrt\beta)$ discards almost the entire weight even at a single time. This note estimates the lost normalization in the original Wilson theory. It does not infer an error of the same size in normalized gaps.

## 1. Two different losses

Take a rectangular spatial torus of sides $L_i\ge3$, volume $V=L_1L_2L_3$, $d=3V$ links, and $n\ge3$ periodic time steps. Write $A$ for the positive Wilson transfer on full product Haar extended by zero on the complement of gauge invariants. It includes the usual spatial half weights. Let $P$ retain twice-spin labels $0\le m_e<r$ on every spatial link for an integer $1\le r\le\sqrt\beta$. Put

$$
 \rho=r/\sqrt\beta,\qquad
 b=2V+1,\qquad b_o=2V-2 .
$$

For numerical constants $C<\infty$ independent of all parameters, **both** quantities

$$
 p_n=\frac{\operatorname{Tr}(P A^n)}{\operatorname{Tr} A^n},
 \qquad
 q_n=\left(\frac{\operatorname{Tr}[(PAP)^n]}{\operatorname{Tr} A^n}\right)^{1/n}
$$

satisfy

$$
 \boxed{\displaystyle
 e^{-CV}\rho^{3b}\le p_n,q_n\le e^{CV}\rho^{3b_o}.} \tag{1}
$$

Also one may take $n=\infty$ with $p_\infty=\|P\Omega\|^2$ for the normalized Wilson vacuum and $q_\infty=\|PAP\|/\|A\|$. Thus if all sides grow and $\rho\to0$, the negative logs divided by $V\log(1/\rho)$ tend to **six**, uniformly in the temporal length including infinity. No relation between the side lengths and $\beta$ is needed for this statement. The leading count removes one link variable per nonroot vertex, as required by Gauss invariance.

## 2. Upper bound by opening the spatial torus

We use the following plaquette estimate on rectangular periodic Wilson lattices,

$$
 \frac{Z(\text{halve the couplings on }J)}{Z(\text{original})}
 \le 2^{3|J|/2}. \tag{2}
$$

Here $J$ is any prescribed set of faces. See [the source comparison in #36](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36). Briefly, choosing a time direction bounds each modified temporal convolution by its original times the scalar Haar ratio at most $2^{3/2}$ by monotonicity of normalized character multipliers. Trace Hölder over the slabs, splitting each modified temporal product at its positive square root, leaves a geometric mean of partition functions with one spatial slice repeated and temporal modifications removed. Repeating with the other axes pays each modified face once.

Drop the spatial wrap links for the following **choice of faces only**. The open box has $3V-\sum_i V/L_i$ links. Select $b-\sum_i V/L_i$ open non-tree links and the same number of faces as follows. Keep as tree all links in direction one, direction two on $x_1=0$, and direction three on $x_1=x_2=0$, using open coordinates starting at zero. For each direction two or three link with $x_1>0$, take the plaquette joining it to its parallel predecessor one step lower in $x_1$. For each direction three link on $x_1=0$ with $x_2>0$, use the predecessor one step lower in $x_2$. Every selected face contains its own selected link once. The other edges are tree links or earlier selected links if one processes the $x_1=0$ plane first in increasing $x_2$, then the remaining planes in increasing $x_1$.
Now restore the wrap links. In each direction $i$ the corresponding wrap links are indexed by a transverse two-dimensional grid. Choose a rooted spanning tree on that **open** grid. For each nonroot wrap link select the face joining it to its parent. Both transverse connectors are nonwrapping because the grid tree is open. Process these new links in order of increasing tree distance. Each new face involves just its own wrap link, its parent and two already processed or unselected transverse links. The three root wrap links remain unselected. This adds $\sum_i(V/L_i-1)$ faces with no duplicates, leaving exactly $b_o=b-3$ selected links in triangular order. Write $J_0$ for the resulting set of faces.

Let $A'$ halve the spatial couplings on $J_0$ and set
$M(x)=\exp(-\beta\sum_{p\in J_0} E_p(x)/4)$,
$E_p=1-\operatorname{Tr}(U_p)/2$. Then $A=M A'M$. From (2) repeated in every slice,

$$
 \|A'\|_n\le 2^{3b_o/2}\|A\|_n .
$$

For fixed unselected links the integral of $M^2$ over the selected ones is exactly $z(\beta/2)^{b_o}$, $z(t)=\int e^{-t E(g)}dg$. Integrate in reverse triangular order using Haar invariance. At fixed unselected links the squared evaluation norm of the space of retained polynomials in the selected links is $D_r^{b_o}$, $D_r=\sum_{j=1}^r j^2$, by Peter–Weyl orthogonality. Thus

$$
 \|MP\|^2\le [D_r z(\beta/2)]^{b_o}\le (C\rho^3)^{b_o}
$$

by the Haar density proportional to $\sqrt{E(2-E)}$. Consequently $\|PAP\|_n\le(C\rho^3)^{b_o}\|A\|_n$. The nonzero eigenvalues agree with those of $A^{1/2}PA^{1/2}$. Applying Hölder against $A^{n-1}$ gives $p_n\le q_n$, proving both upper bounds. This also bounds the squared projection norm on **every** unit vector of physical transfer energy at most $\Lambda$ by $e^{a\Lambda}(C\rho^3)^{b_o}$, using the $n=\infty$ norm bound on $A^{1/2}PA^{1/2}$ and inverting the normalized transfer half power on that window.

## 3. A nonnegative convolution inside the cutoff

Set $l=\lfloor(r+1)/2\rfloor$ and use the real character $\chi_m$ of spin $m/2$. The one-link kernel

$$
 k(g)=D_l^{-1}\left(\sum_{j=1}^l j\chi_{j-1}(g)\right)^2
$$

is pointwise nonnegative, integrates to one, and has nonnegative character coefficients by tensor product decomposition. It vanishes in Fourier labels above $2(l-1)\le r-1$. Its convolution is positive semidefinite and a contraction. For angular distance from identity at most $3c/r$ with $c>0$ sufficiently small, $k(g)\ge c_1 r^3$, since $\chi_{j-1}(\theta)=\sin(j\theta)/\sin\theta\ge j/2$ there. Let $K(x,y)=\prod_{e} k(x_e y_e^{-1})$ be the product convolution. Then $0\le K\le P$ in operator order. Importantly, $K$ also has a nonnegative **kernel**. The sharp projection itself need not have this property.

We prove a pointwise comparison of integrated kernels

$$
 (K A)(x,z)\ge e^{-CV}\rho^{3b} A(x,z) . \tag{3}
$$

There is only a shift of **one** endpoint here, with all $z$ allowed. Fix $x$ and a rooted spanning tree on the full spatial lattice. In the integral over $y$ make the change of variables

$$
 y_e=g_{\rm tail(e)} u_e g_{\rm head(e)}^{-1},\qquad
 u_e=x_e\quad\text{on the tree},\qquad g_{\rm root}=I .
$$

The variables are $V-1$ independent vertex group elements and $b$ off-tree $u_e$. The Jacobian relative to product Haar is one. Solve successively for child variables using the tree edges, then use left and right invariance on the remaining links. By independent gauge invariance at the first endpoint $A(y,z)=A(u,z)$.

Restrict each nonroot $g$ to angular radius $c/r$ about identity and for each off-tree link write $u_e=\exp(i v_e\cdot\sigma)x_e$ with $|v_e|\le c/\sqrt\beta$. Then all $x_e y_e^{-1}$ have angle at most $3c/r$ by bi-invariance and the triangle inequality. The kernel contributes at least $(c_1 r^3)^d$. The Haar volume is at least

$$
 (c_2 r^{-3})^{V-1}(c_2\beta^{-3/2})^b .
$$

Retaining the vertex variables here avoids paying a weak-coupling volume loss on every tree link.

To compare $A(u,z)$ with $A(x,z)$, pair the displacements $v$ and $-v$ under the symmetric restricted Haar integral in exponential coordinates. At fixed time links each affected normalized plaquette trace along $s\mapsto \exp(i s v_e\cdot\sigma)x_e$ has second derivative bounded in absolute value by $(\sum_{e\in p}|v_e|)^2$ using product differentiation and unitarity. Here only displaced occurrences are counted. Each link meets four spatial half-weight faces and one temporal face at this endpoint. The symmetric average of the two log weights is therefore below the initial log weight by at most $C\beta\sum_e|v_e|^2\le C' V$. By the arithmetic-geometric mean inequality and integrating over the time links,

$$
 \tfrac12[A(u(v),z)+A(u(-v),z)]\ge e^{-C'V} A(x,z).
$$

Multiplying the kernel and volume lower bounds and using $d-(V-1)=b$ proves (3).

## 4. Closing the two comparisons

For $p_n$, replace $P$ by $K$ in the trace, a lower bound because $A^n$ is positive semidefinite. Then (3) gives the claimed result by integrating the diagonal of $(KA)A^{n-1}$ using pointwise nonnegative kernels. For $q_n$ use
$A^{1/2}PA^{1/2}\ge A^{1/2}KA^{1/2}$
and eigenvalue monotonicity of the traces of powers. By cyclicity the latter trace is $\operatorname{Tr}[(KA)^n]$, bounded below by applying (3) at every step inside its positive cyclic integral. This proves (1). Compactness and strict positivity of the transfer kernel on the full product space give a simple top eigenvalue, so the two assertions at infinity follow by taking limits. All sums over spins here are on the original Haar space. No gauge fixing determinant or division by residual global orbit volume is required with probability Haar.

## Scope

The upper and lower exponents differ by three link variables, irrespective of side lengths. The two-sided leading rate uses the large spatial volume and $\log(\sqrt\beta/r)\to\infty$ together. At fixed volume the bounds still show the failure of low-spin overlap as this logarithm grows. The vacuum is neutral by uniqueness and invariance under the spatial center twists. The periodic trace calculation sums all physical sectors and does not assume that every twisted trace is positive.

Both the periodic probability of occupying the retained space and the scalar cost per time step can be exponentially small in spatial volume. Scalar factors can cancel when one divides by the compressed partition function. Equation (1) alone therefore proves neither a spectral gap nor a counterexample to one. After choosing a sufficiently accurate cutoff, the missing estimate is still a physical rate for centered periodic observables that survives the actual continuum limits.

# Sharp small-angle deviations for one SU(2) Wilson plaquette

12 December 2026 · follows [#42](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/42) and uses [#36, equation (1)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36) on the original four-dimensional isotropic periodic measure. No statement about the mass gap.

Let \(\vartheta(U_p)=\arccos(\operatorname{ReTr}U_p/2)\) and \(E_p=1-\cos\vartheta(U_p)\). For each sequence of periodic rectangular four-dimensional tori with minimum side tending to infinity, choose any face \(p\) on each torus. If \(t\downarrow0\) and \(\beta t^2\to\infty\), then
$$
 \frac{-\log\mathbb P_\beta\{\vartheta(U_p)\ge t\}}{\beta t^2}\ \longrightarrow\ 1 .
$$
Thus in this regime the cost tends to twice \(1-\cos t\) in lattice action units. The statement is uniform in the face and requires no scale relation between the torus sizes and \(\beta\) or \(t\). It is not a statement at fixed \(t\), nor at the typical scale \(\beta t^2=O(1)\).

## 1. The relevant linear variational problem on \(\mathbb Z^4\)

Use the forward cubical coboundary \(d\), real cochains and counting-measure squared norm (one copy of each positive orientation). Let \(P\) project from square-summable faces onto the closed span of curls of finitely supported link cochains. This space equals \(\ker d\) on square-summable face cochains: in Fourier variables \(d\) is exterior multiplication by \(z_j=e^{ik_j}-1\), whose complex at degree two is exact whenever \(z\ne0\). Explicitly the homotopy is contraction by \(\bar z\) divided by \(|z|^2\); cutting off the neighborhood \(|z|\le\varepsilon\) makes the primitive square-summable. Let the cutoff tend to zero and then approximate the primitives by finite support. Real cochains follow by taking real parts. The projection has rank three at almost every momentum, since the image on faces is the wedge of the nonzero vector with the three complementary directions. Translation invariance and permutation of axes give equal diagonal matrix entries for the six face orientations, so \(P_{pp}=3/6=1/2\). Consequently
$$
 \inf\{\tfrac12\|F\|_2^2:\ dF=0,\ F_p=1\}=1.
$$
Indeed \(\langle F,e_p\rangle=\langle F,Pe_p\rangle\), and \(2Pe_p\) realizes equality. This also shows: for any \(\varepsilon>0\), a finitely supported real link cochain \(a\) exists with \((da)_p=1\) and \(\|da\|_2^2/2\le1+\varepsilon\). Approximate \(2Pe_p\) by finite-support curls and rescale their values at \(p\). In the \(\mathbb R^3\)-valued version with \(\|(da)_p\|\ge1\), the same cost follows by projecting onto the direction of \((da)_p\); using one fixed color attains the infimum.

For an exhausting sequence of finite cubical boxes \(B\) around \(p\), let \(m_B\) be the scalar infimum of \(\|da\|_2^2/2\) over edges of \(B\), with \((da)_p=1\), summing just its faces. Restriction makes \(m_B\) increase and \(m_B\le1\) by restricting the infinite minimizing face field, which is exact on each contractible box. Conversely, zero-extend the minimizing face fields (not their primitives) outside their boxes. A weakly convergent subsequence exists by the norm bound; it is closed because the equation on every fixed cube eventually comes entirely from the box. Its value at \(p\) is one, and weak lower semicontinuity forces the limit cost to be at least one. Thus \(m_B\uparrow1\).

## 2. Upper probability bound from a finite box

On any fixed \(B\), select a spanning tree and root. The gauge that sets its links to identity makes each other edge equal to the holonomy of its tree cycle, up to the choice of orientation. In a cubical box each such cycle is a product of finitely many conjugated face loops and their inverses: retract the path to the root by elementary face replacements, or use simple connectedness of the box's cubical two-skeleton. Hence if all face angles are \(\le s\), all tree-gauge edge angles are \(\le C_B s\). This is a fixed-box assertion with no bound on \(C_B\) as the box grows.

Let \(I_B(t)\) be the minimum nonlinear Wilson action on the box subject to \(\vartheta(U_p)\ge t\). It exists by compactness and is \(O_B(t^2)\), by taking just one edge equal to a rotation of angle \(t\). Every face angle of a minimizing configuration is \(O_B(t)\), so every edge logarithm in the tree gauge is \(O_B(t)\). Identify the SU(2) Lie algebra with Euclidean \(\mathbb R^3\), normalized so that the principal logarithm has length equal to the angle. If \(a_e\) is the edge logarithm divided by \(t\), Taylor expansion of the product of four matrix exponentials and of the logarithm gives
$$
 t^{-1}\log U_q=(da)_q+O_B(t),\qquad t^{-2}\sum_{q\subset B}E_q=\tfrac12\|da\|_2^2+O_B(t).
$$
This estimate is uniform over the minimizing configurations because the scaled logarithms are bounded for this fixed box. The constraint implies \(\|(da)_p\|\ge1-O_B(t)\), so \(I_B(t)/t^2\ge m_B-o_B(1)\). The use of a tree inside a contractible box avoids any assumption about global torus holonomies.

For fixed \(\delta\in(0,1)\), tilt the sum over the faces of \(B\) by \(\beta(1-\delta)\). The product bound of [#36](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36) bounds its moment by \(\delta^{-3|B_2|/2}\), where \(B_2\) is the face set. The event probability is therefore at most \(\delta^{-3|B_2|/2}\exp[-\beta(1-\delta) I_B(t)]\). Keeping \(B,\delta\) fixed until \(\beta t^2\to\infty\) eliminates this prefactor, even if \(\beta t^2\ll\log\beta\). Exhaust boxes and send \(\delta\) to zero to get the lower bound one for the limiting normalized cost.

## 3. Lower probability bound from a compact shift

Choose a compact real trial \(a\) as in section 1, place its support strictly inside a fixed enclosing cubical box \(B\), and choose a spanning tree containing a spanning tree of the connected boundary graph. Modify \(a\) by a gradient to make it vanish on all tree edges, solving for the vertex potential along tree paths from a boundary root. Such a potential is zero on the entire boundary because the original \(a\) vanishes there. Extend it by zero outside the box, so \(a\) still vanishes on edges outside the box and on edges with both endpoints on its boundary. All faces incident on the remaining nonzero edges lie inside \(B\). Its curl is unchanged. Use the fixed-color generators \(a_e X\) with \(\|X\|=1\).

Condition on all links except those with \(a_e\ne0\). The gauge that sets the same tree to identity is then fixed. Let \(G\) be the event that all box face angles are \(\le c t\), for a fixed \(0<c<1\). By the single-face half-tilt from #36 and the union bound, \(\mathbb P_\beta(G)\to1\) uniformly as \(\beta t^2\to\infty\). In this gauge any configuration in \(G\) has box edge angles at most \(C_B c t\).

For fixed \(\kappa>0\), left-multiply edge \(e\) in the positive orientation by \(\exp((1+\kappa)t a_e X)\) in tree gauge and then undo the gauge. Conditional Haar is preserved and the map is bijective because the tree is unchanged. Comparing each new face product to that of the pure trial by the bi-invariant metric gives error at most \(4 C_B c t\) in its angle. The pure trial is abelian; its face angle is exactly \((1+\kappa)t |(da)_q|\) for small enough \(t\). On \(G\) the new angle at \(p\) is at least \(t\) when \(4C_B c\le\kappa\). The increase in total action is bounded above by the new action in the box (old action is nonnegative), which by \(1-\cos y\le y^2/2\) is at most
$$
 \frac{t^2}2\sum_{q\subset B}\big[(1+\kappa)|(da)_q|+4C_B c\big]^2 .
$$
Changing variables gives probability at least \(\mathbb P_\beta(G)\) times the exponential of minus \(\beta\) times this bound. First take the sequence limit, then \(c\downarrow0\), \(\kappa\downarrow0\), and \(\varepsilon\downarrow0\). This gives the matching upper bound one on the normalized cost without a global Gaussian approximation or a perturbation of the coupling.

## Scope and next check

Analytic, conditional on the source inequality in #36. The companion code independently brackets the variational cost with open and compact-support finite boxes; these are floating-point checks, not Wilson Monte Carlo or certified probability bounds. No claim of novelty relative to the full literature is made. The natural next step is a two-face joint rate: compute the off-diagonal projection kernel \(P_{pq}\), then decide what information about genuinely centered observables survives after subtracting marginals. The present one-face rate neither gives connected correlation bounds nor approaches a physical spectral-gap estimate by itself.

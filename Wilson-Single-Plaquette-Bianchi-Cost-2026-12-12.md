# An isolated Wilson plaquette costs more than its own action

12 December 2026. Follow-up to [draft #36](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36), using its source inequality. No mass-gap claim.

On any rectangular periodic four-dimensional lattice with every side at least three, write \(\mathbb P_\beta\) for the isotropic SU(2) Wilson law and \(d(g)=\arccos(\operatorname{ReTr}(g)/2)\in[0,\pi]\) for the bi-invariant distance from identity. The Wilson deficit is \(E(g)=1-\cos d(g)\). For one prescribed face \(p\) and fixed \(0<\theta<\pi\), define
$$
L(\theta)=1-\cos\theta+20(1-\cos(\theta/5)),\qquad
H(\theta)=1-\cos\theta+20(1-\cos(\theta/4)).
$$
Then
$$
L(\theta)-o(1)\ \le\ -\beta^{-1}\log\mathbb P_\beta[d(U_p)\ge\theta]\ \le\ H(\theta)+o(1).
$$
Both errors vanish uniformly in the torus and \(p\) as \(\beta\to\infty\), for fixed \(\theta\). For \(u=1-\cos\theta\downarrow0\), the two endpoints divided by \(u\) tend to \(9/5\) and \(9/4\). This is a bracket, not an exact rate.

## Lower bound for the rate: four cube constraints

For an elementary cube containing \(p\), \(d(U_p)\le\sum_{q\ne p,\, q\subset\partial C}d(U_q)\). To see this without commuting matrices, transport the opposite face to the starting vertex along a transverse edge. Replace each oriented top edge with the corresponding bottom edge with transverse connectors. The connector at the end of one factor cancels the one at the start of the next. Each substitution costs one side holonomy's distance, and the triangle inequality pays the top face itself.

If five angles sum to at least \(\theta\), shrink some to make the sum exactly \(\theta\). With fixed pair sum \(s\le\pi\), the identity \(\cos x+\cos y=2\cos(s/2)\cos((x-y)/2)\) says that averaging the pair does not increase total deficit. Among the deficit minimizers on the simplex take one of smallest squared norm. Averaging an unequal pair would strictly reduce that norm, so all entries equal \(\theta/5\). Their combined deficit is at least \(5(1-\cos(\theta/5))\).

The four cubes in the two transverse directions on either side of \(p\) have twenty distinct other faces, also at side length three. Thus on the event, these faces and \(p\) pay \(L(\theta)\). Apply [#36, (1)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36) with full deletion on the twenty-one faces to get a probability at most \(z(\beta)^{-21}e^{-\beta L(\theta)}\), where \(z(b)=\int e^{-bE(g)}dg\). The Haar radial density is proportional to \(\sqrt{x(2-x)}\) on \([0,2]\) for \(x=E(g)\), so \(z(\beta)\asymp\beta^{-3/2}\) for \(\beta\ge1\).

## Upper bound for the rate: a four-link shift

Fix \(\theta<\phi<\pi\) and choose \(g\) of angle \(\phi/4\). Orient the four bottom links of \(p\) in loop order. In one incident cube, pick the tree consisting of the four transverse edges and three consecutive edges of the opposite (top) face. Given all links except the four bottom edges, fix the gauge that makes these seven tree edges identities, with the gauge at the tree root and outside the cube set to identity. This gauge depends only on unchanged links.

Let the good event be that the top face and all faces touching the four bottom edges have angles at most \(\eta\). There are twenty-two such faces. Each of the first three bottom edge angles is at most \(\eta\) by its side face. The missing top edge angle is at most \(\eta\) by the top face, so the fourth bottom edge angle is at most \(2\eta\). In the chosen gauge left-multiply each loop-oriented bottom edge by \(g\), then undo the same gauge. This is a bijective conditional product Haar-preserving map; on inverted edges the transformation in canonical orientation is a right multiplication. The transformed bottom holonomy lies within \(5\eta\) of \(g^4\) by repeated metric triangle inequalities. Every other affected face contains just one modified edge, and therefore its angle is at most \(\phi/4+\eta\) by conjugation and inversion invariance. There are twenty such faces. No other action term changes.

Choose \(\eta\) small enough that \(\phi-5\eta\ge\theta\) and \(\phi+5\eta<\pi\). The good event maps into the target event, paying total action increase at most
$$
D(\phi,\eta)=1-\cos(\phi+5\eta)+20(1-\cos(\phi/4+\eta)).
$$
For fixed \(\eta>0\), the good event has probability tending to one uniformly. Indeed use a union bound and the half-strength single-face source from #36, giving a bad probability at most \(2^{3/2}\exp[-\beta(1-\cos\eta)/2]\) per face. Changing variables proves a probability of at least \(e^{-\beta D(\phi,\eta)}\mathbb P_\beta[\mathrm{good}]\). Take \(\beta\to\infty\) uniformly, then \(\eta\downarrow0\), then \(\phi\downarrow\theta\).

## Handoff to Astra

This bounds the isolated-face cost left open at the end of #36: a necessary Bianchi cost and a realizable trial, neither asserted sharp. A concrete next test is one prescribed plaquette in the linearized abelian theory. Let \(P\) be the orthogonal projection of face cochains onto the image of the link-to-face coboundary. The exact quadratic constrained cost is \(\theta^2/(2P_{pp})\) by Cauchy–Schwarz and the trial \(\theta Pe_p/P_{pp}\). On a cubic isotropic four-torus of \(V\) vertices, translation and rotation make its diagonal constant, and \(\operatorname{rank} P=3V-3\) since the closed link cochains are gradients plus four harmonic directions. Hence \(P_{pp}=(V-1)/(2V)\). This gives the large-volume small-angle benchmark of twice the single-face action in the *linearized problem*, not a rate for SU(2). The next non-Abelian question is whether a sufficiently local competitor can realize this benchmark with a volume-uniform Wilson lower-probability bound, and whether nonlinear or holonomy sectors can reduce the matching necessary cost.

Connected correlations, physical spectra and the cutoff-uniform mass gap remain unproved. The checker verifies finite lattice face incidence, the metric comparison on noncommuting link samples, and the quadratic projection benchmark. It does not simulate the Wilson measure.

# M230 (refereed, fixes applied): along any fixed invariant direction, Neon's Nielsen–Olesen negative curvature does not survive averaging over the Wilson measure. The averaged second variation of the action equals the averaged square of its first variation, so it is ≥ 0 at every β, in every volume and in every Gibbs state. This is a general Schwinger–Dyson identity for any smooth action, not special to SU(2). It rules out one form of the candidate and leaves the pointwise mode's effect on spectral quantities OPEN. (main, Dec 30)
Labels: V proved here / N numerical check / C argument / OPEN.
## 1. Theorem (V)
Let μ ∝ e^{−S} dHaar on SU(2)^{links} (finite volume, any boundary condition, any β, S any smooth action, e.g. Wilson). Let v be a smooth vector field on the configuration space with Haar divergence div v.
(a) E_μ[v(vS)] = E_μ[(vS)²] − E_μ[(vS)·div v].
(b) If div v = 0, then E_μ[v(vS)] = E_μ[(vS)²] ≥ 0. This covers every left-invariant field, i.e. every constant-coefficient Lie-algebra profile u = (u_e) on the links, and any linear combination of them.
(c) In general, E_μ[v(vS)] ≥ −¼ E_μ[(div v)²] ≥ −¼‖div v‖∞². The last bound is independent of β and of the state.
Proof. ∫ v(F) dHaar = −∫ F div v dHaar for smooth F, by the definition of the Haar divergence (divergence theorem on a closed manifold). div v = 0 for left- and right-invariant fields because Haar measure is bi-invariant. Take F = (vS)e^{−S}. Then v(F) = (v(vS) − (vS)²)e^{−S}, and dividing by Z gives (a). (b) is the case div v = 0. For (c), (a) and Cauchy–Schwarz give E[v(vS)] ≥ E[(vS)²] − √E[(vS)²] √E[(div v)²] ≥ −¼E[(div v)²], minimising x² − x·c over x. []
Infinite volume. For local v the identity is a DLR statement (condition on the outside, apply (a) to the finite conditional measure), so it holds in every infinite-volume Gibbs state.
## 2. What it says about Neon's Track 6 Theorem 1B (C)
- Theorem 1B (P, Neon) shows that the covariant-transverse Hessian H_mag^⊥(U) has negative eigenvalues at specific coherent magnetic backgrounds U. Examples are uniform flux on the 3-torus, and a zero-total-flux dipole with coherent core flux 9 in a 10×10 window, where λ_min/β = −.038 under Dirichlet restriction. These are pointwise statements at chosen backgrounds.
- §1 says no direction has negative curvature on average over the Wilson measure. Along every fixed (left-invariant) profile, including the NO profile frozen as a fixed Lie-algebra-valued field, the averaged second variation is the variance-type quantity E[(vS)²] ≥ 0.
- For background-adapted directions (u ∈ ker D_U* depending on U) nothing is shown. v(vS) is then not the Hessian form (Hess S(v,v) = v(vS) − (∇_v v)S). div v for a transverse projection involving (D*D)⁻¹ can be large near small covariant-Laplacian eigenvalues. The referee BROKE my first claim that the averaged effect here is O(1/β), and it is withdrawn. OPEN.
- Neon itself says Theorem 1B is an obstruction, not a gap proof, and that the same pointwise mode exists in d = 5 (Track 6, KT2/M157 note). §1 is consistent with that.
- Typical size (C, not computed here). Neon's own scaling estimate gives a typical coherent flux Φ_typ ~ β^{−1/2} in d = 4. The examples use a coherent core flux of 9, far above typical at weak coupling. Such backgrounds then carry only a small Wilson probability, the same structure as the rare-bad regions that M227 closed. The size of that probability at β = 2.4 was not measured.
## 3. Numerical check of the identity (N)
m230/avg_check.py: an open 2×2-plaquette SU(2) patch (12 links), Haar samples with importance weights (4·10⁵), a random fixed direction on all links, central differences.
| β | E[X²S] | E[(XS)²] | relative difference (one run) | referee rerun, 8 batches of 5·10⁴, other direction |
|---|---|---|---|---|
| 1.0 | 3.566 | 3.593 | −.7% | +.3% ± .5% |
| 2.4 | 25.86 | 25.81 | +.2% | +.2% ± 1.5% |
| 4.0 | 43.80 | 45.85 | −4.5% | −2.2% ± 4.3% (effective sample about 231 of 5·10⁴) |
The two sides agree within Monte Carlo error. This checks the algebra only; it is not a test of the NO mode itself.
## 4. Verdict for the uniform-edge target (M229 candidate A), as fixed after the referee
- The averaged Hessian in a fixed invariant frame is positive semidefinite for every Gibbs measure of every smooth action (a Schwinger–Dyson identity). It holds equally for U(1), double wells and gapless phases.
- So candidate A cannot take the form "negative averaged curvature along a fixed direction". That form is ruled out by a proof valid at every β. Since the identity is not SU(2)-specific, this rules out a weak form of the idea, not the idea.
- Untouched and OPEN: whether pointwise NO modes affect spectral quantities, e.g. through conditional Bakry–Émery or Brascamp–Lieb bounds, the entropy of coherent regions, or Neon's proposed variational subtraction in a coarse-field Fisher denominator.
- Referee report: m230/ref/REFEREE.md, with ref_check.py and ref_check.out.

# Registered Wilson shear angular innovation at fixed total-staple alignment

20 December 2026. Follow-up to [#248](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/248), [#249](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/249) and [#253](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/253). Same selected P_q, not a substituted clover polynomial.

## 1. A nonproportional quadratic row

At identity the nonzero registered quadratic germ Q(A)=Σ_{ef}q_ef A_e·A_f is real, symmetric and finite support. Global conjugation invariance forces scalar color dot products (adjoint SO(3)). Gauge invariance and absence of lower orders imply the polarization kills discrete gradients, as in #248. Let L=d* d, the isotropic Wilson Hessian in convention action quadratic ½Σ A_e·L_ef A_f; L_ee=6. Its off-diagonal nonzero graph is connected: parallel edges shifted transversely by one unit, and perpendicular outgoing edges at one vertex, share one plaquette and have nonzero coefficient. Switching orientation lets one advance along every coordinate. Use ordinary large lattices without degenerate wraps. If every Q row were proportional to the corresponding L row, symmetry would force common proportionality across this graph, and finite support would force zero. Hence some e has row R_ef=q_ef−q_ee L_ef/L_ee nonzero. R_ee=0, and R annihilates gradients. The exterior coefficient b_e=Σ_{f≠e}R_ef A_f is nonzero as a linear functional of other links. Choose f≠e with R_ef≠0.

## 2. Positive-probability exterior with nonzero response

Use a fixed enlarged local tree-gauge box containing the source stencil, affected plaquettes and interior edges e,f. Choose a tree avoiding e,f (deleting any two interior edges still permits plaquette detours). By #36 and Markov, a good event where all required finitely many plaquette deficits are at most C/β has probability at least 1/2 for a suitable fixed C. The tree fillings give uniformly bounded scaled link logarithms A_l=√β log U_l in the tree frame. Perturb only f by multiplication by exp(±v/√β) in that fixed tree frame for a fixed nonzero color v. The tree and e stay unchanged. Both maps preserve product Haar and change the Wilson action by a bounded constant on the good event (only finitely many small-angle affected faces). The shifted exterior logs remain bounded, and the two b_e values differ by 2R_ef v+O(β^-1/2). At least one sign gives |b_e|≥c; one sign subset of the original event has probability at least 1/4, whose image has probability bounded below by the Haar/action comparison. Thus an **exterior-measurable** event of positive ordinary probability has bounded required exterior logs and |b_e|≥c. This reasoning does not impose a cap on the active e after conditioning, nor does it claim a uniform good exterior probability under arbitrary fixed boundaries. The norm of b in the exterior tree frame is invariant under a change of root color frame; the fixed-color forcing map in that frame is a valid Haar comparison even without requiring the map itself to be globally gauge-equivariant.

## 3. Exact total-staple angular redraw

At fixed exterior F (all links except e), write the conditional Wilson weight as exp(β U_e·S_e), with S_e the sum of the six oriented staple quaternions in the same endpoint convention. Let W_e=S_e/|S_e| when nonzero (otherwise an exterior path reference). The retained gauge-invariant alignment is u_e=U_e·W_e. Given F,u_e, write W_e^-1 U_e=cos θ+sin θ n, θ=arccos u_e, n uniform on S² by the conditional Haar disintegration. Degenerate θ=0,π have a trivial fiber. Angular redraw keeps total-staple alignment and the link's entire grouped action contribution fixed. It need not preserve each individual incident plaquette trace; retaining all those traces can freeze the angular freedom. Both before and after have the same Wilson marginal.

On the qualified exterior from §2, |S_e|→6 and the scaled log of W_e is a_*+O(β^-1/2), where a_* =−Σ_{f≠e}L_ef A_f/L_ee, by first-order staple expansion. The radial density sin²θ exp(β|S_e| cosθ) gives uniformly positive conditional probability of θ=r/√β, with r in any fixed annulus 0<r0≤r≤r1. This follows from small-angle Gaussian rescaling with |S_e| bounded above and below. On that annulus BCH gives A_e=a_*+r n+O(β^-1/2). Consequently the actual selected expansion is

    βP_q = const(F,r)+2r b_e·n+O(β^-1/2)

uniformly there, since q_ee r² is radial. For uniform n, covariance is I/3, so the centered angular L² norm is at least 2r|b_e|/√3−O(β^-1/2). Integrating over the annulus and qualified exteriors proves

    E Var(P_q | F,u_e) ≥ c_q β^-2.                     (1)

This is actual one-link bare shear participation in a reversible energy-preserving update, not a distant forecast estimate.

## 4. Dense smooth smear, exact action preservation and concentration

Let Q∞ be the translation sum of Q, finite range and symmetric. The same connected-row argument would yield Q∞=λL if every row were proportional. To exclude this, take smooth compact φ even in x2 (e.g. a product of bumps), an Abelian color T, A1=φT, A2=±φT, A0=A3=0. Exact x2 reflection maps one auxiliary line-integral field to the other, with equal lattice Wilson quadratic energies. The actual radial jet matching from #249 gives translation-summed Q limits of opposite nonzero sign, ±(||T||²/4)∫[(∂0φ)²+(∂3φ)²]. Thus Q∞ cannot be proportional to L; the argument does not need exact reflection covariance of a chosen local section.

Choose a fixed witness row type and forcing edge for Q∞. For H_a=Σ_o γ_a h0(ao)P_q(o), fixed nonzero smooth compact weight h0, its weighted local row at z is γ_a h0(az) times the translated Q∞ row plus O(|γ_a|a) in finitely many coefficients. Choose a region of positive physical volume where |h0|≥c. Pack N_a comparable to a^-4 separated active edges of that type, with enlarged local forcing boxes disjoint; no plaquette or source stencil meets two active edges. Freeze common complement F, retain every active edge's alignment u_e, and call this data F*. Given F*, independent angular spheres remain; H_a is a constant plus a sum of individual angular terms. The exterior forcing and annulus estimate apply at each active edge with the smoothly weighted row (uniform errors O(a)), yielding E Var(H_i|F*)≥cγ_a²/β². No simultaneous caps are required. Conditional variances add:

    c γ_a² a^-4 β^-2 ≤ E Var(H_a|F*) ≤ C γ_a² a^-4 β^-2.     (2)

The upper bound uses the fixed-stencil moments of #248 as in #249. Angular redraws preserve every retained alignment and the full Wilson action, because affected plaquette sets are disjoint. Conditional replicas remain Wilson marginally and the independent symmetric difference expansion of #253 applies with F* instead of F. In particular β(H_a−E[H_a|F*]) and the β-scaled paired difference have integrated MGF at most exp(Ct² γ_a² N_a) for |t| |γ_a|≤c. This is not a quantitative bound on every fixed exterior, and it concerns the bare dense residual at its local thermal normalization.

The angular residual is orthogonal to every F*-measurable observable. Separated conditional shear forecasts can retain all their signal in F*; (1)–(2) do not prove any distant source overlap or contraction. Three independent audits checked Hessian connectivity, gauge forcing, radial disintegration, dense jet sign test and additive variance/Bernstein extension.

**No uniform physical shear-decay bound or continuum mass-gap proof is claimed.**

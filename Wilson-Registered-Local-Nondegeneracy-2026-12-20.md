# Thermal nondegeneracy of the registered bare Wilson shear

20 December 2026. Base 9179cb5. Follow-up to [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64), [#236](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/236), and [#247](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/247). Use the original isotropic SU(2) Wilson measure and the deficit comparison of [#36, Equation (1)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36). All constants below may depend on the fixed selected bare polynomial and its microscopic stencil but not on coupling or side length (once the fixed patch embeds without wrapping). The result concerns one bare local mark, not the separated registered shear correlations.

Let d_p=1−ReTr(U_p)/2, X_p=β d_p and P=P_q(o,U) the actual bare polynomial in #64. We prove, for β sufficiently large,

- c_q β⁻² ≤ Var(P) = E[P²] ≤ C_q β⁻²;
- for each fixed integer k≥1, E|P|^k ≤ C_(q,k) β^(-k);
- under the probability ν=P² μ_β / E P², and for any deterministic finite plaquette set J and 0≤α<1,
  E_ν exp(α Σ_(p∈J) X_p) ≤ C_(q,α) (1−α)^(-3|J|/2).

In particular the bare-root squared-source tilt preserves rare-event bounds with a cutoff-independent Hölder loss. This does not control the tilt of the propagated shear forecast.

## 1. Nonzero ordinary quadratic Taylor term of the actual choice

Use the pinned upstream revision 319ecd5274241200b27bb5b143a59133fd670ea6. As traced in #236, [Primary.lean](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Next/FOUNDATIONS/Primary.lean) selects the section by classical choice and certifies Sound and Bid.pop. [Source/Local.lean](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Local.lean), definitions partConnection, scaleJet, Projects, and SectionData.Sound, gives its actual matching of derivatives through degree four. In the notation of #64 q(B)=B10·B20+B13·B23 is pure engineering/amplitude grade (4,2).

At all identity links P(I)=0 by Projects. Gauge invariance under simultaneous global conjugation at identity kills the ordinary first derivative: a linear invariant functional on any one SU(2) adjoint copy is zero. Write P(exp(sA_e))=s² Q₂(A)+O(s³) on the finite link vector. This Q₂ is nonzero even without identifying the coefficients. Choose a pure first radial jet B, all higher jets zero, with q(B)≠0 (e.g. B10=B20 nonzero with antisymmetric completion). Its partConnection on each fixed offset link is h² times a constant Lie vector A_e along that link, because B_ii=0. Hol.solves and uniqueness give link holonomies exp(h² A_e). Projects matches the h⁴ coefficient to the nonzero q(B), so Q₂(A)=q(B)≠0.

Under infinitesimal vertex gauge transformations A changes by a lattice exact gradient. Since df(I)=0, comparing second-order coefficients of the gauge-invariant P shows Q₂ is invariant under adding that gradient. On a fixed local spanning tree solve vertex gauge parameters recursively to set tree tangent coordinates to zero. Thus Q₂ restricted to all off-tree link coordinates in the fixed patch is nonzero. No claim about any particular sparse color's restriction is needed.

## 2. Pointwise upper envelope and thermal moments

Enlarge the finite stencil to a fixed simply connected rectangular box, including all plaquettes incident to perturbed links and the finite fillings of tree-gauge loops. Let A be its plaquette set. Tree gauge makes each remaining link a product of transports of finitely many plaquette holonomies. When Σ_A d_p is small, all gauge-fixed link logs are bounded by C_A (Σ_A d_p)^(1/2), by telescoping the finitely many fillings and Cauchy–Schwarz. The quadratic Taylor estimate in Section 1 gives |P|≤C_q Σ_A d_p. Away from this neighborhood the same bound holds by compactness, increasing C_q. This argument does not need explicit Slot coefficients. Alternatively Bid.pop supplies the same envelope directly from the degree-at-least-two polynomial in transported curvature coordinates.

By #36, E exp(Σ_p s_p X_p) ≤ ∏_p(1−s_p)^(-3/2) for any deterministic 0≤s_p<1. Taking s supported on A yields all the fixed moments of Σ_A X_p bounded uniformly; hence E|P|^k ≤ C_(q,k)β^(-k). A one-sided reflection of q in coordinate 1 gives mean zero exactly on the periodic lattice by #64.

## 3. Local lower bound by fixed-box Haar perturbations

The derivative at zero in the #36 comparison gives E d_p≤3/(2β). Use Markov and a union bound on fixed A: for a sufficiently large fixed R the event G that each plaquette in A has quaternion distance ||U_p−I||≤R/√β has probability at least 1/2, uniformly in the lattice. No extensive all-plaquette cap is imposed.

In tree gauge on G, every relevant link logarithm is O_R(β^(-1/2)). Choose a fixed vector v supported on the off-tree coordinates with Q₂(v)≠0. Let T_± left-multiply these links in tree gauge by exp(±v_e/√β). In original coordinates the factors are conjugated by the vertex gauge determined entirely by the unchanged tree. These are invertible product-Haar-preserving maps, conditional on the unchanged tree and other inactive links. For every U∈G, all affected plaquettes before and after either shift remain O_R(β^(-1/2)) from identity, since A includes every affected face. The Wilson energy uses d_p=||U_p−I||²/2 in unit quaternion norm. Thus the change in β times the full deficit is bounded by a finite box constant K_R, independent of β and volume.

BCH and the ordinary quadratic Taylor expansion, uniformly for the gauge-fixed log coordinates on G, give

P(T_+U)+P(T_-U)−2P(U)=2Q₂(v)/β+O_R(β^(-3/2)).

Indeed after writing each initial log as y_e/√β with y bounded, shifted logs are (y±v)/√β+O_R(β^-1), and the second difference of the quadratic Q₂ is 2Q₂(v). For β large enough its magnitude is at least |Q₂(v)|/β. For any constant c, the Cauchy–Schwarz inequality on the three coefficients 1,1,−2 gives

(P(T_+U)−c)²+(P(T_-U)−c)²+(P(U)−c)² ≥ Q₂(v)²/(6β²).

Integrate on G. A change of variables by either Haar-preserving T_±, using the action change bound on G, gives ∫_G(P(T_±U)−c)² dμ ≤ e^(K_R) E(P−c)². Consequently

E(P−c)² ≥ Q₂(v)² μ(G)/[6β²(1+2e^(K_R))].

Taking the infimum over c proves the lower variance. The same argument in a conditional fiber works if all these active links remain free and the frozen exterior is unchanged by the maps: the conditional variance is bounded below by the same constant times β⁻² μ(G|exterior). Such a statement requires the nonzero quadratic direction to be available in that fiber. It is not a lower bound on a conditioned forecast norm.

## 4. A source-squared thermal tilt without a cutoff loss

Fix α<1 and put ε=(1−α)/2. The envelope implies P²≤C_q β^-2(Σ_A X_p)². Absorb that polynomial into C_(q,ε) β^-2 exp(ε Σ_A X_p). Apply #36 with dimensionless sources α1_J+ε1_A. Dividing by the lower E P² bound gives E_ν exp(α Σ_J X_p) ≤ C_(q,α)(1−α)^(-3|J|/2): relative to the latter product, each extra face factor at A∩J or AJ is at most 2^(3/2). The finite stencil A is fixed. This works for every deterministic J, including overlapping sets, without a factor growing with the full lattice volume or a power of its cutoff.

For any event E and fixed p>1, Hölder and the upper moment of order at least 2p give ν(E) ≤ (E|P|^(2p))^(1/p) μ_β(E)^(1−1/p) / E P² ≤ C_(q,p) μ_β(E)^(1−1/p). The comparison is not automatic for a signed smeared source or its spatially propagated forecast: applying the same numerator estimate would divide by that forecast's squared norm, for which the local variance does not supply a lower bound. The actual registered normalization and separated denominator from #64 remain essential.

**Open step:** transfer nondegeneracy/thermal control from one microscopic mark to a normalized physically separated shear forecast, or prove the actual transverse chord loss in #247. No continuum mass-gap proof or physical contraction is claimed. The upstream quadratic term and local perturbation argument were independently reviewed; the upper moments and tilt explicitly use #36's deficit-source comparison.

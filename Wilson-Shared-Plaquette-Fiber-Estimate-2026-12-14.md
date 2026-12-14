# Wilson two-link deletion when the links share a spatial plaquette

14 December 2026. Extends [#106](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/106) to an interacting pair with exactly one common spatial plaquette. The conditional law on the two omitted links does not factorize. This is a local estimate, not large-block control or a continuum mass-gap proof.

## Result and regime

Use the same exact isotropic Wilson transfer, ground-state transform, original cutoff trajectory assumptions and quadratic pressure regime as #106. For a pair S with one shared spatial plaquette set Z=Y outside S, P_S=E_μ(·|Z), Q_S=I−P_S. For f in the [0,E] physical energy window we obtain

    ||Q_S f||² ≤ [C a E exp((67/25)β) + C_E β⁻²] ||f||².

Constants may be very large, but are independent of a, β, volume and link placement on the stated regime. Along the additional trajectory β=(11/(3π²)+o(1))log(1/a), the first term vanishes: (67/25)(11/(3π²))=737/(75π²)<1. The pressure input requires β≥1, spatial side L=4·2^k≥1+log β, and bounded aβ². No claim is made that the construction's full sequence of cutoffs meets these hypotheses.

## Conditioned two-spin density

With outside links fixed, write the shared plaquette half-trace as u·O v for unit quaternions u,v, where O is orthogonal (left/right multiplication and, if needed, inversion on unit quaternions). Set w=Ov. The remaining three spatial terms at each link are linear in its quaternion. In the consecutive slices X,Y,W of #104, the middle two-spin conditional density at fixed X,Z,W is

    const × exp(β[u·w + h·u + k·w]),

where h,k are the corresponding three spatial staples plus respective perturbations of norm at most 2 from the two temporal neighbors. All vectors and measures here use the rotated w coordinates at the second link.

Choose e to be the first of the three unshared spatial staples of the first link (a function of Z). Call the exterior good if the two sums of the three unshared oriented spatial staples, with the second transformed by O, both lie within ε=1/200 of 3e. Then h,k lie in the ball centered at 3e of radius 2+ε. Each has positive projection on e and polar angle with sine at most (2+ε)/3=401/600. We will use the cap of radius θ=arcsin(67/100), strictly larger.

## Coupled cap lemma

For any two fields in this ball, all maximizers of F=u·w+h·u+k·w lie in the two caps of radius arcsin(401/600) about e. First reflect any negative axial component of u or w into the positive hemisphere. The transverse components are unchanged. The pair dot product cannot decrease, and a linear term increases strictly if its spin was in the negative hemisphere because its field has positive axial component. Thus every maximizer is in the positive hemisphere. For two polar angles α,γ in [0,π/2] a dot product has the form cos(α−γ)−(1−c)sin α sin γ, where c≤1 is the transverse-azimuth dot product. Simultaneously capping α,γ at arcsin(401/600) reduces |α−γ| and weakly decreases both sine factors, so the pair dot product cannot decrease. Each field is already in the smaller cap and retains its angle; the same formula shows its dot product increases strictly whenever its partner spin is capped. This proves the assertion, including at the poles by continuity.

The field ball and spin spheres are compact; the strict containment gives a uniform positive gap between the maximum of F and its maximum outside the larger open product cap, by continuity of the two maxima over compact sets. Haar measure of a fixed-radius neighborhood of a maximizer is positive uniformly, and F is uniformly Lipschitz there. Integrating over small such neighborhoods yields a common lower bound p>0 for the larger cap mass, uniformly for β≥1. Mixing over W preserves this lower bound, for every forward row U|X,Z.

## From cap mass to the physical estimate

The forward rows have the #103 ratio: the only X-dependent U factor at fixed Z is the product of two temporal kinetic terms. Orthogonal changes of coordinates preserve the diameter. For normalized restrictions to the product cap, the oscillation of log row ratio is at most 2·2·(2 sin θ)β=(134/25)β. Thus the restricted total variation is at most tanh((67/50)β). Splitting off p mass of each cap-restricted row gives a forward Dobrushin deficit ≥p exp(−(67/25)β), without restricting the actual measure. The U→X→U channel is positive self-adjoint; its norm on conditional mean-zero functions is at most the forward Dobrushin coefficient as in #103. Total variance then bounds the good-exterior part of ||Q_S f||² by C exp((67/25)β)<f,(I−T²)f>. This quadratic form is ≤2aE ||f||² in the physical energy band.

To pay for bad exteriors, put d=(ε/9)^2/2. If all seven spatial plaquettes incident to the pair have deficit ≤d at some u,w, each of the first three staples is within √(2d) of u, each of the transformed second three is within √(2d) of w, and ||u−w||≤√(2d) by the shared plaquette. Since e is the first staple, the first sum is within 6√(2d) of 3e and the second within 9√(2d). Thus a bad exterior forces at least one deficit >d for every u,w. Using the midpoint pressure bound from [Wilson-Quadratic-Pressure.md](Wilson-Quadratic-Pressure.md) on the star of each of the two links gives E[1_bad |f(Y)|²] ≤ C_E/(βd)² ||f||², absorbing the fixed d in the constant. This also bounds E[1_bad Var(f(Y)|Z)] because the bad event is Z-measurable. The stated result follows. Exact comparisons used here are 401/600<67/100 and 737/75<(157/50)²<π².

## Scope

Together with #106 this handles noninteracting and directly interacting two-link deletions of these types, but it does not give a macroscopic blocking rule. A cluster with more omitted neighbors changes the spatial pinning per spin; even if all caps are available, the cross-ratio proof currently pays for every omitted link. Summing or repeating the two-link bounds would also require controlling posterior dependence after marginalization. The ordered physical shear estimate in #64 remains open.

# M149: what a fixed-β Wilson seed near β = 1 gives for (B1) uniform in the mesh (main, Dec 25; DRAFT for review)
Inputs: PR #321 Theorems B/B′/B″ (B1 = purity seed z ≤ .022 on the seed box, uniform in a, for the measure the RG hands to the seed step);
M106/M123 (seed ⇒ gap on windows); B68 (infinite volume); M143 (stability radius of a seed under action changes; (vi): no Wilson-type
reference certifiable at l√σ ≈ 1.1); M144 (certificates extend to single-plaquette β_A ≥ 0 only); M145 (non-RP unit-hypercube actions on even
tori; rectangles excluded); M146 (Dot's pin converges only for β < 1.18). Checker m149/scale.py. Labels V / C.

## 0. Map
(i) (V, definitions) (B1) is a statement about the family of effective measures μ_a on the seed box produced by the UV steps at mesh a, at
    the fixed physical block l (l√σ ≈ 1.1, M121/M143). A Dot seed is a statement about one explicit measure, Wilson at fixed β on spatial 3³.
    The two meet only through an approximation statement:
      (R) there is an action A* (certified by Dot's method) and ε below its stability radius such that for all small a the effective
          action of μ_a on the seed box is within ε of A* per site (M143 norm, after the gauge-invariant block map).
    Given (R), a seed for A* gives (B1) uniform in a (M143 (i)–(iii)) and then Theorem B. Without (R) the seed gives nothing uniform in a.
(ii) (C, leading strong-coupling σa² = −log r₁(β)) Wilson at β = 1 has a√σ ≈ 1.19; the crossover block l√σ ≈ 1.1 corresponds to β ≈ 1.27 at
    leading order (higher orders lower σa², so the true β is somewhat larger). So the physical scale of a 3³ Wilson box at β ≈ 1 is about one
    crossover block per site: Dot's β = 1 target is the right scale, not an arbitrary coupling. But β ≈ 1.27 is above M146's loop-gas
    ceiling 1.18, so at exactly the crossover scale Dot's present resummation cannot run; β = 1 is ~10% coarser than the block.
(iii) (V, from M143–M145) Even with a β = 1 seed, (R) fails at the present certificate scope on three counts:
    - radius: M143's certified radius at β = 1 is 2.85e−5 per site (C), while generic effective actions at one blocking step differ from
      Wilson by O(10⁻²–10⁻¹) per site in adjoint and rectangle couplings (C, MC-RG literature from memory);
    - shape: the certificate covers single-plaquette actions with β_A ≥ 0 (M144); rectangle terms break self-adjointness of the one-step
      transfer in the standard form (M145 (v)), so no present certificate covers them;
    - the UV side: (R) needs control of the flow from a → 0 down to the crossover scale (Bałaban's multi-step program); our one-step bounds
      close only at β ≳ 10^44 (PRs #126–#151), far from the crossover.
(iv) (V) What a β = 1 seed does give: a lattice theorem (fixed β, all window boxes, infinite volume by B68) that the Wilson theory at a
    coupling whose spacing is ≈ one crossover block has a transfer gap, with an explicit number. It is the strongest fixed-coupling input
    available and the right "target action", but it is not (B1).
(v) (C) Shortest honest route from here: (a) a certificate family covering a neighbourhood of the RG fixed trajectory's crossover action
    (≥ 2 parameters, incl. rectangles, so a new transfer framework for range-2 terms); (b) an a priori estimate that the effective action
    at the crossover lands in that neighbourhood for every small a. (b) is the mass-gap problem's core and is not touched by any seed.

# X38: d = 3 fiber over the fully frustrated center-valued coarse field: SU(2) axis order vs compact U(1) chirality (Lane C, Dec 24)

d = 3 counterpart of main's M89 (d2) and Lane D's D26 (4D). Script x38_frustrated_axis.py (x36 heat bath; argument U1 restricts links to U(1) and uses a von Mises heat bath).
Label N throughout. Not huge.

## Setup
- Coarse field (center-valued, fully frustrated): V₁ = 1, V₂ = (−1)^{X₁}, V₃ = (−1)^{X₁+X₂}; every coarse plaquette is −1 (checked by hand: (1,2), (1,3), (2,3) all −1), periodic
  with an even coarse size. Pivot fiber at blocking factor 2 in the x36 gauge (first halves 1, pivots = V, one parent link per face/body centre = 1); the fiber has an exact
  global SO(3) (conjugation of all fine links), since V is central.
- Observable: for each coarse site X and plane (μ, ν), the fine plaquette loop based at X (fiber-gauge invariant, since coarse sites carry no fiber gauge freedom); its vector part
  n(X) is an SO(3) vector (SU(2)); for U(1), the chirality sign of its imaginary part. G(sep) = ⟨n(X)·n(Y)⟩ for the same plane, averaged over pairs with the given sorted coarse
  separation (this averages orientations, so a staggered pattern can partly cancel; nearest-neighbour values are not affected). 600 measurements 5 sweeps apart after 400
  sweeps from a random start; 10-block errors.

## Results (normalised G(sep)/G(0); L = 8 fine = 4 coarse unless stated)
| β₃ | group | ⟨½tr loop⟩ | sep (0,0,1) | (0,0,2) | (0,2,2) | (2,2,2) |
|---|---|---|---|---|---|---|
| 3 | SU(2) | 0.478 | −0.002 | −0.001 | −0.002 | −0.001 |
| 3, L = 12 | SU(2) | 0.477 | −0.003 | +0.000 | −0.000 | −0.001 (sep (3,3,3): −0.000) |
| 6 | SU(2) | 0.589 | −0.049 | +0.008 | +0.001 | −0.005 |
| 12 | SU(2) | 0.643 | −0.215 | +0.149 | +0.024 | −0.008 |
| 24 | SU(2) | 0.671 | −0.328 | +0.379 | +0.173 | +0.043 |
| 3 | U(1) | 0.588 | −0.124 | +0.011 | −0.005 | +0.028 |
| 6 | U(1) | 0.633 | −0.209 | +0.062 | −0.051 | +0.065 |
| 24 | U(1) | 0.655 | −0.074 | −0.037 | −0.070 | +0.076 |
(errors ≲ 0.002 for SU(2) at β₃ ≤ 6, ≲ 0.01–0.02 elsewhere.)

## Reading
- At window couplings (β₃ = 3, 6) the SU(2) fiber over the fully frustrated center field shows NO axis order: correlations vanish already at one coarse spacing at β₃ = 3
  (|G| ≤ 0.003 out to separation (3,3,3) at L = 12). The compact U(1) fiber at the same β₃ has chirality correlations of 0.03–0.07 at separations 2–3.5.
- At large β (12, 24) the SU(2) fiber DOES develop staggered SO(3) axis correlations (0.38 at separation (0,0,2), 0.17 at (0,2,2) at β₃ = 24): this supports M89 (d2)'s
  GUESS in d = 3 (onset between β₃ = 6 and 12 on L = 8; equilibration at large β not separately checked). So uniform-over-V (SCM-u) at ALL scales is likely false for SU(2)
  as well as U(1); the SU(2)/U(1) difference at frustrated V is a difference in where ordering sets in, not a qualitative one.
- What this means for the route (C): the two regimes can be split. Fine scales (large β): frustrated / large-field V are rare (asymptotic freedom), so X35's annealed coupling form
  with rare holes can handle them; there uniform-over-V is neither needed nor true. Window scales (β₃ ~ 3–6): holes are dense (X37: p = 0.88), so the window needs
  mixing AT frustrated V, and there the SU(2) fiber looks disordered while U(1)'s is not. This is the nonabelian lead in its sharpest form so far: a pointwise (uniform-over-V)
  fiber mixing statement only for window couplings, plus annealed rare holes at fine scales. Lemma TILT still applies: neither half implies coarse clustering by itself.
- Caveats: one frustrated pattern (center-valued, fully frustrated), L = 8/12 only, orientation-averaged correlators, no finite-size scaling, β₃ normalisations of SU(2) and U(1) not
  matched physically. d = 4 is Lane D's D26.

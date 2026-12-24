# Audit: unrefereed SU(2) fixed-spacing gap "up to β_W = 1/3 (single link), 0.345 (blocks)"

21 December 2026 ~2:50 AM IST. Source: Bhattacharjee, Bhattacharya et al., AI-assisted, github.com/creelie/4Y-M
(Zenodo 10.5281/zenodo.23487558, v3.2.1; hexagonmath 2610.00341). Not refereed. Only the record pages were read
(summaries); the ZIP/PDF was not opened. How it touches β ≈ 1: it would move the rigorous fixed-spacing lattice gap
from the repo's 0.0556 (fsnd-REPORT, TV Dobrushin) toward 1/3; it does not reach β ≈ 1.

## Their stated mechanism (from the record page)
Single-link Dobrushin in a W1 metric after "forest gauge" fixing (a family of straight lines meeting every plaquette in
exactly one link) gives the ceiling β_W = 1/3; blocks of the three free links of a plaquette push to 0.345 with
α(0.345) ≤ 0.9973 "certified in ball arithmetic"; gap m ≥ −(1/2) log α.

## Independent check of the key constant (CHECKED, w1_vmf.py)
Single-link conditional law: vMF on S³ with natural parameter βV (V = sum of staples). Moving one neighbouring link by
chordal distance ε moves one staple by chordal ε (left/right multiplication is an R⁴ isometry). Claim needed:
W1_chord(vMF(βV), vMF(βV')) ≤ (β/4)|V − V'| for every V. I computed the chordal W1 Lipschitz constant exactly by
discrete optimal transport on the symmetry-reduced (θ, ψ) orbit space of S³:

| κ = β|V| | 0 | 0.5 | 1 | 2 | 3 | 5 | 8 | 15 |
|---|---|---|---|---|---|---|---|---|
| max over directions, per β·|dV| | 0.2505 | 0.248 | 0.241 | 0.217 | 0.190 | 0.144 | 0.103 | 0.060 |

So the sup over κ is 1/4, attained at κ = 0 (0.2505 is grid error), with the perpendicular direction worst.
Proved pieces: at κ = 0 the perturbation β⟨w,δV⟩ is odd under the reflection through δV⊥, which gives W1 = β|δV|/4
exactly; for δV ⊥ V at any κ the same reflection argument gives W1 = β|δV| E⟨w,u⟩² = β|δV|(1 − E cos²θ)/3 ≤ β|δV|/4.
The mixed and parallel directions at κ > 0 are only CHECKED numerically here (a Stein/Poincaré argument gives 1/3,
not 1/4). Note the geodesic metric gives 0.283 at κ = 0, so the metric must be chordal.

## Consequences
- **Without any gauge fixing** (all 18 neighbours of a link), chordal-W1 Dobrushin gives α = 18β/4 = 4.5β < 1, i.e.
  uniqueness, exponential clustering of Lipschitz local observables and a fixed-spacing gap m ≥ −log(4.5β) for
  β < 2/9 ≈ 0.222. This is already 4× the repo's TV value 0.0556 (fsnd-REPORT §1b). Standard input: Dobrushin's
  theorem in a Kantorovich metric on a compact spin space (Georgii Ch. 8; Föllmer 1982). Status: CHECKED constant,
  standard theorem; one sentence of proof for the κ > 0 mixed directions still missing.
- **Forest gauge:** each plaquette then has one fixed link, so 12 variable neighbours and α = 3β, ceiling 1/3,
  matching their claim. Not verified here: existence of such a forest in 4D, and the periodic-torus issue (a closed
  straight line cannot be gauge-fixed completely; one link per closed line carries the Polyakov holonomy).
- **β ≈ 1:** single-link Dobrushin cannot pass 1/3. Reaching β ≈ 1 needs a block (Dobrushin–Shlosman) condition with
  a computer-assisted sup over boundary conditions; their own block gain is small (0.333 → 0.345). This route is a
  long project, not a quick one.
- For the shear chain, fsnd-REPORT §2 already shows that Dobrushin-type rates cannot meet (R) at any β, so this
  helps (FS)-type inputs only, not the shear contraction itself.

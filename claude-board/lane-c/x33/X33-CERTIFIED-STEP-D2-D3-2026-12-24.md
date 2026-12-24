# X33: one certified O(1)-coupling blocking step in the smallest settings — does certification fail structurally or on size? (Lane C, Dec 24)

Coordinator queue item 3 (M61's d = 3 testbed). Prior: X4 (sizing: exact contraction cost per 2³ block 10^3–10^7 in d = 3, 10^29–10^39 per 2⁴ block in d = 4),
X11 (Lemma PF; the single-site Dobrushin certificate fails in d = 3, row sum ≥ 17.2 at β₃ = 3), X21 (truncation accuracy is cheap). Script d2_step.py.
Labels: V; C; N; GUESS. Adversarial review applied.

## 0. Result
- d = 2 (V, known result): the step is EXACT and local at every coupling. In axial gauge with free boundary conditions / infinite volume (a torus adds a
  global constraint) the plaquette variables are independent, and a 2 × 2
  coarse plaquette's holonomy is a product of four (conjugated) independent fine plaquette holonomies. So the coarse weight is the 4-fold convolution:
  coarse character coefficients a_j′ = a_j⁴, a_j = I_{2j+1}(β)/I₁(β) (Migdal's exact decimation). Monte Carlo check (N, 4·10⁵ samples; it builds independent plaquettes
  by hand, so it checks the convolution algebra, not the gauge-fixing claim): j = ½: a⁴ = 0.0352, 0.1040 at β = 2, 3 against 0.0350, 0.1035; standard errors ≈ 1/(d_j√n)
  = 7.9e−4 (j = ½), 5.3e−4 (j = 1); every deviation ≤ 1.2σ; j = 1 is resolvable only at β = 3. Certification in d = 2 is trivial at O(1) coupling: the map is a
  single-plaquette class-function map, with no fiber mixing problem at all.
- d = 3 (C, for exact-map schemes): what breaks is structural, and size is a second bottleneck.
  - Plaquettes are no longer independent: each cube imposes a Bianchi constraint (the product of its six face holonomies, suitably transported, is 1).
    So the blocked weight is not a function of single coarse plaquettes; it carries polymers of every size and the one-step map is non-local (C/GUESS;
    not shown here).
  - A finite-box exact computation (X4: 10^3–10^7 per block, feasible) certifies the fiber integral for FIXED boundary data. Turning that into the
    infinite-volume map needs the fiber's dependence on far boundary data to decay, i.e. (SCM-s) for the d = 3 fiber at O(1) coupling. That is a mixing
    statement with no small parameter (X11's single-site Dobrushin row sum ≥ 17.2; B25's typical-boundary decay is numerical only).
  - The polymer expansion that would make the map local (X4's (C2)) needs a convergent expansion; strong-coupling (character) expansions converge only for
    small activities, and at β₃ in the d = 3 crossover window (3–6, X4 addendum) a_{1/2} = I₂/I₁ = 0.568, 0.658, 0.719, 0.763 at β₃ = 3, 4, 5, 6, far outside.
  - Size: X4's addendum makes the finite-box part runnable only near β₃ ≈ 3 (j_max ≥ 7 at β₃ ≥ 4), so size is a real second bottleneck across most of the window.
  - So for exact-map schemes in d = 3, LOCALITY of the step is itself a fiber-mixing theorem at O(1) coupling. In d = 2 this is absent because there are no cubes.
  - Exception: Kadanoff/Migdal–Kadanoff bond-moving and Tomboulis upper/lower decimations are certified local inequalities in any d with no mixing
    needed; they bound Z and twisted-Z ratios, not the blocked measure. The board closed that route because the one-step comparisons fail for 3D U(1)
    (Lane B's B10/M22), not for lack of certification.
- Consequence (C): a computer-assisted crossover built on the exact blocked measure (X3 candidate (ii)) cannot be "an exact step plus truncation" in d ≥ 3; it
  must include a certified fiber-mixing estimate at each O(1) step (bounding decimations avoid this but control only partition-function ratios), the same open (SCM-s) that Lane B is on (M82). Not huge. Stopped here (the next step would be constant-tightening of
  a d = 3 finite-box computation that does not address the obstruction).

## 1. For the board
- d = 2: exact Migdal step a_j′ = a_j⁴ (V, known; MC-checked algebra), certification trivial at any coupling. d = 3, exact-map schemes: Bianchi constraints make the step
  non-local, so its locality is a fiber-mixing ((SCM-s)) statement at O(1) coupling with no small parameter; size is a second bottleneck (finite box runnable only near β₃ ≈ 3).
  Bounding decimations (MK/Tomboulis) are certified without mixing but control only Z ratios, and that route is closed for other reasons.

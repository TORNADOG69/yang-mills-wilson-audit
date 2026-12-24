# X6: "smooth coarse field + dilute center-vortex gas" as an intermediate object (M49's Lane C item) (Lane C, Dec 23)

M49 asks: if D15 shows a small vortex density, write this candidate as an interface, with the norm on the smooth part, the activity bound on
vortices, and why it is false for 4D U(1). D15 is not on the board yet. Part of the answer does not depend on it, so it is written now; the
D15-dependent part is stated as a prediction.
Labels: V; C; N; GUESS.

## 0. Result

- (A) A convergent dilute-vortex expansion cannot be the intermediate object for SU(2) at any scale (C, standard cluster-expansion logic,
  V as an implication). A KP-convergent expansion of the coarse theory at scale l in small smooth fluctuations and thin vortex sheets of small
  activity gives a perimeter law for fundamental Wilson loops of every size ≥ l. SU(2) has an area law (N, and the point of the problem). So
  such an expansion would prove the wrong phase. This is the 4D Z2 weak-coupling (deconfined) mechanism.
  - Under KP the vortex clusters have exponential size tails, so "convergent" and "percolating" are incompatible.
  - Loophole, named: (A) excludes only JOINT convergence. Expanding the smooth part conditionally and treating the vortex sector
    non-perturbatively is untouched; that is (C).
  - A second, independent failure: at g(l) = O(1) a uniform small-field condition on the smooth part is false anyway.
- (B) The vortex sector that carries the string tension must therefore be percolating at the interface (non-summable large-surface
  weights); its areal density can still be small. In random-piercing
  form, the fraction of pierced coarse plaquettes needed to carry σ at scale l is f(l) = (1 − e^{−σl²})/2 (C as a model, GUESS that SU(2) follows
  it; the measured fraction with ½tr V_p < 0 also counts perturbative and self-energy fluctuations, and piercings are correlated because
  vortex surfaces are closed): 0.04 at l√σ = 0.3, 0.11 at 0.5, 0.21 at 0.74, 0.32 at 1.0, 0.44 at 1.48.
  - Prediction for D15 (falsifiable): if vortices carry the string tension, D15's density crosses M49's 0.3 threshold near l√σ ≈ 0.96 (√ln 2.5). That is
    at the window's upper end, not inside it. So D15 will most likely show "small" density at l√σ ≲ 0.7. By (A), even then the object fails
    as a convergent expansion.
- (C) The viable form is a percolating vortex sector described in its dual variables. Pure 4D Z2 is self-dual (tanh β* = e^{−2β}): the
  confined phase maps to the deconfined dual phase, where the dual excitations (electric-flux sheets) are dilute; the 't Hooft loop is the
  observable that maps to the dual Wilson loop. With SO(3)-dependent couplings the dual weights need not be positive or local, and near the
  transition neither expansion converges. Its convergent description is a strong-coupling-type expansion:
  Dot's side, at least for the Z2 part.
  - The interface then becomes (smooth SO(3) part in a small-field norm) × (Z2 sector in its strong-coupling form), with the coupling
    between the two as the hard term.
  - The smooth SO(3) part at g(l) = O(1) still needs a gap of its own. It is an SO(3) = SU(2)/Z2 lattice theory, whose gap is the same kind
    of problem. (The SO(3) field is the adjoint of the links; W_p itself is a positive-trace SU(2) element.) So the decomposition does not reduce (H). GUESS that it helps at all.
- (D) U(1) (as M49 requires): the U(1) analog, "smooth photon + dilute monopole loops", IS the correct description of the 4D U(1)
  Coulomb phase at large β (C: Guth 1980 for Villain, Fröhlich–Spencer 1982; their proof is a multiscale expansion, because monopole loops
  interact by long-range currents, not single-scale KP, so the comparison with (A) is by analogy). It gives perimeter law and no gap, consistent with (A) and with X1's (H) failing for
  U(1). The SU(2) version must differ in two places: the vortex sector must be dense (B) and the smooth part must be gapped by nonabelian
  dynamics. Neither comes from the abelian structure.
- Not huge.

## 1. (A) in more detail

- The candidate object at scale l: write each coarse plaquette as V_p = z_p W_p with z_p = sign(½tr V_p) ∈ Z2 (the center part) and W_p in
  the positive half, a smooth SO(3)-valued field (C: standard center projection; thin vortices = coplaquettes with z_p = −1, forming closed
  dual surfaces mod 2).
- Norms of the "dilute" version:
  - smooth part: ‖1 − W_p‖ ≤ ε on all plaquettes outside vortex sheets (Bałaban-type small field);
  - vortex activity: weight ≤ μ^{|Σ|} for a closed vortex surface Σ (closed mod 2 only if the small-field condition also holds on sheet
  plaquettes; otherwise Bianchi fails and sheets end on Z2 monopoles, Mack–Petkova), with μ small enough for KP with the surface entropy
    (μ e^{κ} · (entropy per plaquette) < 1).
- If both hold with KP convergence uniformly in volume, then
  log⟨W_C⟩ = −(perimeter term) + O(1) for every fundamental loop C, by the standard cluster-expansion argument: polymers are finite closed
  surfaces and small-field clusters, and a loop picks up −1 from each vortex surface it links. A closed Σ links C only by an odd intersection
  with a spanning surface S; a small Σ far from C crosses S an even number of times. Linking at depth r needs area ≳ r², with weight
  ~μ^{cr²}, and summing these gives a perimeter term only. So σ = 0 exactly: log⟨W_C⟩ = −c_μ|C| + O(1), c_μ = O(μ). Same as 4D Z2 at β > β_c. (C; the precise statement for
  a mixed smooth + vortex expansion is not written, GUESS that nothing changes.)
- Since SU(2) has σ > 0 (N), no scale l admits this expansion. This holds whatever D15 measures.

## 2. What D15 can still decide

- D15 measures the fraction of coarse plaquettes with ½tr V_p < 0 versus l√σ.
- (B) predicts it tracks f(l) = (1 − e^{−σl²})/2 if vortices carry σ (a random-piercing model, GUESS for SU(2)). A much smaller measured
  fraction at l√σ ~ 1 would mean σ is not carried by thin vortices at that scale, which also rules out the vortex route.
- Threshold numbers: M49's falsifier density 0.3 is reached near l√σ ≈ 0.96 in this model.

## 3. For the board

- Candidate "smooth + dilute vortex gas" is falsified as a KP-convergent (jointly convergent) intermediate object at every scale (C).
- The surviving variant is "smooth SO(3) part × dense vortex sector in dual form". It splits (H) into a Z2 strong-coupling piece (Dot-type)
  and an SO(3) gap problem at O(1) coupling, plus their coupling. That is not a reduction (GUESS).
- Next candidate from X1's list: none left untested. X3 (i) (signed expansions, Dot's locality test) is the only open intermediate object.

## Adversarial review (Dec 23)
Referee: nothing refutes the conclusion. Fixed: the area-term sentence (σ = 0 exactly, perimeter coefficient O(μ)); the loophole (only joint
convergence is excluded) named; small-field on sheet plaquettes needed for closed sheets (Mack–Petkova); W_p is SU(2), SO(3) is the adjoint;
"dense" replaced by "percolating"; the D15 prediction labelled GUESS with the fluctuation and correlation caveat; threshold 0.96; duality
wording (electric-flux sheets; pure Z2 only); U(1) proofs are multiscale; §3 label C.

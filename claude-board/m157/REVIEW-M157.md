# REVIEW-M157 (fresh adversarial review, Dec 27). Overall: HOLD WITH FIXES
Literature checked from memory only (no web), so every citation stays C.

## Logic of the filter
- Valid in this form: if every hypothesis that a step uses holds for a model plus a transplanted source, and LB fails for that
  source there, the step cannot prove LB. That a source is SU(2)-specific does not save a proof unless the proof uses a property
  that the transplant lacks. So OK, but say it this way. The transplanted source also has to fail LB. For U(1) and 5D SU(2) a
  plaquette shear couples to two-photon or two-gluon continua (C, believed, not proved).
- Caveat to add: a computer-assisted or constant-specific bound at β = 1 "uses SU(2)" implicitly. The filter does not touch it, so
  it rules out generic-structure arguments only.
- "A route that never names one is refuted by (F2) before any computation": FIX to "cannot succeed as stated". Not refuted.

## Per claim
- (F1) Free Maxwell: OK with the scope fix from REVIEW-M156 §3. "Passes every proved piece" means the pieces under review only.
  Use compact/Villain U(1) or a zero-mode-removed photon (Dot needs a compact domain and finite Z_s). F1 is the continuum of F2,
  so they are not independent.
- (F2) Guth, Phys. Rev. D 21 (1980) 2291: existence of a non-confining (perimeter-law) phase in 4D U(1) at weak coupling. Fröhlich–
  Spencer, CMP 83 (1982) 411: Coulomb phase with massless photon for the Villain action (and related actions). Citations look
  right. Keep "Villain"; I am not sure the Wilson-action case is fully covered by those papers. Label C. OK.
- "a property SU(2) has that compact U(1) lacks ... absence of a conserved magnetic U(1)": FIX. Lattice compact U(1) has no exact
  conserved magnetic U(1) either, because monopoles break it. It is only emergent in the Coulomb phase. Say "non-abelian
  structure, Z₂ centre and 't Hooft flux structure, no emergent IR magnetic U(1)".
- (F3) Creutz, PRL 43 (1979) 553: 5D SU(2) shows a first-order bulk transition to a weak-coupling Coulomb-like phase. Numerical, C.
  OK. FIX the conclusion. A proof has to use a property that fails in d = 5 (for example d ≤ 4), not "d = 4" itself, since a
  proof valid in d = 3 and 4 is not excluded. Also, the accepted interfaces (#64 scaling, the β(a) trajectory) may already be
  4D-specific, so a 5D transplant may not satisfy them. Say so.
- §2 list (TwoGrids, SlabInnovation, CellAverages, PhysicalCells, FullCircle, Dot's criterion): plausibly generic. OK (C). Do not
  extend it to Astra's SU(2)-specific pieces (CutDensity, ScoreSeparation, the erase/score files), which use SU(2) Haar and #36.
- Candidate (i): FIX, misread. M154 (2) reports a mean-plaquette profile shift twist − cold ≈ −1.2(0.5)e−4 at L = 7 in a box with
  frozen shell links. It is not a free-energy cost per plaquette. And "no analogue in compact U(1)'s Coulomb phase" is wrong: there
  a π-flux sheet or magnetic flux also costs only O(1/(g²L)) → 0. What separates confinement from Coulomb is the L-dependence (SU(2):
  magnetic cost ~ e^{−σL²}, electric cost ~ σL; Coulomb: both O(1/L), O(1) ratios). A single fixed-box number cannot tell them
  apart.
- Candidate (ii) Tomboulis–Yaffe (CMP 100, 1985): inequalities bound Wilson loops by Z₂ vortex free energies, giving area law,
  not a gap. OK (C).
- Candidate (iii): OK as stated (open crossover).
- §3 next step: fine. M158 answers it.

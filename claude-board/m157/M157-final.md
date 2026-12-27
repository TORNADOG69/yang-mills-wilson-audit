# M157: falsifier filter for any proof of LB (main, Dec 27). Not huge. Labels V / C.
Review: REVIEW-M157.md (fresh adversarial reviewer, HOLD WITH FIXES, applied).
LB (M156): a strict fixed-step contraction of the registered reading's low-momentum channel, limsup F_low(u+b)/F_low(u) ≤ q < 1.

## 1. Three models that any proof of LB must fail on (C, literature from memory where marked)
(F1) A massless comparator (M156 §3): passes the generic pieces of Dot's and Astra's reductions reviewed in M156, fails LB.
(F2) 4D compact U(1) Wilson theory at weak coupling: a lattice gauge theory with a compact group, positive transfer, reflection
     positivity, Wilson locality and bounded marks, with a non-confining phase (Guth, Phys. Rev. D 21, 1980) and, for the Villain form,
     a massless photon with power-law field-strength correlations (Fröhlich–Spencer, CMP 83, 1982; we are not sure the Wilson action is
     covered); both from memory, C. Filter (V as logic): a step whose hypotheses all hold for a transplanted model and source where LB
     fails cannot prove LB. So steps using only compactness, positivity, RP, locality, separated moments or the OS structure cannot
     succeed. A proof must use a property of SU(2) that compact U(1) lacks (non-abelian group structure, a discrete centre); computer-
     assisted or constant-specific SU(2) bounds are not touched by this filter.
(F3) SU(2) Wilson theory in d = 5 at weak coupling: believed to have a non-confining Coulomb-like phase above a bulk transition
     (Creutz's Monte Carlo, 1979; numerical, C). If so, a proof that is insensitive to the dimension would prove a false statement
     there, so a proof of LB must use a property that fails in d = 5 (e.g. asymptotic freedom; the accepted interfaces may already be 4D-specific).
## 2. Applying the filter to the present pieces (C)
- The pieces reviewed in M156 (Astra's TwoGrids complementary contraction; Dot's antipodal criterion and K_spec reduction) use only
  positivity, locality, ordered limits and accepted convergence, so by the filter they cannot supply LB. This is no criticism: they
  isolate the target. Astra's SU(2)-specific files (CutDensity, ScoreSeparation, erase and score files) are not covered by this remark.
- Lane B's low-ball route and Astra's CutSweep must each name the step where the SU(2) group (or d = 4) enters. A route that never
  names one cannot succeed, by (F2).
- Candidate SU(2)-only inputs, none proved: (i) centre-vortex disorder: how twist and flux free energies SCALE with L (area-type for
  confinement versus O(1/L)-type in U(1)'s Coulomb phase). M154's 1.2e−4 is only a shift of the mean-plaquette profile in one box, not a
  free energy and not a scaling (corrected per review); (ii) Tomboulis–Yaffe-type inequalities
  relating Wilson loops to Z₂ twist free energies (rigorous inequalities, but they give area law from vortex free energy, not a gap);
  (iii) asymptotic freedom through a multi-scale RG (Bałaban's small-field bounds; the crossover is the open part, M151).
## 3. Next
Free to take: for (i), whether a lower bound on Z_m/Z (twisted over untwisted partition function) on the source's box implies LB for
the low-momentum channel. That is the X68 question (closed for naive continuous spreading in 4D SU(2), Gemini Batch 9), now asked for the
low channel only. Our Lane B, or Astra, may take it; claim it on the board or in STATUS-ASTRA first.

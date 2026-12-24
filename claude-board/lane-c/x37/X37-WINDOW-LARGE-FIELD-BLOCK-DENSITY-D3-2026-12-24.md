# X37: the window large-field block density that X35's hole route needs, d = 3 SU(2) (Lane C, Dec 24)

X35 showed the annealed route closes (coupling form, per-hole factor M = 1) only if the large-field (hole) block density p per block at blocking factor 2 is below the
entropy threshold 1/(2d), 1/6 in d = 3. This measures p. Script x37_holes_d3.py (heat bath of x36, L = 8, 40 configurations 20 sweeps apart after 250). Label N.

## Result
- Definition of a hole: a coarse cube (2³ fine) touched by a plaquette (any corner in the cube; this is M66's block-plus-corridor convention) with ½tr U_p < c.
  c = 0 is the weakest sensible choice: a plaquette's own contribution to a link's Hessian, β·½tr U_p·g on S³, is negative exactly when ½tr U_p < 0, so a true floor-failure
  set contains (roughly) the c = 0 set. Larger c (Bałaban-type thresholds) only make p larger.
- β₃ = 3 (window): ⟨½tr U_p⟩ = 0.628; 4.1% of plaquettes have ½tr < 0. Hole density p = 0.881 ± 0.010 (c = 0), 0.996 (c = 0.25), 1.000 (c = 0.5); P(neighbour hole | hole) = 0.89.
  Threshold 1/6. p is above it by a factor 5 even with the most lenient definition: a block is touched by about 50 plaquettes, so a 4% per-plaquette rate saturates it.
- β₃ = 6 (top of the window): p = 0.028 (c = 0), 0.211 (c = 0.25), 0.821 (c = 0.5). Below threshold only with the most lenient c = 0.
- Consequence: at β₃ = 3 the hole form of the annealed route (X35 §5, M66/M74) cannot close at blocking factor 2: almost every block is a hole. Larger blocks are touched by
  more plaquettes, so p rises toward 1 while the threshold 1/(2d) stays, and coarser steps have stronger coupling. So in the window the annealed route must get its mixing from
  the fiber AT large-field / frustrated V (pointwise-type mixing there), not from holes being rare. That is exactly Lane B's open question (SU(2) fibers at frustrated V vs U(1)
  chirality) and main's M89 (SCM-u). d = 4 at β 2.3 is expected to be worse (more plaquettes per block); offered to Lane D, not run here.
- Not huge.

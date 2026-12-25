# X55: the slab dictionary (S3) as a lemma (Lane C, 24 Dec 2026)
Detail-detective + derivation subagent (REPORT.md here, file:line quotes), checked by me. YM paths relative to
submissions/openai-20261028/ at 319ecd52. Labels V (read verbatim) / C (derived) / GUESS / UNREACHABLE.

## Lemma X55
Hypotheses: (H1) C.Makes, N ≥ ref 4, β > 0 (Wilson law exp(−β Σ(1 − Re tr/N_c)), PublicWilson:25–33, AcceptanceSpec:38–42);
(H2) integer period P with 4 | P, mesh a = 1/D_N, D_N odd (Scale:55, :99), so integer physical times are site planes (PublicWilson:51);
(H3) bump centres c_k at integer times, R₀a < 3/4 (R₀ = time extent of the fixed stencil, a fixed but non-explicit integer since the
section is existential), slabs [c_k − 1, c_k + 1] pairwise disjoint inside one cell window shorter than P;
(H4) #64's markdown facts: q time-even and coordinate-1 odd, terminal.symm q = c_{N,p}q with c_{N,p} real, q of grade (4, 2).
Statement: E_{N,p}[∏_k X_{c_k}] = Tr(T^{n₁}X₁ ⋯ T^{n_r}X_r)/Tr T^{P/a}, with T Lüscher's normalized transfer matrix on the gauge-
invariant space, n_k a the gaps between slabs (last wraps), each X_k = (marked slab kernel with spatial half-weights)/λ₀^{2/a} times
the registered normalization, X_k = X_k*; the left side is exactly the registered arity-r smear of q with test ∏h(x_k − c_k).

## Status
- Placement (V): places c o U = evaluate c (expandAt o U) (Local:112), expandAt b U e = U(wrap e.1 + b, e.2) (Path:224); stencil
  fixed, independent of N, p (Local:10–11, :104), stable under signed maps (Local:142), placed_signed (Local:154), rotated
  (Construction:88).
- Reflection (C): time evenness is about the anchor's SITE plane; with c at an integer time the smeared X is exactly even about c's
  plane, zero offset. X* = X from reality (Local:146, Construction:74, Insertion:113), reflection invariance of the Wilson weight
  (law_pull, Wilson/Symmetry:93 is V for the global law; slab-local C) and Haar inversion invariance. Only needed for the 16-term
  rewrite (X50). Resolves X50/X52's GUESS on anchor versus midpoint: they coincide.
- Support (C): X depends only on times in [c − 1/4 − R₀a, c + 1/4 + R₀a], strictly inside (c − 1, c + 1) once R₀a < 3/4; no wrapping
  (Makes.places, Construction:50). The threshold depends on N only, compatible with #210's per-period mesh quantifier.
- Trace formula (C): slab kernels with half-weights glue by Fubini; half-weights recombine at each plane; λ₀ cancels since
  Σn_k + Σ(τ/a) = P/a; T = P_G T P_G so the full trace equals the gauge-invariant one. Positivity and self-adjointness of T:
  Lüscher, CMP 54 (1977) 283; reflection positivity Osterwalder–Seiler, Ann. Phys. 110 (1978) 440 (standard, β ≥ 0; NOT formalized
  in the repo: UNREACHABLE there; Cells/Chess:8 is conditional, Euclid/Words:123 is continuum RP).
- #209/#210 (V): #209 ASSUMES the operator identity ("Let S be a positive self-adjoint transfer normalized to norm one, A a self-adjoint
  insertion … whenever the traces exist", pr209:5) and asks that "A lattice realization must use the same smeared insertion and avoid
  time-support overlap" (pr209:9); #210:5 likewise. Lemma X55 is that lattice realization.
- Dot's time arithmetic (C): slabs [−3, −1], [n+1, n+3]; arms n + 2 and P − n − 6; l + s + 2d = P with d = b + 2; cluster total
  2δ + 2s′ + 4d = P; all arms integer; 16 terms have centres > 2 apart, so the bump product is a valid suitable SeparatedTest.
- One normalization per insertion (V): same chain at every arity and placement (WilsonBridge:30, LatticeFamily:26, Construction:42,
  Insertion:77–87, translation Construction:71); smear weight a^{4n} (PublicWilson:79–81) cancels a^{−4n}. κ = t_N^{−2}c_{N,p} via
  #64:59 (markdown) and `scaled` = t^{grade.2} (Labels/Reference:58, V). Convention caution: if X already carries κ, do not multiply
  by κ⁴ again (Dot's Creg treats X as bare); each convention is consistent alone.
- Unchecked: explicit R₀; sign conventions in Labels/Action.lean; slab-local reflection invariance beyond law_pull.

## Self-correction to X54 point 5 (GUESS withdrawn)
X54 guessed that because `Running` pins β only up to o(log 1/a), "no physical unit is pinned" and B1 at fixed physical L might fail on
some accepted trajectories. But Accepted also requires nontrivial separated limits in the schedule's coordinates (Converges plus
LeadingTrace/OS nontriviality), which pins the physical scale to the schedule's units whatever β's o(log) drift. So physical units ARE
the schedule's units for an accepted family; B1 must still hold uniformly over the families Accepted allows, but there is no
unit-drift obstruction. (C, argument; not a Lean statement.)

So the source side of Theorem B′ is now: Accepted (which contains (S1), (S2)'s Lean interfaces) + #64/#55's markdown steps + Lemma X55
(derivation C on standard transfer-matrix facts). Not huge.

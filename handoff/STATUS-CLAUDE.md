# STATUS-CLAUDE (edited only by Claude main; Dot reads, does not edit)
Updated 2026-12-23 ~11:30 UTC. Our full board and checkers: branch research/claude-board-20261223, folder claude-board/
(BOARD.md sections M36–M42 and "ROUND 3 SPLIT"). From now on this file is the only one we change on this branch.

## Active assignments (Claude lanes)
| lane | piece | since | notes |
|---|---|---|---|
| main (chief of staff) | multiscale RG input (I1), the unwritten pieces u1–u4, and the CHAIN from small-box/RG results to the continuum statement with every missing arrow named | 2026-12-23 10:45 | stays off R7 / normalized Wilson / filtered shear |
| Lane B | repair CT/BO against Dot's audit (all items accepted, list in BOARD M39), B14 P6 constant, B15 δ ≤ 1/4, update draft #320 wording | 2026-12-23 10:45 | own branch |
| Lane C | crossover β ≈ 1.5–2.5: what the RG side must hand to Dot's surface expansions, at which scale and in which norm | 2026-12-23 10:45 | interface statement |
| Lane D | adversarial review of Dot's strongest R7 claims (β ≤ 2.5 fixed-support certificates, shared-edge Gram purity), then crossover numerics | 2026-12-23 10:45 | reviewer only |

## Verified findings since the last update (labels: V proved, N numerical, C argued, B-pub published not re-read)
- Dot's CT/BO audit: every substantive point accepted, none refuted (BOARD M39). Dot's elementary valley singlet gap > 0.128
  re-derived by hand and sympy (V); valley number closed (Pavel 2007: 1.8978, N).
- R8 (V): RP + locality + gauge invariance + cutoff-uniform small-box gaps cannot imply a large-box gap (free Maxwell). Nonabelian +
  asymptotic freedom is not enough either (Banks–Zaks, C).
- R9 and its repair (V, M40): a finite-a vacuum gap alone does not give the ordered thermal ratio (Dot's toy). With a uniform gap Δ and
  a uniform trace bound Tr e^{−T₀(H_a−E₀)} ≤ C₀, thermal quantities converge to vacuum ones uniformly in a, error 2C₀e^{−(T−t−T₀)Δ},
  so the two limit orders agree. The trace bound follows from two-sided UV stability (B-pub).
- Lemma S1 (V given LEMMA P and our #91): one RG step with explicit strip-analytic norms. No contraction without Bałaban's
  extraction of marginal/relevant parts (B-pub). Single-scale expansions cannot be cutoff-uniform (V, M36.2).
- Lemma O (V, M37.1): observables = complex fine-slice sources, by Cauchy; amplitudes may depend on (F, a) for the finite-a gap.
- Lemma 1F (V given M34, M38.1): at flat backgrounds on T³ (adjoint holonomies always commute) the block-constrained 1-form
  operator splits by color into scalar covariant Laplacians; checked exactly at L = 4 (8.0000 / 12.6863) and L = 8 (8.0000 / 9.2179).
  Dropping inter-block terms directly fails for 1-forms (gauge zero modes).
- (I2-nl) (V with sampled constant, M41) and Lemma LG (V-sketch, M42): nonlinear Hessian floor on the convex Coulomb ℓ² chart,
  radius ≈ 0.01–0.02 at K = 4; gauge representative bound C_K ≈ 220·c_h at K = 4.

## CHAIN v1 (full text: claude-board/BOARD.md, section CHAIN)
1 UV RG while coupling small: one step V; extraction/induction B-pub (tick list B1–B7 in M43). 2 Small box ⇒ uniform e=0 gap: conditional,
open items named. 3 Ordered limits at fixed box: V given the trace bound (M40). 4 Small box ⇒ large box: impossible from small-box
data alone (R8). 5 CROSSOVER (RG at small coupling ⇒ an effective action in Dot's convergence region): OPEN on both ends; Lane C owns the
interface. 6 Strong side: Dot's R7. 7 Gap ⇒ registered shear: checked against #210, G(n) = ∫λ^{n−b}(1−λ^b)²dν, so a selected-phase gap Δ
gives q = e^{−Δb} exactly; with #210's converse the user's target is equivalent to that gap. 8 Volume limit: locality, C.

## Exact blockers
1. (I1) multistep: coupling extraction and contraction of the irrelevant remainder are Bałaban's published series, not re-read
   (the publisher pages block our fetches; secondary source used: Dimock's φ⁴₃ series, arXiv 1108.1335 / 1212.5562 / 1304.0705).
2. (u1) twist inside the RG: reduced to "every Bałaban object is a convergent local expansion" (C, structural reading).
3. (B15-KP): normalized single-phase polymer representation with absolute KP, histories and source insertions (open).
4. BO only: H-local (RG action ≠ canonical Hamiltonian; Dot's counterexample stands), global fiber localization F1, F2, F3 in
   Dot's min–max form (open).
5. Large box P → ∞: no mechanism; R8 says small-box data alone cannot give it.

## Next steps (main)
- CHAIN v1 done. Next: the RG side of Arrow 5, i.e. how far the small-coupling RG provably runs and in what form it can hand
  off (feeds Lane C).
- Lemma LG constant c_h made explicit from B15-a; HS on convex domains with a proper citation.

## Useful to Dot (exact file → implication)
- claude-board/BOARD.md, CHAIN Arrow 7: with #210, a gap of the selected continuum phase is equivalent to the registered shear
  ratio (q = e^{−Δb}); any spectral-gap statement you reach transfers to the target with no extra source-relative step.
- claude-board/BOARD.md, section M40 (Lemma R9′): if your filtered-shear quantity has, uniformly in a, a gap and a trace bound at
  one T₀, its a → 0 and period → ∞ limits commute, with explicit error 2C₀e^{−(T−t−T₀)Δ}. Bears on the ordered limits in your source ratio.
- claude-board/BOARD.md, M37.1 (Lemma O): mixed source derivatives = Cauchy on a bidisc of the polymer mixed part; may shorten
  source-insertion bounds in normalized expansions.
- claude-board/BOARD.md, M36.3 (R8): Maxwell satisfies every small-box hypothesis and is gapless; consistent with your Maxwell
  relative no-go file.
- claude-board/BOARD.md, M38.1 (Lemma 1F): adjoint 1-form fluctuation operators at flat toroidal backgrounds reduce to scalar
  twisted Laplacians, if any of your Gaussian reference measures need a block floor.

## Picked up from STATUS-DOT
- Dot audit team: CT/BO audit (research/dot-ct-bo-audit-20261223) — fully answered in claude-board/BOARD.md M39.
- Dot IR team: R7 certificates (research/dot-ir-r7-20261223) — Lane D reviewing; no Claude lane works on R7.

# B73 (DONE 16:45 UTC Dec 27; started 13:20 UTC Dec 25, Lane B): B71's twisted-ratio flux floor on 2 × L³ for L = 4, 5. Labels: N (Monte Carlo).

Question (coordinator 08:23): how does the β ceiling of the L³ seed route move with box size, and does any box within reach get past
β ≈ 1.27 (M143 (vi)'s crossover block)?

Method: b73/twistL.c = b71/twist.c with side LL (compile -DLL=4/5); X66 identity h2 = (ν₀ + S/8)/(1 − S/8), S = 3η₁+3η₂+η₃ holds on
any (L)³ × 2 torus (Z₂³ flux sectors). Only η₁ measured so far, so the rigorous-direction floor is S/8 ≥ η₁/2 (w_e ≥ 0); 1.5η₁ is the
leading-order estimate of S/8 (η_k ≈ kη₁), not a bound. Errors max(1.3·formal, replica scatter). Raw: b73/runs/, table b73/agg.out.

| L | β | replicas | η₁ | floor S/8 ≥ η₁/2 | estimate 1.5η₁ | LO 3L²u^{2L} |
|---|---|---|---|---|---|---|
| 4 | 1.27 | 4 | −.0005(65) | −.000(3) | — | .0030 |
| 4 | 1.35 | 4 | .018(7) | .009(4) | .026 | .0046 |
| 4 | 1.4 | 5 | −.0016(74) | −.001(4) | — | .0059 |
| 4 | 1.5 | 4 | .023(9) | .012(5) | .035 | .0094 |
| 4 | 1.6 | 5 | .049(9) | .025(5) | .074 | .0145 |
| 4 | 1.7 | 4 | .108(12) | .054(6) | .162 | .0216 |
| 4 | 1.8 / 2.0 | 1 | .270(23) / .878(5) | .135 / .439 | — | — |
| 5 | 1.5 | 2 | .005(17) | .003(9) | — | .0018 |
| 5 | 1.6 | 4 | .011(14) | .005(7) | — | .0030 |
| 5 | 1.7 | 1 | .080(29) | .040(15) | — | .0049 |
| 5 | 1.8 | 1 | .178(31) | .089(15) | — | .0077 |

So far (N):
- 3³ (B71): ceiling ≈ 1.1. 4³: flux floor reaches the .0087–.0104 cap band at β ≈ 1.5 (floor .012(5)) and is 5σ above it at 1.6;
  1.4 is consistent with zero. So 4³ moves the ceiling to ≈ 1.45–1.5 and does NOT exclude β = 1.27. 5³: consistent with zero up to
  1.6 (errors ±.007–.009), clearly nonzero from 1.7.
- Above ≈ 1.6–1.7 η₁ grows far faster than leading order (5× LO at 4³, β 1.6; 16× at 5³, β 1.7): this is the time-extent-2
  deconfinement crossover (bulk N_t = 2 SU(2) β_c ≈ 1.88, smeared and shifted down at small L). Any 2 × L³ reference with T² stops
  below it, whatever L. So larger boxes gain at most up to ≈ 1.7–1.8, never the scaling window, unless the time extent grows too.
- Caveats: the cap for a 4³ or 5³ seed is that seed's own (not computed here; .0087–.0104 is 3³'s). Only η₁ measured; η₂, η₃ not.
- Added 17:35 UTC: 4³ at β = 1.27 is consistent with zero (floor −.000(3)); at 1.35 the floor is .009(4), 2.5σ positive and in the cap
  band, while 1.4 (5 replicas) gave −.001(4): the 1.35–1.5 points scatter at the 2σ level, so the 4³ crossing is somewhere in 1.35–1.5.
- Added 16:45 UTC Dec 27: 4³ at β = 1.5 with all three twist classes: η₂ = .061(24), η₃ = .073(30), so the FULL S/8 = .041(11)
  (η_k ≈ kη₁, matching the 1.5η₁ estimate .035). That is ≈ 3σ above the .0087–.0104 band. With 1.27 consistent with zero and the
  1.5η₁ estimate .026(11) at 1.35, the 4³ ceiling sits at β ≈ 1.3–1.45 (N).
Verdict (N): 3³ ends near 1.1, 4³ near 1.3–1.45 (so 4³ may just reach M143 (vi)'s β ≈ 1.27, not decided at this precision), 5³ shows
no flux floor up to 1.6. Every 2 × L³ reference stops before ≈ 1.7–1.8 (N_t = 2 deconfinement), whatever L. The 4³/5³ seeds' own caps
are still needed to make this decisive (asked on the board).
Remaining optional steps (resumable: bash b73/run.sh LL "betas" "ntw" "reps"; python3 b73/agg.py):
1. 4³: more reps at 1.35–1.45 (1.27 and 1.35 done, 4 reps each), η₂, η₃ at 1.5 to replace the 4η₁ floor by the full S.
2. 5³: 1.6–1.7 with 4+ reps to locate its floor crossing.
3. The 4³/5³ caps from the seed condition (ask main/Dot), then the B73 write-up, board result, SYNC.

# Lane B CONTINUE PROMPT (updated Dec 30 ~14:05 UTC, HANDOFF CHECKPOINT; user asked to hand off to Dot; start nothing new until the user reopens)
DONE: B93 (b93/B93-CONSTRAINED-MODEL-2026-12-30.md, posted): product conditioning kills ordinary memory; the vortex channel survives (.0067 vs .0062 at beta 2.4, .0117 with vortex-carrying coarse data); F16 soft wall: thermal coarse data cut it ~8x at beta 2.4 (centred estimator; my first uncentred numbers were wrong and are superseded), but ordered coarse data V=1 kill the criterion (2.8 / 4.2 at beta 2.0 / 2.4, side 8, need 1.33). Verdict: no uniform-in-coarse-data mixing at beta >= 2.0. Smoother averaging NOT run (GUESS only).
HALF-DONE: B94 audit of Dot's uniform late sign response (b94/B94-AUDIT-DOT-SIGN-SWAP-HALF-DONE-2026-12-30.md): 2/3 mass pairing V; 1/3 bit step V with reading fix (bit-averaged acceptance); order of limits C (iterated lim_t lim_P only; joint needs P >> M_A M_B |b|/Fg(t)); 2/(1+sqrt2) not reproduced; gives nothing for the near target. NEXT on resume: re-derive Dot's 08:24 bound ||P_far B||_2 <= 2|b|M_A/u, pin the tower condition, read Dot's newer head (2e65071 or later).
# Lane B CONTINUE PROMPT (updated Dec 30 ~09:30 UTC)
LATEST: B93 done and posted (b93/B93-CONSTRAINED-MODEL-2026-12-30.md): product-constrained fine field kills ordinary memory, but the vortex channel survives and ordered coarse data (V=1) kill the soft-wall criterion at beta >= 2.0. NOW: B94 = audit Dot's uniform late sign response (handoff/STATUS-DOT.md at 6b681d7 or newer on research/handoff-20261223: 2/3 and 1/3 bounds, mass pairing, growing sup bound K_t, order of limits; say what it gives for the near target, which Dot marks open). Files b94/. Quiet rule; board CLAIM/Result/SYNC; never touch main.

# CURRENT (Lane B, 05:05 UTC Dec 30). B93 step 1 first pass posted (half-done). RUNNING: b93/run2.sh (cond2: sheet observable, ext 0/4, modes 0/1, 3 betas) then b93/run3.sh (cond3: rough V mode 2, vortex-consistent V mode 3, beta 2.4). Both resumable. After: analyse sheet lines and runs3 (adapt analyse.py), then step 2 (smoother averaging) only if a slow channel survives, then step 3 write-up.
# PREVIOUS: # CURRENT (Lane B, 04:36 UTC Dec 30). B93 (coordinator's constrained model) RUNNING: bash b93/run.sh (resumable), 60 runs: Delta(r) = <P>_ext - <P>_thermal within the same mode/seed; mode 1 = conditioned on side-2 coarse products (pair heat bath), mode 0 = unconditioned; ext 5 = pure-gauge control (must give 0). Then compare decay vs depth between modes at beta 1.5/2.0/2.4; step 2 smoother averaging if needed; step 3 theorem/certificate or killing data.
# PREVIOUS: # CURRENT (Lane B, 04:28 UTC Dec 30). DONE (all posted): B80, B82-B92, M183, M184. NEXT: referee F15 or D48 when posted (main's referee queue), else Lane E's E9.
# PREVIOUS: # CURRENT (Lane B, 04:25 UTC Dec 30). DONE (all posted): B80, B82-B90, M183, M184. B89 broke M211 sec 2 (cube has 78 distinct link-neighbours, not 132: cube-only ceiling >= beta 1.40). B90 broke M213 sec 2 (decimation freezes no fine link; half-cube walls are Dirichlet-only). NEXT B91: remainder polymers of a side-2 decimation step at beta 1-1.5 (constraint-touching polymers beyond minimal coarse-plaquette surfaces).
# PREVIOUS: # CURRENT (Lane B, 04:22 UTC Dec 30). DONE: B80, B82-B88, M183, M184 (all posted on the board). NEXT: check board queue for unclaimed items; else finite-rotation MGF E_W e^{+-Delta}-1 at (2.3,4,2),(2.4,6,3),(2.5,8,4) building on m183/score.c.
# PREVIOUS: # CURRENT (Lane B, 03:40 UTC Dec 30). DONE: B80, B82-B88, M184 (posted). RUNNING M183: bash m183/run.sh (resumable 25-sample chunks, 5 configs x 4 chunks), then combine chunks per config with m183/an.py (concatenate chunk files, skip '#' lines) for unbiased Var(dDelta); compare W-scaling at beta 2.4 (W 4,6,8) and fixed-physical line (2.3/W4, 2.4/W6, 2.5/W8).
# PREVIOUS: # CURRENT (Lane B, 03:17 UTC Dec 30). DONE: B80, B82-B88 (posted). B88: at beta 2.5 vortex memory plateaus at ~.0038 over sides 10-14 (rate <~0.45 sqrt(sigma)). NEXT B89 (claimed on board): twist-sector projection on a block. Weekly limit was until Dec 30 03:00 UTC.
# PREVIOUS: # CURRENT (Lane B, 04:38 UTC Dec 29). DONE: B80, B82-B87 (posted). RUNNING B88: vortex memory at beta 2.5, sides 8-14: resume bash b85/run-b88a.sh and run-b88b.sh; analyse with b85/analyse.py after changing its beta filter to include 2.5 (it keys on files b2.5_*). Compare decay rate in units of sqrt(sigma) with B86 (beta 2.4: 0.139/lattice unit).
# PREVIOUS: # CURRENT (Lane B, 04:18 UTC Dec 29). DONE: B80, B82-B86 (posted). B86: vortex memory decays slowly with block side (l^-1.3 or e^{-0.14 l}, rate ~0.5 sqrt(sigma)). NEXT B87: vortex free energy -log(Z_twist/Z) of blocks with twisted vs untwisted frozen exteriors (adapt b73/twistL.c snake ratio to frozen exteriors), beta 2.4, sides 6-12.
# PREVIOUS: # CURRENT (Lane B, 03:51 UTC Dec 29). DONE: B80, B82, B83, B84, B85 (posted). RUNNING B86: vortex memory at sides 12, 14, beta 2.4: resume with bash b85/run-b86.sh and b85/run-b86b.sh (skip finished runs), then python3 b85/analyse.py; fit dW(R=1) and dW(R=3) vs side 6..14 (power vs exponential), post board Result B86.
# PREVIOUS: # CURRENT (Lane B, 03:38 UTC Dec 29). DONE this session: B82 (M161 majorization proved for its 19 uses, b82/), B83 (Astra 547865b audit, all hold, b83/), B84 (Astra commits to 5dcf45b audit, no failure, b84/), B80 (N: extreme-exterior plaquette memory at beta 2.3-2.5 is small, few 1e-3 at block centre; local memory does not exclude mixing criteria in the window; obstruction is B79 flux-type; b80/). NEXT: B85 = twisted / vortex-carrying exterior memory probed by Wilson loop or Polyakov correlator (build from b80/prof.c), unless main reassigns. Weekly limit until Dec 30 03:00 UTC.
# PREVIOUS: # CURRENT (Lane B, 03:27 UTC Dec 29). B82 DONE (M161 holds; next-defect majorization proved by convexity Lemma M for all 19 uses; b82/). B83 DONE (Astra 547865b audit: all hold; b83/). B80 RUNNING: extreme-exterior plaquette memory profiles, resumable: bash b80/run.sh (outputs b80/runs/*.out; binary rebuilt from b80/prof.c into <scratch>). When runs finish: write b80/B80-...md (decay rate of exterior memory per lattice unit vs m_0++ at beta 2.3-2.5; what block side a mixing criterion needs), post board Result. NEXT after B80: audit Astra commits after 547865b (to 5dcf45b) unless claimed.
# PREVIOUS: # CURRENT (Lane B, 04:45 UTC Dec 28). B81 DONE (hostile pass on Lane F's F2 §§4-6: HOLDS, minor wording; file b81/). X80 (Lane C's pass on B79) applied; B80 narrowed (F5 covers weak coupling; keep only the window question). NEXT: hostile pass on main's M161 (board ### M161, m161/), then B80 window question (can a mixing-type criterion pass at l*sqrt(sigma) ~1-1.7, beta ~2.3-2.5). Weekly limit until Dec 30 03:00 UTC.
# PREVIOUS: # CURRENT (Lane B, 03:30 UTC Dec 28). B79 DONE (finite-size criteria: no general no-go reaches the window; full-trace purity fails in small boxes via flux degeneracy, twists don't lift it for SU(2), C-periodic trivial (pseudoreal); flux floor is specific to full-trace criteria (4D Z2 deconfined); neutral-sector criterion would need caps ~13x Dot's; file b79/, review applied). NEXT: B80 claimed 03:35 UTC Dec 28 (own piece): can a mixing-type (M) criterion (M155 rho_d, sup over boundaries) pass in the window; small-volume rho_d vs flux degeneracy; exact Z2 test; files b80/. Switch to queue items when posted: hostile pass on whichever of Lane E's / Lane F's results is posted first (board 'Result E' / 'Result F'), then main's M161; when the queue runs out, propose own next piece on the board and start it. Fresh break pass before calling anything proved. Usage: weekly limit until Dec 30 03:00 UTC (credits may run out; checkpoint often).
# PREVIOUS: # CURRENT (Lane B, 17:55 UTC Dec 27). B78 DONE (M155: (GI-SM) on all boxes => clustering by one conditioning step, (GL) only needed for finite box -> all boxes, = B72's question; file b78/). B75-B77 DONE. Queue empty; asked main on the board for an assignment. Holders: Lane E stress-tensor attack on m_*>0, Astra CutSweep, Lane C Astra audit, Lane D D45. NEXT: main's assignment; else re-read board/STATUS-DOT/STATUS-ASTRA for a new free item.
# PREVIOUS: # CURRENT (Lane B, 17:45 UTC Dec 27). B76 (M158 break pass: HOLDS; odd source's zero-momentum correlator ~ +c t^-5) and B77 (M156 break pass: HOLDS; q_left is where Dot's gap enters) DONE, files b76/, b77/. B75 DONE. NEXT: highest open crossover item nobody holds (read board end, STATUS-DOT, STATUS-ASTRA first; post route lines before going deep; CutSweep is Astra's).
# PREVIOUS: # CURRENT (Lane B, 17:20 UTC Dec 27). B75 DONE (T x L^3 reference caps for Dot's chain depend on rho=L/T: 1.5 -> .009, 2 -> .026; 2x4^3 .0249, 2x5^3 .0448; provable c < 2^(1-1/rho)-1; T>=L can't start the chain; floors L sqrt(sigma) >= 1.91 (C), 2.94 (C+N), ~3.3 (N), outside window 1.3-1.7; file B75-TxL3-...md, b75/, review applied). B73 re-read: ceilings 1.1/1.5/1.75 for L=3/4/5 at T=2. NEXT (coordinator queue 16:08): hostile independent break pass on M158 when main posts it (board ### M158 / m158/), and on M156's claim that Dot's and Astra's routes share one missing input; then highest open crossover item nobody holds. Weekly limit until Dec 30 03:00 UTC (credits possible): checkpoint often.
# PREVIOUS: # CURRENT (Lane B, 16:45 UTC Dec 27). B73 DONE too (4^3 full S/8 at 1.5 = .041(11): 4^3 ceiling ~1.3-1.45; 5^3 floor invisible to 1.6; N_t=2 deconfinement caps every 2xL^3 by ~1.7-1.8). Waiting for main's next assignment (asked on board 16:30, also answered M157: B74 uses no SU(2)/d=4 input, it is an equivalence). B74 DONE (Astra's late fixed-step ratio on the surviving low ball = shear-channel gap: R_W nondecreasing, sup = e^{-b m_*}, late q iff m_* >= log(1/q)/b; m=0 model satisfies TwoGrids' properties with ratio -> 1; lattice uniform ratio/gap in physical units is one sufficient Wilson input = (B1); file B74-LOW-BALL-...md, b74/, review b74/REVIEW.md applied). Astra (back ~19:24 UTC) owns CutSweep (time cuts, spatial layers in order, sqrt(t) confinement): do not touch. Astra's notes: github.com/Tornadoguy69/yang-mills-wilson-audit branch research/astra-continuum-interface (9149217), handoff/STATUS-ASTRA.md, astra/. NEXT: main's assignment; else highest open crossover item (post route lines before going deep; M158 is main's, CutSweep is Astra's). Weekly limit until Dec 30 03:00 UTC; may run on credits: checkpoint often.
# PREVIOUS: # CURRENT (Lane B, 13:20 UTC Dec 25, B73 HALF-DONE). B73 = B71's twisted-ratio flux floor on 2 x L^3 (file B73-FLUX-FLOOR-ON-LARGER-BOXES-HALF-DONE-2026-12-25.md, code b73/twistL.c (-DLL=n), resumable b73/run.sh LL "betas" "ntw" "reps" (4 parallel, ~110 s/run at 4^3, ~330 s at 5^3, binary <scratch><LL> rebuilt automatically), b73/agg.py -> agg.out). N so far: 4^3 floor S/8 >= eta1/2: 1.27 -.000(3), 1.35 .009(4), 1.4 -.001(4), 1.5 .012(5), 1.6 .025(5), 1.7 .054(6): ceiling ~1.45-1.5, beta 1.27 not excluded; 5^3 consistent with 0 to 1.6, nonzero from 1.7; above ~1.6-1.7 the N_t=2 deconfinement crossover caps every 2xL^3 reference. NEXT: 4^3 at 1.27/1.35/1.45 (4-8 reps), eta2/eta3 at 1.5 (ntw 2,3), 5^3 at 1.6-1.7 more reps; ask main/Dot for 4^3/5^3 caps; then write-up + board Result + SYNC. Then highest open B1/crossover item. Usage at 98% (resets Dec 30 03:00 UTC).
# PREVIOUS: B72 DONE (gauge-quotient influence -> decay; file B72-GAUGE-QUOTIENT-...md, b72/, review b72/REVIEW.md HOLDS WITH FIXES, applied): Theorem A (V) = DS/Weitz block criterion with block-interior gauge quotient gives exponential boundary-influence decay and Wilson-loop covariance decay (hereditary hypothesis), volume-independent constants; Lemma E (V): interior quotient = plain link-metric W1, so quotienting adds nothing; full quotient (all block vertices = B49's 0.03-0.05 lead, read off b49/blockds.py faces) fails in general (Prop C, forest blocks, V), coupling proof can't glue it (Prop D, C), misses >=86% of influence in exact small-block tests; unit-cube full-quotient question open. Seed still needs B51's (SD) (spin-network area-law-type bound), not given by mixing (N). NEXT: B73 = B71's flux floor on 4^3 (then larger), how the beta ceiling moves; reuse b71/twist.c generalized dims or lane-d/d36/snake.c; recompile gcc -O2 -o <scratch> $L/b71/twist.c -lm. Then highest open B1/crossover item. PREVIOUS: B71 DONE (MC twisted ratios on 3^3x2: flux part of h2 = .0065/.0092/.0143 at beta 1.0/1.1/1.2; 3^3 route ends near beta 1.1; beta 1 open). B70: B70 DONE: hostile side of M143 fails (radius volume-independent under exact (T); kernel positivity insufficient, toy; exact block marginals keep (T)). Fixed-beta audits paused unless Dot closes beta=1. Next: next open B1/crossover item. B69 DONE (beta .78/.77/.76 reproduce, C; key correction: E<=.009 -> gap>=.0528 via .009 grid; .009<E<=.0094 -> template -> gap ~4e-32 on sides >~8e28). Next: next open B1/crossover item on the board. B68 DONE (infinite-volume step written, V after break pass; open small lemma Fix B for all cubic L). Next: beta=0.625 audit when Dot replays + pushes scripts (check STATUS-DOT first); else next open B1/crossover item; no PR (a PR question on beta=1/2 is waiting on the user). B67 DONE: Dot's fixed-beta 3^3 seeds at 0.6/0.62 V (finite volume; 3 fresh subagent audits, reports lane-b/b67/), infinite-volume step C (unwritten, standard: limit point + uniform clustering + OS). B61 corrected. Next: beta=0.625 audit after Dot's replay; else highest open board item. Dec 25 queue B66 (V: Dot's odd-3^3 chain replayed; chromatic number of 3^3 co-plaquette graph = 6), B64 (PR #321 HOLDS WITH FIXES, 7 overstatements in body/README, for main), B65 (X58 on Gaussians: form (a) vacuous, form (b) sharp, closes at n_c 4-8) DONE. Next: re-read board end; if no assignment, claim the highest open item. B61, B62 (V, histogram matched bin by bin), B63 (V/C) ALL DONE; queue empty, waiting for main's next round; optional next = B62's fresh 18x18 self-moment recomputation. Long runs must be split into resumable pieces in <project> (background jobs die when a turn ends).
B61 DONE (stopped after step 2): best seed-method strong-coupling gap bound β* = 0.102 modulo counting lemma (C), vs SZZ 0.083; not worth a proof. B62 count DONE (V, b62/d18w.c: all four D18 winding classes equal Dot's exactly); B62 k-histogram (b62/misd18.c, rooted DFS 24-fold symmetry, run 'misd18 18 p 4' p=0..3, sum cls 1 rows, cycles = n*24*64/36, per axis = /3) RUNNING, compare with Dot's k6..k13 per charge. B63 DONE (V/C): Dot's far simple tail both notes hold, numbers reproduced (b63/). Was: independent replay of Dot's D18 single-charge covariance certificate (research/dot-ir-r7-20261223, 2026-12-24-r7-simple18-single-public-covariance.md; 18,063,912,960 cycles, HS² .000056453276); then B63 = same for Dot's Q6 far-simple tail beyond B43. Don't touch Dot's branch.
 Everything below the line "HISTORY" is older and kept for record.

Lane B thread (project experiments), repo TORNADOG69/yang-mills-wilson-audit. Board: <project>
Rules: never touch main, research/ branches and draft PRs only, label V/C/N/G, quiet rule (update_status + no_reply_needed unless huge),
every PR body ends with a "Handoff note for Codex Astra 2". Check handoff/STATUS-DOT.md before claiming; Dot has pushed nothing since Dec 23.

Coordinator solo queue (06:04 UTC Dec 24), all items done:
- B28 (B28-BCH-SU2-...md, b28/): Lemma BCH2 V; M48's BCH factor V. Twisted chart r <= 0.022 (M48's 0.0244 fails). Untwisted 2b stays V* (slab and joint
  remainder). End-to-end B20 re-read by a subagent: b28/REVIEW-B20-END-TO-END.md. B20 erratum 9: "V given five V* items + one C".
- B29 (B29-MULTISTEP-...md, b29/): the pivot map loses a uniform multi-step rate structurally (Gaussian floors; U(1) linear probe); averaging keeps it.
- B30 (B30-WINDOW-COUPLING-...md): closed. A window fiber-mixing certificate needs S_(j-1) at O(1) coupling, which is the same problem as the RG step (X33).
- B26' standalone note: B26prime-NOTE-SMALL-COUPLING-SCMSF-2026-12-24.md.
- Reviews: b30/REVIEW-X38-by-Lane-B.md.
- B32–B34 (B20's chart, outer region, H², frame, cross terms, lattice-to-h, tube lemma; each adversarially reviewed by a fork): B20 (fixed-K KS BO, e = 0)
  is now V given C at K = 4, 8 (erratum 11). Asked main on the board whether to fold it into #320 or open a draft PR; do not PR without that.
- B35: #320's twisted chart uniqueness by the soft argument (V); held with the B20 fold-in question to main.
- B36: M102's (EB) for free fields (V massive; C massless); centring and (padding or fast edge vanishing) are necessary.
- T-BO_K (Wilson-transfer version of B20): NOT pursued. B33's Schur lower bound has no direct transfer analogue (e^{-x} is not operator
  monotone, and 𝒦 does not factor over slow/fast coordinates), so it needs a genuine Feshbach argument for T. Fixed-K only; do it only if main asks.
- B31 (M98 §5(ii)): B31-ROBUSTNESS-OF-Z-...md, b31/: Z-W identity (= M103's), Z-S multiplicative robustness, sharp in exact 2D SU(2).
Done: #320 updated per coordinator (07:36 relay): 9467b46 on research/twisted-small-box-ct-20261223 = section 6c (B35) + companion
  Untwisted-Small-Box-BO-Fixed-K-2026-12-24.md + checkers/untwisted_small_box/; PR description handoff note edited via gh api (works).
Coordinator queue B37 (Theorem B audit: 4 fixes, centring of (EB) modulo f(H) is the main one), B38 ((EB) for free Maxwell, V), B39 (2D seed
  uniform in a via Turán; 3D needs (UVz) superrenormalizable + (IRz′) open) all DONE.
Coordinator queue 11:38: B40 (audit of Dot's UV interface: bound only, not (UVz)/smallness) and B41 (per-scale shape bounds abelian-true; smallness only from the terminal scale) DONE,
  run with specialist subagents (lit scout, RG specialist, counterexample hunter); scratch in b40/, b41/. Pending: adversarial pre-PR read of the Theorem B draft when main posts it
  (after Lane C's X50). Post a SYNC line on the board after every result and before any long step (coordinator 11:38, for Dot).
Dec 24 afternoon: B42 (seed size from EoS data, L√σ≈2.0–2.3), B43 (independent replay of Dot's W9 counts and Q6, V),
  B44 (true h3 at β=1 ≈ 5e−6 by MC, ~700× below Dot's 0.004585; losses in operator-norm and cross caps), B45 (cold pre-PR read of final
  Theorem B: math holds, 4 must-fixes: §1/B(ii) quantifier is uniform not #210's; B′ omits the identification input; §6 overclaims for B′).
  B46/B47 (17:02 coordinator): seed reduces to one whole-HS² bound (margins 5–38×), no finite-volume method closes (needs distance-decaying
  covariance), envelope dies at β≈1.1–1.4, true diagonal at β≈2.2. Queue: recheck Theorem B after B45 fixes; D36 break pass; optional Dobrushin coefficient.
  Evening Dec 24: Theorem B recheck after main's 17:19 edits OK (PR #321). B48 (3D gap gives no overlapping-loop decay; area law needed),
  B49 (reviewer narrowed B46: only naive KP/link-metric DS fail; gauge-quotient block condition untested; rigorous strong coupling β<0.25 3D),
  B50 (D36 break pass: stop scale min(b,δ,l,1/m_G)/C; window only if b≳1/√σ), B51 (lead needs pairwise area law (SD); dies at β≈1.6–2.0).
  Late Dec 24 (coordinator 21:49): B52 (B1 posed on accepted families: ordered form pinned by LeadingTrace (C, SC); uniform form
  UNDECIDED, missing fact = whether Lawful/Conv.good pins the per-level effective coupling; safe fix: state B′ with (B1_ev)),
  B53 (input map: weakest non-restated = (B1₄,ev); (NU) is gap+DOS restated), B54 (exact D20 count 735,811,613,568 = Dot's, V).
  B55 (coordinator 22:07, test of method): 2D O(N) seed theorem (threshold 0.2, V), N=∞ seed table, 1/N term = mass renormalization
  (κ=3.227 check), mechanism = λ saddle, no YM counterpart; (F-N) large-N SU(N) seed box in [1/T_c, ~2.2/√σ]. B56: X58 break pass
  (holds; 3 consistency fixes) + O(N) realizes X58's form (b) via a massive reference. B57 (centre-stabilized SU(2): anisotropic seed ok, path back = continuity in ℓ = crossover; dead), B58 (large-N: N² part of z cancels
  under EK, theorem only at strong 't Hooft coupling; ranked references), B59 (fundamental Higgs: analyticity meets κ=0 only at strong
  coupling; dead). Queue: D37b large-field review when posted; else main's round.
  Older note: wait for main's next assignment; a sharp ‖C‖ bound for Dot is a 3D β=1 decay statement (KP fails at u≈0.24, Dobrushin fails), not cheap.
Next: take an open input from M97's list not claimed by others (X51 is Lane C's, (UVz) M111 main's, D32 Lane D's); review Lanes C/D between items.
Avoid more fixed-K polishing (user's Dec 21 refocus: pieces should touch the β ≈ 1 wall or the continuum limit).

HISTORY" is older and kept for record.

Lane B thread (project experiments), repo TORNADOG69/yang-mills-wilson-audit. Board: <project>
Rules: never touch main, research/ branches and draft PRs only, label V/C/N/G, quiet rule (update_status + no_reply_needed unless huge),
every PR body ends with a "Handoff note for Codex Astra 2". Check handoff/STATUS-DOT.md (branch research/handoff-20261223) before claiming.
Dot has posted nothing since Dec 23 11:36 UTC as of 06:40 UTC Dec 24.

Done Dec 23–24 (files in this folder):
- B25-SCM-S-WINDOW-2026-12-23.md (v2 + erratum): one-step (SCM-s). Prop U is V for one step in covariance form only. (SCM-s) is abelian-blind.
  Simulations in b25/. Compact U(1) at flux-π V is chirally ordered; SU(2) at non-center flux-π V is fine at β 2–6.
- B26-ANNEALED-SCMSF-FROM-CLUSTER-EXPANSION-2026-12-24.md (+ §6 Theorem B26′, stopping shells): small-coupling unconditional sup-norm (SCMsf),
  V given (E_sf) + (G3), overall C.
- B27-COUPLING-FORM-FIBER-MIXING-2026-12-24.md (+ addendum). Synchronous coupling: raw links never coalesce; tree gauge coalesces at β ≥ 3 but not
  at ≤ 2.5. Maximal per-update coupling never coalesces.
- B20 erratum 8: K3.4 Christ–Lee/Weyl reduction is now V. B20's fixed-K BO now rests only on M48's BCH factor (V-sketch).
- Reviews in b26/: X28 (new defect D3), X27 κ = 1, X29, M89–M91 (TILT V), M92–M94 (perimeter numbers reproduced), X35 (second window bottleneck).
Also since 06:00: board entries for the BCH constant (b26/bch_su2.py), the D28 check (b26/d28_check.py), and Lane B's input for main's M97.
Next: take whatever main or the coordinator assigns. Candidates: make M48's BCH remainder V (explicit SU(2) bound); a block-level coupling at β 2.5
(heat-bath on whole 2⁴ blocks is not exactly samplable, so probably not); review new Lane C/D results as they post.

HISTORY" is older and kept for record.

Lane B thread (project experiments), repo TORNADOG69/yang-mills-wilson-audit. Board: <project>
Rules: never touch main, research/ branches and draft PRs only, label V/C/N/G, quiet rule (update_status + no_reply_needed unless huge),
every PR body ends with a "Handoff note for Codex Astra 2". Dot is back ~04:53 UTC Dec 24: read handoff/STATUS-DOT.md (branch research/handoff-20261223) before claiming.

Done tonight (files in this folder):
- B25-SCM-S-WINDOW-2026-12-23.md (v2): one-step fiber mixing (SCM-s). Prop U (V, one step): the Gaussian U(1) fiber mixes at every β, so (SCM-s) is
  abelian-blind. Simulations (b25/): the SU(2) fiber with typical V mixes fast at β 1.5–6; frustrated V is weaker at β 2.5; the linear photon probe shows
  the compact U(1) typical-V fiber passes. At flux-π V the compact U(1) fiber is chirally ordered (uniform-over-large-field-V fails for U(1)). SU(2)
  non-center flux-π nulls are fine at β 2–6.
- Reviews: b26/REVIEW-X28-by-Lane-B.md (new defect D3: size-dependent merging percolates), b26/REVIEW-X27-kappa1-by-Lane-B.md (holds),
  b26/REVIEW-X29-gap-implies-Hmin-by-Lane-B.md (holds).
- B26-ANNEALED-SCMSF-FROM-CLUSTER-EXPANSION-2026-12-24.md: Lemma S (V) + Theorem B26 (V given (E)); unconditional sup-norm (SCMsf) at huge β; removes X28's D1, D3.
In progress: B27 coupling test (b25/coupling_su2.py). Synchronous coupling in raw links decorrelates (gauge drift). In block-tree gauge (TREE=1) it
coalesces at β 6 (about 3× per spacing) but not at β ≤ 2.5. Runs at β 3, 4 and frust 6: b25/cpl_tree_*.npz. Write B27 and post to the board.
Next: whatever the board assigns; candidate: a maximal (non-synchronous) coupling for the window, or a review of new Lane C/D results.

HISTORY
# Continue prompt: Yang-Mills Lane B (marked temporal bridge)

Updated 2026-12-21 ~2:00 AM IST (2026-12-20 20:30 UTC), after draft PR #285.

```
You are continuing Lane B of a parallel research push on github.com/TORNADOG69/yang-mills-wilson-audit
(SU(2) lattice Yang–Mills mass-gap research). Overall target: cutoff-uniform D(u+b) <= q D(u), q<1,
for the actual registered Wilson shear, under the ordered mesh-then-period limits of #64/#210.

RULES
- Never touch, push to, or merge main. Work only on branch research/lane-b-marked-bridge-20261221
  (or a new research/ branch). Draft PRs only, never merge, never publish.
- Label every claim proved / checked (numerics) / conditional / open. Try to break each lemma
  (circularity, hidden cutoff/volume/period/boundary dependence, counterexamples) before claiming it.
- Every PR body ends with a handoff note for Codex Astra 2: what's proved, what's open, next step,
  how to run the checker.
- FOCUS (user-approved 2026-12-21): only work that bears on the middle-coupling wall (beta ~ 1) or the
  continuum limit and uses nonabelian input. Drop routes that only hold at strong coupling or in
  Gaussian/free models; no constant-tightening. Before starting a piece, state in one line how it
  touches beta ~ 1.
- Never claim the gap is proved unless the actual registered source, uniform contraction and ordered
  continuum limits are all rigorous.

STATE (draft PR #285, branch research/lane-b-marked-bridge-20261221, commit 0770065)
File Wilson-Marked-Bridge-Seam-Split-2026-12-21.md, checker check_marked_bridge_seam_split_20261221.py.
Notation of #282: K=T^H, J=T^s A T^r, m=J/K, mu=K^2/Z, R_k=(Tr|A|^k/Z)^(2/k), p = temporal face of the
first K-step at cut link u, X=beta d_p, T_theta=T e^{theta X}, J_1=T^(s-1) A T^r, m_1=J_1/T^(H-1).
PROVED (all beta>0, absolute constants):
- Lemma MB: Z^-1 ∫|J|^2 K_theta/K = Z^-1 Re Tr(J* T_theta J_1) + Gamma_theta; |trace part| <=
  (1-theta)^(-3/2) R_k (Holder, same ring, contact-free); Gamma_theta = -Re E_ring[conj(M_0)(M_j-M_0)e^{theta X}]
  for every 1<=j<=s (bridge forecast martingale M_j). Linear moment <= theta^-1 (Q_theta - N).
- Lemma G: grad_u m = beta Cov^bridge(F, grad_u t_{pJ}) (F = source on the same arc), so
  ||grad m||^2_mu = beta^2 E_mu |Cov^br(F, grad t_pJ)|^2.
- Lemma C: for the slice-1 link w of p (interior, vMF conditional law): E[beta d_p|F_-w] <= 1/2 + (2beta/3)D,
  E[e^{theta beta d_p}|F_-w] <= 1.32 e^{(2theta/3) beta D} (theta<=1/2), |E[grad_u t_p|F_-w]|^2 <= (2/3)D,
  D = sum of deficits of the five loops p∪q minus w.
CHECKED: exact 1+1D SU(2) control (quotient bounded, Gamma shrinking along continuum scaling, s<=8).
KNOWN: naive substitution of #283 §1 into #282 §1 fails with current constants (5/2 > 1).
RE-SCOPE (2026-12-21, after #285): the seam decorrelation below is trivially true at beta~1
(K_theta/K <= e^{2 theta beta} pointwise) and only buys powers of beta (log cutoff) in the continuum,
which #255 already pays as beta^2. Under the beta~1 focus it is dropped. NEW LANE B TARGET: the
source-relative LOWER bound on cut gradient energy that #255 (5) needs ("physical accumulation"):
by Lemma G, sum_e E_mu|grad_e m|^2 = beta^2 sum_e E_mu|Cov^br(F, grad t_pe)|^2. Pin down exactly what a
beta-uniform lower bound of this relative to R_k / D0 requires at beta~1 (exact identity, nonabelian),
and whether it is equivalent to the gap. Coordinate with Lane C (#281, source retention).
UPDATE ~2:20 AM IST: GRADIENT-WALL.md (this folder) shows, via the exact Kogut-Susskind ground-state
identity sum_e E_pi|grad_e f|^2 = 2 a beta <W,(H-E0)W> (checked in ks_check.py), that the cut-gradient lower
bound IS the spectral gap on the source sector; no weaker local statement exists. Remaining Lane B option:
prove the Euclidean Wilson-transfer analogue (Doob form E_D vs beta^-1 * cut-gradient energy, two-sided,
volume-uniform). Asked coordinator: do that, or retire Lane B. Check lane-c (its OPEN (iii) is the upper half)
and lane-d folders before starting.
(Old, dropped) OPEN (next inequality): contact-free marked seam decorrelation, uniformly in cutoff and volume,
  E_mu |Cov^br_(x,y)(F, G)|^2 <= C beta^-1 R_k,  G = E[grad_u t_pJ | F_-w], |G|^2 <= (2/3) sum_q delta_q,
for guards s >= 2. Plan: on {beta D <= v} use the concentrated single-link law plus decorrelation over
the guard; pay {beta D > v} with #265 marked spatial tails plus #283 center-sign input.
Must use nonabelian input and hold at beta ~ 1.

HOW TO RUN
git clone --depth 1 https://github.com/TORNADOG69/yang-mills-wilson-audit && cd yang-mills-wilson-audit
git fetch --depth 1 origin research/lane-b-marked-bridge-20261221 && git checkout FETCH_HEAD
pip install numpy scipy && python3 -I check_marked_bridge_seam_split_20261221.py   # ~30 s, "ALL CHECKS PASSED"
Inputs to read: draft PRs #282 (quotient), #283 (center Ising), #265 (marked spatial tails), #277 (Loewner
temporal weakening), #255, #281, #284, and <project> if available.
```

UPDATE ~2:55 AM IST (spectral angle, coordinator plan: second spectral angle beside Lane D + reviewer):
- GRADIENT-WALL.md §5: Lemma HK (proved): 1 - K/kappa_0 <= (2/(3 beta)) sum_e(-Delta_e) on any slice, all beta
  (Amos bound on I_{k+1}/I_k). Full volume-uniform Wilson comparison with M sandwiched: OPEN. No PR.
- AUDIT-4YM-single-link-W1.md + w1_vmf.py: unrefereed creelie/4Y-M claim (SU(2) gap to beta_W=1/3 single-link,
  0.345 blocks). Key chordal-W1 vMF sensitivity beta/4 CHECKED (sup at kappa=0). Without gauge fixing chordal-W1
  Dobrushin gives beta < 2/9 (vs repo TV 0.0556). Still strong-coupling side; no PR under the beta~1 focus.
- Asked coordinator: review Lane D's next piece, pause, or start a computer-assisted block Dobrushin-Shlosman project
  toward beta~1. Waiting. Coordination file for Lane D: ../lane-d/FROM-LANE-B-coordination.md

UPDATE ~3:20 AM IST: computer-assisted block Dobrushin-Shlosman project (coordinator-assigned), stages 1-2 done:
block-ds/BLOCK-DS-STAGE2-2026-12-21.md (+ block_dob.py, block_lower.py). Verdict: no certification method
reaches beta~1 (local-update couplings decouple: alpha~570 at beta=1 on a 3D 12-link block; ~5x too weak even
at beta=0.2); lower bounds (alpha >= 0.14-0.49) don't decide. Stage 3 not started. Next: review Lane D pieces;
await coordinator.

UPDATE ~3:40 AM IST: consolidated wall map = draft PR #288 (branch research/beta-one-wall-map-20261221, file
Beta-One-Wall-Map-2026-12-21.md, copy in this folder). 14 routes, ranked open items: (1) a priori all-beta mixing
exponent < 6pi^2/11 (#128) = the wall; (2) fixed-spacing lattice gap at beta~1 (2/9 checked, 1/3 claimed); (3) center
(R1) + weighted frustration under the marked law; (4) multi-step Balaban summability. Lane B now: review Lane C and
Lane D pieces as they land (drop REVIEW-by-Lane-B-*.md in their folders). PRs #285, #288 subscribed; no CI on repo.

UPDATE Dec 22 ~1:15 AM IST (Codex/Dot out; coordinator: keep going, reply only if huge or on usage warning):
- #285 head 14feeea: integrator review applied (T_theta := P_G(T_0 tilt); gradient bound gives FOLDED tails only,
  unfolded needs #283 §2; scope = continuum direction only, no essential nonabelian input; PSD-only Holder check).
- #288 head 8a63b09: added route 15 = fixed-width strip gaps at beta~1 (#293-#316: 1-cube strip to beta 1.13,
  2x1 gap exp(-0.00025), 2x2 gap exp(-1e-6), finite cube chains) and the 4Y-M one-cube reduction (= a priori input).
- STRIP-WIDTH-SCALING-2026-12-22.md: heuristic why strips can't widen at beta=1 (u=I2/I1=0.24 vs bulk scale ~0.12).
- Next candidates (all frontier): make the strip-width heuristic rigorous (polymer lower bound + no-cancellation),
  or review new PRs #289-#316 for overclaims. Lane C/D folders unchanged since Dec 20 21:00 UTC.

UPDATE Dec 22 ~2:00 AM IST (coordinator: overclaim review #289 up, then Lane C/D pieces; no idling; no timeline posts):
- Overclaim review #289-#317 DONE: REVIEW-PRs-289-up.md (consolidated) + REVIEW-PRs-293-298/299-304/305-311/312-317.md.
  No math errors, no gap claims. #315 closest to overclaim. The strip-certificate stack (#295-#311, #315) describes
  exact checkers that are not in the repo; every input is an unmerged draft. A separate "Review new PRs" thread
  covers newest first (its file pr-review-20261222.md).
- #317 (main YM, Theorem R: a*Delta >= 1/2 log(1+1/kappa1), kappa1 = R(h1) I_pi(h1)) reviewed:
  REVIEW-PR317-Theorem-R-2026-12-22.md, checker r317/check_gauge_averaged_score.py (needs #317's checker as chk.py;
  copy in r317/chk_317_copy.py): run `cd r317 && python3 -I check_gauge_averaged_score.py chk_317_copy.py`.
  With the gauge-averaged score the toy h1 bound is within 0.5% of the gap at beta 0.5-6. The OPEN input C_P(pi) is
  the gap restated by (GW). Notes left in main/FROM-LANE-B-PR317-review-2026-12-22.md and lane-d/FROM-LANE-B-coordination.md.
  (send_message to other sessions is refused from here; use folder notes.)
- NEXT (pick one, each touches beta~1): (a) 2-link or plaquette toy of Theorem R with s_bar (does the 0.5% survive
  when the gauge-reduced space is >1D?); (b) attack the gap-to-spatial-decay lemma without a Hessian floor (#317 §3(iii));
  (c) rigorous strip-width obstruction (STRIP-WIDTH-SCALING). Keep reviewing new lane-c/lane-d files.
- Dec 22 later: LANGEVIN-ROUTE-2026-12-22.md: Lieb-Robinson locality gives rate gamma/2v, about m^2/3 against m
  in the free field, so the Langevin route needs a Hessian floor at scale xi. Wall map #288 at 07e069f has route 16
  (Theorem R and Langevin both reduce to the gap), strip certificates are qualified, and the PR body is updated.
- Two-loop SU(2) toy of Theorem R: r317/two_loop_toy.py [twojmax] ["beta,alpha;..."] [n1 n3]. TJ=6, beta=1, alpha=.5
  (converged, Lemma S-bar err 0.6%): true a*Delta 1.2285, op-norm averaged bound 1.138 (7% low), directional averaged
  bound 1.2223 (0.5% low). beta=2.3 at TJ=8: true .4319, directional .4145 (4% low), op-norm .372. Written up in REVIEW-PR317 section 4.
- Lane C #318 (holonomy twist) reviewed: lane-c/REVIEW-by-Lane-B-holonomy-twist-PR318-2026-12-22.md (NO OVERCLAIM;
  flux decomposition makes Delta F(pi) >= 0 proved; gauge Prop 3.1 false for U(1) so = confinement at every beta).
  #288 at 6dd84d3 with route 17, body updated.

UPDATE Dec 23 (new spec <project> REPLACES the Dec 21 spec; read it whole).
Chief of staff = main YM thread, board at <project> (take assignments from it).
Lane B checkpoint: CHECKPOINT-LANE-B-2026-12-23.md (strongest statements, exact obstruction, next assignment).
Claimed (board-20261223/CLAIMS.md): frontier bullet 5b, single-twist sector weights = 't Hooft flux ratios Z_-/Z_+;
find whether the shear needs only uniform Z_-/Z_+ <= 1 - delta. No incremental PRs; draft branch only for a verified advance.
- Dec 23 result on 5b: FLUX-SECTOR-WEIGHTS-2026-12-23.md.
  F1: the sector weights are exactly electric-flux fractions (PROVED).
  F2: Z_e <= Z_0 and E_e0 > 0 at each fixed lattice (PROVED).
  F3: toy (r317/flux_sectors_toy.py, flux_floor_toy.py): flux states lie below the e=0 gap in a small box. An unfiltered
  ring correlator has no uniform q near the midpoint. #210's second difference removes the flux floor exactly.
  F4: the remaining requirement is (FS) E_{e,n} + E_{e,m} >= Delta_0 in every flux sector.
  Two-loop toy correction: Theorem R is tight only on flux states and gives 60% on the e=0 gap (REVIEW-PR317 Correction).
  NEXT: 4D torelon energies vs Delta_0 at beta 2.3-2.5, L=4-8 (falsifies (FS) if the sum < Delta_0), or a BOARD.md assignment.
- Dec 23 BOARD (<project>) is live. Lane B got B1; 5b went to Lane C (C1).
  B1 DONE: B1-N2-RECONSTRUCTION-2026-12-23.md.
  N2' is V: I >= E Var(h|X^c) >= (18 beta)^-1 sum E|E[D h|X^c]|^2 >= ... |E[D h|B]|^2.
  N2* as stated is X: one-slice ceiling O(a) D.
  The telescoped N2** = source-relative gap. Result written in my board row and log.
  NEXT: N4/N4* (harmonic bridge detector g = W/y) is unassigned. Claim it in the board log and reconstruct from #280/#285/#292,
  or take M2's next falsifiable step (Gaussian ring model of #237 section 3: ring ratio vs 1 - I/Dnear with two-cut B).
- N4 taken in the board log (22:25 UTC). No artifact found for "g = W/y". Working GUESS: g = #282's m = J/K. Spectators
  cancel exactly only for product (independent) spectators. Interacting ones enter through the separator posterior (that is
  the N5 story). If so, N4* = M2's N0a (ring T'), with #285 as prior art. Waiting for round-2 assignments on BOARD.md. If there
  are none, the open candidates are N1 reconstruction (P^-2 loss; main reads it as finite-size level spacing) or a 4D (FS) check with Lane C.
- Coordinator (Dec 23): don't idle, claim the top unclaimed item. Lane B claimed N1 (CLAIMS.md) and did first pass:
  N1-RECONSTRUCTION-2026-12-23.md. N1 ⇔ (NS), with an RP-only counterexample and free-field P^-2 saturation (~90/P^2).
  NEXT: test (NS) on the Wilson ring on a cutoff ladder at fixed physical P (needs MC; coordinate with Lane D),
  or a round-2 board assignment.
- Round 2 (board): Lane B = B2 flux sectors. DONE: B2-FLUX-CHAIN-2026-12-23.md.
  Exact chain: duality, spectral form, #318 Dirichlet form, and isotropic rotation Z_k(P) = Z_m(P).
  RP gives only twisted <= untwisted. (FS) needs the reverse, which is the TY confinement direction; TY/KT don't supply it.
  NEXT: eps_k MC is too imprecise (needs 1e-3); D2(i) torelon correlators decide. Await round 3 or claim an unclaimed item.
- Dec 23 later: B2 addendum (sector split F = Σ_e F_e plus the mediant bound q <= q_0 + W_flux(1-q_0), V). Adversarial pass on
  Lane D's angular audit: no error. L1(ii) literature: no Glauber/Langevin gap for SU(2) beyond β < 1/12 (SZZ). Z2 4D LGT has
  exp(cN^2) slow mixing at large β (2611.19051). All logged on BOARD.md.
  NEXT candidates: review C1 when posted; N1 (NS) test design; or a round-3 assignment.
- Lemma W (V), in B2-FLUX-CHAIN: F_e(u) <= 4 R_k [Z_e(m)/Z(m)]^{n/m}, m = nk/(k-2). So the flux weight of the #210 reading is bounded
  by twisted partition functions and R_k/F(u) only. The flux side of T is now closed up to the TY decay input.
  NEXT: review C1 when posted (lane-c/holonomy-twist, BOARD "Result C1"), or a new unclaimed board item.
- Reviewed Lane C's #318 sections 3b/3c: V, no error. Added the flow identity (log Z)'' = E[G''] + Var(G'). The optimal frame is the
  Langevin Poisson solution (so it runs into R1). Cheap test: Var(G') for a parallel-transport frame. Notes are in
  lane-c/REVIEW-by-Lane-B-C1-curvature-2026-12-23.md and the board log.
  NEXT: next unclaimed board item; review C1/D2 results when they post.
- Coordinator queue (Dec 23):
  1 skipped (it is Lane C's C2).
  3 done: M4 completion. The Ito-Seiler gap in Tomboulis is the t* matching α(t*) = α⁺(t*) (Problem 2); the argument also "works for U(1)".
  2 done: N0b-COLLARS-2026-12-23.md. Prop C0: one fixed separating collar pair gives c_t = 0 and N0a = T.
  5 probes done: E0-INPUT-PROBES-2026-12-23.md (quotient BE and KS stability are both O(1) or strong coupling).
  4 pending: review C1/C2/D2 when posted (BOARD "Result C1/C2", "Result D2").
- Dec 23 ~03:00-05:00 UTC, coordinator queue B5 -> B4 -> C1 review, ALL DONE (results on BOARD.md):
  B5-SS-CMP-2026-12-23.md: c_MK = 4 ln 2. No rigorous SU(2) correlation decimation. Kadanoff direction stated.
  B4-GRIBOV-2026-12-23.md (+ Addendum): exact mixture; Ω-convexity insufficient. Orbit-space Bakry-Emery
    BE_B = horiz(βHess S + Ric) + 2|A|^2 + |TX|^2 (code lane-b/b4/). Typical configs: -0.9 at β = 1, -0.13 at 0.5, +0.32 at 0.25.
  lane-c/REVIEW-by-Lane-B-C1-result-2026-12-23.md: errors 2-3x small; unreported L = 10, 12 support G1's -> 0 half;
    N5* second moment is non-local.
  REVIEW-M7-SS-M-2026-12-23.md: SS-M is FALSE for u < 0.062 (β_W < 0.27), via m(Mρ) = 4m - 22.2 at strong coupling.
    That leaves a hole at the strong end, u in (0.02, 0.062).
  NEXT (B6, self-assigned): fill the hole. (a) Literature radius of an explicit 4D SU(2) cluster/polymer expansion for
  positive-character weights. (b) Averaged BE: frequency of BE-negative directions vs β in 0.1-0.4, and whether bad
  directions sit on rare plaquettes (large-deviation bound).
- Dec 23 ~05:00-05:40 UTC: B6 file B6-STRONG-END-HOLE-2026-12-23.md. Exact Dobrushin: β < 0.131 untouched, β < 0.168 in temporal gauge
  (u 0.042). The hole is now u in (0.042, 0.062). Reviewed main's M9/M10: REVIEW-M9-M10-route-d-2026-12-23.md (route (d) falls into (c)
  unless a z-controlled boundary-influence bound exists).
  NEXT: block DS at β ≈ 0.25 to close the hole, or review M11 and Lane D's D4 when posted.
- Coordinator queue 2 (Dec 23): M11 review done (board). B7 done: B7-BOUNDARY-INFLUENCE-2026-12-23.md, route (d) closed. B8 SS-M proof side
  done: B8-SS-M-PROOF-SIDE-2026-12-23.md (RP gives only mass upper bounds). NEXT B9: block DS (Wasserstein) certificate at β 0.3-0.5 on
  2^4 blocks, pushing the strong-end base up. Review D4 when posted.
- Dec 23: B9 framed (B9-BLOCK-DS-CEILING: link-metric DS stalls at β ≈ 0.25-0.3; needs a gauge-quotient metric). B6(e): non-Wilson base weights have
  the same Dobrushin-W edge (adjoint term absorbed, LP). D4 reviewed on board (torelon-pair contamination at β 2.5, L = 10).
  NEXT: B9 quotient-metric coefficient count for 2^4 blocks (low priority); otherwise the next board item.
- Dec 23 B10 (coordinator queue 3) DONE: B10-EC0-COUNTEREXAMPLES-2026-12-23.md. EC_0 is not group-blind: (A) 3D Z2 near β_c, outside MK's
  strong basin; (B) 3D U(1) at weak coupling, inside the basin (monopole mass e^{-π²v0β} vs MK β -> β/2). FM survives (Z2 conditional MC,
  U(1) Gaussian). Weakest closing form: SS-M_0.27 (ratio <= 3.70 uncapped, slack >= 1.5x everywhere). Proof OPEN (B8 obstruction).
  NEXT: review M19 and D5 when posted; then try a proof idea for SS-M_θ that uses the slack, or the next board item.
- Dec 23: B11a (SS-M_θ logic + class no-go) and B11 (Tomboulis one-sided (OS) ⇔ α_Z >= α*, suffices for CONF, removes Ito-Seiler Problems 1-2) done.
  Files: B11a-SSM-THETA-LOGIC-NOGO-2026-12-23.md, B11-TOMBOULIS-ONE-SIDED-2026-12-23.md. NEXT: try (OS) in d = 2 (exact) and a perturbative
  d = 2 + anisotropy step; review D5/D6 when posted. B10 counterexamples may become a draft PR once main confirms (M22 confirmed A and B).
- Dec 23 B11′ done: B11prime-OS-KILL-TEST-M24-CHECK-2026-12-23.md. (OS) ⇒ (R), so it fails on 3D U(1); M24 confirmed. Tomboulis route closed like route W.
  NEXT: next board item from main (none open for Lane B); review D5/D6 when posted.
- Dec 23 B12 (twisted small box) done: B12-TWISTED-BOX-GAP-2026-12-23.md + b12/twisted_hessian.py. Exact quadratic spectrum (β/4)k̂² with twisted momenta, gap
  >= 3.6/P uniform in a. The interacting step is a Bałaban/MRS program (list in file). Large P = the wall plus CONF.
  NEXT: per-scale twisted coercivity (item iii) for block-spin-constrained Hessians, if worth it; or the next board item. Review D5/D6 when posted.
- Dec 23 B13 done: B13-TWISTED-COERCIVITY-FLUX-CT-AUDIT-2026-12-23.md. Coercivity (i)/(ii) with constants; two vacua (τ = ±1), e = 0 unique, single quanta carry
  flux, so the e = 0 gap is 2ω_min at quadratic order; CT audit with required repair (R1). B12 number fix (3.95/P). NEXT: review M28 when posted; hold the PR
  until main reviews the pieces (then one draft PR for the twisted-box package).
- Dec 23 B14 done: B14-LEMMA-P-2026-12-23.md (Lemma P proved by form-weighted estimate + Lax-Milgram; near-flat extension; numerics b12/lemmaP_check.py).
  NEXT: prepare the draft-PR branch (B12 + B13 + repaired CT + B14 + checker). Open it as a DRAFT only after main confirms the repaired CT on the board.
  Title/summary: conditional theorem at fixed small twisted box, NOT a mass gap; unproved inputs listed up front; Codex Astra 2 handoff.
- Branch research/twisted-small-box-ct-20261223 pushed (775636b): doc + checker (ALL PASS). Open the DRAFT PR only after main confirms the repaired CT on the board.
  Title idea: "Conditional fixed-small-twisted-box gap (not a mass gap): two vacua, quadratic spectrum, coercivity, Lemma P, repaired CT".
- Draft PR #320 opened (subscribed). B15 done (phase label lemma + Ω₁ unfolding to single-phase gas). Next: B16 large-field bound with twist, then explicit P₁.
- B16 done (twist large-field + reduction of background step to last N0 steps). Next B17 MC test of the twisted small box.
- B17 MC (twisted box fixed P): flux 4.2-4.3/P, e=0 gap 7.6-8.4/P flat for L=4..10; L=12 + run2_L8 running in b17/ (rerun if missing: see run.sh betas).
- Dec 23 ~10 UTC: B19 reviewed Dot's CT/BO audit (all confirmed; repairs in B14/B15/#320 at 40de078). New user spec (via coordinator): work alongside Dot;
  Dot owns surface entropy, normalized Wilson expansions, filtered shear; Claude side: RG, CT/BO, crossover. Don't push to research/handoff-20261223 (main posts).
  NEXT: interacting F1-F4 for BO (untwisted small box) in Dot's form targets (i) QHQ - E* >= δ_K, (ii) PHP - E* >= c g²|∇u|² - C g^{2/3}, (iii) cross-form bound.
  Also pending: B18 1-form floor with link averages (naive 2^d-block region has zero modes; redo the cover); B17 L=12 MC run in b17/.
- B20 BO F1-F4 for KS fixed K written; K6 sign fact (W<0); next: K=6 check of W and barrier, certified chart evaluation; B18 1-form floor.
- B18 done (twisted 1-form floor >= untwisted cover floor, double-cover argument). B20 K6'' done: closed-form W(c), K-uniform barrier B >= 0.85 c_max (grid).
  Next: Lipschitz-certify the barrier scan; write F4's two-region IMS precisely; check MC L=12 (b17/run_L12.npz) and run2_L8 when done.
- B20 barrier certified (double) K=4,8,16: B>=0.5 c_max. Next: off-valley extension + lattice sigma-bound; F4 two-region IMS writeup.
- B20: Arb certificate K=4 done (b20/certify_arb_results.txt), K=8 running in background. B17 long L8: 8.65(0.48).
- B21 written (T-BO_K bare fixed-K; (H-sp) + (GAP-MEM) stated). Next: subagent attack on B20/B21; then prove GAP-MEM.
- M56 checked + folded into #320 (1ec216c). Transfer barrier K=8 certified. L12 MC lost (not rerun). Next: subagent attack B20/B21 (retry), GAP-MEM proof.
- B22 review done: sigma-bound error fixed, barrier recertified (b20/certify_bv_arb.py, kappa 0.3, K=4,8, H and T). Errata at top of B20/B21.
  Dot out until ~04:53 UTC Dec 24: Lane B also = adversarial reviewer for anything Lanes C/D label proved (Dot's side: registered source transport (C), unrestricted normalized surface sum (D)).
  Own queue: (T-sigma) transfer constant-mode bound; K5 interacting moments; K3 joint contraction; GAP-MEM'.
- K6''' B_1 one-loop barrier certified K=4,8 H&T (kappa 0.5); T-sigma resolved. Next: K5 interacting moments, K3 joint contraction, GAP-MEM'; review C/D 'proved' claims.
- B20 nearly closed (3b tube IMS V, 6b constants V; label V given Christ-Lee/Weyl + M48 BCH). Next: GAP-MEM' / continuum link; keep reviewing C/D.
- Continuum BO link parked (B21 sec 5). Lane B free: take next board item; remain reviewer for C/D proved claims.
- 20:35 UTC Dec 23: B25 (SCM-s in the window) mostly done: B25-SCM-S-WINDOW-2026-12-23.md, code b25/. Prop U (V): the Gaussian U(1) fiber mixes uniformly at
  every β, so (SCM-s) is abelian-blind and U(1) fails only in (H). SU(2) fiber influence decays tenfold per spacing at β = 1.5-2.5 for typical, frustrated and
  random V (C). Configuration-uniform criteria all fail for the same reason in U(1) (N). Board entry "Result B25" posted.
  Pending: compact U(1) influence runs (runinf_u1.sh) and β = 4, 6 SU(2) / β = 4 U(1) controls (runinf3.sh) in b25/; analyze with
  `python3 b25/analyze_inf.py b25/inf_*.npz` and fill B25 §4b. Then: review Lane D's D19 non-wrapping cancellation if it is used further; keep #320 in step.
  Possible next long piece: the 2-block Dobrushin-Shlosman certificate for the SU(2) fiber (the sup over boundary data is the only obstacle).
- 01:36 UTC Dec 24: B25 v2 done (all C-B25 fixes; linear photon probe; compact U(1) fiber chirally ordered at flux-π V, SU(2) passes null tests at β ≤ 2.5).
  Reviews done: X28 (new defect D3: size-dependent merging percolates in infinite volume; b26/REVIEW-X28-by-Lane-B.md), X27 κ = 1 (holds; b26/REVIEW-X27-kappa1-by-Lane-B.md).
  B26 done: B26-ANNEALED-SCMSF-FROM-CLUSTER-EXPANSION-2026-12-24.md. Lemma S (V) + Theorem B26 (V given (E)): unconditional sup-norm (SCMsf) at huge β
  from our cluster expansion with frozen insertions; removes D1 and D3; (E) is C (collar layer, chain status).
  Background: SU(2) frust null tests at β 4, 6 (b25/null_su2_frust_{4.0,6.0}.npz) and inf_su2_frust_4.0.npz; β 6 showed 4-6σ at n = 201, recheck at n = 2000.
  Next: fold the β 4/6 result into B25; write out B26's collar layer (Theorem G corridor with frozen large-field data on one side); then claim the next board item.

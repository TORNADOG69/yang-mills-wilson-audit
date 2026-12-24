# Overclaim review: PRs #293-#298 (TORNADOG69/yang-mills-wilson-audit)

Reviewer: Lane B subagent, 2026-12-21. Read only: nothing pushed, no GitHub comments. Bodies and files fetched by REST at each PR's head ref (single commit each: f67a9b27, 4be966dd, ff0fd114, e502d5c3, 228cce27, 31b1f4a3). Checkers extracted from the notes and run in /tmp/chk with `python3 -I`.

General note for #293, #295, #296: any finite open strip with a positive transfer matrix has a positive gap by Perron-Frobenius, so "finite N-cube gap" says nothing on its own. The content is the explicit rational ratio bound, and every note correctly says that bound gets worse as length grows.

## #293 Certify finite Wilson face-glued cube transfer gaps
**NO OVERCLAIM**
- Scope stated honestly: fixed finite open 1x1 chains of 2-5 cubes at beta=1, plus 2 cubes at beta=1.15. It says outright that there is no growing-chain or continuum result, and that the exp(P beta) tail grows with size.
- Ran the full checker (exact Fraction arithmetic, exact fusion enumeration). It PASSES for every case. Values: q(2 cubes)=0.199980 (<0.2, very tight), q(3)=0.36528, q(4)=0.82520, q(5)=0.72265 (28.8 s), beta=1.15 2-cube q=0.50585. C and W lists match the note exactly.
- Checked by hand: E=8nx-4 and P=5nx-4. E S^4=(3P^2-P)/16 (E t^4=1/8, E t^2=1/4, mixed odd terms vanish by a private edge). The test vector M1 gives lambda1>=Z_s, and the same vector removes the trivial term from the lambda2 min-max. Each network term is bounded by Z_s sup|net|^2 r^m, so the structure of the bound is sound.
- gamma1(1)=0.2401937 < 49/204=0.2401961. This is correct, but the margin is only 2e-6; the checker certifies it rationally.
- What is NOT machine-checked: the normalized spin-network sup^2 lemma (path collapse, d vs d^2 factors). It is argued, standard in spirit, and I found no error.
- Wall/continuum: it sits at beta=1, but only for at most 5 cubes. It does not touch the wall uniformly and does not touch the continuum limit.

## #294 Prove compressed face-holonomy gap and local dressed bound
**NO OVERCLAIM**
- The title names the COMPRESSED model. Section 3 proves on its own that the true ground state is not in P, and that the bare-projection complement norm tends to 1 for N cubes. No full-strip or continuum gap is claimed.
- Re-derived delta = sum (m+1)^2 r_m^4 bound: 0.0156521 < .01566 (tight), and 4 tanh(.016)=0.06399 < .064. The exact deviation at beta=1 is 0.01334, so the bound is valid.
- Local dressed ratio: r^2*10.47 + r^4 e^4/1.5767 = 0.71932 < .720. Also checked: z1=1.13032>=1.125, z2=1.59064<1.591, sum (m+1)^2/((m+1)!)^4 = 0.25699 < .257, and the Gaussian-lift steps E F^4<=15(E F^2)^2 and E F^2<=1.5 E f^2 (pair-term factor 16/(ER)^4=1.281<1.5).
- The step from the Dobrushin bound to the transfer-ratio bound (Section 2, period to infinity, eigenfunction divided by the Perron vector) is a sketch at fixed n. It is plausible, but "Prove" rests on that paragraph.
- Wall/continuum: beta=1, but only for a non-invariant compression. It does not touch the full wall or the continuum limit.

## #295 Certify recursive Wilson gap for finite 6143-cube chain
**WORDING FIX**
- The checker PASSES (exact rational arithmetic, ~1 s). The aligned row bound is C=2.87339 < 2.875 (matches the BigInt figure quoted), q2=0.089347 < .09, E V^2=2.7748 < 2.775, and every recursion determinant inequality holds.
- "Certify" overstates what the checker covers. It certifies only the arithmetic. Two load-bearing analytic lemmas are paper sketches of a few lines each: (a) charged-sector domination ||A_L(x)A_R on Q|| <= gamma1(beta*deg) via the shifted vMF/"Perron comparison", and (b) "maxima attained in the common aligned untwisted model" for the Schur row integral. The base q<.2 also comes from unmerged draft #293. Suggested title: "Recursive finite-chain bound (exact arithmetic; analytic lemmas argued) ...".
- Spot checks pass: gamma1(3)=0.56792 < .57, gamma1(2)=0.433127 < 13/30, the E chi_1^2 vMF moment formula (recurrence 1/(4+kappa I3/I2) is correct; h=2 gives 10/7 and h=3 gives 20/11), Z_s(nx=3)=79/24, and r*sqrt(Var V)=0.3225 < .33.
- Scope is honest in the body: the bound degrades with each join, the next doubling fails, and it says no uniform or continuum gap.
- Wall/continuum: beta=1 on finite 1x1 strips only, with a recurrence that loses ground every step. No uniform wall input and no continuum limit.

## #296 Certify two-time interface bound and finite 393215-cube gap
**WORDING FIX**
- The checker PASSES. NB-walk counts are [6,24,42,300,274877415882], S_vertex=0.71742 < .718, length is 393215 (=3*2^17-1), and all 17 determinant steps hold. I also reproduced the two-time enumeration independently (the #293 checker with the stated temporal-edge filter, nx=2, cutoff 20): C=[4,16,24,108,206,480,1069,2112,4128] and W=[16,64,...,50278174] match exactly.
- Mirrored normalization is correct: the product Perron Rayleigh value is sum gamma_m^4 (E chi_m)^2 >= 1 by reflection symmetry and real characters.
- Same "certify" issue as #295. The .267 cross bound rests on the all-spin loop majorant (Section 2: pairing tight frame, local factor <=1, exp of loop activities), a dense one-paragraph argument that is not machine-checked. The recursion also imports .732 and u=.57 from unmerged #295 and the base .09 from #295/#293. The title should say the arithmetic is exact and these inputs are argued or imported.
- "Finite 393215-cube gap": a positive gap at finite length is automatic. The meaningful claim is ratio <.99027, and the body says correctly that the next step fails.
- Wall/continuum: beta=1, finite quasi-1D strips, not uniform. No continuum limit.

## #297 Prove anchored local-equivalence topology obstruction
**NO OVERCLAIM** (optional tweak: add "conditional" to the title, as the body's status line already does)
- The body states it is a deterministic CONDITIONAL theorem (admissible endpoint classes, anchor/overlap geometry). It explicitly disclaims Wilson sector free-energy comparison, flux suppression and a mass gap.
- Checked by hand: the log-det tail bound (eigenvalues of I-Delta/b lie in [0,1-gamma/b], and the traces agree for k<R); |gPg^-1-P|^2 = 4|Im g x p|^2; the smallest eigenvalue of (|p|^2+|q|^2)I-pp^T-qq^T is >= |p x q|^2/(|p|^2+|q|^2) (it equals det/lambda_+); and the cube-Bianchi angle sum 6*(alpha/2)=3alpha<pi.
- The Lefschetz duality step H^2(T4,T4\D)=H_2(D) and the injectivity argument are standard and correct as stated. The final c(n/r)^2 bad-box count via an odd-degree projection is asserted, not proved in detail.
- Constants C and c are left unspecified, which is fine for a conditional obstruction.
- Wall/continuum: continuum/weak-coupling side (beta large, small-angle anchors). It does not touch beta~1.

## #298 Prove uniform gap for exact gauge-integrated dressed compression
**WORDING FIX** (borderline; needs a fix before "Prove" holds)
- The key input ||Q0 Bhat Q0||/Z_b < .474 (scalar row 2.411, symmetric row 2.522, Gram 6.212) is cited to "the accompanying local even Gram research note". The PR contains a single file, and no such note exists in the branch tree. The Gram certificate is therefore missing, and the result is conditional on it plus drafts #294 and #296. Either attach the certificate or mark .474 as unverified/imported.
- "Uniform gap" refers to the spectral ratio of a non-invariant compression. The body says so, but the title can read as a strip gap. Suggest "uniform spectral ratio <=.721 of the dressed compression".
- Downstream numbers re-derived with mpmath; all pass: p_b=0.84822>.848, ||eta||^2=0.17894<.18, E t=0.14304<.144, E kappa^2=2.2861, alpha=0.34745<.348 (alpha^2=0.1207<.122), rho=0.213639 in (.213,.214), b=0.034984<.035 (tight), slab row 0.2455242 <.245525 with the stated majorant (0.24430 exact), log range 0.19687<.197, total .72005<.721.
- Checked the formulas themselves: the generating function (1-cz)/(1-(1+c)z+c(1+A)z^2), w_n as the second difference of sum b^k rho^(kN)/k, the gamma1(kappa)<=kappa/(4+kappa^2/(6+kappa^2/8)) recurrence (equals 13/30 at kappa=2 against true 0.43313), and concavity for the Jensen step.
- Wall/continuum: beta=1, but for a compression only. No full-strip or continuum content.

# Overclaim review: draft PRs #305-#311 (Lane B, 2026-12-21)

Read only. Bodies, files and branch heads fetched with `gh api`. Each PR adds one markdown note and no checker script. Every input PR it cites (#36, #230, #244, #290, #295, #296, #298, #300, #302, #303) is an open draft and none is merged. Spot-check scripts: /tmp/revC_scripts/spot.py, /tmp/revC_scripts/check307.py (scratch, not committed).

Common point for #305, #306, #308, #311: the notes describe exact rational, directed-rounding arithmetic, "independently replayed". That is a sound method, but the integer DP / CG / Collatz checkers are not in the PRs or in the cited PRs (also .md only). So nobody can reproduce the "certificate" from the repo. They are rigorous-by-description, not checkable certificates.

## #305 Extend full Wilson strip gap to beta 1.06 open and 1.05 periodic
Verdict: WORDING FIX
- Geometry: spatial [0,N] x {0,1}^2, so the transverse cross-section is fixed at 2x2 sites (one plaquette cell). The bound is uniform in longitudinal N, fixed lattice, beta in [1,1.06] open and [1,1.05] periodic. The body says no continuum claim and no growing width. Nothing implies a 4D bulk gap.
- The title omits "fixed 2x2 cross-section / thin strip" and "conditional on draft #300/#302/#295/#296/#298". Suggest: "Conditional thin-strip (2x2 cross-section) Wilson transfer gap on beta in [1,1.06] open, [1,1.05] periodic".
- Range claim: uniformity over [1,B] comes from Bessel-ratio monotonicity plus V_beta <= exp(4(B-1)) V1. The argument is sound as written. The ratio checks pass: I2/I1(1.05)=.251215<.25123 and (1.06)=.253404<.25342. sqrt eta at those r is .12680/.12904 (claims .12681/.12905). z(1)=1.130318>=217/192.
- Recomputed (mpmath): q(1.05)=.54510<.5452; q(1.06)=.54324<.5433; qodd=.96282<.964. The qodd check passes only if /(1-eta) applies to the high term alone. The low row 1.725 already carries 1/(1-eta). With /(1-eta) on both terms you get .9699, which fails, so the parenthesization should be made explicit.
- The tilt parameters x, C, H hold for both B. Tails .3^l sum 1.5229e-7<1.523e-7 and 1.3326e-7<1.333e-7. Wide U/M at 1.05 = .00086462/.0181959, which matches. Totals U<.022837, M<.056418 and the 1.06 row .8061<.81 all reproduce.
- Beta~1 wall / continuum: touches beta~1 only in a quasi-1D fixed-width geometry. Not the 4D wall, not the continuum.

## #306 Extend full open and periodic Wilson strip gap through beta 1.11
Verdict: WORDING FIX
- Same fixed {0,1}^2 cross-section. Uniform in N. beta in [1,1.11]. The periodic rate holds for N>=1500. For 3<=N<1500 there is only a positive finite-list Doeblin bound, and periodic N=1,2 is excluded ("nondegenerate N>=3"). The body disclaims continuum and width. No bulk-gap implication.
- The title says "Wilson strip gap" with no "thin/fixed-width" and no "conditional on draft #300/#302/#305/#295/#296/#298". The periodic claim really means N>=3. The checker is not included.
- Recomputed: I2/I1(1.11)=.264268<.26428; sqrt eta=.140459<.14046; q=.42553<.426; qodd=.87897<.880; .880e^.04=.9159<.916.
- Long tail 1.4293e-6<1.430e-6. Wide U=.00040015<.000401, M=.0042510<.004252. Totals U=.038592<.038593, M=.078347. Row with L<=M/(1-3M-2U): .8527<.86. All reproduce.
- Beta~1 wall / continuum: as #305. Fixed-width beta~1, not 4D, not continuum.

## #307 Rule out generic guarded unequal-arc bridge log-convexity
Verdict: NO OVERCLAIM
- The title says "rule out generic", and the content is two explicit counterexamples (a 4x4 strictly positive SPD discrete transfer and a 5x5 Metzler-generator semigroup). Both are stated to be NOT Wilson counterexamples and NOT about the mass gap. Scope is honest.
- Ran the embedded exact Fraction checker (extracted to check307.py, `python3 -I`, 0.16 s): "Both exact counterexamples passed".
- Cross-check: T = M M^T + 11^T + I reproduces the stated matrix, min eig 1.33>0. Discrete N0 N2/N1^2 = .9154<.92. Continuous N2 N4/N3^2 = .9843<.985. Max rowsum tR/100 at t=12 is 104.5, so the degree-400 tail argument (ratio <1/2) is valid.
- The section 3 midpoint identity (N N''>=(N')^2 at t=0 only) is consistent with the counterexample away from the midpoint.
- Beta~1 wall / continuum: neither directly. It is a negative result that removes a shortcut in the continuum-limit cut-retention program.

## #308 Extend full Wilson thin-strip transfer gap through beta 1.13
Verdict: WORDING FIX
- The title already says "thin-strip". It is fixed-width [0,N] x {0,1}^2, beta in [1,1.13], uniform N. The periodic rate holds for N>=100, smaller N gets a finite-list Doeblin bound. The body says "not growing cubic spatial lattice or continuum". No bulk-gap implication.
- Remaining fix: "Extend" rests on unmerged drafts #306/#300/#295/#296 and on an absent checker. Add "conditional". The odd bound is computed at B=1.17 and used on [1,1.13]. That is monotone in B, which is fine, and the note itself says this is not an even gap at 1.17.
- Recomputed: I2/I1(1.13)=.268575<.26859; gamma1(1.13)/gamma1(3.5)=.434950<.435 (tight but true); q=.353965 (matches the stated .353965404); qodd(1.17)=.934650 (matches .934649903); .935e^.044=.9771<.978.
- Long tail 3.5911e-7<3.592e-7. Tilt x, C, H holds. Weighted class row .970152, which matches the supervisor's .970151948. The KP/Dobrushin margin is thin (.97).
- Beta~1 wall / continuum: fixed-width beta~1 only. Not 4D, not continuum.

## #309 Prove source-relative signed mesoscopic tube innovation bound
Verdict: WORDING FIX
- Everything rests on the hypothesis ||(1+L_a)H||_2 <= C_P "of #244/#290". #290's own body calls itself a "Conditional proof note" on Astra's marked tails and pinned ordered-limit inputs, and both PRs are unmerged. So "Prove" in the title should be "Conditional bound". The body is honest: "under existing normalized spatial difference hypotheses", no contraction, no gap.
- Logic check of section 1: the orthogonality of tau_z G, tau_w G follows from the Markov property, given that each collar lies outside the other's active block. Coloring into Q=O(d^3) classes, then Cauchy, gives ||R G||^2 <= Q sum k_z^2. Then |<H,G>| <= C_P (ad)^{3/2}. Sound given the hypothesis.
- Numeric: on a periodic unit box, (1/V) sum_p (1+lambda_a(p))^-2 / a^3 = 1.0116, 1.0110, 1.0107 for a = 1/8, 1/16, 1/32. That confirms sum k_z^2 = O(a^3).
- Optimizations re-derived: R ~ d^{3/5} a^{-2/5} gives (ad)^{6/5}; R ~ d^{3/4} a^{-1/4} gives (ad)^{3/4}. Both correct.
- Beta~1 wall / continuum: continuum-limit side (a -> 0, fixed physical volume), local only. Not the beta~1 wall.

## #310 Prove iterated actual Wilson source screening and temporal posterior removal
Verdict: WORDING FIX
- It is conditional on draft #230 (titled "Conditional screening ...", which the note calls "verified") and draft #36. It also works only in the pinned regime cL <= beta <= CL, L=log(1/a), with fixed physical periods. The title says "Prove" with neither qualifier. Suggest: "Conditional (on #230, #36), pinned beta ~ log(1/a)". The body says clearly that there is no transfer gap and that section 4 is a slow-mode necessity, not an obstruction.
- Section 3 is the cleanest part: temporal gauge reduces E[F|T_hist] to the Polyakov traces. The 7-coloring selection leaves no plaquette with two active links, so the active links are independent vMF with kappa <= 6 beta. The inequality used, I2/I1(kappa) <= 2kappa/(2kappa+3), was checked numerically on kappa in (0,200]: max difference -4e-5, and it holds asymptotically (3/8 < 9/4 at the 1/kappa^2 order).
- delta_a ~ a^-3 (1+beta)^{3/2} exp(-c/(a(1+beta))) with beta ~ L is superpolynomially small. Correct.
- Beta~1 wall / continuum: continuum-limit side only (weak coupling beta ~ log(1/a)). Not the beta~1 wall.

## #311 Certify partial 2x2 colored occupation and residual Hilbert block bounds
Verdict: WORDING FIX (minor)
- The title says "partial". The body says plainly: beta=1 exactly, open strip with a 3x3-vertex (2x2-cell) cross-section, restricted all-good-color subseries only, residual colors omitted, no class Dobrushin, no 2x2 gap, no continuum. Scope is honest.
- Fix: "Certify" while the checkers are absent and #303 is unmerged. Also, the "e" in the section 1 bound 4 gamma1^2 (log Z)^2/(e beta^2) is the edge count, not Euler's e. Rename it. With e = #edges the growth is linear in area, as stated. At 3x3, beta=1 the bound is .0185.
- Recomputed: Collatz k=1 matches the spectral radius of the 5x5 M exactly (1.1084275 <= 1.108428). Residual Schur rows .9382/.9358/.9388 < .94 (max eigenvalue .9386, tight). 1.709^2 * .342 = .99887 < 1. theta = .43036 < .431. Uwide = .0010579 < .00106. Long tail 1.98e-10 < 2e-10. U total .05387 < .054. 49/204 >= I2/I1(1) = .240194.
- Beta~1 wall / continuum: touches beta=1 in a fixed 2x2 transverse geometry (a width-2 step beyond #303). Partial, not 4D, not continuum.

## Serious items
- No arithmetic error found in any recomputed number. No PR claims a 4D or continuum mass gap.
- One ambiguity to fix in #305: the odd bound passes only with /(1-eta) applied to the high term alone (.9628), and fails if it is applied to both (.9699).
- Systemic: every certificate-style claim (#305/#306/#308/#311) lacks its checker in the repo, and the whole stack sits on unmerged drafts.

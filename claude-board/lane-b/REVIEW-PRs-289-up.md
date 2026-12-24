# Lane B overclaim review, PRs #289 upward (oldest first)
Started Dec 22. Scope check = does the stated status match the content; cheap numbers re-derived where possible.
A separate review thread works newest first; stop where it meets.

## #289 Lane D Fisher testbed (CHECKED numerics). Verdict: NO OVERCLAIM, one stale passage.
- Follow-up 1 correctly says the pi-flux growth was a temporal gauge mode and moves the witness to a Haar-random boundary (5.5 beta on 4^3 to 30.3 beta on 6^3 at beta 6).
- But the "After" bullet (45 beta / 156 beta with pi-flux "points to a collective mode") and "Checked: the three findings above" still present the pi-flux growth as a finding. Open item (a) is already done by Follow-up 1.
- Fix (wording only): strike or mark superseded the pi-flux bullet; change the Checked line to cite the Haar-random witness; close open (a).
- Touches beta~1: yes (at beta 1 (FI) holds with C ~ 0.3 to 1, the easy side).

## #290 Registered thermal Sobolev + mesoscopic retention. Verdict: NO OVERCLAIM.
- Status line is honest: conditional on Astra's translated marked tails (unmerged), #36, #244, #255. All headline estimates are inside that conditional frame.
- Re-derived: (i) the R-optimization sqrt(L)(d/R)^(3/2)+aR gives a^(3/5)d^(3/5)L^(1/5) as stated; (ii) resolvent route: sum k_z^2 = n^-3 sum_p (1+4a^-2 sum sin^2)^-2 ~ a^3 (2pi)^-3 int d^3k/(1+k^2)^2, finite in 3D, so C_P a^3 holds; with Q ~ d^3 the TV is (ad)^(3/2) sqrt(L). Correct.
- The beta^-6 to beta^-2 per-link improvement is continuum-direction only (beta-powers); at beta~1 it changes nothing. The note does not claim otherwise and lists beta~1 mixing as open.
- Product-sign limitation example (h=(1+c prod x_i)/sqrt(1+c^2)) is correct and honestly labeled abstract.
- Minor: q-dependence of C_{j,m,q} unquantified (stated). No fix required.

## #291 Marked adjoint anchors, gamma >= c/L. Verdict: NO OVERCLAIM. Numbers checked.
- Checked numerically (/tmp/chk291.py, 1000 random pairs): commutator identity d([P,Q]) = 2|p x q|^2 (err 9e-16); constant config d_p = 2 sin^2(a_i) sin^2(a_j); horizontal second derivative of the per-site action = -16 sin^4(a) (finite difference agrees to 2e-8).
- vMF polar IBP identities kappa E sin^2 = 3 E cos and kappa E sin^4 = 5 E[cos sin^2] re-derived by hand (density e^{kappa cos} sin^2 on [0,pi]). Correct.
- gamma = c/(beta + r^2) with r^2 ~ L^(2/3); "gamma >= c/L" uses beta = O(L). At fixed beta ~ 1 the note actually gives c/L^(2/3); stating c/L is the weaker, safe form.
- Scope is explicitly ADJOINT SITE Laplacian, not singlet gap; Section 4 gives its own obstruction (negative horizontal Hessian at alpha = A beta^-1/4). Honest.
- Small wording point: "physical locality length O(a sqrt(L))" assumes m ~ sqrt(L) log L steps of range 1; fine.

## #292 Relative center bridge. Verdict: NO OVERCLAIM.
- Lagrange identity for the forecast loss: correct. The bound sqrt(L) <= ||A_perp|| + |A_0| ||B_perp||/||B|| checked: dist to span(B) is a seminorm, dist(e0, span B) = ||B_perp||/||B||. Correct.
- Strict twist dependence: eta T^H eta = 2(B(I,I) - B(I,gI)) > 0 via Peter-Weyl positivity, M equal on both flat orbits, a winding loop separates the orbits. Correct; analytic nonvanishing off a null set follows.
- Scope: finite-lattice, no uniform size; it says so in Section 4. Good.
- Relevance: shows adjoint data (#291) cannot see the relative Z2^3 twist, so any route through #291 must also control the source-relative determinant. Consistent with #288 open item (3).

## Consolidated verdicts #289-#317 (Dec 22)
Detail files: REVIEW-PRs-293-298.md, -299-304.md, -305-311.md, -312-317.md (subagent reviews, read back), plus sections above.
No arithmetic errors found. No PR claims or implies a 4D bulk or continuum mass gap.
- NO OVERCLAIM: #290, #291, #292, #293, #294, #297, #299, #301, #302, #303, #307, #312, #316.
- WORDING FIX: #289 (stale pi-flux bullet), #295, #296, #298 (cites a local Gram note not in the PR), #300 (name the 1x1 cross-section; local constants given #296/#298), #304, #305, #306, #308, #309, #310, #311, #313, #314, #317.
- Closest to OVERCLAIM: #315 (theorem with "certified" exact arithmetic, no checker or data in the PR, rests on unmerged #300/#303/#311, Section 4 a sketch). Relabel before any outside use.
- Systemic: the strip-certificate stack (#295-#311, #315) describes exact rational / directed-rounding checkers that are not in the repo, and every input is an unmerged draft. Rigorous by description, not reproducible yet. Highest-value fix: commit the integer/CG/Collatz checkers.
- #305 odd bound: as written, qodd <= r*1.725 + exp(.2)*2.875*(B*121/240)^3/(1-eta), the /(1-eta) binds to the second term by precedence, and the 1.725 row already carries its own 1/(1-eta). So .9628 < .964 holds as written. Add parentheses for readability only.
- beta~1 wall: the strip PRs sit at beta in [1, 1.13] only on fixed thin cross-sections (1x1, 2x1, 2x2, 3x2). That matches #288 route 15 and STRIP-WIDTH-SCALING-2026-12-22.md: quasi-1D, not the 4D wall.

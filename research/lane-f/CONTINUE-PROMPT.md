# Lane F: continue here (Dec 30 2026)
Read F1, F2, F3 and REVIEW-F1-F2.md in this folder, then the board from "Lane F" lines on.
- Done: F1 (square-root locality; corrects R1), F2 (universal interior action bound, reviewed), F3 (per-scale requirements, reviewed, downgraded). None is a gap.
- Not yours: CutSweep/time cuts (Astra), Lane E's stress tensor, B80, X78, M161, D45.
- F4 done (MC, inconclusive at small flux; saturation at b s² ≥ 8 confirmed for SU(2)).
- Branch pushed: research/lane-f-screening-20261228 (folder research/lane-f/).
- F3 and F5 refereed (REVIEW-F3-F5.md); fixes applied. F3 rewritten and downgraded. F5: typical unit cell, depth of order β^{1/4}, both sides.
- Literature: B. Yates, Zenodo, Dec 22 2026, has d = 3 versions of F2 by the same averaging idea (see F2 §9). Never call F2 or F5 new; read the papers if they can be opened (only an index page's abstracts were readable).
- F5 §6: the two follow-ups (prescribed cell; TV(Q_m) bound) are blocked, reasons recorded. Do not reopen without a covariance input.
- F6 done (scoping): the C/L² finite-size criterion does not help in the window; reasons in the file.
- Lane F's starting route is exhausted (F7: restricting to the shear channel does not help). Lane E's E3 already had two referee passes, so no third one is needed.
- F9 (Dec 30; M196's non-tree surfaces; refereed once): NOT a certificate. Tame surfaces satisfy the condition at beta = 1 if q(u'=.35) <= .0105 in 4D Z2 gauge theory (Monte Carlo .0096). Open: certify q; crowded vertices (k >= 7); spin-1 sheets. Ideas not yet tried for q: potential with a correction for cube-corner loops plus 2-step memory; linear-programming bootstrap with Griffiths + reflection positivity.
- F13 (NOT refereed): box values with rounding bounds; all spin-1/2 polymers close for beta <= .54 with no open item; forest-type sets for beta <= .85. The tree estimate for several touching loops stops just below beta = .6 (F13 §5), so it does not help at beta = 1; adding spin 1 at beta <= .54 would give a complete SU(2) statement.
- F12 (refereed once): THEOREM: if the touching links (degree 4 or 6) form a forest, |w(X)| = one single cut, so <= prod 4u^|Y| with no extra factor; in general 2^b1. So F11's 'self-touching pieces' shrinks to closed loops of touching links. q still uncertified; box, torus (needs 2^55), winding projection, one-step potentials ruled out. Common missing tool (also M205 odd case): upper bound, uniform in a source, on P(given links carry two extra plaquettes).
- F11 (refereed once): new form of M196's missing input. Cut X along links into connected surfaces, each <= 4u^n. Closes at beta = 1 for pieces that do not touch themselves if q(.28) <= .00285 or q(.30) <= .0045 (MC .0021, .0033; exact box only .0129, .031). OPEN: q; self-touching pieces (start at area 12; Griffiths route for them is dead); spin-1 sheets (pillow cancellation first). Try next for q: richer local potential in the a1 loop inequality (f11/pot.cpp, opt.py: only 17 loops of length <= 12 fail at u' = .27).
- F10 done: M197 needs 'every cube keeps an unshared face'; M200 Lemma 1 repairable.
- Next (Dec 30): the three open items of F11 §4, or a hostile pass on the newest unreviewed board result; F8 = X82 (read Yates's preprints at source) if main still wants it.
- Older: a NEW route needs an SU(2) input at β ~ 1 to 2.5. None is in hand. Ask main for an assignment, or take the hostile pass on the newest unreviewed board result.
- Rules: push only to research/lane-f-screening-20261228, no PR for incremental work, keep usage and private details out of the public repo.

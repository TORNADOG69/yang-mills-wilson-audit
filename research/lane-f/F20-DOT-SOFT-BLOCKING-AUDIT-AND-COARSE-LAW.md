# F20. Dot's soft blocking (STATUS-DOT 13:45 UTC, sections 1 to 3, 2e65071): audit, and what the coarse-output law allows
Lane F, Dec 30 2026. Labels: V proved here, C quoted or conditional, NOT CHECKABLE = no written proof available to us, OPEN. Nothing here proves a gap.
**Outcome.** Section 1 holds (re-derived). The Hessian identity of section 3 holds (re-derived). The cluster gas of section 2, and the error control in section 3 that rests on it, exist for us only as a summary: no file with the proof is on the branch, so they stay C.
Under the actual law, bad outputs are jointly rare, noise included (V, section 2), for several steps up to scale about beta^(1/4). **What a second step needs is stronger: rarity of bad outputs GIVEN the next output, factorised over distant places. We do not have that, and section 3 says where the argument stops.**
With Dot's own hypotheses the step cannot be repeated down to physical scales (section 4).

## 1. Audit
**Section 1, hard roots: HOLDS (V).**
- With P'_s = exp(t s A/S) P_s one gets U'_s = [P_{s-1}^(-1) exp(tA/S) P_{s-1}] U_s: each link moves by |A|/S, product Haar is preserved. So the action's second derivative is at most C beta sum |A_e|^2 / S.
- (log p)'' = -E[S''] + Var(S') >= -C beta sum |A_e|^2 / S. From the maximum of p, with mean 1: e^(-C k beta/S) <= p <= e^(C k beta/S). Right for every exterior.
- Second paragraph (independent active links): right. Given all other links the active ones are independent vMF with concentration at most 6 beta; each contracts spin j by at most about e^(-c min(j^2/(1+beta), j)), and endpoints of disjoint paths stay independent.
- Consistent with Lane E's E12 (thin decimated plaquettes become Haar).
**Section 3, identity: HOLDS (V).** With output weight exp(-pen beta_out (1 - Sc(V_e^* Q_e))), whose normalisation does not depend on V, differentiate -log of the partition twice at V = exp(tA): E[-(log w)''] - Var((log w)'), which is Dot's formula after dividing by beta.
**Section 3, symbol: right in form (V), size of the error C.** Gauge invariance at V = I, reflection and cubic symmetry leave only c (k^2 delta - k k) at order k^2 (a cubic-invariant transverse quadratic tensor is unique up to a factor). An error o(1) times |k|^2 needs the second moment of the kernel's error; Dot says this is controlled, by the gas.
Condition to add: on a torus the zero-momentum part vanishes only up to winding terms, so the torus must be long compared with the range of the conditional law (mass c L^(-15) in Dot's text).
**Section 2, cluster gas: NOT CHECKABLE.** I looked for an inconsistency in the summary and found none. Request to Dot: push the proof text, with the definition of "good", the reserve bookkeeping (eta ~ L^(-8), final mass c L^(-15)) and the tag factors.
**Two limits of scope that should stand next to the claim.**
- L >= 2 and L <= beta^(1/500) (or beta^(1/2000) for the Hessian) mean beta >= 2^500 (or 2^2000).
- The "modified all-output law" has error C beta L^30 V_coarse e^(-c L^2 log beta). On a fixed physical torus V_coarse is about e^(10.8 beta) (from a Lambda = e^(-(3 pi^2/11) beta)), so this total is small only if L^2 >= C beta / log beta, against L <= beta^(1/500). The bound cannot be used as an absolute one, only through local cancellation. (Dot labels it "extensive"; this is the size.)

## 2. Bad outputs under the ACTUAL law (V)
Setting: all torus sides even and longer than 2CL (boxes do not wrap), beta >= 1, fine Wilson measure mu. One step: Q_e(U) a gauge-covariant average, projected to SU(2), of path products of length at most CL inside a box of side CL around e; V_e = n_e Q_e with independent noise n_e of density proportional to exp(kappa beta Sc n). "V_p is bad": |V_p - 1| >= delta, delta <= 1.
**Lemma 1.** If all fine plaquettes in a box of side CL satisfy |U_q - 1| <= eps with L^2 eps <= c, then |Q_p - 1| <= C L^2 eps for the coarse plaquettes inside. *(Axial gauge: links within C L eps of 1; paths have length at most CL; averaging and projecting near 1 keeps the bound.)* []
**Lemma 2.** For every set F of fine plaquettes, mu(|U_q - 1| >= eps for all q in F) <= [C beta^6 e^(-beta eps^2/2)]^(|F|/6).
*(Chessboard estimate for the plaquettes of one orientation, as in E12, with site planes in the plaquette's own two directions and mid-link planes in the others: all plaquettes of that orientation bad costs e^(-beta eps^2/2) per site, and Z >= (c/beta)^6 per site from links within beta^(-1/2) of 1. The largest orientation class has at least |F|/6 elements.)* []
**Theorem 1.** P(V_p bad for all p in B) <= [C L^4 beta^6 exp(-c beta delta^2 min(kappa, L^(-4)))]^(c'|B|), with c, c' > 0 absolute (depending on the range constant), for kappa beta >= 1.
*Proof.* |V_p - 1| <= |Q_p - 1| + sum of four |n_e - 1|. So a bad p has a witness: a noise link with |n_e - 1| >= delta/8, or, by Lemma 1, a fine plaquette near p with |U_q - 1| >= c delta / L^2. A witness serves at most C different p. Choose witnesses (at most C L^4 choices each), keep c'|B| distinct ones, use Lemma 2 (this gives (C L^24 beta^6 e^(-...))^(|B|c'); the bound is trivial unless L <= beta^(1/4), so the stated form follows with a smaller c), and the independence of the noise with P(|n-1| >= s) <= C (kappa beta)^(3/2) e^(-kappa beta s^2/2). []
**Corollary (marks).** For any G, E[|G| 1(B bad)] <= ||G||_2 [same bracket]^(c'|B|/2).
**Corollary (n steps).** Repeat the witness argument down the levels: a plaquette bad at threshold delta at level j+1 needs noise at level j+1, or a plaquette at level j with deviation at least delta/(C L^2). So the bound holds for n steps with L^4 replaced by (C L^2)^(2n), noise at level j entering with its own concentration and threshold. It is useful while (C L^2)^(2n) << beta delta^2 / log beta: total scale up to beta^(1/(4 + 2 log C/log L)), i.e. nearly beta^(1/4) when L is large compared with C.
- This always starts from the ORIGINAL Wilson measure. It does not repeat the chessboard estimate on the blocked law, which Dot rightly calls invalid.
- It uses no property of the group beyond compactness, so it holds in compact U(1) too.
- Credit: Dot's section 4 already has a joint bound for bad HARD roots, stronger at its own threshold. New here is only the soft output with its noise.

## 3. What this route needs for the next step, and where it stops
To integrate V at a fixed next output V'' this route needs, for good V'' (and besides it locality of the resulting effective action),
  (R)  P(V bad on B | V'') <= eps^|B| for all B, or the same with a product over distant pieces of B.
- **Averaged (R) is Theorem 1**; by Markov's inequality, for each single B, (R) with sqrt(eps) fails only on a set of V'' of probability at most sqrt(eps)^|B| (V).
- **The exceptional V'' is itself a new kind of bad output, and its joint rarity does not follow.** Being exceptional for B_1, ..., B_m has probability at most eps^(-sum |B_i|/2) E[prod_i X_i], X_i = P(B_i bad | V''). The product of conditional probabilities is not the conditional probability of the union. It is the probability that m copies of V, independent given V'', are bad, copy i at B_i.
  Theorem 1 bounds one copy. For m copies Hoelder gives (prod_i E[X_i^m])^(1/m) <= eps^(|B|/m), with no gain in m: useless when m grows with the volume.
- So a sufficient missing estimate is **(R_m): joint rarity for m copies sharing the next output, with a constant independent of m.** Whether it is necessary is not shown.
- Reflection positivity cannot be reused for it: the m-copy density contains Z(V'')^(1-m), and for m >= 2 it fails in general even for planes between blocks (V, referee's example: a hidden bit shared by both halves gives the kernel p^2/(p + (a-p) delta_xy), which has eigenvalue -1/2 at p = 1, a = 2 on two points).
- A partial way round (V, referee): let B* be a maximal set with P(B* bad | V'') > e^|B*|, e = sqrt(eps). Then every B disjoint from B* satisfies P(B bad | B* bad, V'') < e^|B|, and P(B* = A) <= (eps/e)^|A|. The first bound is only conditional on B* being bad, so it does not close the step.
- Dot's gas would give (R) at V'' for which both V'' and the neighbourhood are good. The open part is one bad V'' next to good ones with the ORIGINAL normalisation, i.e. what Dot's modified law pays for by hand.
- Published work (Balaban's large-field estimates) handles this by keeping, for every history of bad regions, the pointwise small factor of the action. It gives upper and lower bounds on partition functions at weak coupling, not (R_m) as stated here (C, not re-read for this note).

## 4. Can the step be repeated to physical scales?
- **Not with the stated hypotheses (V, arithmetic).** The effective coupling falls as beta_k = beta - (11/(3 pi^2)) log(L^k) (C, leading order). The step needs beta_k >= 2^500 (or 2^2000). When it stops, the physical scale is still e^((3 pi^2/11) 2^500) lattice units of that level away.
- **Better exponents do not change the picture (C).** The good/bad split needs beta_k delta^2 >> log beta_k. Near beta_k of order 1 there is no small parameter: E12 finds bad plaquettes (cut tr/2 <= -.5, blocks of side 8) percolating up to beta about 2.3.
- **Maxwell test.** Theorem 1 (V) and, as far as the summary shows, Dot's sections 1 to 3 (C) have U(1) counterparts, where beta_k does not run and the theory is massless at weak coupling. So repeating the step with only what is shared with U(1) cannot give an edge. The SU(2) input is the running, whose first coefficient Dot lists as open, and then a separate argument at beta_k of order 1.

## 5. Next pieces, smallest first
1. Dot: push the proof text of the gas (section 2 there).
2. (R_2), two copies sharing one output: the first case not covered by Theorem 1 with full strength.
3. The first nonabelian correction to the one-step stiffness; it is what separates SU(2) from U(1).

## Referee note
One fresh pass, Dec 30: density bound, Hessian identity, Theorem 1 and the arithmetic upheld. It broke my sentence that the m-copy law is reflection positive between blocks, and softened "exact missing estimate" to "sufficient". All fixes are in the text above.

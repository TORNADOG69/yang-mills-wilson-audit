# F31. The quadratic form of the full effective action at V = 1 has the SU(2) rate: stiffness beta - (11/(3 pi^2)) log L + O(1) (given input I, fixed kappa)
Lane F, Dec 30 2026. For F29's smoothed step at V = 1. Labels: V proved, V|I proved given input I of F30 (standard massive lattice polarisation, quoted), C conditional, OPEN. **Not a gap proof.** One step, weak coupling, textbook value.
Setting: SU(2), d = 4, L odd, beta >= 1, original Wilson measure on a torus of side (in cells) between C R_3 and exp(beta^c), R_3 = C (L/kappa)^a (log 2 beta)^2. (Theorem 1 is local and holds in infinite volume too; Theorem 2 does not follow there, because F24's decay stops at exp(beta^c).) S_eff = -log output density, S'' its second derivative at V = 1 (F27).

## 1. Statement
**Theorem 1 (V).** There are C, c, a such that for beta >= (C L/kappa)^a (log 2 beta)^a and any two unit vectors v, v' on single coarse links,
 **| S''(v, v') - beta K_1(v, v') - C_1(v, v') | <= C beta^(-1/2) (L/kappa)^a (log 2 beta)^a.**
K_1 is the classical form (F27), C_1 the one-loop form (F30).
**Theorem 2 (V|I).** For fixed kappa and L <= beta^c, for transverse v and all k allowed on the torus, k not 0,
 S''^(k) = beta K_1^(k) - (11/(3 pi^2)) log L |curl X_v|^2 + O(|k|^2), the last constant independent of L and beta.
As |curl X_v|^2 and K_1^(k) are both |k|^2 (1 + O(|k|^2)), the stiffness at long waves (|k|^2 <= 1/beta, which needs side >= C beta^(1/2)) is
 **beta_eff(L) = beta - (11/(3 pi^2)) log L + O(1).**
With L = beta^c the shift is of order log beta, so it is not hidden in the O(1). For U(1) the same proof gives beta + O(1).

## 2. Proof of Theorem 1
Notation of F24, F27: frames, link variables X (tree links 0), good event G, cutoff chi, eps = beta^(-1/2)(L/kappa)^a (log 2 beta)^a, |X| <= eps on the support of chi. Good region and cutoff now have radius 20 R_2 instead of R_2/2. V = 1 is good everywhere. Terms with 1 - chi or grad chi are at most beta^(-10) as in F27.
**Expansions.** On the support of chi, all with constants C L^a ((A4) of F29 holds for any fixed number of derivatives, by the same proof):
 H = beta [ (1/2) X.M X + T_3(X) + T_4(X) + O(eps^5) ] + h_2(X) + O(eps^4), h_2 the quadratic part of minus the log of the Haar density, remainders bounded together with their first derivatives;
 f_v = kappa beta [ v.A X + B_v(X, X) + D_v(X, X, X) + O(eps^4) ];
 Sc q_e = 1 - |A_e X|^2/2 + O(eps^3).
No linear terms: X = 0 is the minimum at V = 1.
**Orders.** Insert in S'' = kappa beta E[ sum v_e.v'_e Sc q_e ] - Cov(f_v, f_v'). With X of size beta^(-1/2), a term beta^j X^n has order beta^(j - n/2). The remainders contribute at most beta^(-1/2) times powers of L/kappa and log beta: for f, beta eps^4 . beta eps; for H, a relative eps^3 on terms of order beta. Also E f_v = 0 exactly (colour rotations), so Cov(f_v, f_v') = E[f_v f_v'] and no disconnected parts appear.
**Repeated integration by parts.** For a polynomial g in X near the supports,
 beta E[(M X)_l g] = E[d_l g] - E[(beta dT_3 + beta dT_4 + dh_2 + remainder)_l g] + O(beta^(-9)).
(For distant v, v' use the union of two balls.) Invert beta M on a ball of radius R_2/2 around l, zero outside; the boundary term is at most beta^(-10) (F27). So a factor X_l is replaced by
 (i) a contraction, or (ii) insertion of a vertex, each step moving the supports by at most R_2/2.
Each contraction removes two factors X and gives beta^(-1), so it keeps the order. Each insertion of T_3 raises the order by beta^(-1/2), of T_4 or h_2 by beta^(-1). All sums are over at most (C R_2 L)^(4 . 10) links and coefficients are at most (L/kappa)^a.
Start from the terms of S'' (leading order beta^1) and stop a branch when no X is left or when its order is beta^(-1/2) or lower. A branch has at most 10 steps. Every stopped branch with factors X left is bounded by |X| <= eps, that is by its order times powers of L/kappa and log beta.
Branches that end with no X have had an even total number of X, so their order is an integer power of beta. Hence
 S''(v, v') = beta a_1 + a_0 + O(beta^(-1/2)(L/kappa)^a (log 2 beta)^a), a_1, a_0 finite sums of Gaussian contractions.
(With one more order in each expansion the error becomes beta^(-1), since the new terms are odd. Not needed.)
**Identification.** a_1 and a_0 depend on beta only through the radius R_2. Fix the ball of radius 10 R_2 (X = 0 outside) and consider the finite-dimensional integral of e^(-beta' H - h) over |X| <= c in it, with beta' -> infinity. The same algebra gives beta' a_1 + a_0 + o(1) for its S''. Laplace's theorem for a non-degenerate minimum that moves smoothly with V gives
 -log int = beta' min H + (1/2) log det (second variation at the minimum, in left-invariant coordinates) + const + O(1/beta'), derivatives in V term by term.
Both are exact statements about the coefficients, so no uniformity in the ball is needed.
So a_1 = K_1 and a_0 = C_1, for the ball. The Haar term is accounted for by the left-invariant coordinates; the tree gauge has constant Jacobian. The ball may be replaced by the whole lattice at a cost beta^(-9), all propagators M^(-1) decaying like e^(-c m_0 dist/L^a). []

## 3. Proof of Theorem 2
E = S'' - beta K_1 - C_1 is translation invariant, even about link midpoints and annihilates pure gauges (each of the three does; C_1 on the torus differs from the periodised infinite-lattice form only by loops that wind around it, of size e^(-c side) and with the same symmetries). By Theorem 1 its entries up to distance R_3 are at most C beta^(-1/2)(L/kappa)^a (log 2 beta)^a; at distance d beyond R_3, up to exp(beta^c), all three pieces are at most beta^(-10) d^(-10) (F27, F29 Theorem 2, and Lemma 3 of F30 with input I for C_1).
So the sum over e' of (1 + dist^2)|E| is at most C beta^(-1/2)(L/kappa)^a (log 2 beta)^a <= 1 for L <= beta^c (larger a), and as in F27 section 3, |E^(k)| <= C|k|^2 on transverse v for k not 0. Insert F30's Theorem. That beta K_1^ = beta|k|^2(1 + O(|k|^2)) with constants independent of L is F30 section 5. []

## 4. Meaning
- For one step with L up to a small power of beta, the quadratic form at V = 1 of the exact blocked action of 4D SU(2) has, for long waves, the stiffness that asymptotic freedom predicts, with an error O(1) that does not grow with L. Everything is proved here except input I; constants depend on kappa.
- This separates SU(2) from U(1) in the true effective action (given input I), not only in a formal expansion.
- It is the textbook one-loop running. No claim of novelty: Balaban's papers contain, from memory and unchecked, a renormalisation-group analysis of this kind for his own averaging; no comparison or literature search was made.
- **What it does not do.** L is at most beta^c, so beta_eff differs from beta by O(log beta) only. To reach beta_eff of order 1 one needs about beta/log beta such steps (C: if every step behaves like the first), each starting from the previous effective action, with errors that add up to less than beta. With an O(1) error per step this would be consistent down to a large constant, not to order 1. That is restarting (OPEN), including the output near V not 1, bad clusters, and the irrelevant terms. A gap needs, beyond that, control at beta_eff of order 1.

## Referee note
One fresh pass, Dec 30: nothing broken. Theorem 1's error was claimed as beta^(-1), the expansions written give beta^(-1/2), which is enough for Theorem 2; corrected. The identification with Laplace's expansion, the far entries, the torus size and the claims were tightened as proposed. Toy checks (a 1D integral, one SU(2) link) agree with a_1 and a_0, Haar term included (f31/t2.py).

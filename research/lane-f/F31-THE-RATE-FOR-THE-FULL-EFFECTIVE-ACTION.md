# F31. The full effective action has the SU(2) rate: stiffness beta - (11/(3 pi^2)) log L + O(1)
Lane F, Dec 30 2026. For F29's smoothed step at V = 1. Labels: V proved, V|I proved given input I of F30 (standard massive lattice polarisation, quoted), C conditional, OPEN. **Not a gap proof.** One step, weak coupling, textbook value.
Setting: SU(2), d = 4, L odd, beta >= 1, original Wilson measure on a torus of side (in cells) between C R_3 and exp(beta^c), R_3 = C (L/kappa)^a (log 2 beta)^2, or infinite volume as a limit of these. S_eff = -log output density, S'' its second derivative at V = 1 (F27).

## 1. Statement
**Theorem 1 (V).** There are C, c, a such that for beta >= (C L/kappa)^a (log 2 beta)^a and any two unit vectors v, v' on single coarse links,
 **| S''(v, v') - beta K_1(v, v') - C_1(v, v') | <= C beta^(-1) (L/kappa)^a (log 2 beta)^a.**
K_1 is the classical form (F27), C_1 the one-loop form (F30).
**Theorem 2 (V|I).** For fixed kappa and L <= beta^c, for transverse v and all k allowed on the torus, k not 0,
 S''^(k) = beta K_1^(k) - (11/(3 pi^2)) log L |curl X_v|^2 + O(|k|^2), the last constant independent of L and beta.
As |curl X_v|^2 and K_1^(k) are both |k|^2 (1 + O(|k|^2)), the stiffness at long waves (|k|^2 << 1/beta) is
 **beta_eff(L) = beta - (11/(3 pi^2)) log L + O(1).**
With L = beta^c the shift is of order log beta, so it is not hidden in the O(1). For U(1) the same proof gives beta + O(1).

## 2. Proof of Theorem 1
Notation of F24, F27: frames, link variables X (tree links 0), good event G, cutoff chi, eps = beta^(-1/2)(L/kappa)^a (log 2 beta)^a, |X| <= eps on the support of chi. Good region and cutoff now have radius 20 R_2 instead of R_2/2. V = 1 is good everywhere. Terms with 1 - chi or grad chi are at most beta^(-10) as in F27.
**Expansions.** On the support of chi, all with constants C L^a ((A4) of F29 holds for any fixed number of derivatives, by the same proof):
 H = beta [ (1/2) X.M X + T_3(X) + T_4(X) + O(eps^5) ] + h_2(X) + O(eps^4), h_2 the quadratic part of minus the log of the Haar density;
 f_v = kappa beta [ v.A X + B_v(X, X) + D_v(X, X, X) + O(eps^4) ];
 Sc q_e = 1 - |A_e X|^2/2 + O(eps^3), and its cubic part has the form of a cubic polynomial.
No linear terms: X = 0 is the minimum at V = 1.
**Orders.** Insert in S'' = kappa beta E[ sum v_e.v'_e Sc q_e ] - Cov(f_v, f_v'). With X of size beta^(-1/2), a term beta^j X^n has order beta^(j - n/2). The derivative of H has the same count.
**Repeated integration by parts.** For a polynomial g in X near the supports,
 beta E[(M X)_l g] = E[d_l g] - E[(beta dT_3 + beta dT_4 + dh_2 + remainder)_l g] + O(beta^(-9)).
Invert beta M on a ball of radius R_2/2 around l, zero outside; the boundary term is at most beta^(-10) (F27). So a factor X_l is replaced by
 (i) a contraction, or (ii) insertion of a vertex, each step moving the supports by at most R_2/2.
Each contraction removes two factors X and gives beta^(-1). Each insertion of T_3 raises the order by beta^(-1/2), of T_4 or h_2 by beta^(-1). All sums are over at most (C R_2 L)^(4 . 10) links and coefficients are at most (L/kappa)^a.
Start from the terms of S'' (leading order beta^1) and stop a branch when no X is left or when its order is beta^(-1) or lower. A branch has at most 10 steps. Every stopped branch with factors X left is bounded by |X| <= eps, that is by its order times powers of L/kappa and log beta.
Branches that end with no X have an even total number of X, so their order is an integer power of beta. Branches of order beta^(-1/2) have an odd number of factors X: one more round of integration by parts turns them into order beta^(-1). Hence
 S''(v, v') = beta a_1 + a_0 + O(beta^(-1)(L/kappa)^a (log 2 beta)^a), a_1, a_0 finite sums of Gaussian contractions.
**Identification.** a_1 beta + a_0 are the first two terms of the formal Laplace expansion of -d_v d_v' log of the integral of e^(-H) over the X in a ball of radius 10 R_2 (zero outside), up to beta^(-9): the same algebra applies to that finite-dimensional integral. For such an integral with non-degenerate minimum at X = 0, minimum moving smoothly with V, Laplace's theorem gives
 -log int = beta min H + (1/2) log det (second variation at the minimum, in left-invariant coordinates) + const + O(1/beta), and the derivatives in V may be taken term by term.
So a_1 = K_1 and a_0 = C_1, for the ball. The Haar term is accounted for by the left-invariant coordinates; the tree gauge has constant Jacobian. The ball may be replaced by the whole lattice at a cost beta^(-9), all propagators M^(-1) decaying like e^(-c m_0 dist/L^a). []

## 3. Proof of Theorem 2
E = S'' - beta K_1 - C_1 is translation invariant, even about link midpoints and annihilates pure gauges (each of the three does). By Theorem 1 its entries up to distance R_3 are at most C beta^(-1)(L/kappa)^a (log 2 beta)^a; beyond R_3 all three pieces are at most beta^(-10) (F27, F29 Theorem 2, and Lemma 3 of F30 with input I for C_1).
So the sum over e' of (1 + dist^2)|E| is at most C beta^(-1)(L/kappa)^a (log 2 beta)^a <= 1 for L <= beta^c, and as in F27 section 3, |E^(k)| <= C|k|^2 on transverse v for k not 0. Insert F30's Theorem. []

## 4. Meaning
- For one step with L up to a small power of beta, the exact blocked action of 4D SU(2) at V = 1 has the stiffness that asymptotic freedom predicts, with an error O(1) that does not grow with L. Everything is proved here except input I.
- This separates SU(2) from U(1) in the true effective action, not only in a formal expansion.
- It is the textbook one-loop running. No claim of novelty: Balaban's papers contain a renormalisation-group analysis of this kind for his own averaging; no comparison or literature search was made.
- **What it does not do.** L is at most beta^c, so beta_eff differs from beta by O(log beta) only. To reach beta_eff of order 1 one needs about beta/log beta such steps, each starting from the previous effective action, with errors that add up to less than beta. That is restarting (OPEN), including the output near V not 1, bad clusters, and the irrelevant terms. A gap needs, beyond that, control at beta_eff of order 1.

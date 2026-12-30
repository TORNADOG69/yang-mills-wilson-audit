# F37. The screening half of "screen, then mix" holds for SU(2) on the scale beta^(1/4), from every start, with constants independent of beta
Lane F, Dec 30 2026. Input for F36's Theorem 2. Labels: V proved, C conditional, OPEN. **Not a gap proof.** Weak coupling, a scale far below the physical one. Uses F2 (Prop. E, filling with exponent 3/4) and F5 Lemma 1.
Setting: SU(2), d = 4, Wilson measure, beta >= beta_0. l_0 = beta^(1/4) (rounded), fixed grid of blocks y of side l_0, S_y = action (sum of 1 - Re U_p) of the plaquettes meeting y. V = cube of side L l_0, L >= C.
**Dynamics.** Each translate of V by a FINE lattice vector is resampled given its exterior at rate l_0^(-4), so at rate 1 per block volume. (F36's proof is unchanged: only rates per block enter.) "Deep": y at distance >= 2 l_0 from the boundary of V; "shallow": within 2 l_0 of it. Per unit time y sees at least L^4 - C L^3 deep and at most C L^3 shallow updates.
**Theorem (V).** For every eps > 0 and L >= C there are G = G(eps), T_0 = T_0(eps, L), independent of beta, such that from EVERY starting configuration, for all blocks y and all t >= T_0,
 **P( S_y(t) > G ) <= eps** (beta >= beta_0(eps)).
This is what step (a) of F36's Theorem 2 needs, with "good" := S_y <= G.

## Proof
**1. Deep updates (F2, F5).** For every exterior, a deep y has S_y <= G_0 = C after the update except with probability eps_1 = C e^(-c beta). (Theorem 2 of F2 with 1/beta in place of its logarithm, n = 2 l_0: n^4/beta <= C.)
**2. Shallow updates.** Let U be the field before the update and suppose S_z <= G for all blocks z within 20 l_0 of y. Fix eta > 0.
 *(a) The wall is good for most positions.* The position of V does not depend on U. Let F_h be the hyperplane slices, parallel to a face of V, that meet Q = the cube of radius 10 l_0 about y. The sum over h of the action of F_h in Q is at most C G. So the faces of V near y carry in Q at most action C G/(eta l_0), except for a fraction C eta of the shallow positions.
 *(b) Filling up to the wall.* For rho in [4 l_0, 8 l_0] put W_rho = V cut with the cube of radius rho about y. This is a box whose sides lie between rho/4 and 3 rho (V is much larger, and y is within 2 l_0 of its faces). Prop. E holds for such boxes with other constants: its proof uses charts at faces, edges and corners and the radial projection, all of them bi-Lipschitz with universal constants.
  The boundary of W_rho consists of pieces of the faces of V, action <= C G/(eta l_0) by (a), and of inner faces, whose plaquettes are new in the layer from rho - 1 to rho. With E(rho) = action of W_rho after the update and D_rho = E(rho) - E(rho - 1), F2 (3.1) in the form of F5 Lemma 1 gives, for all rho in the range and off an event of probability eps_1,
   E(rho) <= C [ 1 + (rho D_rho + C G/eta)^(3/4) + rho^4/beta ] <= C (rho D_rho)^(3/4) + C A, A = 1 + (G/eta)^(3/4).
 *(c) Recursion.* As in F2 section 2 (i): if E(4 l_0) > 2 C A, then E > 2CA on the whole range and rho D_rho >= c E(rho)^(4/3), so E(rho)^(-1/3) grows by at least c/rho per step downwards, which over the range gives E(4 l_0) <= C. So E(4 l_0) <= C A in all cases.
 Hence after a shallow update, except with probability eps_1 and except for a fraction eta of the positions,
  S_y <= (old part outside V) + (new part) <= G + C (1 + (G/eta)^(3/4)) =: Phi_eta(G).
 A shallow position may also leave y untouched; then S_y is unchanged.
**3. Levels.** G_(j+1) = Phi_eta(G_j), G_0 = C. Let m_j(t) = sup over y of P(S_y(t) > G_j). By 1 and 2, with rates per block,
  m_(j+1)' <= -(L^4 - C L^3) m_(j+1) + L^4 eps_1 + C L^3 (eta + eps_1 + C m_j).
 With m_0 <= 1: after a time C J/L^4 . log(L/eps), m_J <= (C/L)^J + C(eta + eps_1). Take eta = eps/(4C), J with (C/L)^J <= eps/4, then beta_0 with C eps_1 <= eps/4. G := G_J depends on eps and J only. []
**Where the exponent 3/4 < 1 is used:** only through F2, for deep updates and in step (c). The levels would work with any finite Phi. For U(1) step 1 fails: a constant flux in the exterior passes through (F2 Prop. 3 and its remarks on fixed block side).

**Second form, for L exponentially large in beta (V, referee).** G above is of order J^4 eta^(-3) with eta ~ eps, so for eps = L^(-C') with L = e^(a beta) it exceeds the trivial maximum S_y <= C l_0^4 = C beta and says nothing. Drop eta instead: a wall piece carries at most C G, so rho x (wall action) <= C l_0 G, and keep tau = 1 + C log(1/eps)/beta in F5 Lemma 1. Then G_(j+1) = G_j + C(tau + (l_0 G_j)^(3/4)), J is bounded for eps = L^(-C'), and
  **G <= C(tau + beta^(3/4))**, far below beta. This covers block numbers up to the physical scale, but G now grows with beta.

## What it gives in F36
- For fixed L and delta and beta >= beta_0(L, delta), F36's (S) can be replaced by this theorem at blocks of side beta^(1/4), provided (M) is read as follows: for every offset of V against the block grid; "good exterior" = the frozen plaquettes of each block have action <= G; disagreements are counted on blocks meeting V, and only the (L - 1)^4 blocks inside V count as healed. Then decay would follow from (M) alone (V as an implication).
- **But at fixed L and large beta (M) is expected to be false (C):** L blocks of side beta^(1/4) are far smaller than the correlation length, and the field there is nearly massless. With L up to the correlation length one is in the second form, where F16's checkerboard wall (action of order beta^(3/4) per block) is no longer excluded.
- **So on this scale screening is proved but does not help with the gap.** It has to be carried to larger scales, with goodness on every scale: F38.
- Not proved here: failure for the U(1) Gibbs measure at fixed block side (C).

## Referee note
One fresh pass, Dec 30: Theorem upheld with small corrections. The first version's last section was wrong for exponentially large L (G exceeded the trivial bound); the second form and the reading above are the referee's.

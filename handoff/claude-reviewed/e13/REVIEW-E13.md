# Referee on E13 (Dec 30, one pass, hostile)
**Verdict: main conclusion stands (the comparison cannot carry the gap; the edge does). No broken proof. Two wrong statements (fixes 1, 2), one gap in the chain (3), one redundant row (4), the rest is wording. check_e13.py reproduces the table; extra runs marked R.**

| item | result |
|---|---|
| Sec. 1: G_C' = M, G_C0 = L, D - E = M - L, direction, D, E >= 0 | OK. R: one mode at finite P, to 1e-41 |
| Density, determinant, 2N+2 atoms | OK as mathematics; see fix 8 |
| Prop. 1 | OK given E_N -> 0; not uniform in N, t, kappa (fix 5) |
| Maxwell comparator | OK: free transverse modes, right three cuts, entrywise product valid (independent, mean-zero factors). R: P = 128 gives E/D = 2.1e-6; 1.6 and .31 reproduced |
| Lemma 2 | OK for the edge only; its corollary on refuting a gap is wrong (fix 1) |
| One source vs M228 sec. 5 | No contradiction: N or t replaces support R. Holds for the shear itself, not for a fixed approximant (fix 3) |
| Constant .23 ln(1/(1-c))/delta | OK given H-a, H-d, H-e |
| Prop. 3 | OK; eps_j < 1 is automatic when m(t_0) > 0 |
| Prop. 4 | Proof OK, c = 2^{theta-1} m(t_0) t_0^{1-theta}/theta. "Strictly weaker" needs "for large j" (fix 6) |
| Headline NO | Right strength for the comparison alone; "change of variables, not a gain" is too strong (fix 7) |

## Fixes, exact wording
1. **Wrong (sec. 3).** m_src <= something positive never refutes a gap. Write: "Measurements at finite reading can rule out a gap larger than a given value. They can neither prove nor refute that some gap exists."
2. **Wrong (sec. 7, Maxwell test).** A good candidate has a hypothesis that fails in Maxwell and then says nothing there. Write: "Ask which hypothesis fails in free Maxwell. If all of them hold there, the estimate can give at most D_00/M_00 = p delta/t at late t: more means an error, and no more means it cannot reach the edge. A useful candidate must use a hypothesis that Maxwell violates."
3. **Gap (sec. 3, sec. 4 H-b).** The edge of a bounded approximant B is not the shear's edge, and E1 needs the stress tensor's. Add: "c must hold for the shear itself, or be the same for a sequence of approximants B_k converging to it in L^2 at the reading. An edge for one fixed B says nothing about m_*."
4. **Redundant (sec. 4).** m(t) >= m_0 (equivalently L <= (1-c)M) gives the result without H-b and H-c; "equivalently" in the EDGE row already uses H-c. Write in H-c: "needed only if the edge is proved through D_N; E_N <= (1 - kappa) D_N is then enough, with 1 - c replaced by 1 - kappa c."
5. Prop. 1: "for every kappa < 1, N and t there is P_0(kappa, N, t) such that E_N <= (1 - kappa) D_N for P >= P_0 (mesh limit first). P_0 is not uniform." In the intro replace "After the period limit it becomes automatic" by "Given Dot's input E_N -> 0 it becomes automatic after the period limit".
6. Prop. 4: assume the inequality "for all j >= j_0". From a fixed t_0 a gap does not imply it (R: atoms at E = 1, 100 with weights 1e-6, 1: m(.2)/m(.1) = .013). Add the example: "d nu = e^{-1/E} dE on (0,1) has no gap, S ~ exp(-2 sqrt t), and m(2t)/m(t) -> 2^{-1/2} > 1/2." (R: .673, .689, .702, .707.)
7. Sec. 2: "It is a change of variables: equivalent to the source gap, so not weaker, though a conditional variance may be easier to bound from below." Sec. 3: "carry the same information *about the edge*" (all moments fix all of rho).
8. Sec. 1, atoms: Dot's text matches degrees <= N with N+1 atoms, which is correct as written. Say "for the pair M_N, L_N the degree is 2N+1, so 2N+2 atoms", not a correction of Dot.
9. Sec. 5, last paragraph: "fall more slowly than" is too strong. Write: "or stay above const delta/t^{1-theta} for some theta > 0". This gives the stretched exponential directly; it is not the same as Prop. 4's inequality.
10. Sec. 5: "What a massless theory does" -> "What a power tail does"; other gapless measures have other eps_j. Add that beating halving gives only Prop. 4; the gap needs sum eps_j < oo.
11. Sec. 2, order of limits: the .31 is N = 0, tau = P/4 (source midway between the cuts); say so, it is not a growing-N effect. At tau = 4, N = 2, P = 32, mass 1 gives .013.
12. Sec. 6: "the one known mechanism" -> "the standard mechanism". "Would give the edge" rows stay C.

## Not checked
Dot's inputs (H-b, H-c, balanced reflection for the filtered source), B74/ed425af, E1's proof (statements only), M221, X91, F15, F16, E7, thermal curvature at large volume, whether Dot's registered skew source is the low-ball shear of E1. The comparator is a smeared Gaussian field, not the Wilson shear.

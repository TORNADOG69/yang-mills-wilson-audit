# Audit of Dot's exact local count source and common collars (062d10a, items 3 and 4)
(Jan 1) **Not a gap proof. Working note, not refereed yet.** V = proved here, N = numerical, C = expected, GUESS.

**Result in short.**
1. **Item 3 is right (V by re-derivation; checked exactly on a small graph in U(1) and SU(2)).**
2. **Item 4 is right under its patch condition (V).** The cancellation itself needs no factorization; the variance bound does.
3. **What is left, the signed covariance b - a, is weaker than the box test. It follows from the test, and in the Gaussian model of U(1) it goes to 0 like 1/n while the test fails (N, with a counting argument).** So it controls the normalization of the projection and says nothing about the gap.

## 1. Item 3
*Re-derivation.* Expand exp(alpha H_e) on every seam bond and integrate the spins with the pairing formula: each vertex of degree 2m gives 1/(n_c (n_c+2) ... (n_c+2m-2)) times the sum over pairings, and each closed loop gives the trace of its rotation, n_c s_A s_B in SU(2) and 2 cos(theta_A - theta_B) in U(1). Choosing j ordered copies on the four bonds turns 1/n_e! into 1/(n_e - j)!, the loops are unordered (1/j!), and the vertex factors change by 1/prod_(l<j)(n_c + 2m_v + 2l). This gives Dot's A_j(m) and the removal identity. The projected kernel replaces L(st) by L(s)L(t)/L(1), s^k = 1 - (1-s)H_k(s), and the difference is (1-s)(1-t)H_cov as stated. The indicator "no detached loop" is sum_j (-1)^j binom(k,j). A bounded function of the local degrees is inserted exactly by replacing the exponentials of the star bonds. The bound exp(2 alpha |E_p|) follows from |H_e| <= 1.
*Independent calculation.* Graph: the 4-cycle with one diagonal, random links A, B, all orders up to alpha^8. Left side: all 105,917 pairings enumerated, loops traced, detached loops counted, the fibre projected. Right side: the local form, with the spin integrals done by exact quadrature over a finite group (24 angles in U(1); the 120 elements of the binary icosahedral group in SU(2), exact to degree 11), no pairings used.
| coefficient | K at alpha^2, 4, 6, 8 | K - K_P at alpha^4, alpha^8, graph sum | local form |
|---|---|---|---|
| SU(2) | agree to all 8 digits | .00443409, .00012132 | .00443409, .00012132 |
| U(1) | agree to all 8 digits | .12421822, .00388567 | .12421822, .00388567 |
The leading coefficient over d_A d_B is 1/64 = M/alpha^4, as Dot has it. *Second case:* two plaquettes sharing an edge (6 vertices, 7 bonds, so both stars overlap), with the center sign -1 on two bonds of p and one bond of the neighbour. 142,914 pairings. K agrees at every order, and K - K_P at alpha^4, alpha^8 is .00138574, .00016616 in SU(2) and .15204922, .03795796 in U(1), the same from the graph sum and from the local form (count_check2.py). *Not tested:* an odd number of center signs on p itself; there s_A s_B changes sign and the projection has to be defined with that sign.

## 2. Item 4
Let H be all variables outside the private patch interiors. If the likelihood of the long book relative to the short one depends on H only, then E_short[F (L-1)] = E_short[E(F|H)(L-1)]. That is the tower property and nothing more is used. L depends on H only if both books contain the same collar with the same actions around every private interior; then the private law given H is the same in both. This is Dot's support condition: no omitted link or plaquette touches an interior, and the star of p (all bonds at its four vertices) lies in interior plus H. The bound E Var(F|H) <= sum E|F_p|^2 needs in addition that the interiors share no action term, so that they are independent given H. Both are met for a large enough fixed stride. At positive density of marks with overlapping stars the second fails, and a dependency graph costs a constant.

## 3. What remains, against the table
b - a = Cov_short(E[F|H], L_c), F = sum_p d_A d_B G_p (first order in the projections).
- **It follows from the box test (V).** By our lemma |b - a| <= 1 - e^(-z), so z <= .022 gives |b - a| <= .022 for the exact a, b.
- **It does not give the box test.** In free Maxwell with a seam of strength alpha = 4 and beta = 2 + .37 log n, take the leading U(1) mark f_p(A) f_p(B), summed over all plaquettes of the seam:
| n | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| sum of the change between the two books | -3.13 | -.396 | -.115 | -.0446 | -.0191 |
| times n | -12.5 | -3.2 | -1.85 | -1.43 | -1.22 |
| z of the same Gaussian books | 7.31 | 3.12 | 2.36 | 2.11 | 2.02 |
 The sum goes to 0 like 1/n and z goes to 1.94. Reason: the change of a local field square between two periods is of order (1/n)^4 and there are n^3 plaquettes. So in the table this route is **D** in column U (N): true where the test fails.
- **Use.** It makes the projection onto fewer counts harmless, after which the whole test is still to be done for the projected kernel.
- **GUESS for SU(2).** The same counting gives b - a of order 1/n at fixed physical size. Proving it needs control of the theory at the physical scale, but no gap.
**So the signed covariance should not get more work as a route to the gap.** The order-one seam itself (Dot's zero mode) is another matter and is not judged here.

## 4. Loose ends for the next reader (trace anomaly; nothing claimed)
- *Identity (V).* S the Wilson action: d z/d beta at fixed n = <S> on (2n)^4 minus 2 <S> on n x (2n)^3. Up to the lattice beta function this is the difference of plaquettes that lattice thermodynamics calls the interaction measure, and integrating it over beta gives the pressure (the integral method, known since about 1990; e.g. hep-lat/9410014). In infinite spatial volume z = 16 p/T^4 with T = 1/(na). So "the trace anomaly summed from strong coupling" is the box test in other words.
- *Candidate that is not a rewording (GUESS).* A lower bound d z/d beta >= kappa > 0 wherever z >= .022 and beta <= K_0 log n + k log log n + C, together with z <= Z_0 at one fixed small physical size. Then z <= .022 after lowering beta by Z_0/kappa, a fixed change of physical size. The first part fails in the Coulomb phase, where z is constant; the second is where running with a bounded total error enters. No method is known for kappa; even the sign of dz/dbeta is not proved as far as we know.
- *Numbers (N), n = 2 (folder local-count-source-audit):* in SU(2) dz/dbeta is positive within errors at all 18 couplings, 39.8 at most near 2.1, 2.3 at 3.0, .48 at 6.0. In U(1) it is negative between 1.0 and 1.05. So the sign is not a general fact.

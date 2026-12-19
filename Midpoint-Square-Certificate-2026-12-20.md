# Sharper same-period bound on omega_delta(0): the square (Christoffel) certificate

Labels: PROVED (full argument here), CHECKED (script + output in this branch), STANDARD (cited, not re-derived), GUESS.
Setting as in Small-Delta-Weight-2026-12-20.md: one even period P, H = P/2, reversible PSD transfer K (E_0 = 0),
Hermitian source S, B(t) = Tr(K^{P-t} S K^t S)/Tr K^P for integer t in [0, P], F(t) = B(t-b)+B(t+b)-2B(t),
omega_delta(0) = (sum_{|Delta|<delta} phi) / (sum phi) = F_small(H)/F(H).

## 0. Result in one paragraph
Lemma MP is the degree-0 member of a family of moment certificates. It is applied to the measure mu behind B(H),
which carries the near-diagonal and Delta = 0 atoms with full weight. The fix: apply the certificate to the F-measure
nu = 4 sinh^2(b Delta/2) mu (so Delta = 0 atoms drop out and near-degenerate ones keep their (b Delta)^2 factor), and use
a degree-2r square that vanishes near the dominant large-Delta atoms. Theorem SQ is valid for every PSD reversible model
and uses only the integer readings B(t), t in [0, P]. On the Z2 toy (3x3 and 4x3, beta in {0.3,...,1.0}, P <= 60) it is never below
the true omega_delta(0) and is within a factor 10 of it in 40 of 84 rows (worst factor 5e18), while MP stays at 0.07 to 0.64.
Prop AT: for any fixed finite model the optimum is <= C * omega_delta(0) with C independent of P.
Prop OPT: no same-period bound can be exact at a fixed P. The explicit pair in Sec. 5 shows this.

## 1. Representation. PROVED
(i) With x = H - t: B(H-x) = sum_{ij} rho_ij cosh(Delta_ij x) =: int cosh(Delta x) dmu(Delta), for |x| <= H, where
mu = sum rho_ij delta_{|Delta_ij|} >= 0, rho_ij = e^{-H(E_i+E_j)} |S_ij|^2 / Tr K^P. (Spectral theorem for K = K^* >= 0;
zero eigenvalues drop out; |S_ij|^2 = S_ij S_ji >= 0 because S is Hermitian; symmetrise i <-> j.)
(ii) F(H-x) = int cosh(Delta x) dnu(Delta) for 0 <= x <= H-b, with nu = 2(cosh(b Delta)-1) mu = 4 sinh^2(b Delta/2) mu.
The readings used are B(t) for t in [H-x-b, H-x+b], which lies inside [0, P]. Because M(y) = B(H-y) is even in y,
the identity holds for x < b too. Delta = 0 atoms have nu-weight 0. An atom at small Delta has
nu/mu = (b Delta)^2 (1 + O((b Delta)^2)).
(iii) cosh(k Delta) = T_k(z), with z = cosh(Delta) in [1, inf) and T_k the Chebyshev polynomial. Also T_j T_k = (T_{j+k} + T_{|j-k|})/2.
So F(H-k), k = 0..H-b, are exactly the first H-b+1 Chebyshev moments of nu on [1, inf).

## 2. Theorem SQ (square certificate). PROVED
Let 0 <= 2r <= H-b, R(z) = sum_{k=0}^r c_k T_k(z) real, z_delta = cosh(delta), and ell = inf_{1 <= z < z_delta} R(z)^2 > 0.
Define the same-period Gram matrix G_jk = [F(H-j-k) + F(H-|j-k|)]/2 for j, k = 0..r. Then

    omega_delta(0) <= c^T G c / (ell * F(H)).

Proof. By (iii), c^T G c = int R(cosh Delta)^2 dnu. Also nu_small = int_{Delta<delta} dnu <= int_{Delta<delta} (R^2/ell) dnu,
and that is <= int (R^2/ell) dnu because nu >= 0 and R^2 >= 0. Divide by nu_total = F(H). QED.
Corollary SQ-f. PROVED. For real nodes q_1..q_r > z_delta, R_f(z) = prod_i (q_i - z)/(q_i - z_delta) has each factor >= 1
on [1, z_delta], so ell = 1 and omega_delta(0) <= int R_f^2 dnu / F(H), again a fixed linear combination of readings.
Remarks. PROVED. (a) min(MP, SQ) is valid. MP is the certificate Q = const applied to mu, and it cannot see the
(b Delta)^2 factor. SQ applies to nu, where Delta = 0 atoms are invisible and small-Delta atoms enter with weight
nu(Delta) <= (b Delta)^2 cosh(b Delta) mu(Delta). (b) Heavy weight at very large Delta cannot hide: the bound is an upper bound
on omega and not a lower bound on 1 - omega, and every atom's R(z_a)^2 * phi_a is inside the reading c^T G c.
This is why it avoids the failure of the 3-reading certificate (1 - omega_0 >= (A - h)_+^2/M2). (c) Any c is allowed,
including one computed from the data.

## 3. Prop AT (asymptotic tightness for a fixed finite model). PROVED
Fix the model (energies are independent of P, and only the atom weights depend on P). Let q_1 < ... < q_N be the distinct
values cosh(Delta) of nu-atoms with Delta > delta (assume no atom at Delta = delta exactly). For every even P with
H >= 2N + b, inf over R of the bound in Theorem SQ is <= C * omega_delta(0), where C = prod_a ((q_a - 1)/(q_a - z_delta))^2.
Proof. Take R = R_f with nodes q_a. It vanishes on every large atom, so int R^2 dnu = int_{small} R^2 dnu <= (max_{[1,z_delta]} R^2) nu_small,
and max R^2 = R(1)^2 = C. QED.
By contrast, if B(H) is dominated by atoms at one Delta* > delta, then MP -> (cosh b delta - 1)/(cosh b Delta* - 1) > 0.
C depends on the model and is huge when N is large, and N grows with volume. So Prop AT says nothing about the ordered
limits of #64/#210 (see Sec. 6).

## 4. Toy test. CHECKED
Files: check_midpoint_square_certificate_20261220.py (output checker_output.txt, 84 rows), check_midpoint_square_crosscheck_20261220.py (out_crosscheck.txt).
Model: exact 2+1D Z2 transfer from sector_data. The computed spectral data (E, S_eig) are taken as the exact model, so
the inequality is tested for a genuine PSD reversible model. b = 1, delta = m_s/2.
Nodes: c is the Christoffel minimiser of c^T G c with R(z_delta) = 1. G is built in mpmath (dps 160) from readings of a
copy of nu binned at width 1e-3 in Delta. This only chooses c, and validity does not depend on it. Variant (f) keeps the real
roots > z_delta. Every r <= (H-b)/2 is tried and the minimum is kept. ell is the exact minimum of R^2 over endpoints and
the real roots of R and R'. If a root of R lies in [1, z_delta], that r is discarded.
The numerator is evaluated as the positive sum over exact atoms, sum_a phi_a R(z_a)^2 (product form), which is the same
number as c^T G c. Readings-only cross-check (3x3, beta 0.7, P 20, r 4): c^T G c from raw mp readings of all 165k pairs is
1.1380260812e-13, against 1.138026073e-13 atom-side (relative difference 7e-9, from the double Chebyshev evaluation).
Readings perturbed at relative 1e-8 shift the bound by 3%; at 1e-12 the shift is negligible.
Result: no row has SQ < omega_true (0 VIOLATION). min(MP, SQ) / omega_true ranges from 1.13 to 4.6e18 (4x3, beta 1.0, P 60); 40 of 84 rows are within a factor 10.

| lattice beta | P=20: omega / MP / SQ          | P=60: omega / MP / SQ          |
|---|---|---|
| 3x3 0.3 | 2.9e-16 / 7.1e-2 / 1.5e-15 | 4.1e-36 / 7.1e-2 / 4.4e-32 |
| 3x3 0.5 | 8.3e-7 / 1.4e-1 / 1.1e-6   | 6.8e-14 / 1.4e-1 / 8.9e-14 |
| 3x3 0.6 | 2.7e-3 / 1.7e-1 / 3.0e-3   | 6.8e-5 / 1.7e-1 / 7.8e-5   |
| 3x3 0.7 | 4.9e-8 / 2.9e-1 / 1.7e-4   | 3.4e-22 / 5.3e-1 / 1.2e-21 |
| 3x3 0.8 | 2.0e-9 / 2.7e-1 / 6.0e-5   | 1.1e-27 / 3.1e-1 / 7.5e-26 |
| 3x3 1.0 | 2.2e-14 / 1.5e-1 / 2.6e-5  | 2.4e-42 / 1.7e-1 / 2.5e-25 |
| 4x3 0.3 | 2.8e-16 / 7.1e-2 / 3.3e-15 | 6.8e-36 / 7.1e-2 / 1.2e-30 |
| 4x3 0.5 | 1.9e-6 / 1.5e-1 / 2.7e-6   | 1.2e-12 / 1.5e-1 / 1.7e-12 |
| 4x3 0.6 | 9.5e-3 / 2.0e-1 / 1.2e-2   | 2.6e-3 / 1.9e-1 / 3.4e-3   |
| 4x3 0.7 | 1.3e-7 / 5.0e-1 / 6.0e-4   | 2.6e-21 / 6.4e-1 / 9.1e-21 |
| 4x3 0.8 | 4.3e-9 / 3.2e-1 / 7.9e-5   | 2.2e-26 / 3.3e-1 / 1.2e-25 |
| 4x3 1.0 | 2.5e-14 / 1.7e-1 / 5.3e-5  | 1.1e-41 / 1.7e-1 / 5.3e-23 |

At P = 8 (r = 1 only) SQ is weak and exceeds MP in 2 of 12 rows (4x3, beta 0.8: 0.247 vs 0.237; 4x3, beta 1.0: 0.157 vs 0.136).
SQ is at or below MP in every row with P >= 12. The SQ/omega gap grows at beta >= 0.8: many distinct atoms need
more nodes than r <= 14 allows (consistent with Prop AT's N).
Correction to the brief (CHECKED, explore.py): near beta = 0.7, MP's looseness is **not** from near-diagonal pairs. At 3x3,
P = 60, 98.9% of B(H) sits at |Delta| in [1.5, 2): the transition 0.3215 -> 1.9236 inside a winding sector, Delta = 1.602,
between delta = 1.227 and m_s = 2.455. Pairs with |Delta| < 0.1 carry about 1e-21 of it. At 4x3 it is 0.2403 -> 1.5343
(Delta = 1.294, 99.99%). These channels outweigh the vacuum signal because E_i + E_j < m_s. MP's limit
(cosh(b delta) - 1)/(cosh(b Delta*) - 1) = 0.54 and 0.64 matches the table.

## 5. Limits of any same-period bound
Prop R (realisability). PROVED. Any finite positive atomic measure mu on (0, inf) comes from a PSD reversible model of the
required form. Take K diagonal with a unique even vacuum (E = 0) and odd states |a> at E_a = Delta_a. Set
S = sum_a s_a(|0><a| + |a><0|), which is odd under the reflection (+1 on the vacuum, -1 on each |a>) with <0|S|0> = 0.
Choose s_a^2 = rho_a Z e^{H Delta_a}/2 (review fix: mu sums ordered pairs, so each atom appears twice). An atom at Delta = 0 needs a degenerate opposite-parity pair at some E_c > 0.
Prop OPT. PROVED (weak direction). The best possible bound from the readings B(t), t = 0..P, is the moment-problem value
V*(P) = sup{nu_small/nu_total : mu >= 0, int T_k(cosh Delta) dmu = B(H-k), k = 0..H}. Every polynomial majorant (MP, SQ)
is >= V*(P). Equality for the best majorant of degree H on [1, inf) is STANDARD (Karlin-Studden / Isii duality), not rechecked.
Explicit pair. CHECKED (check_midpoint_square_pair_20261220.py, out_pair.txt). P = 4, b = 1, delta = 1. Model A has atoms at Delta = 0.6224 and
1.7627. Model B has atoms at 1.05 and 1.9917. Both give B(t) = (18.88, 4.2, 2.0, 4.2, 18.88) (difference 7e-40), but
omega_A = 0.0909 and omega_B = 0. MP = 0.4937 for both. Generic version, PROVED: a mu with more than H+1 atoms in general
position has a kernel direction of the moment map that keeps mu >= 0 and changes nu_small. So no exact formula exists at
fixed P, and V*(P) > omega in general. The gain from Theorem SQ comes from P growing, which adds Chebyshev moments.

## 6. What is still open
- Ordered limits. GUESS: with volume first, nu above delta becomes a continuum on [Delta_1, inf). The optimal R then
  behaves like a weighted Chebyshev polynomial on that support. The bound should be about omega + exp(-2r g), with g the
  Green's function of the support at z_delta, provided Delta_1 > delta with a volume-uniform margin. That margin is
  exactly a gap-type input, so this route still needs something like the #210 watchpoint control. It does not replace it.
- Noise. CHECKED in one case (Sec. 4): the certificate is a cancelling linear combination, so readings need relative
  precision of roughly omega_bound / (sum |c_j c_k| G_jk / F(H)). Monte Carlo readings would need an error-aware version
  (replace G by G - E with an error ellipsoid). Not done.
- Not computed: the primal V*(P) on the toy, so how far SQ sits from the true optimum is unknown where SQ/omega >> 1.

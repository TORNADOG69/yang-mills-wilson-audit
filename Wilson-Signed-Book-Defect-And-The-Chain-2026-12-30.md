# E17: Dot's signed book defect against E_N: not the same number, one sign is enough, and it is Dot's sign (Dec 30)
Labels V / C / N. **Not a gap proof. One fresh hostile referee (holds, wording only). Own numerical checks pass.** Input: Dot's text of 09:25 UTC Dec 30 (relayed; not yet on the shared branch), STATUS-DOT 6b681d7, E13, E16.

## 1. Is Delta = D - L the same object as E_N? No
| | Dot's Delta | E13's E_N |
|---|---|---|
| base cut | balanced (x,y), period P = 2H | short arc I = (s,H), period P |
| moved cut | the NEAR cut goes from x to z, d away from the source; y fixed; new arcs H+d (source side), H-d | the FAR cut goes from H to H+s; near cut fixed |
| compared with | the balanced reading at period P + 2d, times R = Z_{P+2d}/Z_P | the balanced reading at C', period P |
| formula | Delta = (1/Z_P)|T^d M|^2 - |P_(z,y) f|^2 = E[(b^2 - ab) r r^T] | E_N = G_I - G_C' |
| sign | either | always >= 0 |

Both are "same function of the cut fields, two neighbouring periods" differences, and both are controlled by the same scalar chi = Z_{P+2d}Z_{P-2d}/Z_P^2 - 1. Dot's formula and both sign statements check (V; 1500 random chains).

## 2. Which side does the chain need? One side, Delta <~ 0
**Proposition 1 (V).** Suppose, for the source f with F = |P_(x,y) f|^2, that D >= c F and Delta <= eps F. Then L >= (c - eps) F, that is
R * S_{P+2d}(t + 2d) <= (1 - c + eps) S_P(t), S_P(t) = the balanced two-point reading.
After the period limit with R -> 1 this is the edge condition for f, if it holds along t_k -> oo with one c. **So only an upper bound on Delta is needed, and Delta <= 0 is exactly the useful sign.** A negative Delta of any size does no harm.
- In E13's version the error has the bad sign: M - L = D_N - E_N with E_N >= 0, so there E_N must be shown small. **Dot's cut pair is the better one for the chain.**
- What Dot's version still needs instead: R = Z_{P+2d}/Z_P -> 1 (thermal energy times d goes to 0). True at fixed lattice and space (V); C/d-over-P in Maxwell on a torus (C); open for mesh first.
**Proposition 2 (V).** If |r| <= M, then Delta <= M^2 sqrt(chi). *Proof.* Delta = R E_{P+2d}[r^2] - E_P[r^2] <= E_{P+2d}[r^2] - E_P[r^2], since R <= 1, and the cut laws K_{H+d}^2/Z_{P+2d} and K_{H+d}K_{H-d}/Z_P have chi-square distance chi. [] For f bounded by M, r is a conditional expectation of f, so |r| <= M.

## 3. The exact-sign criterion and the skew source
- **For a continuous nonzero r with r(z,z) = 0 both exact criteria are impossible (V).** One-endpoint amplitude: |r| = q(z) forces q(z) = |r(z,z)| = 0. PSD square: a PSD kernel with zero diagonal vanishes. This is Dot's caution, and it covers both forms.
- **But the zero diagonal belongs to equal buffers only (V).** r comes from T^{l+d} X T^{h}, X skew. Its diagonal vanishes identically when l + d = h. In the order of the chain the far buffer h grows and l stays fixed; then only the trace Tr(T^{l+d+h} X) = 0 is forced, not the diagonal.
- **And in that order r becomes a one-endpoint amplitude by itself (V at fixed lattice).** As h -> oo, K_{H+d}(z,y) and (T^{l+d} X T^h)(z,y) both factor with the same Omega(y), so r(z,y) -> psi(z), uniformly. Dot's weighted L^1 approximation then holds, with limiting Delta <= 0. So the criterion is not blocked for the Wilson shear; its error is again governed by the far cut's memory. At fixed lattice Delta -> 0 already follows from Proposition 2 there, so the one-endpoint limit adds something only where chi is not small.

## 4. The Gaussian full-synergy benchmark: correct, and it extends (V)
Setting: near cut X at 0, source in (0,r), inner cut Z at r, far cut Y at distance L, period P > L. Given X, the source, Z and Y form a Markov chain, so for EVERY square-integrable source
|P_{XY} B - P_X B|^2 <= rho^2 |P_{XZ} B - P_X B|^2, rho = sup over X of the maximal correlation of Z and Y given X.
For a Gaussian field each mode of frequency w gives rho_w^2 = sinh(wr) sinh(w(P-L)) / (sinh(w(P-r)) sinh(wL)) <= r/L, for all w >= 0. Maximal correlation of Gaussians is the largest canonical correlation, so rho^2 <= r/L. **Hypotheses used:** Gaussian, nearest-neighbour in time, reflection positive. No gap, no bounded source, no smoothness. Free Maxwell is covered.
- **So full synergy erasure is compatible with no gap.** Dot's conclusion is right.
- **For SU(2) at fixed lattice and space (V):** rho -> 0 exponentially as L -> oo (strictly positive kernel on a compact space), so full synergy erasure holds for the actual shear too, with no cap. This also closes the point E16 left out: G_I - |P_s f|^2 -> 0, and E_N <= rho^2 |f|^2. The rate is the finite-volume gap, so it is not uniform in mesh or space.
- A bound rho^2 <= C r/L uniform in the mesh for SU(2) would replace (TC) and the bounded approximants together. Open.

## 5. Net effect on the chain
M >= (1/2) ln(1/(1 - c))/(2d) follows from: the continuum limit (H-a, #55/#64), R -> 1 and limsup Delta/F <= 0 at each fixed reading, and **D >= c F along late readings t_k -> oo with one c > 0.** The last is the edge: uniform late-time decay of the shear. Everything else here holds in free Maxwell (C, since R -> 1 there is C).

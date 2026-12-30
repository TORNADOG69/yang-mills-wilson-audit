# E16: the far-cut displacement error E_N of a bounded source is bounded by one partition-function ratio, and E_N is all the chain needs (Lane E, Dec 30)
Labels V / C / N. **Not a gap proof.** One fresh hostile referee with own code (e16/REVIEW-E16.md: Theorem holds, no broken step; all fixes applied). Question (Dot, coordinator): does "the far cut alone forecasts nothing" imply E_N -> 0, or can near and far cut together still reveal the source? Notation of E13: P = 2H, I = (s,H), C' = (s,H+s), E(f) = |P_I f|^2 - |P_C' f|^2.

## 1. Theorem (V): the joint error is bounded directly
Let T have a symmetric, strictly positive kernel and finite traces Z_n = Tr T^n. Let f be real, H > s, f supported in the arc (s,H) within distance (H-s)/2 of s (every shifted B_i too), with |f| <= M. Then
**0 <= E(f) <= 2 M^2 sqrt(chi), chi = Z_{P+2s} Z_{P-2s}/Z_P^2 - 1.**
*Proof.* Compare period P with period R = P - 2s = 2(H - s).
(a) g = P_I f depends only on the arc of length H - s that holds f, so it is the same function of the two cut fields (x,y) at both periods, and |g| <= M. The cut laws are mu_P = K_{H-s} K_{H+s}/Z_P and mu_R = K_{H-s}^2/Z_R. The chi-square distance of mu_P relative to mu_R is int K_{H+s}^2 Z_R/Z_P^2 - 1 = Z_{P+2s} Z_{P-2s}/Z_P^2 - 1 = chi. So |E_P g^2 - E_R g^2| <= M^2 sqrt(chi).
(b) At period R the cut (s,H) is balanced, so E_R g^2 = E_R[f Theta_s f]. At period P the cut C' is balanced, so |P_C' f|^2 = E_P[f Theta_s f]. The observable f Theta_s f is bounded by M^2 and lives in one arc of length H - s around s. Given the ends of that arc its conditional law is the same at both periods, and the end laws are again mu_P and mu_R. So |E_R[f Theta_s f] - E_P[f Theta_s f]| <= M^2 sqrt(chi). Add. []
- For f = sum a_i B_i take M = sum |a_i| M_i. By polarization the whole matrix E_N is bounded.
- **Both cuts are treated together from the start.** The argument never uses what one cut knows alone. But E is only the *change* of the joint forecast when the far cut moves by s. It is not what the far cut adds to the near one, G_I - |P_s f|^2; that quantity is not bounded here, and the chain does not use it (section 4).
- The support condition is needed: with f next to the far cut the bound fails.
- No gap, no clustering, no unique vacuum is assumed. This is Dot's thermal-curvature argument with the second half replaced by (b), which needs no spectral cut-off. The constant 2 can be lowered to 3/2. Lane C's X93 Lemma B is an independent bound of the same kind for D - L.
- Check: 400 random chains, both halves hold (e16/check_e16.py).

## 2. When does chi go to 0?
log(1 + chi) is the second difference of log Z in the period: (2s)^2 times the energy variance of the thermal state at period P, averaged.
| order of limits | chi -> 0? |
|---|---|
| fixed lattice, fixed space, P -> oo | **yes (V)**, exponentially: compact link space, strictly positive kernel. Here the literal registered shear is itself bounded, so **E_N -> 0 is proved for the actual source**, every beta, every fixed family. The rate is the finite-volume lattice gap, so this is not uniform in the mesh or in space |
| mesh -> 0 first on a p^4 torus, then p -> oo (Dot's order), fixed bounded f | **open, but not gap strength**: needs Z_{P+2s} Z_{P-2s}/Z_P^2 -> 1 after the mesh limit. Free Maxwell has it: variance ~ const/P^2 (2.63 from the infinite-volume formula, about 1.2 from the nonzero modes on the cube) (C). Accepted separated correlators do not supply it (Dot's spectator example) |
| space -> oo before time | no, with or without a gap: the variance grows with the volume. The bound is then empty; this does not say that E_N fails to vanish |

In Dot's order the literal shear has a cap that grows as the mesh shrinks, so there one must use bounded approximants (E15 section 1) or beat the cap.

## 3. Does the sign or far-alone statement imply it? No, and the joint effect is real (V in the models)
- **Far alone and near alone blind, jointly not.** Two states with flip probability lam, f = c (x_q - x_p). Near sign and far sign together show whether a flip happened in between. With lam H -> 0 and c scaled so that the balanced joint forecast is 1, both single-cut forecasts go to 0 (H = 4000, lam = 1e-8: far 5e-15, near 7e-9). So Dot's caution is right: single-cut erasure does not control the joint forecast. Here c grows with H; for fixed c the joint forecast goes to 0 too, being a share 1/(2H) of the source variance. The model shows that the joint forecast can be far larger than both single ones, not that a fixed bounded source has a surviving hidden joint reading.
- **Even so the far-cut error E goes to 0 there** (E/G_C' ~ 2s/H). E compares two joint forecasts, one with the far cut moved by s.
- **What a real counterexample needs.** A source that changes with P: already in a fixed gapped 3-state chain there are sources, hidden from each cut alone, with E/G_C' = 3.0 at H = 6, 10, 16, 24. Their size compared with the forecast, M^2/G_C', grows exponentially in H (7e4, 1e9, 9e12, 6e17). By the theorem this is forced: E/G_C' >= c needs M^2/G_C' >= c/(2 sqrt(chi)).
- **What excludes it for the Wilson shear:** a fixed bounded source with a nonzero limiting reading. At fixed mesh that is the shear itself; in Dot's order it is the bounded approximants only. Then M^2/G_C' stays bounded and E/G_C' -> 0 as soon as chi -> 0.

## 4. Is E_N all the chain needs? Yes (V)
- E13 uses the far cut only through M_N - L_N = D_N - E_N. M_N and L_N are the balanced Grams, i.e. two-point functions. No later step asks what near and far cut know together. **Joint sign synergy may survive; it does not matter for the chain.** So the coordinator's reading is right.
- *Dot's own discrepancy D - L = E[(1 - a/b) v v^T] is not the same number as E_N.* Both compare the same source at slightly different geometry: Dot moves the near cut at fixed far cut and compares with period P + 2d; E_N moves the far cut inside period P. Both are of thermal-curvature size (X93 Lemma B, and the Theorem here), and either one tending to 0 gives the same conclusion: loss = M - L in the limit. One of them is enough. (C for the identification with Dot's unpublished amplitude criterion; its text was not on the shared branch when this was written.)
- H-c of E13 is replaced by one scalar statement, together with H-b: **(TC) Z_{P+2s} Z_{P-2s}/Z_P^2 -> 1 in the order used.** sqrt(E) is a seminorm bounded by the L^2 norm, so approximants uniformly close in L^2 carry E_N -> 0 to the shear.
- (TC) is proved for period first at fixed lattice, open for mesh first, true in Maxwell. The uniform late-time decay (EDGE) is untouched and remains the only step of gap strength.

**A choice of order.** With the time period sent to infinity first, at fixed mesh and space, E_N -> 0 holds for the actual shear with no approximants. The price: the continuum limit must exist with #55/#64's properties in that order (the accepted family is built mesh first), and EDGE must hold with one c for all meshes and volumes. At fixed mesh and space some c > 0 is automatic and says nothing.

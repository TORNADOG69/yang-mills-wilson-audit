# REVIEW of E16 (hostile fast referee, Dec 30)
**Verdict: the Theorem is correct and its proof is complete once "symmetric kernel" is stated. No broken step. Six wording fixes, F1 to F3 matter. Not a gap proof; E16 says so.**
| item | result |
|---|---|
| chi-square | OK. It is chi2(mu_P relative to mu_R): **mu_R in the denominator**. int mu_P^2/mu_R = Z_R int K_{H+s}^2/Z_P^2 = 1 + chi, using K symmetric. The other direction has no such formula |
| g, cap, R = 2(H-s), C' at P | OK. Both balanced cuts right; f Theta_s f lies in [s-(H-s)/2, s+(H-s)/2], length H-s, complement H-s at R and H+s at P, so the same chi |
| support condition | **Needed**: with f next to the far cut the bound fails by 4.7e4 (my run). It must hold for every shifted B_i, not only B_0 |
| constant 2 | OK, not sharp: total variation <= sqrt(chi)/2, g^2 in [0,M^2], f Theta f in [-M^2,M^2] give 3/2. My worst case used .49 of the stated bound |
| E >= 0, polarization | OK: P_C' f = P_C' g. Complex f needs conj(f) Theta_s f. abs(E_ij) <= sqrt(E_ii E_jj) |
| gauge, slice couplings, f on the cut | OK. Temporal links and plaquettes belong to one arc given the spatial links of the cut slices; the Haar-averaged kernel is > 0; f may use the cut slice, temporal links, and need not be gauge invariant |
| independent check | own code: Z2 gauge theory (256 states, temporal links summed, real and complex f touching cut s), beta .2 to 1.5; 3000 random symmetric chains incl. non-PSD. Both reflections and the chi formula exact, no violation |
| sec. 2, fixed lattice | OK for finite beta > 0: chi = O((lam_1/lam_0)^{P-2s}). Covers the literal shear (polynomial in links) if its time smearing has finite support |
| second difference | OK, including the sign and (2s)^2 |
| Maxwell 2.6/P^2 | 12 pi^2/45 = 2.632 is the infinite-volume density formula. On the cube: 1.203 from the nonzero modes (+1.5 if noncompact zero modes are kept). The P^-2 rate stands |
| sec. 3 numbers | reproduced (5e-15, 7e-9, 3.0; exact ratio 2s/(H-s)). But the joint forecast is only 1/(2H) of the source variance |
## Fixes (exact wording)
- **F1 (sec. 3, first bullet), add:** "Here c grows with H. The joint forecast is 1 only after this scaling; it is a share 1/(2H) of the source variance, and for fixed c it goes to 0 too. So the model shows that the joint forecast can be far larger than both single ones, not that a fixed bounded source has a surviving hidden joint reading."
- **F2 (title and sec. 1, "Both cuts" bullet), add:** "E is the change of the joint forecast when the far cut moves by s. It is not what the far cut adds to the near one, G_I - |P_s f|^2, which is all of the joint forecast in the model of section 3 and is not bounded here." Title: "... the far-cut displacement error E_N of a bounded source ..."
- **F3 (sec. 2 row 1 and sec. 4 end), add:** "The rate is the finite-volume lattice gap, so this is not uniform in the mesh or in space. In this order EDGE must hold with one c for all meshes and volumes; at fixed mesh and space some c > 0 is automatic and says nothing."
- F4 (Theorem): "Let T have a symmetric, strictly positive kernel ... f real ... H > s, every B_i supported within (H-s)/2 of s". In (a): "chi-square distance of mu_P relative to mu_R".
- F5 (sec. 2): "Maxwell: variance ~ const/P^2 (2.63 from the infinite-volume formula, about 1.2 from the nonzero modes on the cube)". Row 3: "chi does not go to 0, so the bound is empty; this does not say that E_N fails to vanish."
- F6 (sec. 3 last bullet, sec. 4): "excludes it at fixed mesh; in Dot's order this holds for the bounded approximants only". And "H-c is replaced by (TC) together with H-b: sqrt(E) is a seminorm bounded by the L^2 norm, so approximants uniformly close in L^2 carry E_N -> 0 to the shear".
## Not checked
Dot's spectator example and thermal-curvature argument, X93 Lemma B against this bound, E15's cap, whether (TC) mesh-first is truly weaker than the gap in SU(2) (plausible, C), the exact time support of the registered filter, novelty.

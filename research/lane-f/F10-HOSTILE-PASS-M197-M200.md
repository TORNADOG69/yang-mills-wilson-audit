# F10. Hostile pass on M197 (addendum) and M200 Lemma 1 (Lane F, Dec 30 2026)
By hand (V); one fresh reader still to confirm.
## M197 addendum (mixed labelings of tree-like cube chains)
1. **Counterexample at a fully surrounded cube.** Take a cube with neighbours glued on all six faces (the adjacency graph is a star, so a tree; the "rest" of the middle cube is empty).
Each outer cube minus its shared face returns c chi(U_F), c = 1/16. The middle integral is int over the cube's links of prod_i f_i(U_i), f_i = chi chi_{j_i}.
On a cube only equal spins survive, with int prod chi_J = (2J+1)^(-4). So:
 - no membranes: 1/16; all six spin-1 membranes: 1/16 + 1/256, i.e. I(S) = (17/16) I(empty), so (ii), (iii) and gamma <= 1 fail there;
 - j_i in {1,2} on all six faces (not all 1) also survives through J = 3/2, so (i) fails too.
Size: a factor 1 + 1/16 on a rare polymer; harmless numerically. Fix: assume every cube keeps at least one unshared face.
2. **Shared faces that touch along a link** (bent chains). The rest of the middle cube is then not a sphere minus separate discs, so the written proof does not apply (e.g. two adjacent faces give c' chi(W) with W their joint boundary, not chi(F1)chi(F2)).
The conclusion survives when at least one face is unshared: the holonomies g_i of the shared faces are then independent and each enters the rest once, so the integral picks the spin-1/2 coefficient of f_i, which is 1 for j_i = 0, 1 and 0 otherwise.
## M200 Lemma 1 (marked polymers)
1. **The displayed inequality is wrong as stated.** sigma' = sigma (sym. diff.) D_C need not be link-connected and need not contain l, so it is not dominated by the sum over single closed polymers through l.
Repair: every component of sigma' touches links(D_C). A KP bound sum_{X containing l}|omega|e^{x L} <= a gives a factor exp(a |links(D_C)|) for the free components, and l lies either in links(D_C) or in one component.
The constant C_A becomes larger; the rate is untouched.
2. **The majorant property points one way only.** Adding plaquettes is controlled, but the map also deletes D_C's plaquettes, so one also needs omega(X) <= K^|Y| omega(X union Y).
An area-exponential majorant c^|X| has both. F9's vertex majorant does not have it as it stands (it vanishes on sets that are not closed), so use r^|X|-type bounds.
3. The map is one-to-one on the half-integer part for fixed D_C (the 2^F factor is not needed). Integer-spin plaquettes on D_C need their own finite factor, which the note does not state.
Verdict: Lemma 1 is repairable and stays conditional on (F); M197 needs one extra hypothesis.

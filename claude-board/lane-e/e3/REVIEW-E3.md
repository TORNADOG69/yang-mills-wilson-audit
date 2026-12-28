# Referee report on E3 (lattice light cone from diagonal reflections), Dec 28

**Verdict: HOLDS WITH FIXES. I could not break the inequality.** Given (S), cosh E >= 2 - cos p_i is correct, and the constants are correct. The written proof has two real gaps (F1, F2) and one false formula (F3), all repairable in a few lines. Hypothesis (S) and three claims in s.0 and s.3 are worded too strongly (F5-F9). "At every coupling" is not proved for SU(N): (S) is open there away from uniqueness.

| Step | Verdict |
|---|---|
| 1 Diagonal RP, Wilson action | Correct for beta >= 0; one missing case (F4) |
| 1 Shift D positive, other shift unitary | Correct |
| (i)-(ii) one-variable analyticity | Conclusion correct; the measure as written is not defined at half-integer s (F1) |
| (iii) cross theorem | Applies; statement and un-smearing need writing out (F2) |
| (iv) w and the value 1/2 | Correct |
| (v) neighbourhood of (i lam, p) | Correct |
| (vi) reading off nu | Displayed formula false for general O; E = 0 not covered by the jump (F3) |
| (S) | Sufficient; "unique" must be made precise (F5) |
| s.0 constants, sharpness, Ising | Correct with F6, F7 |
| s.3 torus claim | Unsupported: its hypothesis is false for that geometry (F8) |

## Step 1: diagonal reflection positivity
Checked:
- Planes x0 - x1 = n, all integers n. Only (0,1) plaquettes with two opposite corners on the plane cross it, and U_p = A (Theta A)^{-1} with A the two-link path on one side. The (0,j), (1,j) plaquettes lie between planes n and n+1, or touch one. (j,k) plaquettes lie on a site and never cross.
- Links in the plane (directions j >= 2) and plaquettes in the plane are Theta-fixed and carry a positive weight: <F Theta F> = int dU_plane e^{S_plane} sum_alpha |int dU_+ e^{S_+} F B_alpha|^2 >= 0. No gauge fixing is used and F need not be gauge invariant.
- The index expansion is right: Re tr A B^+ = (1/2) sum_ab (A_ab conj B_ab + c.c.), both terms of the form F . Theta F.
- D = shift by e0+e1: Theta_1(x + e0 + e1) = Theta_0(x), so <F, D F> = <tau F, Theta_1 tau F> >= 0 from RP at plane 1. Contraction by the usual iterated Schwarz argument. e0 - e1 commutes with Theta_0, hence is unitary. OK.
- Brute force: on a 2x2x2 cube with all side plaquettes and both plane links, the weight matrix is PSD to rounding for Z2 (beta .7) and Z3 (beta 1, 3). The S3 plaquette kernel is positive definite for beta .3, 1, 3. Negative control: beta = -1 fails for Z3 and S3.

**F4.** "Isotropic nearest-neighbour lattice theory" is too broad. Any nearest-neighbour spin action satisfies diagonal RP, but the one-step time transfer matrix is >= 0 only with LINK-plane RP (ferromagnetic / beta >= 0). An antiferromagnet has negative eigenvalues and "energy E" loses its meaning. State in (S): time RP for site AND link planes, i.e. x0 = n and n + 1/2; beta >= 0.

## Steps (i)-(ii): half-integer separations
As written, d^s e^{i theta r} with s, r in (1/2)Z is ambiguous on the circle (double cover), so "finite measure on [0,1] x circle" is not meaningful on the odd sublattice.

**F1 (replace the first sentence of (i)).** On the Hilbert space of the half space x0 + x1 >= 0 let T0, T1 be the shifts by e0, e1. Since Theta_0(x + e0) = Theta_0(x) - e1, we get T0* = T1. They commute and T0 T1 = D <= 1, so T0 is a NORMAL contraction. With n = x0 + x1 and m = x0 - x1, for n >= N,
  G = int rho^n e^{i phi m} dmu(rho, phi),  mu a finite complex measure on [0,1] x (R/2 pi), n = m mod 2,
where rho^2 = d. Summing over m of the parity of n (k0 x0 + k1 x1 = (a n - b m)/2) puts phi = b/2 or b/2 + pi, giving sum_n (rho e^{ia/2})^n and sum_n (-rho e^{ia/2})^n. The poles are at Re a = 0 mod 4 pi and Re a = 2 pi mod 4 pi. Together: only Re a = 0 mod 2 pi, as claimed. The same for n <= -N with e^{-ia/2}.

Other attacks on (i):
- O off the plane, or not symmetric: harmless. tau_x O enters the half space once n(x) is large, whatever m is. mu is then a polarized, complex measure; its positivity is not used.
- Near terms |n| < N: entire in a (finitely many e^{ian/2}), bounded sequences in m, so distributions in b. OK.
- Real a in (0, 2 pi): the distribution value of the torus sum is the Abel boundary value, which equals the analytic function there. OK.
- (a,b) in (0,2 pi)^2 is the diamond |k0| < min(k1, 2 pi - k1), half the momentum torus. It contains (0, p) for every p in (0, 2 pi), which is all that is used.
- Transverse momenta: transverse shifts are unitary and commute with everything in both pictures. Smearing with a finite kernel of nonnegative symbol only changes local vectors. OK.

## Step (iii): the cross theorem
Statement to quote (Siciak 1969 for planar domains; Zahariuta 1976 in general; survey arXiv:0901.1991): D, G domains in C, A subset D and B subset G nonpolar and locally regular (compact intervals are), f separately analytic on X = (A x G) u (D x B). Then f has a unique analytic extension to {w(a; A, D) + w(b; B, G) < 1}, w the relative extremal function. **No boundedness or joint continuity of f is needed.** For a slit in a planar domain w is the harmonic measure used in the note.

**F2 (un-smearing).** Convolving with chi in real (a,b) requires the strip S_eps = {eps < Re a < 2 pi - eps} and compact slits A_eps. The theorem then extends G^ * chi, not G^. Undoing it is a step, not a remark, because step (vi) needs a function that is NOT smeared in Re k0: smearing in Re k0 moves the cut. Write: for all chi supported in the eps ball, chi -> extension of G^ * chi is linear, translation covariant, and continuous by the closed graph theorem, hence equals E * chi with one analytic E on the envelope (as in the standard edge-of-the-wedge proof for distributions). As eps -> 0, w_eps decreases to w pointwise, so every compact subset of {w + w < 1} is reached; uniqueness glues the pieces.

## Steps (iv)-(v)
- zeta = -cos(a/2), the boundary correspondence, w = 1 - angle/pi and w < 1/2 iff |zeta| < 1 all check. Random-walk estimates of harmonic measure at three points agree (.404/.408, .453/.455, .298/.300).
- |cos((p + i lam)/2)|^2 = (cos p + cosh lam)/2 checks. Both a and b lie in S for p in (0, 2 pi). The path lam' in [0, lam] stays in the open envelope.
- **The envelope is exactly optimal.** The massless lattice scalar at zero transverse momentum is singular on cos(a/2) cos(b/2) = 1, i.e. zeta_a zeta_b = 1, and there w(a) + w(b) = 1 identically (checked to 1e-14 at 2000 points). Worth adding to the note.

## Step (vi)
**F3a.** The kernel sinh E/(cosh E - cos k0) with ONE measure nu is wrong unless the two time directions give the same measure. For general O,
  G^(k0,p) = entire(k0) + int dnu_+/(1 - e^{ik0 - E}) + int dnu_-/(1 - e^{-ik0 - E}),
nu_+ from the vector O Omega and nu_- from the reflected one. nu_+ is singular only at k0 = -iE and nu_- only at k0 = +iE. The envelope is symmetric under (a,b) -> (conj a, conj b), so (-i lam, p) is covered too. Use lam < 0 for nu_+. The jump there is 2 pi nu_+ and must vanish.
**F3b.** Say why both sides carry the same E: for Re k0 > 0 and Re k0 < 0 separately, the time-picture function, smeared in p, is analytic and agrees with E on a real interval of k0 next to 0.
**F3c (E = 0, p != 0).** The jump does not see an atom at E = 0. There nu_+{0} = nu_-{0} and the two poles cancel, leaving 2 pi delta(k0). Argue instead: by (i)-(ii) the DISTRIBUTION G^ on the real torus is an analytic function near (0,p), p != 0, so it contains no delta(k0).
**F3d.** Conclude for the joint spectral measure: nu_+ of the open set {cosh E < 2 - cos p_i} is 0 for every local O, and local vectors are dense, so that spectral projection is 0. "For a.e. p" is then unnecessary. T = 0 (E = oo) contributes to finitely many terms only.

## (S)
**F5.**
- Diagonal tori are right. For Z^2/<(M,M),(N,-N)> the swap fixes the planes x0 - x1 = 0 and N pointwise and exchanges the two halves; x0 + x1 = 0 and M likewise. Axis tori do NOT work for the diagonal planes: the swap maps x0 - x1 = L/2 to itself with a glide by half a period. Diagonal tori do not work for the time planes for the same reason. So no single torus has both, and equality of limits is really needed.
- "Unique infinite-volume limit" must read: unique translation-invariant Gibbs (DLR) state, or: the axis-torus limit and, for each i, the (0,i)-diagonal-torus limit coincide. In d dimensions that is 1 + (d-1) families. Uniqueness of the axis-torus limit alone is not enough.
- No conflict in using both kinds of RP on one state: they are two sets of inequalities for the same expectation, each closed under limits.
- (S) is a THEOREM at every beta in more cases than the note says. For Ising, Z2 gauge and U(1) Wilson, free boundary limits are independent of the exhaustion by Griffiths/Ginibre monotonicity, and every plane has symmetric exhausting boxes. So for U(1) and Z2, E3 is unconditional for the free state.
- arXiv:2611.35889 (Nov 2026) does the same for Ising, Potts, XY and Heisenberg. Its Appendix A selects, for O(N) spins at every N and beta, one state whose spin two-point function has all axial and diagonal positivity, WITHOUT uniqueness, by adding small RP-preserving pair couplings and using the pressure variational principle. A version for a fixed gauge-invariant local O in SU(N) Wilson theory is a plausible route to remove (S) for a selected state. (C: not checked; I read that paper only through a text extraction, and it is a recent preprint.)

## Counterexample search (own code)
- **Multi-component Gaussians, exact proof.** K = A - 2B(c0 + c1) - 4C c0 c1. Link RP: B >= 2C; diagonal RP: C >= 0; stability: A >= 4B + 4C. With c = cos p,
  A - 2Bc - (2 - c)(2B + 4Cc) >= 4C(1 - c)^2 >= 0, hence cosh E >= 2 - c for the whole family. 20,000 random cases: minimum margin -1e-9 (rounding). With one component it fails as soon as C < 0: with J1 = 1 and next-neighbour J2 = -.05 the margin is -.0016 to -.36. So diagonal RP is the hypothesis that matters.
- Anisotropic Gaussian (Kt = 1, Ks = .5): violated, margin -.06 to -.99, as the note says it should be.
- 2D transfer matrices in momentum sectors: Ising L = 4-10, Ising with J2 and four-spin K4, 3- and 4-state Potts, 5- and 6-state clock. Every model satisfying both RPs obeys the bound; smallest margin +.055 (critical Ising, L = 10). Ising with J2 < 0 (time RP holds, diagonal RP fails) violates it by up to -1.6.
- Mixtures: (S) is convex, the extra invariant vectors sit at E = 0, p = 0, no violation.

## s.0 and s.3 claims
- **F6 (sharpness).** Scalar: correct; in d = 2 take the gradient field, since the massless scalar itself does not exist. Ising: cosh E(p) + cos p = cosh 2K coth 2K = (1 + s^2)/s, s = sinh 2K, is right, but it is the ONE-PARTICLE dispersion for K <= K_c. For K > K_c the plus-state spectrum starts with two-kink states; say so.
- **F7 (scaling limit).** The limit gives E >= max_i |p_i|, i.e. only E >= |p|/sqrt(d-1). The usual cone E >= |p| needs rotation invariance as well. Rephrase.
- **F8 (torus of side L).** Z x (Z_L)^{d-1} has no diagonal reflection, so (S) is false there, not merely unverified. Delete the bullet or label it N/open. Finite-ring data support the inequality, but nothing in this proof does.
- **F9 (consequences for E2).** arccosh 2 = 1.31696 at |p_i| >= pi/2: correct. 2 arcsinh(1)/pi = .56110: correct, by concavity of arcsinh(sin(p/2)) on [0, pi]. It beats .37 c0 = .487. But "Lemma L is superseded" is true only for isotropic actions: Lemma L also covers anisotropic and Kogut-Susskind theories, which is the setting of Theorem E2, and E3 says nothing there. "Uniformly in beta and in the group" needs "wherever (S) holds".
- "At every coupling" in the title: add "given (S)".

## Literature (short search; not exhaustive)
- The inequality cosh E >= 2 - cos p, or a lattice spectral condition derived from diagonal RP, was **not found** in several wordings. This is not evidence of novelty. Do not call it new.
- Closest: arXiv:2611.35889, "Universal rotational invariance of two-point functions in cubic lattice models" uses axial AND diagonal site mirrors for one kernel, with spectral representations and complex-angle analyticity, to get O(3)-invariant scaling limits. No light cone or cross theorem was found in it. Must be cited.
- Diagonal RP for the Wilson action is known: Kazakov-Zheng, arXiv:2404.16925 s.3.2, with the same expansion, citing their earlier bootstrap paper. Cite it; do not present s.1 as new.
- Continuum relatives: Bros-Epstein hep-th/0204118 (positivity and causality give Lorentz-invariant dispersion).
- NOT read: Glimm-Jaffe CMP 51 (1976) "Particles and scaling for lattice fields and Ising models" (page blocked; the most likely place for a prior lattice bound), Schor, Froehlich-Israel-Lieb-Simon, Kotecky-Shlosman, Messager-Miracle-Sole, and Siciak's original paper.


---
# Second pass (new referee, Dec 28): are F1-F9 applied correctly, is anything new wrong?

**Verdict: HOLDS. The proof of the inequality is now correct given (S).** One formula needs a normalisation (S1). Three sentences outside the proof still need wording fixes (S2-S4). No change to any constant.

## F1-F9
| Fix | Status |
|---|---|
| F1 normal T_0, parity | Applied; signs correct; "finite measure" slip, see S1 |
| F2 un-smearing | Applied correctly |
| F3 a-d reading off nu | Applied correctly, signs checked below |
| F4 time RP on both planes, beta >= 0 | Applied |
| F5 precise (S), U(1)/Z_2 free state | Applied, labelled C |
| F6 sharpness | Ising part applied; "gradient field in d = 2" missing, see S2 |
| F7 max_i, not the full cone | Applied |
| F8 torus claim | Applied (removed) |
| F9 scope of the E2 consequence | Half applied, see S3 |

## Independent re-derivation
- **Signs of a, b, l, n.** x_0 = (n-l)/2, x_1 = (n+l)/2, so k.x = n(k_0+k_1)/2 + l(k_1-k_0)/2 = (an + bl)/2. Correct.
- **T_0* = T_1.** Reflection in x_0 + x_1 = 0 is (x_0,x_1) -> (-x_1,-x_0) and sends e_0 to -e_1. Correct. They commute, so T_0 is normal, and D = T_0 T_0* >= 0 is automatic; the remark about the halfway plane is harmless. ||T_0 F||^2 = <F, DF> gives boundedness.
- **Negative x_1 with n > 0** is not covered by powers of T_0 and T_1 alone, but the shift by e_1 - e_0 is unitary and commutes with everything, so rho^n e^{i phi l} is right. On ker D only the first term n = N survives. Harmless.
- **Sum over l of the parity of n** forces phi = -b/2 or -b/2 + pi, hence factors (+-1)^n, hence series in +-rho e^{ia/2}. Poles only at Re a = 0 mod 2 pi. Correct.
- **(iii)** chi acts in both variables, so strips and intervals both shrink; the note says so. Linear + translation covariant + continuous gives E * chi. The square {a, b in (0,2pi)} contains a real neighbourhood of (k_0,k_1) = (0,p). Correct.
- **(iv)-(v)** rechecked by hand. Correct for either sign of lam, since w is invariant under complex conjugation.
- **(vi) sign.** For x_0 >= 0 the terms are e^{i k_0 x_0 - E x_0}, sum 1/(1 - e^{i k_0 - E}), pole at k_0 = -iE. So nu_+ sits at -iE and nu_- at +iE. As E >= 0, only nu_+ can jump at k_0 = -i lam', lam' > 0. Correct as written. (Numerically the massless pole is a zero of 2 - cos k_0 - cos p at the same point.)
- **E = 0, p != 0.** The jump argument first removes 0 < E < lam. What is left is c_+ sum_{x_0 >= 0} + c_- sum_{x_0 < 0}, with delta coefficient pi (c_+ + c_-) and a principal value with coefficient c_+ - c_-. Both c's are >= 0 (they are masses of positive measures), so absence of the delta alone gives c_+ = c_- = 0. Correct, and it does not need c_+ = c_-. Worth adding "c_+, c_- >= 0".
- The conclusion is empty at p = 0 (cosh E < 1 is impossible), consistent with the header.
- E3 tacitly gives more than it lists: diagonal RP implies that the state is invariant under the swap of x_0 and x_i (put G = 1 in the Hermitian form and translate). So time RP carries over to every spatial direction, site and link planes. E4 needs this; say it once in (S).

## Required
**S1 (step (i)).** With mu FINITE the formula must read rho^{n-N}: the leftover shift from the range of O gives rho^{n-N}, and rho^{-N} mu' is not finite near rho = 0. Replace "for n beyond the range of O, G = int rho^n e^{i phi l} dmu(rho,phi)" by "for n >= N (N = range of O), G = int rho^{n-N} e^{i phi l} dmu(rho,phi)". The first report had the same slip. The singularities do not change.

**S2 (s.0, "Sharp").** The massless scalar does not exist in d = 2. Replace "the massless free lattice field has equality at p = (p_1, 0, ...)" by "the massless free lattice field (d >= 3; in d = 2 its gradient) has equality at p = (p_1, 0, ...)".

**S3 (s.3, first bullet) overclaims.** Theorem E2 is proved for continuous time and H = sum h_z (Kogut-Susskind), where E3 does NOT apply; for isotropic Wilson, where E3 applies, E2 is only a sketch needing (EE) for a family of defect measures. So E3 and Theorem E2 do not currently combine into one theorem. Replace "the momentum half of E2's input is free; what is left at gap strength is a statement at p = 0, as it must be." by "the momentum input (UV) is free for isotropic Wilson. Theorem E2 itself is proved only for Kogut-Susskind time, where E3 does not apply; its isotropic version is still a sketch (E2 s.3). No statement at p = 0 follows from E3."
Likewise, in s.0 change "For E2:" to "For (UV) in E2 (isotropic lattice only):".

**S4 (s.3, M157 filter).** "E3 holds for weak-coupling U(1), 5D SU(2) and every critical point satisfying (S)": (S) is not known for 5D SU(2) at weak coupling. Replace by "E3 does not exclude gapless theories: it holds for the free-boundary U(1) state at weak coupling and at every critical point satisfying (S)."

The other claims (sharpness for Ising, c0 = arccosh 2, .561, max_i in the scaling limit, no torus claim, "do not call it new") are correctly worded. check_examples.py was rerun: no violation.

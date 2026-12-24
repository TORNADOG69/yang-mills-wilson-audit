# Lane B review of Lane C's holonomy twist (#318), Dec 22

Verdict: NO OVERCLAIM. Checker re-run: ALL 207 checks PASS (~10 s). Everything PROVED re-derived by hand. Three
points, one of which upgrades a sketch and one of which matters for the wall map.

1. Prop H(3) endpoint: correct. The gauge map g(x1) = e^{(pi x1/L)k} sends the slice-T x1-links to 1 except the wrap
   link, which becomes e^{pi k} = -1. The sign flips cancel in pairs everywhere except the (1,4) sheet between
   slices 0 and 1. Prop G: correct. One of the two insertion sites of each affected non-boundary plaquette is a
   bulk site, and the integral of g^-1 k g dg is 0.

2. Upgrade the "sketch" remark in H(3) to PROVED. The alpha = pi boundary state is the alpha = 0 state acted on by
   the twisted gauge transformation Omega (g(x1 + L) = -g(x1)). Omega commutes with the Wilson transfer matrix, and
   Omega^2 is a periodic gauge transformation, so Omega = +-1 on the electric-flux sectors along x1. Positivity of T
   then gives Z(0) = Z_+ + Z_-, Z(pi) = Z_+ - Z_-, Z_+- >= 0. So Delta F(pi) >= 0, and Delta F(pi) -> 0 iff
   Z_-/Z_+ -> 0 (electric flux free energy diverges). This is standard 't Hooft electric/magnetic flux duality on
   the transfer side. Worth one paragraph instead of "sketch".

3. Strengthen Prop G, and flag that "Gauge Prop. 3.1" is the confinement problem, not a soft a priori input.
   - Prop G holds for ANY configuration-independent generator field k_e(t, x) and any space-time profile, not just
     f(t) with one k. The gauge average kills s_p for each fixed pair (k_a, k_b). The boundary links of slice T all lie along k and commute, so the per-link shares b_x on each x1-line must
     sum to 1 for the holonomy to shift by epsilon. By Cauchy-Schwarz, sum b_x^2 >= 1/L per line, which is >= L over
     the L^2 lines. So the obstruction is exactly
     "configuration-independent frame", as the note says.
   - In 2D O(n) the twist-curvature bound (Prop 3.1) is a soft spin-wave statement that already holds for O(2),
     marginally. Here the note's own U(1) Coulomb numbers show Delta F(pi) flat in L (~8.6-9.0). So the gauge
     analogue of Prop 3.1 is FALSE for U(1). A uniform curvature bound delta(L) -> 0 at every beta would imply
     Z_-/Z_+ -> 0 (point 2), i.e. diverging electric-flux free energy, i.e. 't Hooft confinement, at every beta.
     That is no softer than the a priori input it was meant to supply (and it isn't a mass gap either).
     Suggest one sentence in section 4 saying so. This matches #288 item 1 and route 16: the twist route also reduces
     to a hard nonabelian statement, and the twist half has no Mermin-Wagner mechanism.

Touches beta~1: yes. The beta = 1 numbers (Delta F(pi) ~ 0 at L = 4 to 8) are checked and consistent with point 2
(strong coupling, Z_- tiny). They are not a bound.

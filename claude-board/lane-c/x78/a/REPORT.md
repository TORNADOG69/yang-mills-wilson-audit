# X78/a: contact terms, the Jensen route for K_cut, and what replaces it (28 Dec 2026)
Scripts (python3 -I): free2d.py (mesh ladder), pscan.py (large P, isotropic), rpjensen.py (reflection-refined Jensen).
Labels V / C / N / GUESS. Not huge.

## Summary
- D44's Jensen route with the RAW source fails: kappa_raw ~ a^d, R4_raw -> 3, so R4/kappa^2 ~ a^(-2d) (a^-8 in 4D, up to logs).
  This is an obstruction to that bound, not to Dot's criterion: K_cut itself stays bounded in every comparator (N, V).
- Right replacement (V as logic): apply Jensen to the WINDOW FORECAST S0 = E[f | window-end slices] = D/K_w (Dot's own
  transfer-matrix path function, D44 review fix 4), not to raw f. Markov in time gives E[S0 | cuts] = H_+ exactly, so
  K_cut + 1 <= E S0^4 / D_+^2. The contact part of f is exactly E Var(f | window ends) and drops out.
- Better still (V given equal arcs): K_cut + 1 <= E[S0^2 (theta S0)^2] / D_+^2, a separated single-circle moment (6x sharper in N).
- Gaussian comparators: K_cut lies in [2, 14] for a pure quadratic source (sharp, rank one). M156's 80 is the bound for mixed
  chaos 1+2 (V).
- What is left for SU(2): (W1) sup R4(S0) < inf, (W2) sup E S0^2 < inf, (W3) liminf D_+ > 0 (the #210 anchor). None is gap-strength
  (all hold in massless comparators). All are open: window-book moments at fixed physical thickness.

## 1. Free comparator (N, exact Gaussian formulas)
2D lattice scalar, mass m in {0.3, 0.02}, torus P x ell. Composite O = a^-2 grad_1 phi grad_0 phi (dimension 2 = d).
f = h(.-c2) - h(.-c1): space-time bumps of radius 1/2, centres 1.5 apart (Dot/Astra's later-minus-earlier mark).
Cuts are full slices at 0 and P/2. Window ends are at 0.5 and 4, at distance 1/2 from the bump supports.
Moments come from kappa_n = 2^(n-1)(n-1)! Tr(BC)^n. Conditional means are linear-Gaussian, and the forecasts are again quadratic forms.

| a | E s^2 | R4 | D_+ | kappa_raw | R4/kappa^2 | K_cut | R4(S0) | kappa(S0) | Jensen(S0) |
|---|---|---|---|---|---|---|---|---|---|
| 1/4 | .784 | 4.97 | 3.11e-6 | 3.97e-6 | 3.2e11 | 7.49 | 7.31 | .039 | 4742 |
| 1/8 | 2.80 | 3.65 | 3.02e-6 | 1.08e-6 | 3.1e12 | 7.46 | 7.13 | .042 | 3959 |
| 1/16 | 10.6 | 3.20 | 3.05e-6 | 2.86e-7 | 3.9e13 | 7.45 | 7.09 | .044 | 3719 |
| 1/24 | 23.7 | 3.09 | 3.06e-6 | 1.29e-7 | 1.9e14 | 7.45 | 7.09 | .044 | 3654 |

Slopes over the last three meshes: E s^2 -1.97, kappa_raw +1.95, R4/kappa^2 -3.80 (tending to -4 as R4 -> 3), D_+ -0.01, K_cut 0.00.
At m = 0.02 the picture is the same: K_cut = 7.73 and Jensen(S0) = 3238 at a = 1/24.
Large P (pscan, ell = P, m = .02), at a = 1/8 and 1/16, P = 12..32: K_cut goes 7.5 -> 7.98 and Jensen(S0) 1679 -> 2156 (1507 -> 1907).
Both converge in P. (P < 12 puts the cut through the source. That layout is invalid and is excluded.)
d-general (C): for a composite of dimension Delta = d, kappa_n(s) ~ a^(-d) int f^n, so E s^2 ~ a^-d, R4 - 3 ~ a^d,
kappa_raw ~ a^d and R4/kappa^2 ~ a^(-2d). For general Delta with 2 Delta > d, E s^2 ~ a^(d - 2 Delta).

## 2. H1, H2 (verdict: correct, with one sharpening)
- H1: V in the comparator, C for SU(2) (needs OPE-type short-distance bounds). It is not needed for the obstruction.
- H2 for SU(2) (C, with a rigorous core). Since R4 >= 1, R4/kappa^2 >= (E s^2 / D_+)^2. D_+ = F_b(u) is the registered reading, finite by
  Accepted convergence. For the lower bound, Var s >= E Var(s | G), where G is all links except a set U of links farther apart than the
  stencil. Given G, the U-links are independent (each plaquette meets at most one), so s splits into a sum of one-link terms. That gives
  E s^2 >= c_a a^-4, where c_a is a per-link conditional variance in the registered normalization
  (polylog in a by asymptotic freedom: GUESS for the power). So the raw bound diverges like a^-8 up to logs.

## 3. H3 corrected
- (V) For any path function g with E[g | cuts] = H_+, Jensen gives K_cut + 1 <= E g^4 / D_+^2. g = H_+ is optimal (equality).
- (V given X55's slab/trace dictionary) The window W = [c1 - 1, c2 + 1] holds both slabs, and the cuts lie outside it. Given the
  window-end slices, f is independent of the cuts (Markov in time), so E[f | ends, cuts] = S0 and the tower property gives
  E[S0 | cuts] = H_+. With K_w = K_{b+2}, D/K_w = E[f | ends] entrywise. Also E f^2 = E S0^2 + E Var(f | ends), and the second
  term holds the whole contact divergence.
- (V) K_cut and R4(S0)/kappa(S0)^2 are invariant under f -> lambda f (multiplicative renormalization). Mixing with the identity
  cancels in the signed difference. Mixing with other dimension-4 operators does NOT cancel; it changes the source. That does not
  matter for the registered object, which is a fixed lattice section, but it does for its T_12 identification.
- (V given equal arcs and Astra's "reflected path has the same forecast", SlabInnovation) H_+^2 = E[S0 . theta S0 | cuts], hence
  K_cut + 1 <= <S0^2, theta S0^2> / D_+^2 <= E S0^4 / D_+^2. N: 650 versus 3719 at a = 1/16 (true value 8.45). The same with raw f is
  single-sheet with no inverse kernel, but it returns the contact term (~ a^-8).
- The real loss in every Jensen form is the capture kappa(S0)^-2 (about 500 here). That loss is uniform, so it is harmless.

## 4. H4 re-derived (V)
For a Gaussian field (any m >= 0; a massless compact zero mode decouples exactly from gradient sources), conditioning on the cut
sigma-algebra is the second quantization of the projection, so it preserves Wiener chaos order (Janson, Gaussian Hilbert Spaces).
A centred quadratic s is pure second chaos, so H_+ is too. Exactly, K_cut = 2 + 12 Tr Y^4 / (Tr Y^2)^2 with Y = M C_cc, which lies in
[2, 14]; 14 is attained iff rank one (chi^2_1 - 1: E X^4 / (E X^2)^2 = 15). Chaos 1+2 gives 3^2 hypercontractivity, so K_cut <= 80.
Minkowski extends both to Hilbert-valued H (B77), giving <= 15 and <= 81. Uniform in a, P and u. Caveat: compact U(1) at large beta
is not Gaussian, so M156's comparator statement for it is C (spin-wave), not this V.

## 5. H5 assessed
- (V, standard) A norm-one 2->4 bound for E[. | cut] forces maximal correlation <= 1/sqrt3. Proof: take F = 1 + eps g with
  E g = 0; at order eps^2 the bound gives E(Pg)^2 <= Eg^2 / 3. For the transfer semigroup, the Gross LSI gives the same and implies
  a gap. So the Nelson route is gap-strength. For Gaussians, a FINITE-constant 2->4 bound on all of L^2 holds iff ||Pi|| <= 1/sqrt3
  (Nelson's sharp criterion). That fails for massless fields as the volume (= P) grows, so it is gap-type too.
  Only source-restricted bounds (fixed chaos degree) avoid the gap.
- (C) Why generic tools stall. E H_+^4 is a four-page book glued at the cuts (inverse kernel K_H^-2). Only two arcs exist, so traces
  reach two pages (Astra: ||h||^2 = ||M||_HS^2 / Z_P). Pointwise Doeblin lower bounds on K remove the inverse, but they are
  gap-strength and fail in the UV (unbounded Gaussian densities). RP and chessboard give only single-sheet bounds. Hoelder in time
  ends in the window Jensen. I found no inverse-kernel-free, contact-free bound, and I did not prove a no-go.
- (GUESS) The chaos/near-Gaussian route needs weak coupling at the window distance 3/4 and the reading scales, in registered units.
  Accepted pins those units to the schedule (X55 self-correction), so whether they are perturbative is not known. "Strongly coupled"
  is not established.
- Uniformity needed (V as logic): only K_cut C- -> 0 in the ordered limit at each fixed reading u. With
  log(1 + C-) <= 8dG(P/2)/P, it suffices that limsup_a K_cut(a, P; u) = o(P / G(P/2)) as P -> inf. The constant may depend on u.
  A sup over all (a, P, u) is not required. (W1)-(W3) are needed only as limsup_a at each P, then limsup_P, at fixed u.

## 6. Is the registered #210 source raw? (C, from M101, X55, X54)
It is raw: #64's P_q (q = B10 B20 + B13 B23, dimension 4), smeared by a space-time radial bump of physical radius 1/4 and normalized by
kappa = t_N^-2 c_{N,p}, then filtered as D = [T^b, X]. It IS physically time-smeared, which settles review fix 4's sharp-time worry.
But a 4D smearing does not remove the contact divergence (sec. 2). As a transfer object, though, X sits in the width-two slab
[c - 1, c + 1] with support within [c - 1/4 - R0 a, c + 1/4 + R0 a]. So D/K_w is already a forecast from physical distance
>= 3/4 - R0 a. If Dot's R4 means E|D/K_w|^4 (review fix 4), D44's bound is the S0 bound and the obstruction does not bite.
If it means the raw path moment, it bites. D44's text says "raw contact moment", so that reading is the one corrected here.

## Open inputs (none gap-strength; all OPEN for SU(2))
(W1) sup R4(S0) < inf and (W2) sup E S0^2 < inf. These are two- and four-page window books of fixed physical thickness. They need UV
control of a slab's conditional law given rough face data, plus insensitivity to far face data as the spatial side P grows. That
holds in comparators (Dirichlet-type slab mass) and is close in spirit to the board's frozen-slab question, but only at fixed
thickness. (W3) is the D_+ anchor (#210 positivity, C). (W1)-(W3) imply K_cut bounded at fixed u, so eps_cut -> 0 given C- -> 0.
No published result gives (W1) or (W2) (Balaban gives periodic partition-function bounds, not conditional moments).

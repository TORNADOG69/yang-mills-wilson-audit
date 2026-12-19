# Free massive lattice scalar: exact large-volume test of the shear target and Theorem SQ

Labels: PROVED (full argument here), CHECKED (script + output in this branch), GUESS.
Setting and notation as in Small-Delta-Weight / Midpoint-Square-Certificate (2026-12-20): even P, H = P/2,
B(t) = Tr(K^{P-t} S K^t S)/Tr K^P, x = H - t, F = sum phi cosh(Delta x), omega_delta(x), r(x) = F(t+b)/F(t) at t = H-x.
Watchpoint u = t in [b, H-b]; "latest watchpoint" = u = H-b (x = b); midpoint = x = 0. b = 1 throughout, delta = m.

## 0. Bottom line
The free field passes the target **uniformly in L, d, P and q, by a short exact argument** (Prop FF1): every
thermal transition |p> -> |p+q> comes with a vacuum -> |p, p+q> partner of *exactly equal* mu-weight, at
Delta >= 2m. So omega_delta(x) <= (cosh b delta - 1)/(cosh 2bm - 1) (= 0.235 at m0 = 0.5, delta = m), with no
dilute-gas input at all. Thermal weight at the midpoint is NOT small (exactly 1/2 of mu; up to 39% of the
F-measure); it is harmless only because of the pairing. Hence this model cannot discriminate between proof routes:
it is a consistency check, not evidence for Wilson at beta ~ 1. The pairing is the structural fact that 3L, M1, M2
violate (a thermal amplitude with no comparable vacuum partner).

## 1. Model and exact formulas. PROVED (standard) + CHECKED
Action 1/2 sum[(phi_{t+1}-phi_t)^2 + sum_i (phi_{x+i}-phi_x)^2 + m0^2 phi^2] on L^d x Z_P. Transfer-matrix
dispersion (exact for this action): cosh w_p = 1 + (m0^2 + sum_i 2(1 - cos p_i))/2; m = w_0 = arccosh(1 + m0^2/2) > 0,
so no zero mode. Periodic propagator of one mode, 0 <= t <= P: G_p(t) = cosh(w_p(H-t)) / (2 sinh w_p sinh(w_p H)).
Source S = sum_x f(x) phi(x)^2, f = cos(q x_1) (sin(q x_1 + s) gives the same |f~|^2 for q != 0, pi), q = 2 pi n/L.
<S> = 0 (translation invariance), so normal ordering only shifts S by a multiple of sum_x f = 0; the filter would kill
a constant anyway. Wick (exact): B(t) = 2 sum_{x,y} f f D(x-y,t)^2 = sum_p G_p(t) G_{p+q}(t) (overall constant dropped).
cosh*cosh = (cosh + cosh)/2 gives the exact atomic form
  B(H-x) = sum_p c_p [cosh(Sig_p x) + cosh(Dl_p x)],  c_p = 1/(8 sinh w sinh w' sinh(w H) sinh(w' H)),
  Sig_p = w_p + w_{p+q} >= 2m (vacuum <-> pair),  Dl_p = |w_p - w_{p+q}| (thermal p -> p+q, Dl in [0, w_max - m]).
CHECKED (check_free_field_check_exact_20261220.py, mpmath dps 60, out_check_exact.txt): propagator vs Matsubara sum (rel. 1e-60); position-space
Wick double sum vs momentum form (1e-60); F readings vs atoms (4.7e-15 in float); Theorem SQ readings-only c^T G c
(mp, Gram of F readings) vs atom side sum phi R^2 (1.0e-12). All scans then use the atom form (positive log-sum-exp).

## 2. Prop FF1 (pairing bound). PROVED
For every spatial bilinear slice source S = sum_{x,y} A(x,y) phi(x) phi(y) (A real symmetric, any f, any q, any d, L, P),
the connected B(H-x) = sum_{(p,p')} W_{pp'} [cosh((w_p + w_p') x) + cosh((w_p - w_p') x)] with W >= 0 (W = |A~(p,p')|^2
times the positive G-prefactors). Hence for every x >= 0 and delta > 0,
  omega_delta(x) <= (cosh b delta - 1)/(cosh 2bm - 1)   for 0 < delta <= 2m,
and by Prop SW the shear ratio obeys r(x) <= 1 - (1 - sech b delta)(1 - (cosh b delta - 1)/(cosh 2bm - 1)) < 1
uniformly in L, d, P, q, x >= b (delta = m, m0 = 0.5: r <= 0.915; observed <= 0.653).
Proof. Fix delta <= 2m, so no pair atom is small. Per pair (p,p'), the small part is at most the thermal atom,
phi_th cosh(Dl x) <= 2(cosh b delta - 1) W cosh(delta x) (present only if Dl < delta), while F gets at least the pair atom
2(cosh(b Sig) - 1) W cosh(Sig x) >= 2(cosh 2bm - 1) W cosh(delta x). Sum over pairs. QED.
Same argument, exact identity: the thermal share of mu at the midpoint is exactly 1/2 (CHECKED: 0.5 +- 3e-15, out_therm.txt).
Prop FF2 (any polynomial slice source). PROVED. For S = sum_x f(x) Q(phi(x)) (or any polynomial in the slice field) of
degree n, Wick's theorem for Wick products w.r.t. the equal-time covariance C_P gives
B - const = sum_{k=1}^n k! V^{-k} sum_{p_1..p_k} |g_k^(p)|^2 prod_i G_{p_i}(t), all coefficients >= 0. A product of k
cosh's is 2^{1-k} sum over signs of cosh((w_1 +- w_2 ... +- w_k) x): 2^{k-1} equal-weight atoms, the top one at
sum w_i >= k m. So omega_delta(x) <= max_{2<=k<=n} (2^{k-1} - 1)(cosh b delta - 1)/(cosh(k b m) - 1) (k = 1 has no small atom
for delta <= m), uniform in L, d, P. (Normal-ordering w.r.t. C_P makes g_k P-dependent; S itself is fixed. Fine.)

## 3. Numbers (check_free_field_scan_20261220.py; out_L1, out_P1, out_L23, out_P3; 360 rows, every row asserts om(0) <= FF1 bound,
## om(b) <= om(0), and both SQ bounds >= om(0); no assertion failed). CHECKED
(1) True omega_delta. Max over all rows: om(0) = 0.065 (m0 = 0.5), 0.082 (m0 = 0.1); FF1 bound 0.235 / 0.249.
L -> infinity first, d = 1, m0 = 0.5 (om(0) / om(b) / r_late):
| q, P | L = 64 | L = 512 | L = 2048 |
|---|---|---|---|
| n=1 (q -> 0), P=64 | 2.4e-4 / 1.5e-4 / 0.6427 | 3.7e-6 / 2.4e-6 / 0.6449 | 2.3e-7 / 1.5e-7 / 0.6450 |
| n=1, P=1024 | 7.9e-5 / 5.1e-5 / 0.6485 | 2.7e-7 / 1.7e-7 / 0.6525 | 1.7e-8 / 1.1e-8 / 0.6526 |
| q = pi/2, P=64 | 1.1e-2 / 3.9e-3 / 0.3378 | 1.27e-2 / 4.6e-3 / 0.3378 | 1.29e-2 / 4.7e-3 / 0.3378 |
| q = pi/2, P=1024 | 1.18e-2 / 4.1e-3 / 0.3336 | 1.20e-2 / 4.2e-3 / 0.3336 | 1.20e-2 / 4.2e-3 / 0.3336 |
q -> 0: om ~ q^2 ~ L^{-2} (Dl_p -> 0, phi ~ (b Dl)^2). q fixed: om(0) converges in L (intensive).
d = 3, L = 8..40, m0 = 0.5, q = pi/2: om(0) = 6e-3..1.9e-2, r_late = 0.285..0.336, converged by L = 24.
P -> infinity at fixed L: om(0) tends to a constant set by the minimiser of Sig_p (e.g. L=16, n=1: 1.188e-2 for all
P >= 64, = (cosh Dl* - 1)/(cosh Sig* - 1 + cosh Dl* - 1) with Dl* = w_q - m). P -> infinity after L -> infinity,
q = pi/2: om(0) decreases slowly (1.6e-2 at P = 256, 1.2e-2 at 1024, 5.8e-3 at 4096 [L = 256]) because
Sig''(-q/2) = 2 w''(pi/4) ~ 0.012 at m0 = 0.5 (near-inflection, quartic minimum). At m0 = 0.1, w''(pi/4) < 0: the minimum of
Sig splits off p = -q/2 and the dominant thermal atoms sit at Dl* in (delta, 2m), F-share 0.39, om(0) ~ 1e-28 at P = 1024.
(2) Shear ratio. sup over watchpoints is always at the latest one (r_sup = r_late in all 360 rows). Max r_late:
0.6528 (m0 = 0.5; -> sech 2m = 0.6531 as q -> 0, L, P -> inf), 0.9802 (m0 = 0.1, sech 2m = 0.9803). q = pi/2 gives
r -> sech(Sig*) ~ 0.333. So q < 1 uniformly; the margin is the gap (sech 2bm), as it must be.
(4) Thermal contamination (check_free_field_therm_20261220.py, out_therm.txt; fit log share = -s P + a log P + c, P = 16..256):
| case | share at t = b in F: s, a | in mu (B): s, a |
|---|---|---|
| d=1 L=4096 q=pi/2 | 0.4952, -0.46 | 0.4947, -0.54 |
| d=1 L=4096 n=1 | 0.4963, -1.25 | 0.4952, -0.46 |
| d=3 L=48 q=pi/2 | 0.4911, -1.64 | 0.4903, -1.79 |
m = 0.4949. So at the early/late end the contamination is e^{-m P} P^{-d/2} = e^{-2mH} H^{-d/2} (one thermal particle),
intensive (L-independent for q fixed), **not e^{-Hm}**. An extra (bq)^2 ~ 1/H appears in F when q -> 0 (a -> -3/2 in d=1).
At the midpoint it is O(1): exactly 1/2 of mu, 2.5e-2..7.5e-2 of F (q = pi/2), up to 0.39 of F (m0 = 0.1).
The heuristic "thermal = e^{-Hm} small" is therefore wrong at the midpoint, where Lemma MP / Theorem SQ are applied.

## 4. Theorem SQ with model-independent rules. CHECKED (bounds valid in every row)
Rule C (fixed, uses only m and the band top): R(z) = T_r(y(z))/T_r(y(z_delta)), y affine [cosh 2m, cosh 2w_max] -> [-1, 1].
ell = 1 exactly (PROVED: on [1, z_delta], y <= y(z_delta) < -1 and |T_r| increases in |y| there). Also PROVED:
SQ_C <= R(1)^2 om_delta(0) + nu([delta, 2m))/F(H) + T_r(y(z_delta))^{-2}, with |R| <= 1 on [z_delta, inf).
Rule K (data, fixed r): kernel (Christoffel) polynomial of nu restricted to Delta >= delta with R(z_delta) = 1; its zeros lie
in that support, so ell = 1 (Cor SQ-f); evaluated in product form. The full-nu Christoffel minimiser (R(z_delta) = 1) puts a root in
[1, z_delta] (ell = 0) and is useless.
Results at r = min(8, (H-b)/2), P >= 64, max over L: rule C <= 0.038 / 0.21 / 0.38 (m0 = 0.5, d = 1/2/3), <= 0.79 / 0.91 / 0.92
(m0 = 0.1). Rule C converges in L in every family (e.g. d = 1, n = 1, P = 1024: 0.0243, 0.0274, 0.0281, 0.0281 for
L = 64, 128, 512, 2048). So **yes: a fixed-degree model-independent certificate stays bounded below 1 uniformly in L**.
Rule K is often far sharper (1e-6..1e-23) but is not uniform: for q = pi/2, m0 = 0.5 it exceeds 1 (up to 1e4), because
R is huge at the small atoms. Two rows (d = 3, m0 = 0.1, n = 1) failed numerically (inf; valid but empty).
Degree vs gap (out_highr.txt, d = 1, L = 2048): with Green's exponent g = arccosh|y(z_delta)| (0.061 at m0 = 0.1, 0.308 at 0.5),
rule C at m0 = 0.1, n = 1, P = 1024 is 0.94, 0.79, 0.43, 0.073, 1.3e-3, 2.5e-5 for r = 4, 8, ..., 128 (~ e^{-2rg} plus R(1)^2 om).
At m0 = 0.5, q = pi/2 the optimum is r ~ 8 (0.019); r = 64, 128 give 0.65, 75, because the R(1)^2 om term grows like e^{2r g'}.
So the useful degree is r ~ log(1/om)/g ~ 1/m: uniform in L, not uniform as m -> 0. This matches the GUESS in
Midpoint-Square-Certificate Sec. 6 (bound ~ om + e^{-2 r g}, needs a volume-uniform margin above delta).

## 5. What this says for the Wilson lane
- PROVED: no free lattice field (any d, any polynomial slice source) is a counterexample to uniform q < 1; the
  reason is the family pairing of Prop FF1/FF2, which is a Gaussian (Wick) identity.
- GUESS: in an interacting theory the analogue is a "source-calibrated pairing" hypothesis: every thermal
  near-diagonal weight rho_th(i -> j) is bounded by K times the vacuum weight of a partner state at Delta >= Delta_1 > delta,
  K uniform in L. Then omega_delta <= K (cosh b delta - 1)/(cosh b Delta_1 - 1) by the same proof. Crossing relates
  <p'|S|p> to <0|S|p, p'> but does not bound one by the other in general; 3L, M1, M2 are exactly models with K = infinity.
  This is a cleaner, checkable target than omega itself, but it is still a gap-type input, not a proof.
- CHECKED: the dilute-gas size e^{-2mH} only governs the ends of the window, not the midpoint.

## 6. Files (all in this branch)
ff_core_20261220.py (model, atoms, omega, ratio, SQ rules C and K); check_free_field_check_exact_20261220.py -> out_check_exact.txt;
check_free_field_scan_20261220.py {L1, P1, L23, P3} -> out_*.txt (columns: om(0), om(b), r_late, r_sup, sech2m, SQ rule C, SQ rule K, degree r,
FF1 bound, thermal F-share at midpoint and at t = b); check_free_field_therm_20261220.py {therm, highr} -> out_therm.txt, out_highr.txt.
Run: cd this branch && OMP_NUM_THREADS=1 python3 check_free_field_scan_20261220.py L1 (each section < 2 min). Printed 0.000e+00 = exp underflow
of a genuinely tiny ratio (< 1e-308); all sums are positive log-sum-exp, no cancellation.

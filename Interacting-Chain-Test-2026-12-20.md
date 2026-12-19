# Interacting test of the volume-free small-Delta weight: exact Ising-type chains (2026-12-20)

Labels: PROVED (full argument here), CHECKED (script + output in chain_test_20261220/), GUESS.
Setting as in Small-Delta-Weight / Free-Field-Volume-Test: K = e^{-tau H_spin} (PSD, self-adjoint, so reflection
positive in time), even P, H = P/2, F(H-x) = sum phi cosh(Delta x), omega_delta(x), r(x) = F(x-b)/F(x), b = 1 step.
delta = half the lowest Delta in the support of S|0> (as specified). "Latest watchpoint" x = b, midpoint x = 0.

## 0. Bottom line
1. Where S|0> contains the lightest particle at momentum q (Z2 broken: models A, A3, D; this is the Wilson-plaquette
   situation), everything is fine: about 780 exact rows, L = 6..15, P = 4..64, omega_delta(0) <= 0.51, r_sup <= 0.90
   (about sech(b eps_lo), the gap value). At fixed q and P, omega and the thermal share are L-stable (L = 9, 12, 15).
   As P grows at fixed L, omega -> 0 like e^{-H(Sigma_th - eps_lo)}, with Sigma_th - eps_lo ~ m for q = 2pi/L.
   The mechanism is **one-particle dominance of the vacuum row**, not the free-field crossing pairing.
2. Where symmetry removes the one-particle line (Z2-even source in a Z2-symmetric chain: free fermion B AND
   non-integrable C), the target **fails jointly in (L, P)**: at fixed L, P -> infinity, the thermal atom
   |k=0> -> |k=q> (one particle) has a lower Sigma = E_a + E_b than every vacuum -> pair atom, because in 1+1D the
   finite-volume two-particle levels are lifted (fermion-like quantization, S(0) = -1). With q = 2pi/L this gives
   omega_delta -> 1 and r_late -> sech(b(eps_{2pi/L} - m)) -> 1 (r = 0.909 at L = 14, P = 64 in C; 0.970 in B).
   In the order L -> infinity first (fixed P), these models look fine (omega decreasing in L). PROVED for B, CHECKED for C.
3. The pairing ratio thermal/vacuum-row is intensive only in the dilute window L e^{-mP} << 1. At fixed P it grows like
   Z(P) - 1 ~ e^{c L e^{-mP}} (CHECKED: (Fth/Fvac)/(Z-1) is L-stable), while omega itself stays L-stable. So a
   "thermal <= K x vacuum-row" hypothesis is false at fixed P as L -> infinity in every model; a volume-free version
   must pair each thermal transition i -> j with creation atoms i -> i + pair from the same background i (GUESS).
Caveat: L <= 15 is small; q fixed needs L multiple of 3 or 4, so only 3 sizes per q. Discreteness of lattice momenta
moves atoms across the sharp cut |Delta| < delta, so omega_delta (not r) jumps between sizes. Read trends, not limits.

## 1. Models, method, checks. CHECKED
H = -J sum Z_jZ_{j+1} - J2 sum Z_jZ_{j+2} - g sum X_j - hz sum Z_j, periodic, J = 1. tau set so tau*gap ~ 0.5 (as m = 0.495
in the free-field test). A: g 1.5, hz 0.1 (paramagnet, non-integrable), tau 0.39. A3: g 1.5, hz 0.3, tau 0.22.
B: g 1.5, hz 0 (free fermion), tau 0.5. C: g 2, J2 0.3, hz 0 (Z2-symmetric, non-integrable), tau 0.44.
D: g 0.6, hz 0.3 (ferromagnet in a field, confined "meson" spectrum), tau 0.14. All have a unique ground state, gap 0.47-0.57 (scaled).
Source S = sum_j sin(qj + s) o_j, o_j = Z_jZ_{j+1} ("zz") or X_j ("x"), q = 2pi n/L in {pi/2, 2pi/3, 2pi/L}; <0|S|0> = 0 by
translation; with s = 0 (x) or s = q/2 (zz, bond centres) S is odd under the site/bond reflection j -> -j, and for
2q != 0 the phase s drops out of all atoms exactly, so every s gives the same numbers.
Exact diagonalization per translation sector (dense eigh, up to 2^15/15 ~ 2.2k states), O_q maps sector k to k - q.
ip_core.py, ip_atoms.py. check_brute.py -> out_check_brute.txt: sector atoms vs full 2^L brute force B(t),
6 cases x 3 (P,t), rel. error <= 7e-14 (s = 0.37 in brute force: s-independence confirmed).
Large L (scan_big.py): atoms dropped only if provably < e^{-50} of the vacuum atom at every x and every H >= Hmin
(bound: value <= lA - 2H min(Ea,Eb)); identical to unpruned output at L = 12 (all digits).

## 2. Joint maxima (summarize.py -> out_summary.txt; 1300+ rows; latest watchpoint was the sup in every row). CHECKED
| model (S|0> has 1-particle line?) | max omega_delta(0) | max r_sup | where |
|---|---|---|---|
| A (yes) | 0.127 | 0.816 | q = 2pi/L; r -> sech(b m) = 0.887 as L grows |
| A3 (yes) | 0.053 | 0.861 | same |
| D (yes, mesons) | 0.506 | 0.896 | P = 4, q = 2pi/3; flat bands, r ~ sech(b eps_q) |
| B free fermion zz / x (no) | 1.000 / 1.000 | 0.964 / 0.970 | q = 2pi/L, P = 64 |
| C non-integrable zz / x (no) | 1.000 / 1.000 | 0.909 / 0.909 | q = 2pi/L, P = 64 |
At fixed q (pi/2, 2pi/3) B and C have r_sup <= 0.70; omega_delta in B x reaches 0.83 at L = 15,
P = 64 but the dominant atoms sit just under delta (r = 0.50); with delta/2 omega = 1e-5..1e-42 (out_halfdelta.txt).

## 3. Volume dependence at fixed q = 2pi/3. CHECKED (out_*_2pi3.txt, big_*_L15.txt)
omega_delta(0) [total thermal F-share at x = 0] / r_late, at P = 16:
| model | L = 9 | L = 12 | L = 15 |
|---|---|---|---|
| A zz | 3.5e-2 [5.2e-2] / 0.2524 | 4.9e-2 [6.2e-2] / 0.2528 | 7.7e-3 [6.6e-2] / 0.2529 |
| A3 zz | 7.0e-3 [1.6e-2] / 0.5226 | 8.8e-3 [1.7e-2] / 0.5227 | 9.5e-3 [1.7e-2] / 0.5227 |
| D zz | 3.4e-2 [4.1e-2] / 0.8101 | 3.6e-2 [4.1e-2] / 0.8101 | 3.6e-2 [4.2e-2] / 0.8101 |
| B zz | 5.4e-2 [8.3e-2] / 0.1487 | 8.6e-2 [1.07e-1] / 0.1507 | 1.00e-1 [1.17e-1] / 0.1514 |
| C zz | 1.0e-2 [0.49] / 0.0977 | 3.4e-2 [0.33] / 0.0927 | 6.0e-2 [0.27] / 0.0936 |
| B x | 0.16 [0.95] / 0.343 | 0.33 [0.93] / 0.355 | 0.43 [0.92] / 0.359 |
r_late is L-stable to 3-4 digits and the thermal share to 1-2 digits in A, A3, D; omega_delta jumps (A: 4.9e-2 -> 7.7e-3) because
the thermal atoms p -> p+q with Delta just below delta exist or not depending on L. A3 at P = 8, 16, 32, 64:
omega(0) 2.1e-2, 8.8e-3, 5.3e-4, 6.3e-7 (L = 12) vs 2.3e-2, 9.5e-3, 5.4e-4, 6.2e-7 (L = 15). P = 64 to L = 15 is
far from the regime P >> L^2 where Section 4 bites, so these fixed-q runs cannot rule it out for B, C at larger L.

## 4. Fixed volume, P -> infinity (limit.py -> out_limit_min.txt, q = 2pi/L)
Lemma PL. PROVED. For fixed finite K, S: as H -> infinity, e^{H Sigma_min} F(H - x) -> sum over the atoms with
Sigma = E_a + E_b = Sigma_min of phi cosh(Delta x). Hence if every such atom has |Delta| = Delta*, lim r(b) = sech(b Delta*);
if the minimisers are vacuum-row atoms with Delta = eps_lo > 2 delta, lim omega_delta = 0. (Finite sum; the rest is e^{-cH}.)
Prop FF-fermion. PROVED for the stated sizes, with a CHECKED input (nonzero thermal amplitude, L = 6..12) (standard Jordan-Wigner/Bogoliubov solution; finite-size sector offset e^{-L/xi} neglected,
the margin below is checked exactly). Model B, Z2-even bilinear source (zz or x), q = 2pi/L, L >= 6: vacuum (NS sector,
momenta odd multiples of pi/L) to two fermions with k1 + k2 = q, k1 != k2: Sigma_vac,min = eps(pi/L) + eps(3pi/L);
thermal (R sector) |k=0> -> |k=q>: Sigma = eps(0) + eps(2pi/L). Since eps is even and increasing in |k| on [0, pi],
Sigma_vac,min > Sigma_th. Given a nonzero thermal amplitude (CHECKED: |M*|^2/|M_vac|^2 = 0.41..0.85 zz, 2.5..2.9 x),
Lemma PL gives lim_P r_late = sech(b(eps(2pi/L) - eps(0))) -> 1 as L -> infinity. So no uniform q < 1 over all (L, P).
Exact check: Sigma_vac,min = 2.14145 at L = 8 equals 0.5[eps(pi/8) + eps(3pi/8)] to 5 digits.
| model | L = 6 / 8 / 10 / 12: dSigma = Sigma_vac,min - Sigma_th,min | lim r_late | r_late at P = 64 |
|---|---|---|---|
| B zz, x | +0.735 / +0.560 / +0.434 / +0.345 (L^2 dSigma 26..50) | 0.736 / 0.860 / 0.922 / 0.955 | 0.736 / 0.860 / 0.922 / 0.954 |
| C zz, x | +0.790 / +0.698 / +0.598 / +0.510 | 0.524 / 0.684 / 0.794 / 0.864 | 0.524 / 0.684 / 0.794 / 0.864 |
| A, A3, D zz | -0.47..-0.51 at every L (vacuum 1-particle wins by ~ m) | omega -> 0 | omega(0) <= 2e-7 |
C at L = 13, 14: r_late(P = 64) = 0.889, 0.909, still rising; omega(0) = 1.000. The crossover is fast (H* = 1/dSigma ~ 1.3..3)
at these L, and dSigma ~ 1/L^2 means H* ~ L^2: for L -> infinity first, the failure moves to P >> L^2.
In C (non-integrable) the inequality is CHECKED, not proved; it is the generic 1+1D two-particle level repulsion
(S(0) = -1). GUESS: in d = 3 the sign of the two-particle finite-volume shift (scattering length) decides the same race.
Contrast: free boson (Prop FF1) has the vacuum partner |0, q> at exactly Sigma_th, so this mechanism is absent there.

## 5. Pairing ratio (pairing.py -> out_pairing_2pi3.txt; check_dilute.py -> out_dilute.txt). CHECKED
Thermal small-Delta F (no ground-state leg) / vacuum-row F, at x = 0, q = 2pi/3:
- Dilute window (P >= 16 here, log Z(P) < 0.2): roughly L-stable, e.g. A zz P = 16: 3.6e-2, 5.3e-2 (L = 9, 12);
  D P = 16: 3.5e-2, 3.7e-2, 3.7e-2 (L = 9, 12, 15); B zz mu-ratio thermal/vacuum ~ 0.9-1.2 (free-fermion near-crossing).
- Non-dilute (D, P = 2): ratio 6.4, 19.4, 58 for L = 6, 9, 12, tracking Z(P) - 1 (log Z = 2.19, 3.29, 4.38);
  (all-thermal / vacuum)/(Z - 1) = 1.44, 1.41, 1.40, and omega(0) = 0.514, 0.518, 0.522: omega intensive, ratio not.
  Same pattern in A, B at P = 2..4 (normalized ratio within 7% from L = 9 to 12).
- Without a one-particle line (B, C) the ratio is not bounded in P at fixed L: it grows like e^{H dSigma} (Section 4),
  e.g. C zz q = 2pi/L, L = 14: 1.08 (P = 16) -> 35 (P = 32) -> 3.8e4 (P = 64).
- Large intensive constants occur: B x (X_j nearly commutes with the paramagnetic vacuum, so pair creation is weak):
  thermal/vacuum mu-ratio 21..640 at L = 12. Any K in a pairing hypothesis is source dependent.

## 6. What this says for the Wilson lane
- CHECKED: an interacting, local, gapped, reflection-positive model can satisfy the target uniformly in L and P with no
  crossing identity: it suffices that S|0> has the lightest one-particle line at E_lo < Sigma_th (here 2m - E_lo ~ m)
  and that thermal transitions cluster (thermal share L-stable). The plaquette source with momentum q couples to the
  lightest glueball, so Wilson is of this type (GUESS: no selection rule removes that line for sin(q x + s) plaquette sums).
- PROVED/CHECKED: the free-field crossing pairing is a bosonic finite-volume coincidence. Without the one-particle line
  the uniform target genuinely fails in the joint (L, P) family (Section 4), so any proof must use the one-particle
  overlap (a source-calibrated lower bound on <glueball_q|S|0>) or fix the order L -> infinity before P -> infinity.
- GUESS (refined target): omega_delta <= C(1-particle overlap, gap, cluster constants) uniformly, via a row-by-row
  comparison (for each background i, transitions i -> j vs creations i -> i + particle), not via the vacuum row.
- Not shown: anything about the Wilson measure at beta ~ 1; anything at L -> infinity proper (L <= 15).

## 7. Files (chain_test_20261220/)
ip_core.py (sector diagonalization, source blocks, brute force), ip_atoms.py (atoms, pruning, omega, ratios).
check_brute.py -> out_check_brute.txt. scan.py MODEL OP Q Ls Ps -> out_<M>_<op>_<q>.txt (run_all.sh, 30 files, L 6..14,
P 4..64); scan_big.py -> big_*_L15.txt (run_big.sh). summarize.py -> out_summary.txt. limit.py -> out_limit_min.txt.
pairing.py -> out_pairing_2pi3.txt. check_dilute.py -> out_dilute.txt. check_halfdelta.py -> out_halfdelta.txt.
Columns of scan output: L n P | gap eps_lo delta | om(0) om(b) r_late r_sup x_sup | pair(0) pair(b) thermal-share(0) vac-small(0).
Run: cd chain_test_20261220 && OMP_NUM_THREADS=1 python3 scan.py C zz min 8,10,12,14 16,32,64 (< 2 min); L = 15 needs ~4 min, 3 GB.

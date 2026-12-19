# Center-vortex ('t Hooft) free energy vs the shear small-Delta weight: exact 2+1D Z2 test

Labels: PROVED (argument here), CHECKED (script + output in vortex_test_20261220), STANDARD (cited), GUESS.
Model: exact transfer matrix of check_strong_coupling_z2_20261220.py (copied unchanged), plaquette plane-wave
source S, b = 1, delta = m_s/2, readings as in Small-Delta-Weight / Midpoint-Square-Certificate. Shear columns use even P only.
Files: vt.py (all quantities), crossing.py, analyse_vt.py (post-checks), out_3x3.txt, out_4x3_{a,b}.txt,
out_3x4_{a,b}.txt, out_girth2.txt (2x2, 3x2, 2x3, 4x2, 2x4), out_crossing.txt.

## 1. Definitions (exact)
Time t, spatial x (code dir 0, length L1), y (code dir 1, length L2). Code sector s = 2 e_x + e_y, with e_x, e_y the
electric winding parities. Z_e = Tr_e K^P.
- Temporal twists (center twist in the (t,x), (t,y) or both planes): Z(k) = sum_e (-1)^{e.k} Z_e and F_k = -log(Z(k)/Z).
  In the confined regime this is evaluated as -log1p(-2 Z_odd/Z), so there is no cancellation.
- Spatial twist ((x,y) plane, one vison): Z_xy = Tr K_tw^P, where K_tw flips the sign of one spatial plaquette on
  every slice, and F_xy = -log(Z_xy/Z).
- Electric flux free energies F_e = -log(Z_e/Z_0). Torelon energy E_tor = min_{e != 0} min spec_e. Vison energy = E_0(tw).
CHECKED (isotropy): on rows where P equals a spatial side, (t,y) and (x,y) twists are related by a lattice rotation.
In all 80 such rows (3^3, 2^3 and 4x3x4, among others) F_ty = F_xy agrees to all printed digits. This also fixes which e pairs with which k.
CHECKED (beta_c): F_tx(2^3) = F_tx(3^3) crosses at beta = 0.737 (out_crossing.txt). STANDARD duality with 3D Ising
gives tanh beta_c = exp(-2 K_c), K_c = 0.2216546, so beta_c = 0.7614.

## 2. Prop VT: vortex free energies control the flux-sector part of omega, and only that. PROVED
Split omega_delta(0) = omega^(0) + omega^flux by the sector of the atom (sector 0 vs e != 0). Then

  omega^flux <= 2(cosh b delta - 1) ||S||^2 (1 - Z_0/Z) / F(H),   1 - Z_0/Z = (1/4) sum_{k != 0} (1 - e^{-F_k}) <= (1/4) sum_k F_k.

Proof. The small atoms of sector e weigh <= 2(cosh b delta - 1) B_e(H), with B_e(H) = Tr_e(K^H S K^H S)/Z (Lemma MP, per sector).
Hoelder with Schatten exponents (4, inf, 4) and A = K^H >= 0 gives Tr(A S A S) = ||A^{1/2} S A^{1/2}||_2^2 <= ||S||^2 Tr A^2,
so B_e(H) <= ||S||^2 Z_e/Z. S preserves every sector. Summing over e != 0 and using
Z_0/Z = (1/4) sum_k Z(k)/Z (Fourier inversion) finishes the proof. QED
CHECKED: 0 violations in 1334 rows. The single flagged row is P = 3, which is odd, so the atom formula does not apply there (out_analyse.txt).
Corollary (fixed finite model, P -> inf). PROVED: F_k(P) ~ 2 sum_{e.k odd} Z_e/Z decays at rate E_e. F(H) >= vacuum-row
atom ~ e^{-H m_s}. So omega^flux -> 0 whenever 2 E_tor > m_s.
CHECKED: the measured decay rate of F_ty equals the sector minimum. Examples: 0.8931 at 4x2, beta 0.5, and 1.6616 -> 1.660 at 4x3, beta 0.5.
Exact fate criterion. PROVED, by comparing exponents in a finite exponential sum: omega_delta(0) -> 1 iff the smallest
E_i + E_j over small atoms is below the smallest over large atoms. The vacuum row puts the latter at <= m_s. Using m_s
as the proxy (header "P->inf:" in the outputs), the P = 40 -> 60 trend agrees in 78/78 (L, beta) cases.
The Hoelder constant is very loose: Hol / omega^flux reaches 1e12 at 3x3, beta 0.1. Only the rate is sharp.

## 3. Data. CHECKED (b = 1, values at P = 60 unless noted; full rows in the out files)
| L, beta | m_s | 2E_tor | vison E | F_ty | F_xy | omega0 P=20 / 60 | r1 | MP | SQ (P=40) |
|---|---|---|---|---|---|---|---|---|---|
| 3x3 0.3 | 4.99 | 7.16 | 3.5e-5 | 1.1e-93 | 2.1e-3 | 2.9e-16 / 4.1e-36 | 0.014 | 7.1e-2 | 4.1e-26 |
| 3x3 0.5 | 3.13 | 3.32 | 5.7e-3 | 1.0e-43 | 0.34 | 8.3e-7 / 6.8e-14 | 0.087 | 0.14 | 3.1e-10 |
| 3x3 0.6 | 2.60 | 1.72 | 4.6e-2 | 9.0e-23 | 2.78 | 2.7e-3 / 6.8e-5 | 0.148 | 0.17 | 4.9e-4 |
| 3x3 0.7 | 2.45 | 0.64 | 0.24 | 8.4e-9 | 14.1 | 4.9e-8 / 3.4e-22 | 0.371 | 0.53 | 1.5e-12 |
| 3x3 0.76 | 2.57 | 0.33 | 0.45 | 8.9e-5 | 26.7 | 1.2e-8 / 4.3e-25 | 0.280 | 0.37 | 2.5e-13 |
| 3x3 0.9 | 3.11 | 0.09 | 1.00 | 0.15 | 60.4 | 7.2e-12 / 5.8e-35 | 0.129 | 0.22 | 1.2e-13 |
| 3x3 1.2 | 4.49 | 0.01 | 2.00 | 1.91 | 121 | 3.7e-19 / 3.2e-56 | 0.027 | - | - |
| 4x3 0.5 (P<=28) | 3.03 | 3.32 | 8.8e-4 | (P=20) 7.6e-15 | (P=20) 1.8e-2 | 1.9e-6 / (P=28) 1.1e-7 | 0.096 | 0.15 | (P=20) 2.7e-6 |
| 3x4 0.5 (P<=28) | 3.12 | 3.32 | 8.8e-4 | (P=20) 8.6e-21 | (P=20) 1.8e-2 | 3.7e-12 / (P=28) 7.6e-16 | 0.089 | 0.14 | (P=20) 6.3e-12 |
| 4x2 0.5 * | 2.78 | 1.79 | 1.4e-2 | 1.1e-23 | 0.83 | 0.145 / 0.986 | 0.744 | 4.5 | 0.949 |
| 4x2 0.6 * | 2.36 | 0.78 | 8.9e-2 | 1.6e-10 | 5.31 | 0.837 / 1.000 | 0.609 | 1.22 | 1.000 |
| 3x2 0.5 * | 3.01 | 1.84 | 4.1e-2 | 2.2e-24 | 2.48 | 0.083 / 0.933 | 0.490 | 2.8 | 0.651 |
(* girth 2: one side has length 2.) No row has omega0 above MP or above SQ (analyse_vt.py, check (d)).
In every 3x3, 4x3, 3x4, 2x2, 2x3 and 2x4 row computed, omega0 -> 0 as P grows.
PARTIAL: the 4x3 and 3x4 scans reached only beta 0.3 and 0.5, with P <= 28 (the CPU was shared with the W-box job). I stopped them to free the CPU.
Those rows behave like 3x3: the small weight is in the flux sector of the length-3 side, 2E_tor = 7.16 / 3.32 > m_s, and omega -> 0.
Rerun the rest with: python3 vt.py 4 3 0.6,0.7,0.76,0.9,1.2 4,8,12,20,28,40,60 20,40 (about 5 min per beta on a free core).

## 4. Findings
(F1) Confining F_v, yet omega_delta -> 1. CHECKED. At 4x2, beta = 0.5 the temporal-twist free energy has a clean area
law, F_ty ~ e^{-0.893 P} with 0.893 = sigma * 2. The vison is nearly free (E = 0.014), the standard confined signature.
Yet omega0 = 0.145 -> 0.774 -> 0.986 (P = 20, 40, 60). The same happens at 4x2, beta 0.4 and 0.6 and at 3x2, beta 0.4 and 0.5.
Mechanism (exact atom): a thermally populated torelon (electric string around the short side, E = 0.893) is moved by S
to a string excitation at E = 1.583. That gives Delta = 0.69 < delta = 1.39 and E_i + E_j = 2.476 < m_s = 2.777, so
this channel beats the vacuum row. 100% of the small weight is in sector e_y.
Caveat: the shear ratio r1 rises (0.14 -> 0.74) but stays <= sech(b Delta_dom), which is 0.80 here and 0.61 at beta 0.6.
So this is a counterexample to controlling omega with delta = m_s/2, not to q < 1 at this fixed L.
(F2) Deconfining F_v, yet omega tiny. CHECKED. At 3x3, beta >= 0.7 the cube test is on the deconfined side
(F_tx(3^3) > F_tx(2^3) past 0.737). The vison costs 0.24 to 2.0, so F_xy = 14 to 121 at P = 60. On this torus F_ty decays
only at the tiny tunnelling rate E_tor = 0.32 to 0.005, which is the finite-L remnant of deconfinement. Yet omega0 = 3e-22 to 3e-56 at P = 60. The flux sectors are near-degenerate
copies of sector 0, so they add no small-Delta atoms (A_flux > A_sec0 > m_s throughout).
So omega is not a function of the phase in either direction.
(F3) Near beta_c. CHECKED on 3x3: the largest omega0 at fixed P is at beta = 0.6, on the confined side of the
crossover (2.7e-3 at P = 20). It is 100% flux-sector: torelon 0.858 -> 1.924, A = 2.78 against m_s = 2.60, a margin of only
0.18, so it decays slowly. At beta = 0.7 to 0.8 the small weight moves to sector 0 and decays fast; there r1 is set by the
large-Delta thermal channel (Delta = 1.6), not by small atoms. GUESS: the dangerous regime is "light torelons with soft string
excitations", i.e. sigma L comparable to m_s / 2. This is not the deconfined side.
(F4) What F_v cannot see. PROVED, structural. (a) The untwisted readings B(t) live entirely in the magnetic m = 0
sector. F_xy (the spatial twist / vison free energy) enters no reading, so no identity can link it to omega. Only
correlations through the spectrum are possible. (b) omega^(0) depends only on sector-0 spectral data of (K, S). The F_k depend
only on the traces Tr_e K^P. So F_v bounds omega^flux and nothing else. In all Z2 rows tested, sector-0 small atoms had
A_0 > m_s (CHECKED, not a theorem). By Prop R (Midpoint-Square-Certificate), abstract models with any sector-0 behaviour exist.

## 5. Relevance to the shear target. GUESS
For SU(N) the same Fourier structure holds: Z_N electric-flux sectors are given by the Z_N transform of the temporal twists
(STANDARD, 't Hooft). So Prop VT transfers verbatim with Z_N characters: vortex free energies bound only the
center-flux (torelon) contamination of the small-Delta weight. In the registered isotropic order (side = period -> inf),
E_tor ~ sigma L -> inf whenever sigma > 0, so this channel is already harmless there, as in Follow-up 7's dilute window.
The thin-torus counterexample (F1) needs fixed L with P -> inf. The open part of the target (Prop EQ: the gap of the
selected measure) lives in sector 0, which F_v does not touch. So, on this evidence, the 't Hooft free energy is not
a route to uniform q < 1. At best it removes one thermal channel that the isotropic order removes anyway.
Not done: SU(2) (no exact transfer matrix at these sizes), 4x4 (sector dimension 32768, too big for dense diagonalisation),
an error-aware version for Monte Carlo readings.

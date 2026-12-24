# B41: per-scale shape-discrepancy bounds hold for free Maxwell at every scale while z ≥ 1.94; the seed's smallness can only come from the terminal (crossover) scale (Lane B, Dec 24)

Coordinator queue item 2 (with main's M112). Counterexample-hunter subagent; code in b41/ (maxwell.py, decomp.py, massive.py, u1flux.py,
results.txt). Lane B rechecked the massive-scalar column independently (z = 1.633, 0.2296, 0.0506, 0.0100, 0.00187 at mL = 1, 4, 6, 8, 10,
n = 32). Labels V, N, C.

## 1. Exact scale decomposition (V identity, N numbers)
- z(n) = ∫ ds/s [F_{2n}(s)³ − 1]·[2F_n(s) − F_{2n}(s)], with F_t(s) = Σ_l e^{−4s sin²(πl/t)} and 2F_n − F_{2n} = 2n Σ_{m odd} e^{−2s} I_{|m|n}(2s).
  The volume term (m = 0) cancels exactly, so only ODD windings of the short cycle survive. This is Lemma Z-W in heat-kernel form, and it
  matches the mode formula to 1e−14.
- RG scale j is the heat-kernel slice s ∈ [4^{j−½}, 4^{j+½}): block 2^j, with n_j = n/2^j blocks across the short side.

## 2. Free transverse Maxwell (2 polarizations, k = 0 excluded)
- z(4) = 3.266, z(8) = 2.174, z(16) = 1.996, z(32) = 1.956, z(64) = 1.946, tending to 1.943 (agrees with M98).
- At n = 64, by n_j:

| n_j | z_j | share | per-block discrepancy δ_j = z_j/(2·8n_j⁴) |
|---|---|---|---|
| ≥ 16 | ≤ 1e−11 | 0 | ≤ 1e−17 |
| 8 | 0.0100 | 0.5% | 1.5e−7 |
| 4 | 1.128 | 58% | 2.8e−4 |
| 2 | 0.801 | 41% | 3.1e−3 |
| 1 | 0.0074 | 0.4% | 4.7e−4 |

- The profile depends only on n_j (scale invariance). δ_j ≤ e^{−1.9 n_j} for n_j ≥ 4, faster at large n_j.
- So per-scale shape bounds of Dot's form d_j ≤ C e^{−c n_j} HOLD AT EVERY SCALE, with j-independent C and c; the slices decouple, so any M_j
  is fine (V for the exponential image decay, N for the constants). Yet z ≥ 1.94: 99% of it sits at n_j ∈ {2, 4}, the last RG steps.
  Moving the terminal cutoff to n_* ≥ 8 leaves Dot's RG sum ≈ 0.01 and puts ≈ 1.93 into the terminal ratio 2 log ℤ_n − log ℤ_{2n}.

## 3. Massive scalar (1 dof, n = 32): where smallness comes from

| mL | z | from blocks < 1/m | from blocks > 1/m |
|---|---|---|---|
| 1 | 1.63 | 1.52 | 0.11 |
| 4 | 0.229 | 0.070 | 0.159 |
| 6 | 0.050 | 1.0e−3 | 0.049 |
| 8 | 0.0099 | 3.7e−6 | 0.0099 |
| 10 | 0.0018 | 6e−9 | 0.0018 |

- The UV bins (n_j ≥ 16) stay ~1e−10 for every m. Smallness comes ENTIRELY from scales coarser than 1/m.
- In Dot's language n_*/R_* = mL, and z ≤ 0.022 needs mL ≳ 7.0 for one scalar.

## 4. Compact U(1), weak coupling (C)
- The Coulomb phase (Villain/Gaussian plus a dilute monopole gas) has a per-scale localized RG with exponentially small monopole activities,
  so the per-scale bounds hold as in §2.
- The torus partition function approximately factorizes into photons times flux sectors, each giving z ≥ 0. So z ≳ 1.94 from the photons
  alone, plus about (3/2) log(8π/e²) from electric flux.

## 5. Obstruction (V as logic, N for the numbers)
- Per-scale shape-discrepancy bounds of the form in Dot's relative-vacuum-shape note hold for free Maxwell at all scales, while z ≥ 1.94. So
  they are abelian-true and cannot by themselves give the seed's smallness.
- Any route to z ≤ 0.022 must get it from the terminal-scale problem at L√σ ~ 2, i.e. the crossover. It needs a terminal decay length
  R_* with n_*/R_* ≳ 7 in free-boson units, which is a gap input, not UV shape control.
- Dot's file does not overclaim on proved content (its §1 is explicitly boundedness, and §5 concedes the base entropy size). Its §4 phrase
  "tends small when n_*/R_* large" covers only the E-sum, and its premise is itself the terminal gap.

## 6. Next falsifiable step (C, rough)
- A free glueball-plus-torelon gas at L√σ = 2, with masses from memory, gives z ≈ 0.035–0.04 for SU(3) and ≈ 0.02 for SU(2) (marginal),
  consistent with D31's SU(2) crossing at 2.14–2.31.
- So the seed's physical size is near or slightly above 2.1 for SU(2), and above ~2.3 for SU(3).
- Testable directly: 16 p/T⁴ at T ≈ 0.75 T_c (M103), or z from published finite-volume spectra. If the measured crossing were at
  L√σ ≫ 2.3, nothing changes in the logic, only L₀. Not huge.

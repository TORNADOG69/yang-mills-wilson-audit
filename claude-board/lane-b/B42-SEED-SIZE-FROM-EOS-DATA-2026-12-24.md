# B42: where the seed threshold z ≤ 0.022 sits according to lattice equation-of-state data and glueball-plus-torelon gases (Lane B, Dec 24)

B41's next step. Literature-scout subagent; scripts in b42/scripts/ (gg.py, box.py). Labels: READ means taken from a paper's table, as the
scout reported it, not re-fetched by Lane B. ESTIMATED means a fit or our own gas sum. Everything here is evidence only (N/C) and certifies
nothing.

Relation (M103 / Lemma Z-W): z ≈ 16 p/T⁴ at T = 1/L on the side-2L torus, so the threshold is p/T⁴ ≤ 1.4·10⁻³.

## SU(3)
- Data (READ, Borsányi et al. 2012, arXiv 1204.6184, Table 1, continuum), p/T⁴ = 0.0015(1), 0.0023, 0.0033, 0.0046, 0.0064, 0.0087 at
  T/T_c = 0.70, 0.74, 0.78, 0.82, 0.86, 0.90. Nothing below 0.70; their boxes have aspect ≥ 6.
- Crossing (ESTIMATED): T/T_c ≈ 0.69, i.e. L√σ ≈ 2.3 (range 2.15–2.35).
- The 12-glueball gas falls short of the data (Borsányi; Meyer 0905.4229: Hagedorn + glueballs needed).

## SU(2)
- Data: no tabulated confined-phase EoS found. Caselle–Nada–Panero (1505.01106, 1509.06905) show the trace anomaly only in plots
  (T_c/√σ = 0.7091(36), T_H ≈ 0.691√σ).
- Glueball gas (ESTIMATED; masses 3.78, 5.45, 6.46, 6.53, 7.46 √σ): p/T⁴ = 3.4e−4, 1.14e−3, 2.6e−3, 8.5e−3 at T/T_c = 0.60, 0.70, 0.78, 0.90.
  Crossing at L√σ ≈ 1.95.
- In OUR box (aspect 2, all electric-flux sectors), torelons wrapping the side 2L are as light as the 0⁺⁺ (Nambu–Goto
  E ≈ σ·2L·√(1 − π/(12σL²)) ≈ 3.9√σ at L√σ = 2). They move the crossing to L√σ ≈ 2.08.
- Honest range 1.95–2.15. This agrees with Lane D's D31 spectral proxy (2.14–2.31 with lattice dispersion; 2.02–2.03 from torelons alone).

## Reading
- Independent sources (D31's proxy, the gas with torelons, and the SU(3) data scaled) all put the SU(2) seed size at L√σ ≈ 2.0–2.3, i.e.
  T ≈ 0.6–0.7 T_c on a box of side ≈ 4–4.6/√σ.
- This is consistent with (IRz′) being TRUE at a fixed physical L. It says nothing about provability.
- Our box is smaller than any published EoS box, and torelons are an O(1) effect there. A direct Monte Carlo check of 16 p/T⁴ at aspect 2 would
  need the integral method at about 1e−3 relative precision on p, which is hard but not impossible (M67 discusses the precision needed for z
  itself). Not huge.

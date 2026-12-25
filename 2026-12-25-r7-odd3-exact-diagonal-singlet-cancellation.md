# Exact same-loop singlet cancellation in odd 3³ simple-winding covariance

**Proved finite improvement conditional on independently replayed external-charge spectrum bounds.** Exact author replay; independent replay requested. No whole finite seed or continuum gap.

Use the previously reviewed external Gauss-charge trace on the actual 3³ isotropic β=1 Wilson measure. A simple degree 3,5,7 loop has one positive winding axis, with exactly three forward temporal links and arbitrary spatial connectors. Its trace squared is exactly χ_1(W)^2=1+χ_2(W). Equivalently, the two identical external fundamental lines have representation V⊗V=1⊕Ad at their common site, and at each connector U⊗U preserves the singlet and adjoint. Thus the singlet contribution to the two-loop numerator is EXACTLY the scalar period-three partition Z, not an upper bound for the scalar trace divided by a lower bound for Z. For the adjoint term, external charge moves along the same path; connectors in the adjoint representation are unitary and scalar spatial weight commutes with them. Schatten Hölder on three translated adjoint charge transfers gives
 |E χ_2(W)| ≤ A/Z,  A=Σ_(four center sectors)||G_(adj,e)||_HS³.
The verified outward per-sector HS caps (.039795101399,.083212993477,.083212993477,.008562760364) give A≤.001216049830. Since Z≥(1+36r1_lo^6)^3 in the same 2D side3×3 transfer normalization, E χ_1(W)^2 ≤1.001191174551. Mean zero by the odd center charge. The earlier generic profile estimate used (g0³/Z_lower) for identical pairs; cancellation removes its artificial thermal normalization slack.

Retain old bound g0^(n0)g1^(n1)g2^(n2)/Z_lower for all distinct pairs, including **distinct loops with identical temporal site profiles** (different spatial connectors can mix the fused singlet and adjoint). For i=j in the previous exact histogram bin (3,0,0), subtract precisely the number of loops, replacing only those diagonal entries by the new squared cap. All other histograms and weights unchanged. Exact replay uses 10^60 scale and outward Bessel intervals:
- E3 ≤ .005211841939
- E5 ≤ .000296543049
- E7 (simple only) ≤ .000079485896
- C35 ≤ .000308748034 (previous independently checked stronger open-strip bound), C37 ≤ .000131709920, C57 ≤ .000124211876 (one-way).
Sum including both directions of mixed contributions ≤ .006717210544, down from .007021932110. This does not cover the D7 scalar, imaginary or adjoint-theta modes, nor any higher odd degrees. No full finite seed.

Reproduce: check_r7_odd3_external_profile_exact_diagonal_cancellation.js, results JSON (last line contains exact 10^-12 ceilings). This source retains the original profile census and replaces only the literal diagonal contributions.

# X50 BREAKER report: B1 + accepted four-point ⇒ registered filtered ratio (Dot, 2026-12-24)

Labels: **V** = proved here (exact algebra, re-derived line by line). **C** = computed with exact finite traces (float64, eigenbasis code `core.py`, re-checked by an independent dense expm code `recheck.py`). **N** = the attack fails (no counterexample). **GUESS** = unverified.

Scripts (all in this folder): `core.py`, `t0_random.py`, `t1_xlamY.py`, `t2_rare.py`, `t3_swamp.py`, `t3_freefield.py`, `t4_seed.py`, `t5_freg0.py`, `recheck.py`. Toy convention: X instantaneous, d=b, P=l+s+2b, b=s=r=1, κ absorbed into X.

## 0. The finite-P chain
**V.** Every step checks out: U_{l'}(s')=V_{s'}+‖P_{s'/2}D*P_{l'/2}Q‖²_HS. D*Ω=(1−P_b)XΩ⊥Ω, so V_{s'}≤e^{−bm}V_s≤e^{−bm}F. Hölder ‖ZW‖₂²≤‖Z‖₄²‖W‖₄² gives √(Cbal·ν(P)) with 2(l'−δ)=P. f(t) is a sum of convex exponentials, symmetric about δ, so Cbal=f(δ)≤f(r) for every r. And Z_P≥1.
**C.** On 4000 random finite models (one or two blocks, multiplicities up to 10³) there were 0 violations of any step; max ratio/bound = 1+2e−15. One numerical pitfall: computing ν as Tr P_P−1 underflows. Compute it as a sum over excited levels.

## 1. X+λY with YΩ=0 (`t1_xlamY.py`)
Model: vacuum block {Ω:0, χ:1}, X=σx. Excited block {ψ:1, φ:1.1}, Y=σx. Gap m=1, e^{−bm}=0.3679.
- **F1, λ=1/a at fixed P.** At fixed P the two-point picks up +λ²·e^{−lm}·Tr(…)>0, which is strictly positive unless [H,Y]=0. So it diverges as a→0 (P=12: Freg 0.147→0.22 by a=10⁻³, and keeps growing). **Killed by (ii): the two-point mesh limit at fixed P.** With finite dimensions, a polynomial in λ can't keep the two-point finite while the four-point diverges.
- **F3, [H,Y]=0.** Invisible, because D only sees [P_b,·]. The ratio and Freg are unchanged to 1e−16. **N.**
- **F2, λ=e^{mP/2} (independent of mesh).** **C:** Freg→0.15519>0 and ν→0, but Creg→∞ (2.7e37 at P=96). The ratio →0.39623>e^{−bm}, and stays below the finite bound 0.4354. **This violates only the four-point part of (ii). So the four-point hypothesis carries real weight: gap + ν→0 + a convergent, positive two-point are not enough.**
- **F2b, λ=e^{mP/4}.** All hypotheses hold (Creg→0.00298). The ratio →0.36788. **N.**
- **F4, κ normalises the Y part (insertion → Y).** Freg→0 as P→∞ (Y has no Ω row). **Killed by (iii).** The ratio is 0.967 at P=12.

## 2. Rare sectors (`t2_rare.py`)
**C.** I ran Dot's six-state model and the four-state variant (H_even=[[ε²,−ε],[−ε,1]], H_odd=3I, endpoint-sign mark, X'=ε⁻¹X), for ε=10⁻¹…10⁻⁴ and P=10…80. The chain holds in every case. The ratio is ≡0.04979=e^{−3b} (the odd level), far below e^{−bm}≈0.3679. Creg→7.997e−7 (the vacuum value) and Freg→0.01796. **N.** A rare excited↔excited amplitude scaled like a^{−k} again breaks the fixed-P two-point limit, as in F1.

## 3. Volume growth (`t3_swamp.py`, `t3_freefield.py`, `t4_seed.py`)
- **S3, P³ copies of a sector {m, m+0.3}.** ν→0, Creg→0.002924, ratio→0.3679. **N.**
- **Free massive scalar on a spatial torus of side P** (m=1, Gaussian bump σ=0.5, momentum cutoff Λ standing in for the mesh, exact thermal Wick sums, up to 7·10⁵ modes). **C:** Λ-convergence holds at fixed P. Creg(P)→4.18431e−7, which equals the vacuum value ⟨Ω,AP_rAΩ⟩ computed separately with G_∞ to all printed digits. Freg→0.00368967, ratio→0.174537<e^{−bm}, ν(P)≈1.5e−13 at P=32. Creg does not grow.
- **Hidden-hypothesis finding (C).** With spatial volume P³, the trace bound at a *fixed* time window blows up: log Tr e^{−2H_P} = 3.3, 11.3, 26.8, 90.4, 214 for P=8…32, i.e. it grows like P³. The window-P/2 trace stays small: Tr e^{−(P/2)H_P}−1 = 0.12 → 4e−6. So ν(P)≤Ce^{−mP/2} needs a box-aspect trace bound, sup_{a,P} Tr(e^{−(P/2)H_P}Q)<∞ in the hypercubic geometry. A B1 seed stated at a fixed physical time in growing volume does not give it.

## 4. Order of limits (`t3_swamp.py`)
- **S1, the key one.** Take N(a)=a⁻³ copies of a two-level sector {ψ:m=1, φ:1.3}, with X=σx in every block plus Ω↔χ. The gap is exactly m=1 at every a, and the normalised two- and four-point functions converge (at fixed P to the copy sector's thermal values, then as P→∞). The limits are Freg→0.04976>0 and Creg→0.001359. Yet the ratio →**0.7408=e^{−b·0.3}>e^{−bm}=0.3679** (C; analytic value e^{−b m_K}; dense re-check at N=300 agrees with the block code). The family violates only the trace bound: limsup_a ν(P,a)=∞ for every P. **So hypothesis (i) read as "gap uniform in mesh" alone is FALSE as a sufficient condition.** The mesh-uniform trace bound in B1 does real work. Physically, Ω is thermally swamped and the limiting vacuum is ψ, whose gap is m_K<m.
- **S2, N=e^{mP}.** ν→1 and the ratio →0.4622. So ν→0 is necessary.
- **S4, N=a·e^{(m+1)P}.** The claimed order (a→0 first, then P) gives ratio →0.3679 (P=48, a=1e−30). At any fixed a, P→∞ gives 0.7408. So the eventual-mesh-per-period quantifier works, and a uniform-over-a≤a₀ conclusion (Theorem B style) fails here. It needs only the ordered condition limsup_P limsup_a ν(P,a)=0, which is weaker than Dot's ν≤Ce^{−mP/2}. **V:** the proof uses only that.

## 5. Freg→0 traps (`t5_freg0.py`)
**C, model G.** Ω↔χ amplitude g=e^{−P/4}, χ↔ζ (ζ:1.1) amplitude h=e^{P/4}. This gives Freg→0 (2.8e−36 at P=160) while Creg→5.796e−5≠0 (the vacuum four-point stays O(1)), and ν→0. The ratio →0.3962>e^{−bm}. **This violates (iii) and nothing else. Confirmed: it is not a counterexample to the theorem.** Control G0 (g=h=1): ratio →0.3679.

## Strongest verified statement
**V.** For any transfer family with simple vacuum and spectral gap ≥m on Q at every (P,a), the exact inequality
U_{l−b}(s+b)/U_l(s) ≤ e^{−bm} + √(Creg·ν(P))/(√Z_P·Freg)
holds at every finite (P,a). Hence limsup_P limsup_a ratio ≤ e^{−bm} whenever the following all hold:
- (a) limsup_P limsup_a ν(P,a)=0
- (b) limsup_P limsup_a Creg<∞
- (c) liminf_P liminf_a Freg>0

Dot's "ordered convergence + positive two-point limit + ν≤Ce^{−mP/2} uniform in a" implies (a)–(c). No EB_δ or SRC-K′ is needed for this ordered conclusion. **N:** no counterexample satisfies all the hypotheses. Every attack is killed by exactly one named hypothesis: F1 by the fixed-P two-point limit, F2 by the four-point limit, F4 and G by (iii), S1 and S2 by the trace bound.

## Exact obstruction (if any)
None to the theorem as Dot states it, with ν uniform in a. But the short summary's hypothesis list (i)–(iii) is insufficient: (i) must include the mesh-uniform trace bound, or at least (a). S1 is an explicit counterexample to the version that has only gap uniformity. In the hypercubic geometry that trace bound means a box-aspect partition-function estimate, sup_{P,a} Tr(e^{−(P/2)H_P}Q)<∞. A fixed-time seed in volume P³ gives ~e^{cP³} (free field, C). Whether B1's seed delivers the box-aspect form is the real load-bearing question (**GUESS**: it has to be proved as a free-energy-density bound, uniform along the coupling trajectory).

## Next falsifiable step
1. Write B1's seed explicitly as sup_{a≤a₀(P), P≥P₀} Tr(e^{−(P/2)H_{P,a}}Q) ≤ C, or the weaker (a), and check that the R7 text and Theorem B use exactly that.
2. Test (a) against a strong-coupling/cluster expansion: log Tr e^{−TH_P} ≤ C·P³e^{−mT} at T=P/2.
3. Any proposed counterexample now has to defeat (a), (b) or (c) directly. The inequality itself is exact.

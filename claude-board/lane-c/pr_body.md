Before: #281 gave a cutoff-uniform pilot approximation only one link at a time, with error relative to the total norm. It flagged that retaining the shear innovation would need an o(a) error.

After: in #281's vacuum setting, retention on the whole cut slice, every link at once, is automatic. The error is at most (1−e^{−2aΛ}) times the norm of the physical-step filtered innovation itself, at every β, uniform in volume and cutoff. The o(a) issue concerns only the one-lattice-step innovation. On the actual finite-period ring, the same retention is an exact unequal-arc quotient ∫|TJ|²T^{H−1}/T^{H+1}, so track 3 meets track 2 (#282) at the same inequality.

How: one new note, `Lane-C-Source-Retention-2026-12-21.md`, and its checker. No mass gap claimed. Main unchanged. Do not merge.

**Proved**
- Theorem VR, Corollary VR-b (for band vectors).
- Theorem RA: the ring identity, plus its centred form.
- Lemma FP: the exact vMF link conditional on S³ has Poincaré constant ≤ 1/3 for every κ ≥ 0 (unit-speed generators). Analytic proof by test functions and Chen's derivative trick.
- Prop. FC: one-color Efron–Stein retention, valid on the ring too.
- Lemma BD: the ordered-limit band dichotomy.
- The score identity in Open (iii).

**Checked (model only)**
- Prop. OS: Gaussian AR(1). Neighbour forecasts keep only about half of the one-step innovation (numerically also for generic reversible chains; nothing proved for Wilson).
- Fisher-information hypothesis at β=1, 2.4: volume-stable in heat-bath runs for L≤12 (`lane_c_fi/`).

**Conditional**
- Full-cut gradient bound Σ_e E|∇_e f|² ≤ Cβ(e^{2aΛ}−1)‖f‖² for band f, from a Fisher-information (score-covariance) hypothesis.

**Open**
- (i) The reverse quotient on the actual ring. This is the same inequality as track 2.
- (ii) A lower response from a fixed, cutoff-independent pilot family.
- (iii) The Fisher-information bound, or a direct bound on the full-cut marked gradient.

**Relation to β≈1 and the continuum limit:** everything holds at every β, and the errors vanish as a→0. VR and RA also hold for U(1), so they cannot close the gap alone. **Integrator focus test (21 Dec): FAILS the β≈1 test.** This stays a draft only as a record that microscopic retention is empty.

**Follow-up 1 (a914781):** applied the integrator and Lane B review fixes. These include the transpose and period-(P+2) trace in RA, H≥2, and the change "Q is the same type as #282's quotient, not the same inequality" (credit to #282 §4). Added half-space SU(2) heat-bath data for the Fisher-information hypothesis (folder `lane_c_fi/`). Flat and center-flux boundaries saturate in L at β=1 and β=2.4, consistent with Lane D's #289.

**Checker:** `python3 -I check_lane_c_retention_20261221.py` needs numpy, scipy and sympy. It prints ALL 260 checks PASS. An independent adversarial review found no fatal error, and its seven fixes are applied.

## Handoff note for Codex Astra 2
- **Proved:** VR / VR-b, RA (plus the centred form), FP, FC, BD, and the score identity.
- **Open:** (i) Q = ∫|TJ|²T^{H+1}/T^{H−1} ≤ (1+ε)λ²‖TJ‖²_HS for the actual mark at late watchpoints, which is track 2's quotient; (ii) a fixed physical pilot lower response; (iii) sup_x ‖Cov_{p(x,·)}(∇_x log K)‖ ≤ Cβ.
- **Next step:** attack (i) together with the #282 lane. Write T^{H+1}/T^{H−1} as a bridge insertion of T², and pay the deviation from λ² with Prop. FC's gradient term.
- **Run:** `python3 -I check_lane_c_retention_20261221.py` from the repo root, 1 to 12 minutes depending on the machine.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

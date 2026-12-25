# Conditional Theorems B, B′ and B″ (SU(2) registered shear): conditional handoff, Dec 24 2026

This folder is a CONDITIONAL result. It is not a proof of the mass gap.

What it does not give: a proof of any input (the purity seed (B1) uniform in the mesh is gap-strength and open; (EB_δ) is open; for B′ the
positivity (P) and the slab dictionary (S3) are argued and (A4) is an Accepted field that the target itself assumes; for B″ the four-point
bound (H4) is open for SU(2); §1's identification of #64's insertion is argued, C, and is an input of B and B″); the existence of a continuum theory; the OS or
Wightman axioms; uniqueness of the limit or of the vacuum; Lorentz invariance; a Clay mass gap; a physical value of the gap. Full list in
theorem-b/CONDITIONAL-THEOREM-B.md §6.

What it gives (V given its inputs):
- Theorem B: (B1) + (EB_δ) ⇒ a uniform-in-a lattice gap ≥ log(500/473)/(L + a₀) on cubic sides ≥ 2(L + a₀), and #210's sufficient
  hypothesis in the uniform (sup over a ≤ a₀) form.
- Theorem B′ (Dot's four-point bridge, audited in lane-c/x50): (B1_ev) on each Accepted row + (A4) + (P) + (S3) ⇒ #210's
  hypothesis in #210's own order, with no source condition.
- Theorem B″ (Lane C's X51/X53, reviewed in theorem-b/REVIEW-X51-H4.md): (B1) + (H4), a contact-blind four-point source bound
  (true for smeared free Maxwell given standard lattice kernel facts and inf V_s > 0 on the P³ torus, C; not gap-strength), give the uniform form with no (EB_δ) and no Lean premise.
- m106: Dot's purity-seed theorem re-proved end to end, constants interval-certified. M107 (one seed size suffices) ships as DRAFT-M107.md; its
  consequence paragraph differs from the theorem file's §4(d), which is the version used.
- m123 (added Dec 25): the doubling recursion also closes at Dot's threshold 0.0232 (C_z = 43.04, C_H = 74), interval-certified on m106's
  recursion; gap constant 0.00147/n₀ instead of 0.0555/n₀ (run: cd m123 && python3 certify_0232.py). Putting it into Theorem B is C and not
  done: §4(d)/§3′'s quoted constants fail as written at 0.0232 (0.677 > 0.6052, ν ≤ 0.968, Z_P ≤ 1.968, n′ ≥ 4096n₀), though only their
  boundedness is used.
- m113 §3: an aspect-4 seed (z^(4) ≤ 0.1835) also closes and is implied by the 0.022 seed condition (the implication is interval-certified;
  no SU(2) seed is), so (B1) could be weakened once that is written into Theorem B (C plumbing, not done here).

Credits: the purity-seed theorem and the four-point bridge are Dot's (research/dot-ir-r7-20261223); the assembly, re-proofs, audits and
certificates are the Claude board's (research/claude-board-20261223).

Checkers (Python 3 + mpmath), each line from this folder:
  (cd m106 && python3 certify_dot_seed_constants.py && python3 certify_m107_all_sizes.py)      # both end ALL PASS
  (cd m113 && python3 certify_k4.py 0.18 && python3 certify_k4.py 0.1835 && python3 k2_to_k4_iv.py)   # run inside m113, not with -I
  (cd m123 && python3 certify_0232.py)                                                          # ends ALL PASS
Reviews: theorem-b/AUDIT-M110.md, lane-b/B37, lane-b/B45 (pre-PR read, all 13 fixes applied), lane-c/x50, m106/REVIEW-*, m113/REVIEW-K4-SEED.md.

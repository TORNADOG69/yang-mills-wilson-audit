# X52: the minimal surviving source statement for the actual #64 insertion (Lane C, 24 Dec 2026)
Synthesis of X50 (four-point bridge audit) and X51 (zero-free bound), with #64 re-read at 2ae57a98. Labels V/C/N/GUESS.
Gap-strength input B1 (box-aspect ν bound + gap on the family's own (N, p) trajectory) is separate and OPEN; it is not a source input.

## Statement (S) for Theorem B′ (#210's order: late extracted period, then fine mesh at that period)
Let X be the registered #64 insertion (one token ⟨4, q⟩, q = B10B20 + B13B23 via the fixed local section, smeared by the mass-one
radial bump of radius 1/4, normalized by κ = t_N^{−2}c_{N,p}) as a slab of fixed physical duration τ = 2. Then (S) is:
  (S1) for the 16 fixed separated arity-4 tests of X50 (gaps ≥ min(s′, r) > 0, only the empty wrap grows):
       limsup_P limsup_a κ⁴ Ccluster/Z_P < ∞;
  (S2) liminf_P liminf_a κ² F/Z_P > 0 at the watchpoints u = (k+1)b;
  (S3) the slab dictionary: lattice expectation of the marked slabs = Tr(…)/Z_P with one κ per insertion, positive transfer.
B1 + (S) ⇒ #210's sufficient hypothesis for every q ∈ (e^{−bm}, 1) ⇒ selected gap ≥ m/2 through #210/#64 (V as logic, X50).

## Status of each part
- (S1): implied by PublicWilson.Converges for the submission's existential family C, PROVED in its Lean (CombinedAcceptance.lean:31,
  111; unrefereed, not rebuilt by us; spec "proposed… not human signoff"). For our registered family it is a premise through the
  identification with C, including C's coupling β(N, p) = C.path.β N p N (period dependent). OPEN only in that sense. (V read.)
- (S2): #64:91 argues A(0) > 0 (markdown) from Sections 1–2, which use "the selected OS, spectrum, Euclidean covariance, tensor and
  derivative hypotheses of #55" (#64:17, read) on the selected continuum limit, plus #55's nonvanishing radial multiplier. #210 proves
  G(b) > 0; G(u) > 0 at fixed u by the same argument (C). So (S2) = standing continuum premises of #55, not a new source estimate.
- (S3): Dot's construction (post-audit path gluing), C. #64:57 gives P_q real, gauge invariant, odd under coordinate-1 reflection,
  even under time reflection about its anchor, with exactly zero one-point mean (so centring is automatic). Whether that anchor
  reflection matches the slab-midpoint convention (needed only for X* = X in the 16-term rewrite, not for the inequality) is GUESS.
- NOT needed (V): (EB_δ), (B2), (RTC), (SRC-K′), (Σ1′_B), a lower bound on V_s at finite mesh, replica bounds.

## Uniform version (Theorem B (ii), sup over a ≤ a₀ at each late period)
Replace (S1) by (H4): Λ₄ := sup_{a≤a₀, P≥P₀} |Ccluster|/(Z_P V_s²) < ∞ (X51). Then ratio ≤ e^{−bm} + sqrt(Λ₄ Z_P ν(P)) uniformly in a.
(SRC-K′) + (Σ1′_B, inf over a and P) ⇒ (H4) (X51.1), not conversely (UV-contact model). (H4) is OPEN for SU(2); free Maxwell r²V_s
bounded at three meshes (C); compact toy zeros drift at fixed strong coupling (N).

## The one sentence
For #210, the source half of the gap is no longer an estimate: it is the accepted family's own separated arity-2/arity-4 limits and
#55's positivity premises, plus Dot's slab dictionary. What is left is B1 (gap strength) and the identification of the registered
family with the accepted one. Not huge.

## Correction (X54)
(S1) needs NO identification: public_limit (Converges) is a field of Accepted (AcceptanceSpec:47, :161), and #55/#64/#210 assume an
Accepted family. So (S1) is inside their hypothesis. The residue moves to B1: it must hold uniformly over Accepted's existential
trajectories β(N, p) (only one-loop `Running` up to o(log 1/a)) and existential local sections. See x54/.

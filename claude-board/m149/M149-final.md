# M149: what a fixed-β Wilson seed near β = 1 would and would not give for (B1) uniform in the mesh (main, Dec 25)
Review: REVIEW-M149.md (fresh adversarial reviewer, HOLD WITH FIXES 1–13, applied; one claim REFUTED and corrected). Checker scale.py.
Labels V / C / GUESS. Not huge.

(i) (V, definitions; C that nothing else is available) (B1) is about the fine Wilson measure at β(a); by Lemma BI (M98/X58) it is the
    same number for the exact block marginal at physical block l, which already has (T) and is a torus-indexed family. A Dot seed is about
    one explicit measure (Wilson at fixed β on 3³). Every bridge we know is an F/z comparison at the block scale: show F (or z) of the exact
    block marginal lies within the certificate margin of a certified reference. Sufficient forms: a per-site action bound (M143 (i)–(iii)),
    an a-dependent reference family (M143 (iv)), a tuned block kernel (M72b: kernel weight moves the projected β_F from .74 to 1.10 at
    l√σ ≈ 1.48), or transport along the AF flow (M99). None is supplied. Without one, a fixed-β seed gives nothing uniform in a.
(ii) (C/GUESS) Scale: leading strong coupling gives a√σ ≈ 1.194 at β = 1 (1.189 with the −4u⁴ correction, coefficient from memory). Higher
    orders LOWER σa², so the matched β is SMALLER than leading order says (the draft had the direction wrong). The block l√σ is itself a
    GUESS in [1.05, 1.14] (M121 model, M124 erratum): matched β ≈ 1.12–1.44 (1.12–1.37 with the correction). So β ≈ 1 is roughly the
    block scale, but matching σ is not matching h₂: the binding fact is M143 (vi), leading-order h₂ on 3³ passes the .0094 cap near
    β ≈ 1.05. Whether the matched β lies below M146's pin ceiling 1.18 depends on the guessed block size.
(iii) (C) (R)-type bridges are not supplied at the present certificate scope:
    - size of the mismatch: in F form the leading-order margin tolerates Δβ ≈ .06, while the board's own data put the true miss at
      20–40% in σl² (M143 (vi), M72b), i.e. Δβ ≈ .3; RG-projected actions carry |β_A| ≤ .06 (M72b) and link-sharing correlations 2–9× Wilson's
      (M72).
    - shape: Lemma BI means the bridge never needs (T) for the reference; what is missing is a way to CERTIFY a reference with negative
      adjoint terms (M144: certificates need β_A ≥ 0) or rectangle terms. Rectangles have no one-step transfer; a nonnegative rectangle
      coefficient keeps reflection positivity through site planes, negative ones (Symanzik −1/12, Iwasaki −.331, DBW2 −1.41, the sign
      RG-derived actions have) break it (C, literature from memory).
    - UV side: landing in any neighbourhood needs Bałaban-type multi-step control; our one-step bounds close only at β ≳ 10^44.6.
(iv) (V conditional on a seed that does not exist yet) A β ≈ 1 seed would give a fixed-coupling lattice theorem with infinite volume by B68.
    Its size depends on the route (B69): E ≤ .009 gives gap ≥ .0528 lattice units (≈ .044√σ); .009 < E ≤ .0094 gives ≈ 4e−32 on sides ≳ 8e28.
    A β = 1 certificate near the cap would be the second kind unless E is pushed under .009.
(v) (C) Shortest honest route: certify a reference family that contains the block marginal's effective action (negative adjoint and
    rectangle terms included), and prove the F/z comparison for every small a. The second part is the core of the problem and no seed touches it.

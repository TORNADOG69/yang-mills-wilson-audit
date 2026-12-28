# REVIEW-M163 (hostile referee, Dec 28)

VERDICT: HOLDS WITH FIXES. Lemma 1, Lemma 2 and the vertex theorem are correct under (C), and (C) holds on every actual use. Nothing breaks the step. The fixes are about exposition (the vertex sentence, the "new neutral state" wording, infinite spectra), one dependency the note under-labels (the verifier checks (G), not (C)), and an overclaim in §4.

What I ran (scripts in /tmp/m163rev/):
- Instrumented frontier.js (a copy of rev_frontier_dump.js logging exact BigInt hi, mass, floors, and every call that reaches the guard, pass or fail). Default premises: terminal .063430435928, 343 nodes. Exactly 19 calls reach the guard. All 19 pass, and all 19 set fullUsed.
- (C) at 120 digits from the exact hi: min ratio 1.494897897 (n=3, a=4, b=5). This matches the note.
- The same dump on all 24 passing grid runs in Dot's folder (B from 1.28 to 4.651): 19 uses each, (C) holds in all, min ratio 1.5008.
- Hessian test on the 19 actual (p, q, h): 57,000 points, up to 40 states, very uneven, near-zero masses, one big mass plus 1e−12 dust. Min eigenvalue of diag(y^{(2−p)/2}) H diag(y^{(2−p)/2}) is .179 > 0.
- Direct polytope test on the 19 sets: 380,000 feasible configurations (multi-state copies with identical spectra, 1–5 free states, random excess splits, total < h or = h). Excess over the vertex max: 0.
- check_convexity.py reproduces: 19/19, 1.4949, 19,781 segments, 0 violations.

## Findings

1. Lemma 2 (asked to attack). HOLDS. I re-derived the full Hessian: (q/p)[diag p(p−1)y^{p−2}/(1+A) − ∇A∇Aᵀ/(1+A)²] − [diag q(q−1)y^{q−2}/(1+B) − ∇B∇Bᵀ/(1+B)²]. The dropped term +(Σ q y^{q−1}v)²/(1+B)² has the right sign. Cauchy–Schwarz with weights sqrt(p(p−1)) y^{(p−2)/2} v and sqrt(p/(p−1)) y^{p/2} gives the stated pA/(p−1). The bracket simplifies to (p−1)(1+A) − pA = p − 1 − A, so q(1+A)^{−2}[(p−1) − A] is right. Bounding (1+B)^{−1} ≤ 1 and writing y^{q−2} = y^{p−2}·y^{q−p} gives the (q−1)(1+A)² y^{q−p} term. For p < 2 the factor y^{p−2} blows up at 0, but it multiplies a bracket that is positive there. So the form is PSD on the open set {y > 0, Σy < h}, and continuity of D on K finishes the argument. No counterexample exists under (C), and none showed up in the tests. No fix needed. Optional: show the full Hessian once, so the reader sees where the (1+A)^{−2} comes from.

2. Theorem: "at a vertex each sector, and the neutral part, has all its mass in one state, and among the sector masses at most one constraint is slack besides Σ y ≤ h." The conclusion is right, but this sentence is garbled and does not prove it. Fix: give the two-step reduction.
   (a) A vertex of P has each block (the free part, and each group's common spectrum) supported on one state. Otherwise, moving mass between two states of a block at fixed block sums is a line through the point inside P.
   (b) The block sums S then form a vertex of R = {S_0 ≥ 0, S_j ≥ w_j, S_0 + Σ g_j S_j ≤ h}. Put t_0 = S_0 and t_j = S_j − w_j. Then R is the simplex {t ≥ 0, t_0 + Σ g_j t_j ≤ e}, whose vertices are 0 (this is O), e at t_0 (this is V₀), and e/g_j at t_j (this is V_j).
   That is exactly the list. Splitting the excess between the free part and a group, or between two groups, is never a vertex.

3. Lemma 1: "So mass may be added (to a new neutral state) until Σ y = h." This is legitimate but misleading. Nothing is added to the true configuration. The true configuration already lies in P, and Lemma 1 is needed only to show D(O) ≤ D(V₀) along the segment O → V₀ (adding mass to the free state keeps every constraint: floors are lower bounds, Σ y ≤ h stays true up to e). Fix: say that. Also rename "neutral state" to "free state": any excited state outside the floored copies (neutral, or a charge sector with no floor in gs) plays this role, and V₀ covers all of them.

4. "the copies of a group carry equal sector masses" (Theorem) vs. "identical spectra" (§1). Both encodings work. Identical multisets can be relabelled into coordinatewise-equal spectra, D is permutation invariant, and with only equal block sums the vertex list from finding 2 is the same. Fix: state which one is used, and cite M161 finding 12 (the axis exchange is a unitary commuting with the transfer, so the spectra are identical).

5. Missing line: the spectrum is infinite (L²(SU(2)^links)). Fix: truncate each block to its top N states and put the block's tail mass on its top state. This keeps the floors, the copy equality and Σ ≤ h, and it converges in ℓ¹. D is ℓ¹-continuous on bounded sets (|Σy^p − Σz^p| ≤ p Σ|y−z| for y, z ≤ 1). So the finite-dimensional theorem passes to the limit.

6. Point 4 of the brief (code vs. V₀/V_j). MATCHES. ex = hi − mass is the excess. j = −1 puts ex in one free state with every copy at w. j ≥ 0 puts w + ex/g_j on each copy of group j. The rounding is safe throughout:
   - wu = w + ce(ex,g) and upPow (rootNU rounds the n-th root up, pow rounds up) give an upper bound on ν(a);
   - wl = w + ex/g (floor) and vPowLo (root − 1, pow down) give a lower bound on ν(b);
   - logI(sm)[1] is an upper bound, logI(sb)[0] a lower bound, and ce(b·…, a) rounds up.
   The floors w = N·wn·Q/bx are rounded down. That enlarges P, which is safe, and the Ky Fan floor is on the top-N sum, which is at most the sector total. ν(n) ≤ hi is inherited from the M161 sector inverse (findings 2–3 of REVIEW-M161: ν(n) ∈ [mass, H_max], and lowerF is increasing there). Fix: cite that, since §1 just says "Σ y_i ≤ h".
   Cosmetic, in Dot's file: the comment "((m-n)/(b-n))^n >= (1+h)^n h^(b-m)" does not match the code, which uses (a−n)/(b−n) and h^{b−a}. The code is the correct (G).

7. §3: "(C) is not implied by Dot's guard in general, so a runtime check of (C) in frontier.js would make the verifier self-contained." This is true, and it is the main dependency. As written, frontier.js checks (G), but the proof needs (C). So the step is V for these 19 uses only together with this note's external check. I confirmed the 19 are all the uses (finding header), and that (C) also holds on all 24 passing grid runs (min ratio 1.5008). Counterexample showing (C) is genuinely stronger than (G): n = 1, a = 2, b = 8, h = .605 satisfies (G) but not (C). That is about 1.1% of my random (G)-true draws, though none of them is near the actual uses. In 172,720 (G)-true cases on the neutral-vs-split segment, I found no interior maximum. So (G) alone may well suffice, but that is unproved. Fix: label §2 "V under (C); (C) verified externally for the default premises and all 24 grid runs". Recommend the runtime check (it is monotone in h: the left side falls and the right side rises as h grows, which also justifies the note's 1e−9 round-up of h; state that).

8. check_convexity.py header: "(S) Schur-convexity of D within a sector (pairwise): see M163 Lemma 2". This is the wrong reference. Lemma 2 is convexity, not Schur-convexity. Also, its random segment test draws p, q and h at random with at most 7 states, so it says little about the actual sets. Fix: correct the comment, and add a Hessian or polytope test on the 19 actual sets (mine are in /tmp/m163rev/hess.py and poly.py).

9. §4: "every lemma of Dot's 343-node direct-ratio verifier is checked by us, except two of Dot's inputs we did not rewrite ... Plus Tr G_short³ ≤ B." This overclaims and is ambiguous.
   (a) M162's Bessel-ratio monotonicity (I_{ν+1}/I_ν increasing, Amos 1974) is labelled C there ("from memory"), so not every lemma is V.
   (b) λ₀ ≥ 1 for the neutral floor is an input (trivial, but list it as M162 §5 does).
   (c) "Plus Tr G_short³ ≤ B" does not say whether it is checked. REVIEW-M161 finding 9 calls it V once written out; either write it out or list it as an input.
   (d) The gap conversion is not part of the 343-node verifier. It uses Dot's n8 template, M106 Steps 4–9 and M123's constants; cite them.
   (e) Replace "on large enough boxes" with "on periodic boxes of side ≥ 2n0′ ≈ 6.4·10^29 (n0′ ≈ 3.2·10^29)".
   (f) "z ≤ 1.025 (unproved)" reads as if only z is unproved. All three premises are unproved.
   (g) Add the detour floor's 5% headroom (M162: the DAG passes at a = .36 and fails at .37), since it is the tightest proved input.
   The last sentence ("fixed-coupling finite statement, not the continuum gap") is honest; keep it.

10. Title and §1: "Closes the last step of Dot's 343-node direct-ratio verifier that M161 had only tested." This is fine after finding 7's label. With it, M161's N label on the majorization becomes V given (C), which answers REVIEW-M161 finding 11: convexity, not Schur-convexity, is what ranks the free vertex against split excess.

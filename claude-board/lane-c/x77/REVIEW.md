# X77 review (fresh hostile reviewer, Dec 27 2026)
Labels V (checked here) / C (plausible, not proved) / N (not checked). Script: rev/r1.py (python3 -I).

## Verdict: HOLDS WITH FIXES
Lemma 1 and the D44 chain are right. Three statements in §1, §2 and §4 need fixing. One trap in the Bałaban-to-(UVS2) step is real.

## 1. Lemma 1 (V)
- The algebra is exact. D = 2G(s) − G(2s), and the vacuum term cancels. r1.py ran 20,000 random nonnegative spectra, including degenerate tops, for the s,s and s,t forms and D ≥ 0: 0 violations.
- Hypotheses actually used: T ≥ 0 as an operator, trace class, λ0 = top eigenvalue. Simplicity of λ0 is NOT used, since a degenerate top only adds log(mult) ≥ 0 to G. T ≥ 0 IS used. For an indefinite T, Tr T can be below λ0 (spectrum {1, −0.9}: G(1) = −2.30) and monotonicity fails at odd n. For the plain Wilson action T ≥ 0 is classical (Lüscher 1977). Cite that, not generic RP. "Hölder / RP" for D ≥ 0 is overkill: it is (Σx)² ≥ Σx² for x ≥ 0.
- Gauge sector (V, standard): integrating the last time slice of timelike links inserts the Haar projector P_inv. So the periodic Z is Tr over ALL of H_inv: every electric-flux (centre) sector e ∈ Z₂³, no twist. It is not Tr over the full L². The draft says "gauge-invariant space", which is correct; it should say "all flux sectors".
- λ0: the kinetic kernel is pointwise positive, so the top state is a positive, unique, gauge- and centre-invariant function in the e = 0 sector. It is the right λ0.
- At weak coupling on a small torus the e ≠ 0 levels sit only tunnelling-small above λ0 (C). That adds at most log 8 to G. It is harmless for (UV0) and for C± → 0.
- Lattice parity (fix): s0/a, 2s0/a and P/(2a) must be integers. Use n0 = ⌈s0/a⌉ with tori n0 and 2n0, and G(a⌊P/2a⌋) with a⌊P/2a⌋ ≥ s0. Monotonicity makes this costless.

## 2. Consistency with D44 (V)
- (UVS2) gives 2 log Z(s0) − log Z(2s0) ≤ 2(E − e_aVs0) + (E + 2e_aVs0) = 3E. So G ≤ 3E.
- Re-derived Dot's bound from convexity and monotonicity of G. log(1+C+) ≤ 4dG(P/2)/P, and log(1+C−) ≤ 8dG(P/2)/P for P > 8d, so 8d is valid (loose for C+). Hence C± ≤ exp(24dE/P) − 1 holds.
- Notation fix: d here is D44's temporal separation, while §4 says "any d" for the dimension. Rename one of them.

## 3. (UVS2)
- Weaker than D44's form (V). D44's form at s0 and 2s0 gives (UVS2) with E′ = 2EVs0.
- Stronger observation (V): if e_a may depend on V, (UVS2) is EQUIVALENT to (UV0). Take e_a = −log λ0/(aV); then log Z + e_aVs = G(s) ∈ [0, G(s0)]. So the only content of the "Bałaban-type" route is that a LOCAL e_a works. The Casimir term E_Cas(V)·s cancels in D. Say so, so nobody counts (UVS2) as independent evidence.
- Trap 1: zero modes (V on a comparator, C for SU(2)). Bałaban-type bounds compare Z with a normalization (Gaussian determinants and RG constants). On a torus a Gaussian with zero modes dropped or gauge-fixed carries log(ℓ/a) terms that are not extensive.
  - These do NOT cancel in D: the coefficient is 2c − c = c.
  - r1.py, 2D massless lattice scalar on N × N and N × 2N tori. With the zero mode dropped, D = −1.38, −2.07, …, −4.84 for N = 8 to 256, which is −log N (diverges). With the zero mode compact (√#sites × fixed radius), D = 0.3541 (converges).
  - For SU(2) the torons and holonomies play this role. (UVS2) holds only if the normalization equals exp(−e_a|Λ|) times an a-uniform O(1) factor, with the compact moduli integrated exactly. This is D44 review item (ii), and it is now sharp.
- Trap 2: geometry (C). One torus must be anisotropic (ℓ³ × 2ℓ). Tori with all sides equal can't give a time doubling at fixed V, and doubling all four sides changes V. Bałaban's block RG needs sides divisible by L^K. Rectangular tori are plausible but UNVERIFIED (X75: 4D papers unread).
- Not traps: aspect-ratio dependence of e_a (a local density, so finite-size effects go into E(V, s0)); boundary pieces (periodic).

## 4. §§2–4
- §2 (V): SB for SU(2), g* = 2 × 3 = 6, G = sV(π²/90)·6/s⁴ = (π²/15)(ℓ/s)³. Valid only for s ≪ ℓ.
- §2 (C): at s0 = ℓ on a small torus, G is toron-dominated, with level spacing ~ g(ℓ)^{2/3}/ℓ. So G(ℓ) ~ const·log(1/g(ℓ)): finite at fixed ℓ, but not SB-like. Rephrase "O(1)".
- §3 (V): toy G = log(1 + N e^{−Es0}) is correct. The claim fits T ≥ 0, trace class and convexity. "Chessboard" does not apply to an abstract T, because it needs a local reflection-positive measure. Drop it, or keep it under "local counterexample open".
- §3 (V, by derivation): the thermodynamic-integration sign checks out. G(β=0) = 0 since T = rank-one projector. G ≥ 0 forces ∫(ε0 − εT) ≥ 0, matching a positive interaction measure.
- §4 (FIX, wrong as stated): "(UV0) TRUE for free Maxwell". On a periodic torus the noncompact constant holonomy modes are gauge-invariant free particles. T then has continuous spectrum, Tr T^n = ∞, and G = ∞ (the comparator above shows the divergence). Replace with "compact U(1)₄ at weak coupling" (compact holonomy rotors, C). The filter conclusion stands with that example.

## Required fixes
1. List the hypotheses as T ≥ 0 (Lüscher), trace class, Tr over all of H_inv. Drop "λ0 simple" as a needed hypothesis.
2. Lattice rounding of s0, 2s0, P/2.
3. State that (UVS2) with V-dependent e_a ⇔ (UV0). The content is locality of e_a.
4. Add the zero-mode trap: the normalization must be extensive up to O(1) with compact moduli exact, otherwise log(ℓ/a) survives in D.
5. Mark the anisotropic-torus requirement as UNVERIFIED for Bałaban.
6. §2: G(ℓ) is toron-dominated. §3: drop chessboard. §4: free Maxwell → compact U(1).
7. Notation clash for d.

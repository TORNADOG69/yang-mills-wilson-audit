# Blind adversarial review of X50 (audit of Dot's four-point bridge)
Reviewer: fresh, did not see the draft's construction. Labels as in the draft (V / C / N / GUESS).

## Verdict: ACCEPT WITH FIXES
No mathematical error found. The inequality chain, the quantifier reading and the Lean citations hold. The fixes are about scope, wording and two caveats that are missing.

## 1. §1 inequality, re-derived (V)
In the eigenbasis, U_l(s) = Σ_ij e^{−lE_i−sE_j}|D_ij|². Split i = 0 off: V_{s'} = Σ_j e^{−s'E_j}|D_0j|². D_00 = 0 needs only P_bΩ = Ω, so V_{s'} ≤ e^{−bm}V_s ≤ e^{−bm}F. The rest is ‖Y W‖²_HS with Y = P_{s'/2}D*P_{δ/2} and W = P_{(l'−δ)/2}Q. Hölder (2 ← 4,4) gives ‖Y‖₄²‖W‖₄² = √Tr(P_δAP_δA) · √Tr(P_{2(l'−δ)}Q). Since l' − δ = P/2 exactly, the second factor is √ν. f(t) is a sum of e^{−2δE_i}e^{t(E_i−E_j)}, so it is convex. It is symmetric because |A_ij| = |A_ji| (A Hermitian), hence f(δ) ≤ f(r) on [0, 2δ]. Total time (2δ−r) + r + 2(s'+2d) = P. κ (real, same per insertion) cancels, and the √Z_P factor is exact. No sign, term or time count is wrong.
My own check, review/indep_check.py: 3000 random Hermitian X with thick padded D (d = b + 2e), a separate code from deriver/ and breaker/. 0 violations, max ratio/bound 0.9994.

## 2. §3(a)
Theorem B §4(d) does give ν(⌈N/2⌉a) < 0.832, uniformly in a ≤ a₀, on the hypercube of side N = P/a. It needs **P ≥ 4(L + a₀)** (so m′ ≥ 2n₀), which the draft omits. The gap then gives ν(P) ≤ ν(m′a)e^{−m(P−m′a)}. Since P − m′a ≥ P/2 − a/2, the stated bound follows (V given B1).
I reran breaker/t3_swamp.py; S1 lives there, not in t4_seed.py. The draft's numbers are reproduced: Freg → 0.04976, Creg → 0.001359, ratio → 0.7408 = e^{−0.3b}, and limsup_a ν = ∞. S1 is a genuine abstract counterexample to "gap + ordered two/four-point convergence + Freg > 0". One overstatement: "two codes". recheck.py's dense run is at N = 300, where the model is not swamped (ratio 0.369). The swamped values rest on the block code plus the analytic limit. S4 is also reproduced.

## 3. §3(b): Lean sources (read myself)
- Register.lean:88 `abbrev Token := (d : ℕ) × L.Ref d`. Ref d = (L.coord d).Coeff is a ℂ-module, so ⟨4,q⟩ is one token. ✓
- PublicWilson.lean:85–90 Converges: ∀ n v t, eventually suitable along volumeOrder, ∃ row, the mesh limit at every suitable p, then the extracted limit. ✓
- AcceptanceSpec.lean:47 public_limit. Lines 43–45 are the moment identity (moment_eq, WilsonBridge:49). ✓
- CombinedAcceptance.lean:31 `public_limit := YangMills.fromWilson C ho`. ✓ The theorem combined_acceptance starts at **line 111**, not 112 (minor).
- "Proved for the existential C" is accurate. fromWilson derives Converges from `ho` (Ordered), which comes from `YangMills.constructed`.
- Suitability is not addressed explicitly. It holds: the cluster test has fixed support (two pair arms s', separator r, fixed slabs), placed in a fixed window, so for P larger than about twice the window every coordinate lies in (−P/2, P/2). Only the empty wrap grows, and it is not part of the test. The products of disjoint bumps are TestFunctions on `separated 4`. The draft should say this.

## 4. §4
I quoted #210:15 myself: "for every integer k>=1, on all sufficiently late extracted periods (depending on k) and all sufficiently fine meshes at each such period, find one valid aligned watchpoint u>=b+kb with positive F(u) and F(u+b)/F(u)<=q with the same q<1."
limsup_P limsup_a ratio ≤ e^{−bm} over extracted periods, together with liminf Freg > 0 (which gives F(u) > 0), yields this for each fixed q ∈ (e^{−bm}, 1), with u = (k+1)b before the midpoint. ✓
"Sup form not delivered" is correct and fairly stated, including the honest note that S4 breaks B1. Missing: Theorem B (ii) in its sup form remains valid under (EB_δ). The bridge proves a *different* theorem, not a correction of B.

## 5. §6 and hidden analyticity
"Needed for nothing on the #210 route" is right as a statement about which inputs depend on which, given the inputs the draft names. Freg > 0 comes from #64:91 and #210:13 positivity, not analyticity. The Lean construction does use analyticity in β (YM/Extension/UV/Bare.lean:59, `AnalyticOnNhd` on a ball around C.beta N p). That is finite-volume analyticity, entire for a finite integral, and sits inside a proved premise. It is harmless and is not (SRC-K′).
#55 is still unread (N), so "#64 positivity uses no analyticity" is unchecked.

## 6. Overclaims and missing caveats
- **Missing caveat (load-bearing).** The Lean coupling is β(N,p) = C.path.β N p N (Source/Construction.lean:38), indexed by period as well as mesh. B1 must hold on *C's* trajectory, uniformly over every (N,p) with mesh ≤ a₀. Theorem B's "every registered a ≤ a₀" assumes β depends on a only. This belongs in the identification caveat.
- **"(b) is not an extra source assumption" is too strong.** #210 itself uses only arity-2 moments (#210:13). Arity-4 convergence comes free only through the identification. Without it, (b) is an unproved four-point continuum statement on the B1 trajectory. Say it plainly: the bridge trades (EB_δ) for identification plus trust in an unrefereed Lean build.
- §7 fix 2 / §3(b) "Dot misreads… calls it a premise". For *our* family it is still a premise, so Dot's caution is correct. Soften this.
- "(EB_δ)/(B2)": (B2) is a retired label (AUDIT-M110:139, absorbed into EB_δ). Drop it.

## Exact fixes
1. §3(a): add P ≥ 4(L + a₀).
2. §3(a): S1 lives in breaker/t3_swamp.py. "Two codes" should read: block code + analytic limit; the dense check at N = 300 is unswamped.
3. §3(b): add the suitability sentence (fixed cluster window, eventual suitability, product test on `separated 4`).
4. §3(b): change CombinedAcceptance.lean:112 to 111.
5. §3(b), §6: add the β(N,p) identification caveat. Replace "not an extra source assumption" with "extra unless the identification holds".
6. §3(b), §7.2: for our family, all-arity convergence is still a premise (via the identification). Dot is right on that.
7. §4 recommendation: "add Theorem B′ (#210 order, B1 + identified convergence + #64 positivity)" instead of "restate (ii) / drop (EB_δ)". Theorem B under (EB_δ) stays valid and stronger. Delete "(B2)".
8. §6: label the "nothing" claim as V (dependency only), conditional on B1, the identification (incl. β(N,p)), the slab dictionary (C) and #55 (N). Note the harmless β-analyticity in Bare.lean:59.

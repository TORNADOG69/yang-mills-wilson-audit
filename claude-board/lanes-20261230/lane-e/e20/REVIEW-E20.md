# Hostile review of E20 (Dec 30). Verdict: HOLDS WITH FIXES. Theorem 2 survives a full re-derivation. The defects are in what is said around it.
D = derived here by hand, N = numerical here, R = recall, L = read online.

## 1. Theorem 2: correct, constants included (D)
- States: O in 0 < x0 <= a/8 moved by a; <psi,e^{-2aH}psi> = S_O(2a); X lives in a < |x0| <= 9a/8. OS support is right. -S_O'(2a) = <e^{-aH}psi, H e^{-aH}psi>.
- Ward windows with eps ~ r^-4: side term <= C T0 R^3 R^-1 R^-4 = C T0 R^-2 -> 0 at fixed T0 (the file omits T0). Late face <= C int d^3z (T0^2+z^2)^-2 = C'/T0 -> 0. Order R first, then T0. These use reflections in tilted four-dimensional planes; the constants there are finite (compact set of directions, separated supports) but are not the K of the theorem.
- Far: X has |z| <= 2a/16, plane at 3a/16, T at >= 4a/16. 2|z| - 3a/8 >= |z|/2 iff |z| >= a/4. Factor sqrt(K) S_O(2a) is the right one. K < oo at each a: copies are a/8 apart across the plane, 2a apart in time. 16*4pi*4 = 256 pi ok.
- Near: 3a/4 of evolution is left on each side after a/4 is given to T_00; |Im w| <= a/2 leaves e^{-aH/4}psi, norm^2 S_O(a/2). |z0 + x e| >= |x| since e is orthogonal to z0, so the same ray set |x| >= a/4 works for every z0. 16*4^4 = 4096 ok. Volume pi a^3/48 ok. Two-constant theorem applies (g bounded and analytic beyond the closed strip).
- w = .544668: write .5447, not .5446.
- H4 is for ONE fixed s. So kappa is finite only for a >= 4s. Say so.
- Mean of X: E[T X] = E[T (X - EX)] since T has mean 0, so K may be replaced by K_c = K - 1 >= 0. With K as defined, K >= 1 always.
- H5 is indeed not used. Continuity at distinct points and words with separated supports are.

## 2. Corollary 3: logic right; its status is understated
- F1 (must fix). DECAY and TAME together are EQUIVALENT to the gap, and **given DECAY, TAME is exactly equivalent to the gap** (gap => TAME empty; TAME + DECAY => gap). So TAME is not a technical extra: after DECAY it is all that remains. It is not a gap assumption on its own: Maxwell and any phase with a nontrivial scaling limit satisfy it (D for Maxwell: exact scaling makes kappa_a, D, K, eta constant; kappa finite by a(f)e^{-H} number-energy bounds). For real gapless phases it is plausible; it fails precisely in a gapless phase whose stress tensor fades at long distance.
- F2 (must fix). "DECAY for all components" is used, and section 4 states DECAY for the shear. This is an extra step, but it can be PROVED. Lemma (D, sup checked N): the Kallen-Lehmann measures rho_2, rho_0 of T are positive; per shell K_ab(m,r) = r^-6 f_ab(mr) (with m^4 absorbed in the measure). f_12 > 0 on [0,oo), including m = 0, where it is positive in spin 2 and spin 0. All f_ab(x) are continuous and O(poly e^{-x}), so K_ab(m,r) <= C K_12(m,r/2), uniformly in m. Computed ratios for ab = 00,01,11,12 and m r from 0 to 40 are all <= .24. Other directions follow by rotation. The radial mass-one smear of #64 multiplies each shell by [int h cosh(m x0)]^2 >= 1, so the point shear at centre distance n+4 is <= the smeared one. Hence shear DECAY => eps(r)^2 r^8 -> 0 for all components and c(a) -> 0. This also covers the bridge missing in the last bullet of section 4.
- F3 (must fix). Phases. #64's R(n) is an average over phases. t^8 S_av -> 0 gives L^1 convergence, so a single phase only gets it along a subsequence, while c(a) is a sup over all r >= a. DECAY must be assumed phase by phase (or uniformly).
- Weakening worth having: TAME needs no bounds on kappa, D, K separately. Enough: K_c c(a_j/8) -> 0 and (kappa D)^{1-w} (K_c c)^{w/2} -> 0, i.e. kappa D = o((K_c c)^{-.598}).
- The "shear itself" remark is right: K_c c >= const, given kappa, D bounded and eta. It holds with K_c, which is what makes "non-Gaussian" literally correct.

## 3. Section 4
- F4 (must fix). **Raw, not filtered.** Free Maxwell has raw S ~ t^-8. The registered filtered reading is B(t-b)+B(t+b)-2B(t) ~ b^2 S'' ~ t^-10. So t^8 G_b -> 0 is TRUE in free Maxwell (E1 Prop. 3 and its review say so), and DECAY read on the project's target object is no test at all. For G_b the statement is t^10 G_b -> 0.
- "t^8 S is a positive constant" is exact only for the point field; smeared it tends to a positive constant (#64's h has mass one, so the constant is not 0). Likewise "Phi = r = 8 at every scale" in section 2 is for the point field.
- Renormalisation: right for the raw R(n) of #64: c_{N,p} and a_N^-8 cancel in B(n)/B(0), and the limit 0 ignores finite constants. n is PHYSICAL separation after mesh, then period, limits, not lattice steps. At fixed beta the statement is a different one.
- F5 (must fix). "So DECAY separates pure SU(2) from every gapless comparator" assumes pure SU(2) has DECAY, which is unproved.
- Comparators (C, R): conformal <T12 T12> along time = C_T/2 t^-8 > 0; pions: d1 phi d2 phi gives t^-8, all shells add with positive sign; an improvement term can only slow the decay. Fair. Massless QED: the infrared has the massless electrons as well as the photons, and its continuum limit is doubtful.
- F6 (must fix). DECAY is strictly weaker than a gap for positive measures. For field theories it may be the gap in disguise: with a nontrivial scale-invariant infrared limit whose stress tensor is the limit of T, C_T > 0 and DECAY fails; so DECAY without a gap needs a phase without such a limit. No example is known to me. The file does not say this.

## 4. Sections 1 and 2: correct
- Section 1 identities, (a), and int (r-8)dt/t = +oo <=> t^8 S -> 0: ok (improper integral, r may dip below 8).
- Prop. 1: ok, needs r0 > 0; if the integral diverges the bound is 0. t/ln(1+t) is complete Bernstein (ln(1+t)/t = int_1^oo ds/(s(s+t)) is Stieltjes). m -> 0; h ln r -> 1 slowly (.79 at t = 1e8). ok.
- "Stronger than the gap" is right: a gapped S can have u = Phi/r >> 1 at arbitrarily late times (levels M + 2^-i crossing near t = 8^i). But if u < 1 from some time on, a gap gives the law with its own h. The strictness is only this, or fixing h in advance.

## 5. Overclaims
- F7. Section 3 heading: exact S on any time interval fixes mu (Laplace uniqueness). What is proved is about approximate knowledge of S alone. Finite-scale criteria using the whole theory are not excluded.
- F8. Section 6 "There is no fourth case", "settled": a tautology (any condition implies the gap or does not; if it does, it equals it or is stronger). It is not a result, and sections 1-4 only give examples.
- F9. "DECAY carries the SU(2) content": unsupported; TAME would also have to be proved for SU(2).

## 6. Literature
- L: Rattazzi-Vichi arXiv 1009.2725 (partial machine reading of the paper, not checked by eye): C_T >= f(d) > 0 for 4D CFTs with a scalar of dimension d, 1 <= d <= 2, from crossing and unitarity plus an assumption on scalars in the OPE. This is the conformal relative of Theorem 2, with crossing doing the work of the bounded K. Cite it.
- R: Poland-Simmons-Duffin 2010 (same question); lambda_{OOT}^2 ~ Delta^2/C_T.
- One search for a "vanishing infrared T implies a gap" theorem found nothing; that is weak evidence. Do not call Theorem 2 new.

## 7. Replacement wording
- Sec. 2, last bullet: "It fails in Maxwell for lack of a start: for the point field Phi = r = 8 at every scale, so h(8) = 1."
- Sec. 3 heading: "Approximate knowledge of S alone on a finite range cannot decide (V)".
- Sec. 4 DECAY: "t^8 S(t) -> 0 for the RAW shear, in each phase. In Wilson terms n^8 R(n) -> 0, R(n) = #64's raw ordered ratio, n = physical separation. For the filtered G_b the matching statement is n^10 G_b(n) -> 0; n^8 G_b(n) -> 0 already holds in free Maxwell."
- Sec. 4 Maxwell: "t^8 S tends to a positive constant."
- Sec. 4 separation: "DECAY would separate pure SU(2) from every gapless comparator on our list if pure SU(2) has it, which is not known."
- Sec. 4, add: "For positive measures DECAY is strictly weaker than a gap. In field theory it may be equivalent to it: any phase with a nontrivial scale-invariant infrared stress tensor violates it, and we know no gapless theory that satisfies it."
- Sec. 5 c(a): "DECAY for the shear in a phase gives c(a) -> 0 there for all components: shell by shell every component at distance r is at most a constant times the shear at r/2 (V, constant checked numerically)."
- Sec. 5 kappa, K: "a >= 4s (H4)"; "K = sup_n E[X theta_n X]/S_O(2a)^2 - 1 (T has mean zero, so the mean of X drops out)"; w = .5447; window terms "O(T0 R^-2) at the sides, O(1/T0) at the late face, R -> oo first".
- Sec. 5 after Cor. 3: "DECAY and TAME together are equivalent to the gap; given DECAY, TAME alone is. So this splits the problem and does not shorten it. TAME is not proved for SU(2)." Delete "DECAY carries the SU(2) content."
- Sec. 6 first bullet: "Sections 1-3 give examples: a relation equal to the gap, one stronger, and the limits of finite-range data. They do not classify all relations." Delete "Settled" and "There is no fourth case."
- Sec. 6 second bullet: "DECAY is a strictly weaker condition on positive measures; whether it is easier for SU(2) is a guess."

## 8. Not verified
E1's hypotheses in the Lean source; #64 itself (read only through the project digest); infrared pictures of the comparators; whether kappa_a stays bounded in an interacting gapless phase; the lemma's constant is numerical (its finiteness is derived). check_e20.py runs and agrees, but tests sections 1-2, w and two constants only, not Theorem 2 or anything about DECAY or TAME.

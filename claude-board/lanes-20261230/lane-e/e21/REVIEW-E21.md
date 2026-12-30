# REVIEW of E21 (hostile referee, Dec 30)
**Verdict: HOLDS WITH FIXES.** Sections 1 and 3 are right in substance. Must fix: F1 (proof of Prop 2(i)), F2 ("exact order 1/c"), F3 ("never the tame field"), F4 ("exact need ... each doubling"). Labels: V re-derived, N my own numerics (Bessel closed forms, not the author's quadrature), R not checked.

## 1. Section 1: holds (V)
- Far: |z| >= 2a/A, plane 3a/(2A): separation 2|z| - 3a/A >= |z|/2 >= a/A, so |F| <= 16|z|^-4 sqrt(K_c c) S_O(2a), integral 32 pi A sqrt(K_c c) S_O(2a)/a. K -> K_c is right (T has mean zero, E X = S_O(2a)).
- Near: fixed s0, strip |Im w| <= a/2 leaves heat a/2 - s0 on each side: |F| <= kappa_0 S_O(a - 2 s0). For a >= 4 s0 this is <= kappa_0 S_O(a/2), so **D is unchanged: S_O(a/2)/S_O(2a)**.
- Result: a m_O(2a) <= (32 pi/(3A^3)) (a^4 kappa_0 D)^{1-w} (A^4 sqrt(K_c c))^w + 32 pi A sqrt(K_c c). A = 8 gives back E20's pi/48, 4096, 256 pi. C_A is finite, about 32 pi A.
- w(A) = 1 - (2/pi) arcsin tanh(2 pi/A) -> 1; A = 8, 16, 64: .5447, .7562, .9376. **check_e21.py uses tanh(pi/A) (rays at a/A), not the text's 2a/A**: its table is off by a factor 2 in A.
- Exponent condition (1-w)(4+N) < w(d-nu)/2, with nu < d for the second term: right. A depends on (d, nu, N) and must be fixed before the fields.
- "What is left of TAME is one statement": too strong. A live field and D <= a^N are still needed, and K_c <= a^nu is compared with the assumed power, not with 1/c.

## 2. Section 2
- **F1. (i): 1.6 is true, the proof does not give it.** Bump centres are at separation t + a/8, so doubling 2a -> 4a has lambda = 4.125/2.125 = 1.941, and the argument gives 1.567; its best choice of lambda gives 1.577. Correct proof: for each shell t m = 6 - x G'(x)/G(x), whose minimum is 5.355 (spin 2, x = 1.89) and 6 (spin 0) (N). m is a weighted mean over shells, so a m_O(2a) >= 5.355/2.125 = **2.52**.
- **(ii): holds.** Order (-a,0), (-a,3a/8), (a,0), (a,3a/8); projections disjoint (box a/8; gaps .0458, .4587, .0458 re-derived), each T dressed by ra, one half of the smallest gap. theta_n and the tilt mix components, so C is needed; bumps have mass one. T_1 Omega and T_4 Omega give D' S_O(2a), T_2 and T_3 give (kappa' a^-4)^2. Conditions to state: ra >= the H4 buffer, i.e. a >= 44 s; **H4 for every component of T**, whereas E1's H4 names T_00 only (E1's reading of the Lean slab words covers any insertion; R). As an inequality with kappa' = oo allowed it is trivially true otherwise.
- (iii): holds, with c = c(a/8).
- **F2. "exact order 1/c from both sides": not proved at every scale.** Lower bound: const/c(a/8), a supremum over all later distances. Upper bound: C/c~(a), one scale. c~ <= C c always. The reverse can fail: the shear is only known to fall at least like t^-5.36, so r^8 eps^2 may rise again later. It holds at record scales, where the supremum defining c(a/8) is attained at a/8: there c(a/8) = (a/8)^8 eps(a/8)^2 <= const D' c~(a), since a/8 > .0458a. If c -> 0 and c > 0, such scales exist arbitrarily far out.
- **F3. "never the tame field": overclaim.** Without DECAY it is false: in free Maxwell the smeared stress is itself tame (E20). With DECAY it is empty as a distinction: by E20 Cor. 3 no live field is tame then.
- "For any field": right with three additions. kappa_O and D'_O are maxima over the rotated copies of O (O is not a tensor component in general); D'_O must be bounded; support in the a/8 box. "Every live field must fail this" is right if "this" includes D'_O bounded, and it needs DECAY and bounded kappa, not a gapless phase.

## 3. Section 3
- Shell decomposition, averages 2/45, 1/3, 1/2 and 1/15, and t^-6 with the measure divided by m^4: right (V). The null shell can only be p_m p_n; the other conserved covariant is not positive. t is the distance between bump centres. A radial bump multiplies a shell by its spherical mean, 2 I_1(mr)/(mr) >= 1: right (V), and it tends to 1 as m -> 0, so (ii) and (iii) do not depend on the bump.
- sup = 2.321 and 1.000 (N, confirmed). Mixed spins are covered, since S is a sum over shells with positive weights.
- **Sharper for doubling:** sup G(2x)/G(x) = 1.516, so rho <= 1.516/64 = **1/42**, not just 1/27.
- (ii), (iii): both directions right (V). Large masses: G(x) >= c e^{-x} for x >= 1 and S(t0) < oo give int e^{-mt/2} dw < oo at large t. Say so; no divergence. (iii) is for t -> oo, mu -> 0.
- (iv): this is a gap of the shear. The gap of the theory needs E1 Theorem 1 with H4 and the bridge H5, not H1 to H3 alone.
- Maxwell w ~ mu^2, S ~ t^-8: right.

## 4. Wilson statement
- t = n + 4, mesh then period, B(0) as normaliser: right, for late *extracted* periods. B(n) <= eps (n+4)^-8 B(0) is the same as n^8 R(n) -> 0.
- Phase averages: "where the ordered ratio is the phase's own" hides that R is an average. DECAY of the average gives DECAY only along a subsequence, for almost every phase. DECAY_d of the average gives DECAY_{d'} for every d' < d in almost every phase, at all distances (sum over dyadic mu; V). Neither reaches a chosen phase.
- prod 256 rho_j -> 0 gives DECAY at all distances: right; S nonincreasing is enough (t^8 S(t) <= 256 t_j^8 S(t_j)).
- **F4. "the exact need is: each doubling must weaken by more than 256": wrong.** Single doublings may fall short; the need is sum_j -ln(256 rho_j) = +oo. And beating 256 at every step means nothing: **free Maxwell with these bumps has rho < 1/256 at every finite distance** (t^8 S(t) = int y G(y) b(y/t) dy, b increasing; 256 rho = .9708, .9927, .9995 at t = 4, 8, 32, unit bump at radius 1/4), with a summable margin.
- **F5. "common to all massless theories tested": false.** E1's Obstruction 4(a) (free massless scalar with the shifted stress, a null atom) has S ~ t^-6 and rho -> 1/64. "free 27" also reads as free theory; say "automatic".
- E19 bullet: E19 is for t far below 1/Lambda with its own smearing, and says smearing outweighs the effect except at very small s/t. It says nothing on the raw bumps at t >= 4 units.

## 5. Section 4
- Infinite product: S = sum of S_j with limit terms not going to 0, so it is infinite: right. But then T is not an operator and kappa, c do not exist, so its fields are not "tame" in E20's sense, only live with bounded K and D.
- "If it does, DECAY alone is the gap": right as an equivalence, for one phase of the limit theory. Not that DECAY would be proved.

## 6. Replacement wording
- Sec. 1, end: "What is left of TAME: live fields with D at most a power of a and K_c <= a^nu for some nu < d." Add: "w(A) = 1 - (2/pi) arcsin tanh(2 pi/A); D = S_O(a/2)/S_O(2a) for a >= 4 s0; C_A about 32 pi A." In the script use tanh(2*pi/A).
- Sec. 2 heading: "Under DECAY the stress is live but not tame, and its fourth moment is bounded above by 1/c~".
- Prop 2(i): "a m_O(2a) >= 2.5. Proof: with t the distance of the bump centres each shell has t m = 6 - x G'/G >= 5.35 (N), and t = 2.125a."
- Prop 2(ii), add: "for a >= 44 s, with H4 for all components of T".
- After Prop 2: "So in a phase with DECAY and bounded kappa, kappa', D, D': const/c(a/8) <= K_c and K <= C/c~(a). At the scales where c(a/8) is attained at a/8, which occur arbitrarily far out, both are of order 1/c. The two bounds give no contradiction."
- "For any field", end: "So K is bounded if D'_O is bounded and the vacuum fluctuation is a fixed share of kappa_O^2. Under DECAY with bounded kappa every live field must fail this. (In Maxwell, where DECAY fails, the stress satisfies it.)"
- Prop 3(iv): "The shear has a gap iff w([0, mu]) = 0 for some mu > 0; with H4 and H5 this is the full gap (E1)."
- Sec. 3 Wilson, first line: "B is an average over phases; DECAY for it gives DECAY in almost every phase, along a subsequence."
- "rho <= 1.52/64 = 1/42 is automatic."
- "So the exact need is: **sum over doublings of -ln(256 rho_j) = +oo.** Single doublings may fall short. Beating 256 each time is not enough: free Maxwell with these bumps does so at every finite distance, by a summable margin. Reaching 256 is what theories with an ordinary scale-invariant infrared stress do; a massless scalar coupled linearly to the stress gives only 64."
- E19 bullet: "In perturbation theory, at distances far below 1/Lambda, the coefficient of t^-8 starts to fall (E19, C), also in gapless theories. This says nothing about large distances."
- Sec. 4, product: "... has live fields with bounded K and D and no gap, but its stress correlator is infinite, so T, kappa and c do not exist."
- Sec. 4, last bullet: "What remains is a live field for which D'_O and kappa_O^2/S_O(2a) can be bounded without assuming the gap. For the stress this is the same as c~ staying away from 0."

## 7. Not verified
The Lean source (H4 for all components, uniform in the phase); #64's own proof (only its definitions and order of limits were read); Rattazzi-Vichi; E19's sources; the comparators' infrared pictures. The constants 5.355, 2.321, 1.516 are numerical on a grid of 4001 points, not interval bounds. check_e21.py runs; it tests the averages, the two suprema and the gaps, nothing else.

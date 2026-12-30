# F9. The closed-surface sum of M196 at beta = 1, compared with 4D Z2 gauge theory
Lane F, Dec 30 2026. Labels: V = argued in full here (see referee note at the end), C = computed, N = Monte Carlo, G = guess.
**Outcome: not a certificate. The sum is reduced to one number of a simpler model for all "tame" surfaces; three pieces stay open (§5), and the number itself is only measured by Monte Carlo.**
Fundamental weight u = I2(1)/I1(1) = .24019. Polymers: link-connected mod-2 closed plaquette sets X in Z^4 (spin-1/2 only), w(X) = int prod_p 2u tr U_p.
S(a) = sum_{X containing a link} |w(X)| e^{a L(X)}, L = number of links. Wanted: S(a) <= a.

## 1. Comparison with Z2 gauge theory (V)
Let S be the random even plaquette set, P(S) ~ u'^|S|. Then P(component of p equals X) = u'^|X| Z(links of X removed)/Z.
Remove links one at a time. In any domain D, Z(D minus l)/Z(D) = P_D(l untouched) >= 1 - 3 q_D, because a touched link lies in >= 2 of its 6 plaquettes.
q_D = P_D(p in S) = u'm/(1 + u'm), m = <sigma_p> with p's own weight removed. By Griffiths' second inequality m grows with D, so q_D <= q(u'), its value on Z^4,
q = (u' M - u'^2)/(1 - u'^2), M = <sigma_p>. Summing over X:
  (1)  sum_{X containing p} u'^|X| (1-3q)^L(X) <= q(u'),  and through a link <= 3q(u').
Removing the four cubes through p: the part with |X| >= 10 is at most q - 4u'^6 (1-3q)^12 (there is none of area 8: C, enumerated; odd areas vanish because X is a boundary of 6-faced cubes).

## 2. Weight bound (V)
Z^4 is bipartite. Each link integral is a projection, so w(X) is an inner product of an even-vertex tensor and an odd-vertex tensor. Cauchy-Schwarz gives
  (2)  |w(X)| <= (2u)^|X| prod_v E_v^{1/2},  E_v = int over SU(2)^(links at v) of prod over corners (l,l') of tr(g_l g_l'^{-1}).
A corner graph that is a cycle of length k has E = 2^{2-k}. So an embedded surface has |w| <= 2^chi u^|X| (cube: exactly 4u^6).

## 3. Exact vertex table (C, f9/vertex.py, rational arithmetic)
All 2^17 even corner graphs at a vertex, up to the 384 symmetries, were integrated exactly. The hoped-for uniform bound E <= 2^{-k/3}
(which would give |w| <= (2^{1/3}u)^|X| for every X) is FALSE as a vertex bound (this does not decide whether |w| itself obeys it): it holds with equality for a cube corner (k = 3), and first fails at k = 7
(E = 1/4 against 2^{-7/3} = .198). It fails badly for crowded vertices (k = 24: E = .779).
Call X *tame* if at each vertex r_v = [2^{k/4} E^{1/2} (u/u')^{k/4} (e^a/(1-3q))^{m/2}]^{4/k} is at most its cube-corner value r (m = links used at v).

## 4. The tame sum
By (1) and (2), with L = (1/2) sum_v m_v and |X| = (1/4) sum_v k_v, when r <= 1:
  (3)  S_tame(a) <= 48 u^6 e^{12a} + 3 [q - 4u'^6(1-3q)^12] r^10.
q by Monte Carlo (N, 8^4, f9/mc.cpp; statistical errors below 1e-4, not certified): u' = .34: .00787, .35: .00963, .36: .01186, .37: .01476.
| u' | a | r | cubes | rest | S_tame <= |
|---|---|---|---|---|---|
| .34 | .0200 | .972 | .0117 | .0073 | .0190 |
| .35 | .0225 | .959 | .0121 | .0088 | .0209 |
| .36 | .0250 | .950 | .0124 | .0112 | .0236 |
So for tame surfaces the condition S <= a holds at beta = 1 **if** q has the measured value; q(.35) <= .0105 would do (up to about .012 with a re-optimised). The margin is 5-7%.
The true rest is far smaller (areas >= 10 add roughly .0015 to S, estimated from counts complete to area 14; G), so the loss is in the method, not in the sum.

## 5. What is not done
(a) **A certified upper bound on q(u') near .35.** Tried: exact 2^28-state wired box [-1,2]^3 x time gives q <= .072 at u' = .32 and about .16 at .35 (true .005, .010): far too weak, the wired walls order the box. (A first version of wired.cpp had a wrong time weight; fixed.) Loop recursion
<sigma_g> <= sum_{T odd at l} u'^|T| <sigma_{g+dT}> with all loops of length <= 8 gained nothing over the trivial cap tanh(6 artanh u'), because the tail for longer loops was that cap.
Better coefficient (V): <sigma_g> <= a1 sum_{6 p at l} <sigma_{g+dp}> + a5 (quintuples), a1, a5 the odd Fourier coefficients of tanh(beta' sum s_i), triples have negative sign and drop out.
a1(.30) = .221, a1(.33) = .233, a1(.36) = .244. A one-step area or length potential needs 2 sqrt5 a1 <= 1, i.e. u' <= .306 at best (.302 with a5).
That is necessary, not sufficient: x^(minimal area) is a super-solution only if some link has exactly one area-lowering plaquette. The 6-link loop around a cube corner has two at every link
(both halves of the cube fill it), so the potential has to be corrected for such loops; not done. In any case (3) needs u' ~ .34-.36, so one step of memory is not enough at beta = 1.
(b) **Crowded vertices.** At u' = .36, 199 of the vertex classes (all with k >= 7) are not tame, and 121 (k >= 10) have r_v > 1 (at u' = .34: 235 and 179, both from k = 7), so (3) cannot be extended by this uniform comparison: their weight grows faster per plaquette than the Z2 weight. They are rare, but rarity has to be proved separately.
(c) Spin-1 sheets (M197, M198) are not included.
So M196's missing input is still missing. (a) and (b) are concrete questions; neither is known to be false. (b) is not a finite check.

(d) **M200's corrected target** (weight e^{x L}, x ~ .07-.08, dressed recursion) is out of this method's reach: (3) needs 2^{1/3} u e^{2x} < max of u'(1-3q)^2, which is about .339 (N, u' = .38), so x < .057.
The plain sum S(a) already contains every link-connected polymer, cube trees included, so S(a) <= a needs no dressing; that is the form to aim at here, with a tiny rate left over.

## 6. What this says about M196
No exact enumeration here shows failure of S <= a at beta = 1; for spin-1/2 surfaces the evidence (low-area counts, N above) suggests it holds; that is heuristic. Nothing here is a mass gap statement.

## Referee note
One fresh pass, Dec 30. Sections 1-4 survived: exact contraction of 10,596 random surfaces (link degree up to 6) gave no violation of (2); the vertex table was recomputed by Monte Carlo.
It found the wired.cpp bug and the wording points now fixed. Its suggested extra (an unconditional tame bound for u <= .189 from the minimal-area potential) is NOT adopted: the cube-corner loop above breaks the argument.
Its check of q reran the same program, but F11's referee later confirmed q at u' = .28, .30, .32 with an independent program. F11 supersedes §4-5: the target is now q(.28) <= .00285 or q(.30) <= .0045.

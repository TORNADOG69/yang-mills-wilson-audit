# F11. Crowded vertices, the number q, and spin-1 sheets: where each stands
Lane F, Dec 30 2026. Continues F9 (same notation; beta = 1 means u = .24019). V = argued in full, C = computed, N = Monte Carlo, G = guess, OPEN.
**Outcome: still no certificate at beta = 1. The target moved from "q(.35) <= .0105" to "q(.30) <= .0045", and one class of polymers (surfaces that touch themselves along links) has no bound yet.**

## 1. Item 1: crowded vertices
(a) (N) They are harmless in fact. The gas with F9's vertex majorant as its weight (all closed sets, crowded ones included; f11/modelH.cpp, 6^4) has density .0042 at a = .0225 and .0075 at a = .07; cubes make up 85% and 81% of it, and components with a vertex k >= 7 a few 1e-5 (about 1e-4 at a = .07). So F9's bounds are good enough; what fails is F9's way of summing them.
(b) A uniform comparison with a Z2 model cannot do it: on the full lattice of plaquettes the vertex majorant grows like .47 per plaquette, above any Z2 coupling below its transition (.414). (C for .47; no statement about the true |w| there.)
(c) **Replacement (V).** Do not use vertices; cut the links.
 - If every link of X lies in exactly two plaquettes, X is a closed connected surface pinched at vertices, and |w(X)| = 2^chi u^|X| <= 4 u^|X|, whatever happens at the vertices.
 - At a link in 4 plaquettes, int U^(x4) = (1/6) sum over the 3 pairings of |pi><pi|. Relative to two separate sheets each pairing has weight 2/3. At a link in 6 plaquettes: 15 pairings, weight 1/3 each.
 - So |w(X)| <= sum over ways to cut X into connected surfaces ("pieces") of prod over pieces of 4u^|Y| times these link weights. Two different pieces meeting at a link cost at most a factor 1.
 - A piece that meets itself at n4 links of degree 4 and n6 of degree 6 has weight at most omega(Y) = 4u^|Y| 2^n4 5^n6.
 - Rooted-tree sum: S(a) <= T whenever T >= e^f - 1 with f = sum over pieces Y through l of omega(Y) [e^a (1+T)]^L(Y). KP needs T <= a.
Crowding as such has disappeared. What is left is **self-touching** pieces. They start at area 12: two cubes sharing one link give exactly 16u^12 = (2/3)16u^12 + 2(8/3)u^12, and the last two terms are reconnected, self-touching spheres.
(d) Closing condition for pieces without self-touching (cubes exact, area >= 10 through F9 (1)): f <= 48u^6 e^{12a}(1+a)^{11} + 12 [q - 4u'^6(1-3q)^12] r^10, r = u e^{2a}(1+a)^2 / (u'(1-3q)^2) < 1.
At beta = 1 it closes if q(.28) <= .00285, or q(.30) <= .0045, or q(.32) <= .00675 (f11/tol.py). Monte Carlo: .0021, .0033, .0052.
(e) OPEN, and the obvious route is ruled out (referee, N + V). The factors 1, 2, 5 at link degrees 2, 4, 6 define a Z2-type gas. Reading them as moments of a bounded link variable and using Griffiths fails:
the weights 1 + u'xxxx go negative, and with exp(beta xxxx) the model is already ordered below the couplings needed. The gas itself has a first-order transition near u' = .30 (4^4, thermodynamic integration; density .0022 at .28 in the dilute phase),
so for it only u' ~ .28 can be used, without any monotonicity tool. A possible fix is to keep 2^chi instead of 4 for self-touching pieces.

## 2. Item 2: the number q
(a) (C, floating point) With the time weight of F9's box program corrected, the exact 2^28-state wired box gives upper bounds q(.25) <= .0041, q(.26) <= .0058, q(.27) <= .0085, q(.28) <= .0129, q(.30) <= .031 (float sums, not interval arithmetic; the referee's independent Monte Carlo of the same box agrees).
(b) (C, given (a); floating point, not certified) A pure count at beta = 1: the sum over ALL closed connected surfaces through a link of u^|X| e^{a L(X)} is at most .0386 for every a <= .037. (Weight u^|X| only, without the Haar factors 4 and 2.)
(c) With (a), condition 1(d) closes up to beta = .84 for pieces without self-touching. With the Monte Carlo values it would close up to beta about 1.05. So the box is short by a factor about 4.5 in q at u' = .28.
(d) Why the box cannot simply be enlarged: the next size (2 x 2 x 3 inside) has 2^40 states per slice.
(e) Free-energy convexity is also too weak: even tori bound the free energy by reflection positivity, but on the computable tori wrapping planes (.75 u^4 per site on 2x2x2xL) exceed the whole allowance; 2x2xLxL (.25 u^4) is already too large to compute.
(f) Most promising: one-step loop inequality with a1(u') (F9 §5) and a local potential. New data (C, f11/pot.cpp, opt.py): among all 3,675 connected loops of length <= 12 (up to symmetry), a 4-parameter potential (length, bends, straight passes, crossings)
fails on only 17 loops of length >= 6 at u' = .27, worst score 1.058; the worst are the fully bent ones. (The test drops the a5 term, .0073 at u' = .27, and does not test disconnected loops as separate constraints.) So a richer potential may work, but a proof has to cover loops of every length, and I have no local argument for that. OPEN, not an obstruction.

## 3. Item 3: spin-1 sheets
OPEN; no bound. Idea tried: chi_1 = chi^2 - 1 turns a spin-1 plaquette into a doubled fundamental one, at 3u_1/(2u)^2 = .51 of the weight of two separate sheets, plus a term -3u_1 with no sheet.
It does NOT work in absolute value (referee): a doubled plaquette by itself is a closed "pillow" of weight 3u_1 = .118, six per link, so f >= .7; and the empty terms need not have covered links once other spin-1 plaquettes are dropped too.
The pillows cancel against the -1 terms, so that cancellation has to be done before taking absolute values. For orientation: on a 1x1 tube with spin-1 on every cross-section the factor is 1.1177 per four plaquettes, i.e. 1.028 per plaquette.

## 4. State of M200's input (F)
Not certified. Needed: q(.28) <= .00285 or q(.30) <= .0045 (Monte Carlo .0021, .0033); a bound for self-touching pieces; a bound for spin-1 sheets. None is known to be false. Only the first is supported by numerics in the form needed.

## Referee note
One fresh pass, Dec 30. §1(c), 1(d), 2(a), 2(b) survived (exact cuts on 1,280 random sets; independent Monte Carlo of the box and of q). It ruled out the first version of 1(e), found the error in the first version of §3, and the rest is applied above.

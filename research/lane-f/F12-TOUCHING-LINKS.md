# F12. The factor 2 per touching link disappears unless touching links close into a loop; and why q is still not certified
Lane F, Dec 30 2026. Continues F11. V = argued in full, C = computed, N = Monte Carlo, G = guess. beta = 1, u = .24019, spin 1/2.
**Outcome: item 1 is reduced to closed loops of touching links. Item 2 (a proof of q(.28) <= .00285 or q(.30) <= .0045) is not done; the routes tried and their exact shortfalls are in §4.**

## 1. Setting
X is a closed link-connected plaquette set. A link is *touching* if 4 or 6 plaquettes of X contain it. K(X) is the graph formed by the touching links.
A *cut* pairs up the plaquettes at every touching link; X becomes a disjoint union of closed surfaces with product of 2^chi =: 2^chi(cut).

## 2. Theorem (V)
(a) If K(X) is a forest, then |w(X)| = 2^chi(cut) u^|X| for one single cut. So |w(X)| <= prod over its pieces Y of 4u^|Y|, with no factor for touching links.
(b) In general |w(X)| <= 2^b1 max over cuts of 2^chi(cut) u^|X|, where b1 = |links| - |vertices| + |components| of K(X) if all links of degree >= 4 have degree 4. In general replace 2^b1 by min over link sets F whose removal leaves a forest of 2^(n4(F)) 5^(n6(F)).
Proof. At a vertex v the links of X with two plaquettes contribute chi*chi = chi/2 and join corners into paths. So the tensor at v is a product of singlet pairings between strands of touching links, projected at each touching link.
If v is a leaf of K(X), only one touching link l meets v, so the paths pair the strands of l among themselves: the tensor at v is a pairing vector |rho>, already invariant. Hence at l the projector P may be replaced by 2^(-d/2)|rho><rho| (d = degree of l), since P|rho> = |rho> and <rho|rho> = 2^(d/2).
That is the cut rho at l with coefficient exactly 1. After it l consists of ordinary two-plaquette links, and K(X) has lost a leaf. Repeat; a forest is used up. This proves (a).
For (b), first cut b1 links so that a forest remains, using the frame identity (3 cuts of weight 2/3, sum 2; degree 6: 15 of weight 1/3, sum 5).
Checks (C, exact arithmetic, f12/core.py, entangled.py): about 6,000 random sets. In every set whose core is empty after peeling (a slightly wider class than forests) |w| equals a single cut; with b1 = 1 the maximal ratio seen is exactly 2, from area 16 on (four touching links around a plaquette).
The referee confirmed both statements with an independent program (tensor contraction over the binary icosahedral group): 1,044 forests with chains of 3 to 6 touching links, 38 with a degree-6 link, all equal to the peeled cut.
So the factor 2 is real, but it belongs to closed loops only.

## 3. What this does to the scheme
(a) (V) For all X whose touching links form no closed loop, F11's tree sum holds with pieces Y = arbitrary closed link-connected sets of weight 4u^|Y|, self-touching allowed. F11's 1(d) therefore covers all of these, not only pieces with every link in two plaquettes.
 - (C, floating point) it closes up to beta = .84 with the exact box values;
 - at beta = 1 it closes if q(.28) <= .00285 or q(.30) <= .0045.
(b) Rates (f12/rate.py), mu = max (x - S(x)): with Monte Carlo q, .0199 at u' = .28 and .0229 at u' = .30; with q(.28) = .0025 exactly .0099, with q(.30) = .0040 exactly .0087; at the break-even values above, .0005 and .0003.
(c) Remaining: sets with a closed loop of touching links. Expanding the product over F of (1 + x), x = 1 at degree 4 and 4 at degree 6, and using that each subset of F belongs to one mod-2 cycle C of K(X),
   |w(X)| <= max_cut 2^chi(cut) u^|X| * sum over C in K(X) of 4^(n6(C)), n6(C) = number of degree-6 links of C.
   (A first version without 4^n6 was false: the referee found a set of area 62 whose four touching links have degree 6, with ratio 5.)
The term C = empty is covered by (a) for every X. So the missing sum runs over closed loops C (at least 4 links), each link of which lies in >= 4 plaquettes. In Z2 language: a bound on P(every link of C has degree >= 4), summed over C.
This is the same kind of estimate as M205's odd case (every link of a loop has degree >= 3). One inequality of this type would serve both.
(d) (G, sizes) Choosing the plaquettes at C alone costs, per straight link, 15u^4 + u^6 = .064 at weight .2555 = u e^{2x}; bends are cheaper because two links share a plaquette (.12). Against 7 directions this is about .78 < 1 per link, so the sum over loops converges, marginally (with the tree dressing (1+T)^2 it is about .96), even before
paying for the rest of the surface. But the shortest loops then give about .01 to .05 after the root is moved to C, against a room of .002 to .003, so the cost of closing the surface has to be included. Not done. The pieces hanging on C can also bring extra factors 4, which this estimate ignores.
For M205's odd case the same crude count diverges (about .40 per link, times 7), so there the closing cost is needed even for convergence.

## 4. The number q: routes ruled out, with the shortfall
Needed: <sigma_p> <= .2894 at u' = .28 (true .2869, N) or <= .3136 at .30 (true .3101).
1. Exact wired box, 2^28 states: .3223 and .3926. Next size 2^40.
2. Free energy (NEW, V in principle): the transfer matrices are positive, so lambda_max^L <= Tr T^L for every L >= 1, odd included, and any torus bounds the free energy from above. With convexity in log u' this bounds q.
 The allowance is an excess of about 1.0e-4 per site for the target at u' = .28 (u1 about .293) and 1.7e-4 for the one at .30 (u1 about .314); a rigorous lower bound on the free energy at u' is needed as well. Sides 2x2x2xL give .75u^4 = 6e-3, 2x3x3xL about 3.5e-4 (planes u^6/6 twice, tubes 3/2 u^8). The cheapest torus that passes is 3x3x3xL (planes u^9), with 2^55 states; tori with a single side 2 can pass at leading order (1.5u^8) but need at least 2^65. Out of reach, but the first route whose error is small enough in principle.
3. Projecting on zero winding does not remove the bad sheets: for sheets in the two short directions the projection only fixes parity, while they occur at positive density.
4. One-step loop inequality with a potential b(g). It contracts by itself only while 6a1 <= 1 (u' about .2). Above that b must encode the filling of g. With b = sum over fillings of y^area (a5 dropped) the condition becomes: for each loop g some link l in g has E(degree of l) <= (1/a1 - 6y)/(1/y - y), i.e. 1.05 to 1.11 for y between .36 and the transition at .414 (u' = .28).
 This cannot reach the target: the degree is at least 1, which forces y >= .33, and the bound it returns is then at least <sigma_p>_y > y > .2894. At best it certifies convergence of an iterated recursion.
So (3c) and M205's odd case, and the convergence question in route 4, all ask for the same missing tool: an upper bound, uniform in the source, on the probability that given links carry two extra plaquettes. Griffiths' inequalities give lower bounds for such joint events, and reflection positivity gives product bounds only without a source and without the connection to a root. I have no proof.

## 5. Effect on M204 / M205 (for main)
- (Fq) q(.35) <= .0105 is replaced by q(.28) <= .00285 or q(.30) <= .0045. (Fc) crowded vertices is no longer needed; it is replaced by (Fl): sets with a closed loop of touching links.
- M204's rate .0092 and M205's .0079 belong to F9's tame scheme. In the new scheme use 3(b); the spin-3/2 correction (.2% per cube corner) still has to be redone here.
- Nothing is certified at beta = 1. With certified-type input (floating-point box) the scheme closes only for beta <= .84, for spin 1/2, and without closed loops of touching links.

## Referee note
One fresh pass, Dec 30: §2 and §3(a) stand; the formula in §3(c) was wrong for degree-6 links and is corrected; §4 items 2 and 4 corrected as above.

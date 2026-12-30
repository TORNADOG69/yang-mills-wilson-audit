# E24: locality is needed only on average over the coarse field, and that form is enough for the gap theorem (Dec 30)
Labels: V proved here from the listed inputs; C from a source or expectation; N numeric; G guess. **Not a gap proof.** Refereed once: Theorem 1 holds, Proposition 2 holds after repairs; the reading was corrected in five places.
Question: E23's Proposition 2 used LOC, "given the coarse field V, fine details are local". (E23 already allowed an exceptional set of V.) The uniform finite-size criterion fails at the sides tested from beta about 2 (B93, N: centre-vortex sheets; the soft wall under ordered V), and M223's mechanism (C, constants G) says the uniform rate tends to 0 as beta grows. Which corrected version survives, and is it enough?
**Answer.** The average over the actual law of V is enough (Theorem 1). Fixing the coarse centre flux as well adds nothing for decimation, and restricting to vortex-neutral observables does not work (section 3). "Typical V are fine" is not enough either: long transmitting clusters must be exponentially rare (section 2).

## 1. Averaged locality is enough
Blocking maps V_0 = U -> V_1 -> ... -> V_J (block side 2 each time, possibly with extra randomness), law of each V_j the actual marginal. Distances at level j are in units 2^j.
**(ALOC)** There are C, c > 0, k, the same for all j < J, such that for all functions F, G of V_j, bounded by 1, on finite sets X, Y of blocks, with |X| replaced everywhere by (1 + diam X)^4 (needed: a local map of independent fields can violate the version with |X| alone):
  (A1) |E[ Cov(F, G | V_{j+1}) ]| <= C (|X| + |Y|)^k e^{-c dist(X, Y)};
  (A2) || E[F | V_{j+1}] - E[F | V_{j+1} within distance r of X] ||_2 <= C |X|^k e^{-c r}, the norm being L2 of the actual law.
No supremum over V, no frozen exterior.
**(CLASS)** Infinite volume, or constants uniform in the volume. For functions of V_J bounded by 1 on X, Y: |Cov(F, G)| <= C (|X| + |Y|)^k e^{-c dist(X, Y)}.
**Theorem 1 (V).** ALOC and CLASS give |Cov(f, g)| <= C' e^{-c' d 2^{-J}} for all bounded local f, g at distance d >= d_0(f, g) 2^J, with c' depending on c only (k, f and g enter C'). With reflection positivity the fine theory has a gap at least c' 2^{-J} in lattice units.
Proof. Put f_0 = f, X_0 its support, f_{j+1} = E[f_j | V_{j+1} on X_{j+1}], X_{j+1} = the blocks within rho_j of X_j; the same for g. All are bounded by 1. By the covariance formula and (A2),
  Cov(f_j, g_j) = E[Cov(f_j, g_j | V_{j+1})] + Cov(f_{j+1}, g_{j+1}) + O(C |X_j|^k e^{-c rho_j} + the same for Y_j).
Let u = d 2^{-J} and rho_j = theta 2^{(J-j)/2} u with theta small. In fine units the supports grow by at most sum_j 2^{j+1} rho_j <= C theta d, so the distance stays >= d/2 (up to O(2^J)) and dist(X_j, Y_j) >= u 2^{J-j}/2. The errors at level j are at most polynomial(2^{J-j} u) times e^{-c theta 2^{(J-j)/2} u}. Their sum over j is at most C' e^{-c theta u/2}. The last term is CLASS. []
- Constants need to be uniform over the steps but the rate is only lost once, not J times.
- **CLASS is the gap of the blocked theory in units 2^J. Given ALOC, CLASS and the conclusion are equivalent.** The theorem moves the gap question to the coarse law; it does not remove it.
- **ALOC does not imply the gap.** Free Maxwell with a genuine linear average plus nondegenerate noise, gauge-invariant F: conditional covariance massive on the block scale and independent of V (C). CLASS fails there. Whether the gap implies ALOC is undecided.
- **For decimation ALOC is not uniform in j already for a free field:** for the decimated massless scalar in d = 4 the conditional decay rate in block units is 1.32, .65, .32, .16, .08 at spacing 2, 4, 8, 16, 32 (referee, N). So many steps need a genuine average (an evenly smearing type). What B93 measured, and the remark on decimation in section 3, concern one or a few steps.

## 2. How ALOC can hold although the uniform version fails
**Proposition 2 (V).** Mark each block as bad or good depending on V_{j+1} near it. Assume
  (Q) |Cov(F, G | V)| <= C (|X|+|Y|)^k e^{-c D(X, Y)}, D = the least number of GOOD blocks on a chain of neighbouring blocks (80 neighbours) from X to Y: nothing at all is assumed inside bad clusters;
  (P) P(all blocks of a set S are bad) <= eps^{|S|}, with 160 sqrt(eps) < 1.
Then (A1) holds. If the difference of E[F | V] for two fields V, V' that agree within r of X is at most C|X|^k e^{-c D}, D counted on chains from X out to distance r minus the marking range, (A2) holds too, with half the rate.
Proof. If D < d/2, the best chain, taken without repeated blocks, has m >= d blocks, at least m/2 of them bad. The number of chains is at most |X| 80^m and of subsets 2^m, so P(D < d/2) <= |X| sum_{m >= d} (160 sqrt(eps))^m. Otherwise e^{-cD} <= e^{-cd/2}. For (A2) draw V' from the conditional law given V near X; both have the actual law, and within that distance their bad blocks coincide, so (P) applies with the same threshold. []
This is how the two killers could be harmless (C):
- **Vortex sheet (M223).** The sigma model lives on a sheet of coarse plaquettes near -1. To carry a signal over distance d the sheet must have size d, and it is then paid for by its own probability, if (P) holds for its blocks.
- **Soft wall (F16, B93).** It needs a frozen exterior with mixed signs across a hyperplane. ALOC has no frozen exterior. The influence runs along the wall. In depth, B93 finds ordinary (cold/hot) memory killed for every type of V, but the centre-vortex signal is not killed at beta 2.4 (N).
**The average can be good where the uniform bound is bad (V, toy).** Fine Ising spins on a line, couplings strong with probability p independently: the uniform rate -ln tanh K_strong is as small as we like, the averaged correlation is (p tanh K_strong + (1-p) tanh K_weak)^d.
**"Typical V are fine" is not enough (V given standard percolation facts, toy from the referee).** V independent on the bonds of Z^2, coupling infinite with probability 1/2, else 0. CLASS holds perfectly, since V is independent. For almost every V all clusters are finite. Yet E[<s_0 s_x>_V] = P(0 <-> x) is at least a power of 1/|x|, so the full theory has no gap. So good behaviour of typical V does not give ALOC; the tail of the cluster size decides, and absence of infinite clusters is not enough either.

## 3. The two suggested corrections
- **Fixing the coarse centre flux too: adds nothing for decimation (V).** There every Wilson loop along coarse lines is the same number for U and for V. So the flux through every coarse loop is already a function of V. For an averaging map it holds up to the averaging error (C).
- **Vortex-neutral observables only: not enough.** (i) (V) The class is not preserved by the induction: the Wilson action is not invariant under flipping single links by -1, so E[f | V] of a neutral f is in general not neutral. (ii) (C) The mode in M223, a direction n in S^2, is felt by neutral observables too, through its gauge-invariant combinations.

## 4. Status of the inputs for SU(2)
| input | weak coupling | middle couplings | strong coupling |
|---|---|---|---|
| (Q) good blocks screen, any exterior | F24: screening through entirely good shells, first step, L odd (V there), with a small floor. Scattered bad blocks: open even here | open; B93 (N) favourable for ordinary memory, not for the vortex channel | expected |
| (P) bad blocks rare as sets | F22 to F25 for fine fields and tubes; for V itself large beta only (E12, F23) | for a fixed cut on plaquettes: numerically such bad sets percolate at cut -.5 up to beta about 2.3, and at -.9 rarity is not obtained (E12, M227). Open for a cut adapted to (Q) | not needed |
| CLASS | false | false or unknown | expansion, but the potential need not be uniformly summable: M223's mechanism threatens the usual hypothesis |
- (P) with small eps is sufficient, not necessary. Given (Q), E[e^{-c D}] <= e^{-c' d} is enough; that needs exponential tails for the bad clusters. A definition of "bad" that is as small as (Q) allows is the open point.
- **A direct test (N, cheap with B93's sampler).** For two fine fields U, U' drawn independently given the same V: E[Cov(f, g | V)] = E[f(U) (g(U) - g(U'))]. Measure it against distance at beta 2.0 to 2.4 with V from the actual law. Decay alone proves nothing there, since the full theory already decays; the question is whether the conditional rate stays bounded below as beta grows while the full rate falls. This tests (A1) for one f, g and one step, not (A2). It must have no frozen exterior, and U' must start independently of U: if it starts from U and the chain is slow, the vortex channel would pass falsely.

## 5. Verdict
- Uniform locality is not needed. The averaged form ALOC, together with CLASS, is enough for the gap theorem (V).
- **ALOC has not been tested.** B93's data with thermal V are favourable for ordinary memory and for the soft wall at sides 6 to 8, and unfavourable or neutral for the vortex channel at beta 2.4 (+.0067(11) against +.0062(11) free).
- It is not proved for SU(2) at middle couplings. Open: the tail of transmitting coarse clusters, centre-vortex sheets above all; ALOC uniform over many steps for a genuine average; and CLASS, which is where the gap sits.

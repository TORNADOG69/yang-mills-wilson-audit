# F46. Walls that react strongly: which have a local marker, and what Theorem 2' really implies
Lane F, Dec 31 2026. Labels V, C, OPEN. Not a gap proof, no runs. Setting: F45 Theorem 2' ((S') bad patterns of bounded size, rare from every exterior without one nearby; (M') mixing between walls without bad patterns), F36, F43.

**Verdict.**
1. **At weak coupling no marker helps on small blocks (V, section 2):** for blocks of a few lattice units, whatever patterns are chosen, (S') and (M') cannot both hold while C <= L <= c(delta) beta^(1/4). For blocks of side l, b(l) <= C L^4 is necessary (C), b = 4/g^2 at the block scale.
2. **Theorem 2' proves more than a gap (V, section 1):** it forces EVERY exterior to be forgotten exponentially fast, whatever is good or bad.
3. **There is a gapped theory where that is false (V, section 3):** four-dimensional Z2 gauge theory at weak coupling. The exterior forces a vortex sheet through the middle. No choice of patterns works at any fixed block size. So (S') + (M') is strictly stronger than a gap, and a proof for SU(2) must use that nothing like this sheet is forced there.

## 1. What (S') and (M') imply, for every choice of patterns
**(UWM)** There are C, c > 0 such that for every box, any two exteriors, and every set X of blocks at depth at least d, the two laws on X have a coupling modulo gauge that disagrees with probability at most C |X| e^(-c d).
**Proposition 1 (V).** (S') and (M') with the constants of Theorem 2' imply (UWM).
*Proof.* Run the block heat bath of F36 in the box with exterior xi, from a start with law mu^xi, and with xi' from mu^xi'; both stay stationary. Up to time T = c_1 d/L^5 no influence of the exterior has reached depth d/2, except with probability C |X| e^(-c d). Until then the copies move near X as in infinite volume from two arbitrary starts. F36 steps (a) to (d) hold for any start and give disagreement on X at time T with probability at most C |X| e^(-c T) (steps (c), (d) applied again and again, with weights). At time T the laws are still mu^xi and mu^xi'. []
(UWM) gives a gap directly. So: **(S') + (M') => (UWM) => gap.** The choice of good and bad is a tool of proof; it cannot save a theory in which some exterior is remembered.
**Lemma 2 (V), one-size form.** Distances are for gauge invariant functions of one block. Let V sit at depth more than r + 2 R_0 in a larger box. If two exteriors of the larger box give laws in V under which a fraction above 1 - delta/2 of the blocks have laws with total variation distance above 1 - delta/4, then (S') and (M') cannot both hold, for any choice of patterns.
*Proof.* For each y near V choose a translate of V inside the larger box in which y is deeper than r + R_0, condition on its outside and average. So by (S') the walls of V drawn from the two laws have, with probability at least 1 - C L^4 eps, no bad place in or near V. (M') with A = dV (each wall good together with its own outside; the outsides may differ beyond dV too) couples the inside for every such pair of walls with at most (1 - delta) L^4 disagreements on average. Averaged over the walls this contradicts the assumption, which forces more than (1 - 3 delta/4) L^4. []

## 2. Weak coupling: every wall reacts
F43: at weak coupling a one-block change of a FLAT wall already breaks (M) when changes of order 1 are allowed. One can call such changes bad and keep only typical ones, of size b^(-1/2); then the lower bound of F43 becomes c L^(1/2) upset blocks (V in Maxwell, sketch for SU(2)), which does not contradict (M). So the flat wall alone does not settle it. Lemma 2 does:
**Proposition 3 (V, corollary of F5(b)).** Blocks of fixed side at least 2. If L >= C(delta, r + R_0) and L^4 <= c(delta) beta, then (S') and (M') cannot both hold, for any choice of patterns.
*Proof.* F5(b) with error c delta and side n = C (L + r + R_0): a constant flux theta/n^2 in the exterior and a flat exterior are told apart by all but a fraction c delta of the cells, each with total variation distance at least 1 - c delta. Lemma 2. []
Larger L at the same beta is not excluded by this. For blocks of side l the same count reads b(l) <= C L^4 (C). F43 gave the stronger necessary b(l) <= C L, but for a fixed notion of good.
**What weak coupling can still teach:** only (S'), that is, which labels are screened on the way (F2, F37, F40: strong flux is). In the range of Proposition 3 it cannot produce the marker, because there the weak fluxes are labels that every block reads and no pattern can call bad: they are typical fields plus a shift that is not rare from that exterior.

## 3. A gapped theory in which no choice of patterns works
**Proposition 4 (V, Peierls argument).** In four-dimensional Z2 lattice gauge theory at large beta (UWM) is false. So (S') and (M') cannot both hold, at any fixed block size, also far above the correlation length, for any choice of patterns. In the state with trivial exterior, correlations of local gauge invariant functions decay exponentially (standard, by duality to strong coupling; from memory).
*Proof.* Box of side n. Exterior xi_0: all links 1. Exterior xi_1: the links on the wall chosen so that every square of side n in the 12 plane, at each position (x_3, x_4), has boundary holonomy -1 (one line of negative plaquettes, the boundary of the central 34 plane). Then every such square contains an odd number of negative plaquettes: let S be the connected component of negative plaquettes that contains the wall line; it crosses every such square an odd number of times. Its area is at least n^2, and by the Peierls estimate (exchange S for the flat sheet) at most (1 + a) n^2 with probability tending to 1, a -> 0 as beta -> infinity. Moving more than half of the sheet over the central square of side n/10 away from the central plane by eps n costs extra area at least c eps n^2. For a < c eps this is excluded. So under xi_1, with probability near 1, the cube of radius eps n around some central point contains a piece of a connected sheet of diameter at least eps n/2. Under xi_0 this has probability at most n^4 e^(-c beta eps n). (UWM) with X = that region, |X| <= n^4, would make the two probabilities almost equal. []
**Reading.** F36 and F45 also conclude that the state is unique. With rigid sheets it probably is not (C). So what fails here is forgetting from every exterior, not decay in the one state we care about.
**The mixed action.** At beta_A = infinity the mixed fundamental and adjoint SU(2) action is this Z2 theory. So no constants in (S'), (M') or (UWM) can be uniform in beta_A. At finite beta_A the sheet can tear: a hole of size R costs about beta_A R and saves about beta R^2 (C). So this is not a counterexample there, nor for the Wilson action.
**What it means for the pattern question.** The sheet is perfectly visible in one block. Visibility is not the problem. If the sheet is bad, (S') fails, since the exterior forces it at any depth. If it is good, (M') must fail (V, by Proposition 4); the likely way is that walls with two competing sheets are tipped by a small change and of order L^2 blocks flip (C).

## 4. The known mechanisms
Verdicts are C except where F40, F45 or Propositions 3 and 4 are named.
| mechanism | visible in a bounded pattern? | rare from every exterior? | verdict |
|---|---|---|---|
| frozen frustrated walls (F16; Lane E's boundary modes) | yes, action density in the wall | expected (C): the wall layer goes away inside | Theorem 2' handles it if the depth is bounded |
| strong flux | yes, action of order 1 | yes up to side beta^(1/4 + c) (F40, V); beyond, C | handled where F40 holds |
| weak flux, b F^2 per block a large constant | no: typical field plus a shift | no, on small blocks while L^4 <= c beta (Prop. 3) | kills it there; harmless only once the flux itself is screened |
| near-degenerate vacua: wall flux near half a quantum, wall Chern-Simons number 1/2 | no: spread over the whole wall, field of order L^(-2) | no, in boxes smaller than the confinement length | same: a small-box effect (C) |
| minus walls against a weak plus field (layering, Basuev; from memory) | yes | yes | handled: this is what good and bad were made for |
| slow states (F36's chain; pair chain of F45) | yes for each fixed example | no: slow on both sides forces slow between | (S') fails, as it must: no gap |
| slow state shared among more than R_0 blocks | no | - | (M') fails, no gap |
| forced sheets (Z2, Prop. 4) | yes | no | **Theorem 2' cannot be applied although correlations decay** |
**Rule (C, counting).** A wall pattern with a net free energy cost c_0 > 0 per block, uniform over exteriors, is marked by R_0 of order (log(L/delta)/c_0)^(1/3): over that size it is rarer than eps_0. That is well below L^(1/5). So the main dangerous labels are those with (nearly) zero cost per wall block (weak flux, holonomy, sparse patterns) and those forced through the bulk (sheets, slow states).

## 5. What is left for SU(2), without patterns
**The target can be stated with no good and bad at all: (UWM) at blocks with b(l) of order 1, with C and c uniform in the lattice spacing.** It is sufficient for the gap, not necessary (section 3). By Theorem 3 of Lane E's E32 and by F15 such statements can be checked at one size, but only with frozen holes, where the wall problem returns. Theorem 2' is a way to prove it.
Pure SU(2) has no forced sheet of the Z2 kind at the cutoff: SU(2) is simply connected and every wall has a cheap filling (F2). Whether something like it is forced at the confinement scale is the question. The candidates are labels without cost per wall block: weak flux and holonomy. F39 looked for the first and was undecided.
**Next question, in one line:** for blocks with b(l) of order 1, does the effect of every exterior on a central block fall like e^(-c d), uniformly in the lattice spacing?

*Status:* one referee pass: upheld after repair, all corrections applied (Proposition 3 now rests on F5(b); the first proof had a gap).

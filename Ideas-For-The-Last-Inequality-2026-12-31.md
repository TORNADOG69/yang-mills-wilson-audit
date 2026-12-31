# E46. One round of new ideas on the last inequality
(Dec 31) **Not a gap proof.** V proved, C source or expectation, N numerical.
Target (E44): **sum over i >= 1 of e^(-t E_i(2t)) <= .011 at one t, expected t = 2.1/(root of the string tension).** Rule: say what the idea gives in compact U(1) in its Coulomb phase and in SU(2) in d = 5, where the inequality is false; drop it at the first failure. Not repeated here: small-box expansion, orbit space curvature, separate bounds of energies, block criteria (F55, F58), R and flux cost (F56, F57, F60).

## Verdict
**Nothing survives.** Eight ideas, each with its failure. One gives a sharp limit: **a weaker threshold for z, of the kind that holds for all reflection positive models and gives a simple vacuum, cannot shrink the box below about 1.3 fm (V for the threshold log 2; N, model, for the size).**

## The numbers to beat
In the Coulomb phase of compact U(1), z tends to 1.94 from the photons plus flux sums that depend on the charge; the sum is never below **5.53** (N; reached at g^2 = 3.37 and at the dual value 11.71; at the self-dual charge g^2 = 2 pi it is 5.65). So U(1) misses z <= .022 by a factor of 250, at every charge.

## The ideas
1. **Weaken the test.** Perhaps z(n) <= c with a much larger c already gives a gap on all larger tori; then a smaller box would do. (Ours .022, others .058 and .069.)
 *U(1), d = 5:* no conflict in large boxes up to 5.53, resp. z large (C).
 ***Limit (V):* no theorem "z(n) <= c for one n implies a simple vacuum and a gap bounded below on all larger tori", valid for all local reflection positive models, holds with c > log 2 = .693.** The four-dimensional Ising model at low temperature and zero field has two vacua and z(n) -> log 2 as n -> infinity. Placed next to SU(2) at small beta it is an example with gauge fields too. A theorem that promises only a gap in each pure phase is limited by gapless models instead (critical Ising: z about 3.3 to 3.5 at n = 2 to 4, N; U(1): 5.53). Theorems special to SU(2), other shapes and tests on single flux sectors are not covered.
 *What it would buy (N, gas of glueballs and flux loops with string corrections):*
 | c | .022 | .058 | .13 | .693 |
 |---|---|---|---|---|
 | side of the box, fm | 1.88 | 1.71 | 1.58 | 1.27 |
 Controlled small-box results end at .3 to .55 in units 1/root(string tension), .13 to .25 fm (M128). **Failure:** even the best conceivable test leaves a box 5 times too large for them. Uncontrolled numerical small-volume results reach 1.3 to 1.7 in the same units (C), against the 2.8 needed. At c = log 2 the temperature 1/t is .71 root(string tension), about where SU(2) deconfines (C), so the gas model stops being reliable there: 1.27 fm is an indication, not a bound. (c = .13 is a threshold claimed by others for a related number in three dimensions, listed only for scale.)
2. **Start from a Higgs phase.** Add a Higgs doublet with strong coupling kappa: all fields massive, inequality true for a suitable t. Lower kappa to 0 at fixed box.
 *U(1) with a charge-one Higgs field:* the start holds as well, and lowering kappa leads into the Coulomb phase (C). **Failure:** the start knows nothing about the end; one needs that no level falls on the way, which is the inequality.
3. **Squeeze one side of the box** to s -> 0, where the theory becomes three-dimensional, with certified results nearby (E43), then widen.
 **Failure at the start:** flux around the short direction costs almost nothing, two nearly degenerate vacua (center symmetry), so z is at least about log 2 (C). With an added term that keeps the center symmetry the start is fine for SU(2). *U(1)* fails already there (the holonomy stays massless). But SU(2) with several massless adjoint fermions, periodic around the circle, is expected to have the same kind of gap on a short circle and none when the circle opens, if it has an infrared fixed point (hypothesis). So the start does not decide the end.
4. **Theta angle and anomaly.** At theta = pi the vacuum cannot be unique with a gap, which ties the flux sectors together.
 *U(1):* free photons meet the same kind of constraint (C). **Failure:** it says what a gapped phase must look like, not that there is one.
5. **a-theorem:** fewer massless fields at long distance than at short distance.
 **Failure:** SU(2) starts with three vector fields, so one or two photons, or a glueball without mass, are allowed (C). *U(1)* obeys it with equality.
6. **Supersymmetric index,** then make the gluino heavy. The index (2 for SU(2)) is the number of bosonic minus fermionic states of zero energy, known exactly.
 **Failure:** the target is false at the start, which has two vacua (C). And the index is a sum with signs and has the same value in every box, also in small ones where the sum in the target is large. So it cannot bound a sum without signs (V, given the index).
7. **All convexity relations from reflection positivity,** in the four side lengths and for all flux sectors, together with the duality between electric and magnetic flux.
 **Failure (V as logic, C for the limit):** take the subgroup {1, -1} of U(1) to define twisted boundary conditions and flux sectors as for SU(2). The U(1) values obey every one of the relations, with z >= 5.53. So the relations alone do not imply the target.
8. **Monotone z.** Show that z falls as the box grows, or as the coupling at the box scale grows.
 *U(1):* z is constant in the size, monotone in the weak sense, and stays above 5.53. **Failure:** monotone is not enough; one needs a definite decrease at every size up to 1.9 fm. With a rate that is the statement that the coupling runs up to order one, with no fixed point on the way. SU(2) with massless adjoint fermions shares the start and may stop (hypothesis). In *d = 5* z grows.

## What the list says
Ideas 2 to 8 use facts that hold, or have a counterpart, in a theory where the target fails. Idea 1 shows that changing the test cannot replace the missing step. Any survivor has to bound the change of the levels with the size of the box, by an amount, from about .2 fm to 1.9 fm with our threshold, 1.3 fm with the best one of this kind, for pure SU(2) in four dimensions. We know no tool that does it.
*Status:* one hostile referee pass within the group, all corrections applied.

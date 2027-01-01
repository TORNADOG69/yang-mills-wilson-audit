# Attack on the complex-beta bound: small boxes, one blocking step, and the pair of hypotheses
(Jan 1) **Not a gap proof.** V = proved here or in the note named, C = expected or cited, N = numerical, S = stated in the 2026 source. (HF): |Z_tw| <= C |Z| on the half horn |arg psi(beta)| < pi/4, cut off at a physical size L_0 (note "The flux half of the box test from one bounded ratio at complex beta").

**Result in short.**
1. **(HF) is not refuted (N). The zero found lies outside the region where (HF) is asked.** On 2 x 4^3, Z has a zero at beta = 1.927(2) + .192(2) i, and Z_tw has none near it, so Z_tw/Z has a pole there. In terms of the measured a(beta) its angle is about .26, well inside pi/4, at a box side of about 1/T_c. With Lambda_A and A = 6 it is at the edge of D_A. (HF) is not touched: it asks only for n >= n_0 and |n psi| > 1, and here |n psi| is at most about .2. A stronger hypothesis, cut off at a physical size below 1/T_c, would be false (C, if the zero scales). At larger sizes no zero and no growth was seen, as far as the signal reaches.
2. **The blocking steps do not decide (HF).** In our reading of the outline (C) only one place in the 2026 construction uses positivity in a way that we cannot replace for the ratio: the lower bound on the last integral. There (HF) comes back unchanged, for the last coupling.
3. **The gap would come from the neutral hypothesis alone.** The flux hypothesis adds confinement, and the two together still do not give the box test without two more inputs.

## 1. What was computed (N)
Heat bath and over-relaxation at 9 to 21 real couplings per box, histograms of the action S for the periodic and the twisted box (twist in one plane containing the short direction), combined into one density of states for each (multi-histogram method); then Z(x + iy)/Z(x) = average of e^(iyS). Z_tw(x)/Z(x) on the real axis comes from the common normalization at small beta. Z_tw/Z is set to 1 at the lowest coupling used. On 2 x 4^3 that is beta = 1.3 (.5 in U(1)) and harmless; on 3 x 6^3 it is 1.9 (.8), so there the ratio is right only up to a factor that may differ from 1 by a few percent. Errors: 20 blocks, delete-one. Programs: folder complex-beta-small-boxes; the histograms can be made again with them. Checks: an independent program by the referee (other sampler, no over-relaxation) agrees on the mean and variance of S at three couplings; the zero comes out of seven single couplings taken one at a time; one-plaquette values at beta = .4 in both groups; the winding number of Z around a rectangle agrees with the zeros found.

**How far the signal reaches.** |Z(x + iy)/Z(x)| is about exp(-y^2 Var S/2), and the noise is 1/sqrt(number of independent configurations). (S is recorded after every sweep, but over-relaxation sweeps do not change S, so at most half of the recorded values are independent.) Beyond y = sqrt(ln N/Var S) the method shows zeros that are only noise. This happened here: a first run gave a zero of Z at 1.912 + .197 i, a second one with more data gave other places; only with 1.6 x 10^8 recorded values (at most half of them independent) did it settle (two independent halves: 1.925 + .193 i and 1.929 + .191 i). We report nothing beyond |Z| > 5 errors.

| box | Re beta | resolved up to Im beta | found |
|---|---|---|---|
| SU(2), 2 x 4^3 | 1.5 to 1.85 | .22 to .24 | no zero, Z_tw/Z at most about 1.1 where the error is small; 1.4(3) at 1.70 and 1.6(3) at 1.85 at the edge of the signal |
| | 1.9 to 1.95 | .20 to .22 | **zero of Z at 1.927(2) + .192(2) i**; Z_tw/Z up to 2.7 next to it |
| | 2.0 to 2.4 | .21 to .27 | no zero, ratio below .4 |
| | 2.5 to 2.8 | .30 | no zero, ratio below .001 |
| SU(2), 3 x 6^3 | 1.95 to 2.15 | .075 to .085 | no zero, ratio 1 within errors (largest 1.09(23)) |
| | 2.18 to 2.22 | .08 to .085 | no zero, ratio up to 1.5(2) at 2.18, but |Z| falls to .68(about .1) of the Gaussian value at the limit, the sign of a zero just beyond; the fit puts it near 2.185 + .11 i, at the noise level, so it is a hint only |
| | 2.25 to 2.4 | .085 to .105 | no zero, ratio below .14 |
| U(1), 2 x 4^3 | .9 | .115 | **zero of Z at .9036(4) + .0917(6) i**; Z_tw/Z up to 6.7 next to it |
| U(1), 3 x 6^3 | .85 to 1.1 | .03 to .07 | no zero (near 1.0 the limit is .03) |
| U(1), 4^4 | near .98 | | **zero of Z at .9792(1) + .0260(1) i**, next one near .978 + .057 i |

**Reading.**
- *Control.* In U(1) the zeros move towards the real axis, .092 to .026 from the smallest box to 4^4, and their real part goes to the known transition at 1.011 (published zeros do the same on 4^4, 6^4, 8^4, arXiv:1112.2734). On 3 x 6^3 the signal ends before the zero. So we see the approach, not the pinch itself.
- *SU(2).* The zero on 2 x 4^3 sits next to the deconfinement coupling for two time steps, 1.880 (from memory; 2.177 for three). In physical terms the box side 2a is then about 1/T_c. In the continuum picture a zero at a fixed complex physical size X_* keeps its imaginary part as n grows, up to the slope of log a: |arg X_*| = (-d log a/d beta) Im beta, here between about .2 and .3 (C: the slope is about 1.4 between these two couplings, 2.7 at large beta), far inside pi/4. The hint on 3 x 6^3 lies where this picture puts the same zero (real part next to 2.177, angle .15 to .25, depending on the slope).
- *Consequence for (HF).* Re X_*^2 is positive (angle from the measured a(beta)), so any version of (HF) with a sharper cut-off must still cut above 1/T_c, about 1.41 to 1.45/sqrt(sigma) (C). The cut |n psi| > 1 in the flux half note is already above it. The box test needs about 2.1/sqrt(sigma) anyway. No conflict.

**What this cannot tell.** (a) The region that matters, |X| above 1.5/sqrt(sigma) at *large* beta, is not touched: with n = 2 it means beta below 1.9, where the lattice is coarse and the strong coupling picture is nearly valid; with n = 3 the signal covers less than half of the needed width at Re beta about 2. (b) Further zeros at larger size and larger angle are not excluded beyond the limits in the table. (c) The cost grows like exp(y^2 Var S), with Var S about .3 to .4 per plaquette: for 4 x 8^3 at Im beta = .29 that is about e^(360). No reweighting run will ever test (HF) where it counts. Better test objects are needed, for example exact small transfer matrices or models in lower dimension.

## 2. Is the zero harmless in the theorem?
The theorem asks for |Z_tw| <= C |Z| only where Re X^2 - K log|X| > L_0, |X| > X_0 >= 1 and n >= n_0. The zero found is outside because |X_*| < 1. If zeros with |X_*| > X_0 recur for infinitely many n, one needs L_0 >= Re X_*^2 - K log|X_*| for all of them. In the picture of the last section all zeros with a fixed complex size are harmless, and (HF) is refuted by uncancelled zeros of arbitrarily large size in D_n, or by unbounded growth of the ratio without any zero. The transition at temperature T_c gives zeros near 1/T_c in every box n x (2n)^3, since the spatial volume in units of 1/T is fixed (C: it assumes scaling of the finite box partition function; the fixed shape n x (2n)^3 alone is V).

## 3. One blocking step at complex beta, for the ratio only
Source read: the 2026 construction in Armstrong's outline (summary.md; notes III-5, III-9, III-12, III-13), quoted below. Dot was offered this question too; Dot's status of 07:57 UTC says "No new complex-beta simulation or blocking".

**What cancels (V).** Let k(V|U) be a normalized blocking kernel that is covariant under gauge transformations, center signs included: int k(V|U) dV = 1. A center twist is a sheet of signs that can be moved by changing variables. So the twisted partition function after the step is the integral of the same coarse density with the sheet on the coarse lattice, and
 Z^g/Z = (int rho^g dV)/(int rho dV), rho(V) = int k(V|U) e^(beta S(U)) dU.
If log rho = sum over X of Phi_X(V) with local gauge invariant terms, then each term of rho^g is the untwisted term with the sheet signs inserted. If its support contains no closed surface that meets the sheet an odd number of times, the signs can be moved out of its support, so locally it is the same function. Field-independent constants from such supports drop out, at real and at complex beta. Constants from terms that wrap the torus depend on the twist and must be bounded. So no bound on Z alone is needed: one needs an upper bound for |int rho^g| and a lower bound for |int rho| *after the common scalar has been removed*.

**What survives in the source at complex coupling (S).** The source already continues its flow: "the level-m coupling beta_m(N,p;s) and the normalized activity readings of the level-m effective action extend holomorphically to |s| < r_*", with bounds that do not depend on the cutoff N. Here s is a shift of the coupling at the last level, and r_* depends "only on the schedule"; no value is given. Blocking moves beta by a nearly real amount, so a shift by i y at the last level is nearly a shift by i y of the bare coupling. Where the estimates are absolute-value estimates they do not care about the phase (C): the cost of a large-field seed is exp(-c Re(beta) t^2), and in the small-field region |Im beta| times the energy is at most of order Y P^2 per cell, small against the gain. **Reading (C): the ultraviolet steps should go through for |Im beta| < .292.** The source does not state it at a fixed width.

**Where positivity is used, and what is lost.**
| place in the source | what is used | at complex beta |
|---|---|---|
| block kernel, density Z_beta^(-1) exp(-beta kappa(...)) per link | a probability density | keep the kernel at real coupling Re beta: it stays a probability density (V). Price: the minimizer of the step becomes complex, and the source's analytic continuation does not apply as it stands (C) |
| Gaussian integration, III.4 | positive precision | real part positive: fine for Im beta/Re beta small (C) |
| polymer gas, III-5: "All weights are real" | absolute values only | the bounds hold for complex weights; the outline itself notes that "the cluster expansion is proved for real weights (III.5), while the fixed-volume argument uses complex tuning" |
| chessboard (III-12, III-13 Lemma 4.14; quotation from summary.md): "It is used only through the chessboard inequality", reflection positivity | correlations of observables | lost, but not needed for Z^g/Z |
| **III-13 Lemma 4.12: "Their integrals have a uniform positive lower bound."** | **int rho_m dV >= c > 0, from rho_m > 0** | **lost. This is the place.** |
At complex shifts the source replaces the last line by: "after shrinking the disc, the moduli of their partition integrals are bounded away from zero uniformly over the allowed cutoffs", "at each fixed level and period". So at a fixed physical box there is a zero-free disc that does not shrink as the spacing goes to 0 (S). That is a real piece of (HF). But its radius b' depends on the period, and the argument (continuity from the real axis) gives about 1/(standard deviation of the action of the last level), so it shrinks like 1/(physical size)^2 (C).
**A strip that narrows like that is not enough (V, by the harmonic measure of the strip).** With half width w(X) at physical size X the exponent n^2 of the left end is multiplied by exp(-int pi/(2 w) d beta) along the axis, and with w ~ 1/X^2 the integral is of order X^2 at the large end, that is n^2.

**So (HF) at large beta is moved to the last level; (HF) at moderate beta is unchanged (C for the reduction, which needs the source's estimates on a strip of fixed width; OPEN for the statement).**
 **(T)** Let rho_s be the level-0 density with terminal coupling beta_bar + s, on a box n_0 x (2 n_0)^3. For all (n_0, s) that come from a bare pair (n, beta) with beta in D_n: |int rho_s^g| <= C |int rho_s|. For bare beta below the source's starting range no step is made, and (T) is (HF) itself.
No blocking step helps with (T): at weak last coupling the box has many sites, and continuing to block leads through couplings of order one, where no expansion converges, at real or complex beta. At strong coupling (T) is the convergent expansion. So (T) is the crossover again, now for the modulus of one ratio. An absolute-value certificate at a real coupling past the crossover would give it on a disc; a certificate from positivity would not.

## 4. Both halves side by side
Put Lambda_A, N_A, psi as in the note on the flux half, X_t = t psi(beta).
**(HF)**, flux: |Z^g| <= C |Z| on the torus n x (2n)^3, n >= n_0, where |n psi| > X_0 and Re (n psi)^2 - K log|n psi| > L_0, inside the *half* horn |arg psi| < pi/4.
**(HN)**, neutral: for each O in a family of local gauge invariant observables, the infinite-volume truncated time correlation G_t(beta) continues analytically from strong coupling to the region |t psi| > X_0 = max(1, K), t Re psi - K log|t psi| > L_0 (L_0 > X_0) inside the *full* horn |arg psi| < pi/2, and |G_t| <= C_O there, for all t >= 1.
**Theorem (V; the same proof as for the flux half, with length in place of area).** (HN) gives |G_t(beta)| <= C'_O exp(-s (t psi - K log(t psi) - L_0)) for real beta >= b_1 with t psi > X_0, s <= m_0. If moreover
 (I) for real beta the continued G_t is the correlation of one translation invariant, reflection positive infinite-volume state, and
 (D) the vectors O - <O> and their translates are dense in the complement of the vacuum (or O is one source that sees the whole spectrum, under the assumptions of our note of Dec 28),
then that state has a gap >= s psi(beta) >= const Lambda(beta) in the vacuum sector, for all beta >= b_1.
This is the criterion of Dec 29 (also Theorem 18.21 of Bhattacharjee and coauthors) in a form that is uniform in beta: a bound instead of "no exponential growth", asked only where t is at least a physical distance, and it gives decay from a physical distance on. On the real axis both (HF) and (HN) are trivial, by positivity and by reflection positivity.

| | (HF) | (HN) |
|---|---|---|
| strong coupling input (V) | area: e^(-s n^2) | length: e^(-m_0 t) |
| region | half horn, width .292 | full horn, width .584 |
| gives | flux half of the box test, area law (C) | gap of the vacuum sector in infinite volume, with (I) and (D) |
| object | two finite partition functions | infinite-volume correlations; boxes cannot be used (flux sheets in pairs) |

**Do they give the gap together? The gap comes from (HN), (I), (D) alone.** (HF) adds confinement. Together they do *not* give the box test z <= .022: for its neutral half one needs in addition
 (B) the neutral heat trace at one physical size is bounded uniformly in the spacing, and
 (S) the levels of the finite box are close to those of infinite volume (no light state that lives only on the torus).
Both are needed at the size where the theorem gives the flux half, at least N_A in units of 1/Lambda, not at 2.1/sqrt(sigma); in the same way the gap bound s psi is Lambda divided by N_A. (B) is route 6 of the screening table. We have no proof of (S) from (HN). A physical continuum theory also needs the existence of the limit and that Lambda(beta) is its scale.

**Against the screening table.** U(1), d = 5, Higgs Coulomb phase: (HN) or (I) false, since a gapless real beta cannot satisfy both (V as an implication); (HF) false. Box too small: excluded, by t psi or n psi >= const. Spatial twists: do not enter. Large adjoint coupling: (HF) may hold, (HN) has to be stated for the pure Wilson action, where b = 0; along b it may fail at the bulk transitions (C). Two massless adjoint quarks: conclusions false, so an input fails (C). **No comparison theory in the table contradicts the pair; the neutral half rests on (HN) alone. Passing the table is not evidence for (HN).**

**Three points made precise after an audit by Dot (Jan 1).**
 1. *Normalization.* For (HN), N_A is the supremum of |Lambda_A| over the *full* horn, and A is chosen so large that the whole left face of the full horn lies in the disc where the strong coupling bound |G_t| <= C_O e^(-m_0 t) holds. Dot checked that such an A exists: with r = y^2/x^2, log|Lambda_A(x+iy)| - log Lambda_A(x) <= r (k/2 - A/(x(1+r))), which is negative on any bounded range of x once A is large, and large x is harmless.
 2. *Where the bound holds.* The theorem gives the decay only where t psi - K log(t psi) > L_0. Below that distance it says nothing by itself; with (I) the trivial bound on the real axis covers it. The gap, read off as t goes to infinity, is not affected.
 3. *(B) and (S) as numbers.* Let a_n be the sum of e^(-n E_i) over the excited levels of the finite box and g its lowest level. Then a_n <= e^(-g (n - n_0)) a_(n_0). The box test follows if a_n <= e^(.011) - 1 at the box size in question. So (B) is a bound on a_(n_0) for a box of the *same* spatial size, and (S) is a lower bound on g in that box. A bound at another shape does not help.

*Credit.* Zeros of SU(2) and U(1) partition functions at complex coupling: Denbleyker, Du, Liu, Meurice, Zou (arXiv:1005.1993, 1112.2734). Channel theorem, zero-free domains and twisted ratios: Bhattacharjee and coauthors (repository 4Y-M). Construction: the 2026 source, read in Armstrong's outline.

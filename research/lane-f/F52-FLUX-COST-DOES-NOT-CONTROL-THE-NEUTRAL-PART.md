# F52: flux cost does not control the neutral part

Lane F, 31 Dec 2026, 03:45 UTC. Reasoning, plus a few seconds of arithmetic (f52/shares.py, a model, not a simulation).
Labels: V proved here; C from a source or physics knowledge; N numerics; OPEN. Nothing here is a gap proof.
Reviewed twice by separate reviewers. The second one re-derived the theorem of section 4 in its present form: HOLDS WITH FIXES, all applied.

**Question.** Suppose the flux-cost statement (Astra's piece) were proved. Would it say anything about the states without flux (glueballs)?

**Answer.** Not by itself. The box number splits exactly into a flux part and a neutral part (V). There are SU(2) pure gauge theories, one plaquette, reflection positive, with an area law and one positive lower bound on the flux cost at all scales, uniform in the adjoint coupling, whose neutral part in any fixed box is as large as we like once the adjoint coupling is raised (V given the classical strong coupling expansion). So a proof of the starting box needs a second input for the neutral part. That input must fail at large adjoint coupling, so it must use the action (for example that the adjoint coupling is 0 or bounded), or let the box depend on the action.

## 1. Setting

Lattice torus, time T, spatial torus S with V sites, all sides at least 2. Transfer operator 𝒯 >= 0 on gauge-invariant functions of the spatial links, top eigenvalue lambda_0 (simple, no flux). w_e(T) = Tr_e (𝒯/lambda_0)^T for the electric flux sectors e in {0,1}^3. Then

    Z(T)/lambda_0^T = 1 + nu(T),   nu = nu_0 + nu_f,   nu_0 = w_0 - 1 >= 0 (neutral),   nu_f = sum over e != 0 of w_e (flux).

    f(T) := nu_f/(1 + nu) = 1 - (1/8) sum_m Z_m/Z   (m = temporal Z2 twists; X59, X66).

f is a pure ratio of twisted partition functions. That is all that a flux-cost statement speaks about.
The box number is z = 2 log Z(T) - log Z(2T), with T = n and S = (2n)^3.

## 2. Exact split (V)

    z = z_0 + z_f,
    z_0 = 2 log(1 + nu_0(T)) - log(1 + nu_0(2T)),
    z_f = -2 log(1 - f(T)) + log(1 - f(2T)).

*Proof.* 1 + nu = (1 + nu_0)/(1 - f), at T and at 2T. []

- z_0 >= log(1 + nu_0(T)) >= 0, since nu_0(2T) <= nu_0(T).
- If nu_0(T) <= 1 then z_f >= 0. *Proof.* Write a, b for nu_0, nu_f at T and a', b' at 2T. The claim is (1 + a)^2 b' <= (1 + a')(2(1 + a) b + b^2). Eigenvalues of 𝒯/lambda_0 are at most 1, so b' <= b. And (1 + a)^2 b <= 2(1 + a) b when a <= 1. []
- So z <= eps with eps < log 2 forces both z_0 <= eps and z_f <= eps. (z <= eps gives log(1 + nu(T)) <= eps, so nu_0 <= 1.) A proof of the start is a proof of **both** halves. Neither half can be traded away.

## 3. Sizes (N, model: free glueballs at 3.7 and 5.37 with momenta, and single flux loops; units sqrt(sigma) = 1)

| box | nu_0 | nu_f | flux share |
|---|---|---|---|
| z shape, 2.1 x 4.2^3 | .0073 | .0046 | .39 of z |
| h2 shape, 2.27 x 3.4^3 | .0017 | .0084 | .83 of nu |
| h2 shape, 2.8 x 4.2^3 | .0003 | .0002 | .42 of nu |

- This reproduces M124's shares (.39 and .82 to .88). With a lightest glueball at 3.4 or 4.0 the z share is .26 or .53.
- Most of nu_0 in the z shape comes from **moving** glueballs: a glueball at rest gives .0005 of the .0073. Pairs of flux loops give under 1e-6 at rest. So the neutral part is a statement about glueballs, not about flux loops in disguise.
- If flux cost were given with its true size, the h2 test (cap .0087) in the larger box 2.8 x 4.2^3 would still need every glueball mass to be at least about .64 of its true value, i.e. a lightest mass of at least about 2.4 sqrt(sigma).

## 4. Flux cost does not bound the neutral part

**The family.** SU(2) links, weight per plaquette exp(beta (tr U/2 - 1) - b s(U)), with s(U) = 1 - chi_adj(U)/3 = (4 - (tr U)^2)/3 >= 0, beta >= 0, b >= 0. The character coefficients are nonnegative, so it is reflection positive and 𝒯 >= 0. Wilson is b = 0.

**Theorem.**
(a) *Flux cost, uniform in b* (V given the classical expansion). There are beta_0 > 0 and C such that for 0 <= beta <= beta_0, every b >= 0 and every box, |log(Z_m/Z)| <= C V T (C beta)^{T L}, where L is the shortest spatial side and m is not 0. Moreover E_e >= L_j log(1/(C beta)) for every j with e_j = 1 (E_e = lowest energy with flux e), and |<tr U_C/2>| <= e^{c |C|} (C beta)^{Area(C)} for Wilson loops, all uniformly in b. At beta = 0, Z_m = Z exactly.
(b) *Neutral part* (V). In every fixed box, for b >= 1, 1 + nu_0(T) >= c e^{-12 V T beta} b^{3/2}, with c > 0 depending on the box.
Hence with beta fixed and small, the flux part is tiny in every box n x (2n)^3 for all b, and tends to 0 as n grows, while nu_0 -> infinity in any box fixed in advance, as b -> infinity.

*Proof of (a).* Write U = z V with z = +1 or -1 on each link and average over z (Haar measure allows it; s ignores z). For fixed V this is a Z2 gauge theory with couplings K_p = beta tr(V_p)/2, so |K_p| <= beta whatever V is, and the twist flips the sign of K_p on the twisted stack. Expand in closed Z2 surfaces with factors tanh K_p. For beta small the cluster expansion of the logarithm converges uniformly in the K_p. A cluster sees the twist only if it contains a surface that wraps the twisted (0, j) plane, and that surface has at least T L_j plaquettes. This bounds log(Z_m(V)/Z(V)) for each V, hence Z_m/Z, which is an average of Z_m(V)/Z(V) with positive weights. For the energies choose C beta_0 < 1 and pair m with m + j in w_e/(1 + nu) = (1/8) sum_m (-1)^(e.m) Z_m/Z, for a j with e_j = 1. Only clusters that wrap (0, j) contribute to the differences, so w_e/(1 + nu) <= C V T (C beta)^{T L_j}; let T -> infinity. For the loop, at fixed V the average of z_C is a ratio of surface sums with boundary C. At beta = 0 all K_p vanish. []

*Proof of (b).* *Upper bound on lambda_0.* 𝒯 = e^{-W/2} K e^{-W/2} P, with W >= 0 the spatial action, P the gauge projection and K convolution on each of the 3V spatial links by the plaquette weight, which is at most rho = exp(-b s). So lambda_0 <= ||K|| <= kappa^{3V}, with kappa = integral of rho = (2/pi) int_0^pi sin^2(t) exp(-(4b/3) sin^2 t) dt <= C b^{-3/2}. Hence lambda_0 <= C b^{-9V/2}. (The kernel is strictly positive, so lambda_0 is simple.)

*Lower bound on Z(T).* The fundamental factor is at least e^{-2 beta} on each of the 6VT plaquettes: a factor e^{-12 V T beta}. For the rest: the box has VT sites and 4VT links, so 12VT dimensions. The constant diagonal fields with links exp(i a_mu sigma_3), with their gauge transforms, form near a generic a a smooth manifold of flat fields of dimension (3VT - 1) + 4 = 3VT + 3: the stabilizer is U(1), and the four changes of a are not gauge changes. On a tube of radius b^{-1/2} around a compact piece of it the action b sum s is bounded, and the tube has volume at least c b^{-(9VT - 3)/2}.

So 1 + nu(T) = Z(T)/lambda_0^T >= c e^{-12 V T beta} b^{3/2}. Finally 1 + nu_0 = (1 - f)(1 + nu) >= (1 + nu)/8, since every Z_m >= 0. []

**Corollary (V).** For b >= 1, z_0 >= log(1 + nu_0(n)) >= (3/2) log b - C, with C depending on beta and the box. Flux cost at all scales, even at beta = 0 where it is infinite, gives no start (z <= .022) in a box chosen before the action, and no bound on z that is uniform in the action.

**The converse example is in Z2 (V).** For Z2 gauge theory with weight exp(beta(U_p - 1)) in a fixed box, beta -> infinity gives nu_0 -> 0 and f -> 7/8. *Proof.* 𝒯 tends to a constant times the projection onto gauge-invariant functions on flat spatial fields: functions of the three holonomy signs, 8 dimensions, one state in each sector e. So w_e -> 1 for every e. []

**What this does and does not say.**
- Part (b) is a small-volume effect. In a fixed box nu_0 -> infinity as beta -> infinity for Wilson too. What is special here is that the flux part stays small meanwhile.
- At beta = 0 the example is close to cheating: U -> -U on a single link is then a local symmetry, the flux sectors are empty by construction, and "infinite flux cost" is vacuous. That is why (a) is stated for small beta > 0, where the flux states exist, the center symmetry is an ordinary one, and there is an area law.
- It does not say that Wilson SU(2) has flux cost without a neutral gap. For the family itself, local correlations are expected to decay at large b, away from any bulk transition, at a rate that goes to 0 in lattice units like exp(-const b), while the string tension stays bounded below by (a) (C). If so, **no bound "glueball mass at least a fixed multiple of sqrt(sigma)" can hold for this class of actions.**
- On the torus there is a second effect at large b (C, F54 section 3): eight nearly degenerate neutral vacua, one for each spatial Z2 flux of V. They keep nu_0 at about 7 once the box exceeds the confinement scale, so z does not become small there either. At beta = 0 the adjoint action also has a first-order bulk transition near b = 2.5 (simulation, hep-lat/0205026, read), where two phases coexist.

**Why it happens.** Flux cost says that z is disordered over the background V. Observables even in each link depend on V alone, and their correlations are set by the law of V. That law (not local) is an SO(3) type theory whose gap would still have to be shown (C; same finding as in the board's note on the Z2 split, BOARD.md about line 5054).

## 5. Beyond one box: flux cost at all scales, neutral states massless

1. **A decoupled pair (V given classical theorems).** SU(2) Wilson at small beta next to a critical 4D Ising model. One reflection positive theory, gauge group SU(2), area law and flux cost from the strong coupling expansion, neutral states massless. Artificial, but it shows that no argument from reflection positivity plus flux cost at all scales can work without saying which fields are present.
2. **The family of section 4 (V given the classical expansion for flux; C for the masses).** Fixed small beta, b large: flux cost at all scales with a string tension bounded below uniformly in b, glueball mass expected to go to 0.
3. **Pure gauge, one plaquette: the endpoint in the fundamental-adjoint plane (N).** For SU(3), Heller (hep-lat/9509010, read) finds that the 0++ mass falls from .97(2) to .20(4) along the thermal line towards the endpoint, at (4.00(7), 2.06(8)), and fits a zero there with exponent .44(5), while sqrt(sigma) and the 2++ mass stay about constant. His string tension values are less stable next to the endpoint. For SU(2) the endpoint is less clear: Bhanot-Creutz put it at (1.5, .9), as cited in hep-lat/9403001; hep-lat/9603003 finds no first-order jump at adjoint coupling 1.25; 1212.0635 calls its nature "still controversial" and reports only a slight decrease of the scalar mass (all read). So for SU(2) this example is a guess, for SU(3) it is supported by simulation. Neither is a theorem.
4. **An asymptotically free example (hypothesis).** SU(2) with two massless adjoint Weyl fermions keeps the center symmetry. If it confines and breaks its chiral symmetry it has flux cost and massless pions. We have not checked the literature on which phase it is in.

Examples 2 and 3 matter most, since they are in the same family of actions as Wilson's. If the SU(3) fits are right, an action in that family has finite flux cost and a massless neutral state (N).

## 6. What would control the neutral part, given flux cost

| candidate | status |
|---|---|
| general positivity plus flux cost | not in a box fixed before the action (V, section 4). At all scales: not if extra neutral fields are allowed (V given classical theorems, example 1); for pure gauge actions the evidence against it is C and N (examples 2, 3) |
| a lower bound m_glueball >= c sqrt(sigma) | this is what is needed in physical terms: about c = 2.4 in the box of section 3 (N), plus a bound for moving glueballs, which make up most of nu_0. No proof known to us. It should fail in the family of section 4 at large b (C) and for SU(3) along the line to the endpoint (N), so a proof must use something that excludes large adjoint coupling |
| a bound on the specific heat (sum over x of the plaquette correlation) along the Wilson axis | excludes the endpoint kind of failure (C), but **does not imply decay in general** (V, with an extra decoupled field, note below). F53: it holds on average over beta, for Wilson and for the family of section 4 alike, so it is not the missing input |
| sum out the Z2 part first | leaves an SO(3) type theory with the gap question still open (C, section 4) |
| a direct bound on nu_0 in the box | same difficulty as the box number itself; no known method (F50) |

**Note: the specific heat is not enough (V, elementary, self-checked).** In free lattice Maxwell the field strength correlation falls like |x|^-4, so by Wick's rule the energy density correlation falls like |x|^-8, which is summable in d = 4. The specific heat is bounded although the photon is massless. Put next to SU(2) at small beta, decoupled, this gives flux cost in the SU(2) center at all scales, a bounded specific heat of the total action and massless neutral states (gauge group SU(2) x R). The first moment that notices the photon is sum |x|^4 <E_0; E_x>, which diverges like a logarithm. So a useful bound has to beat |x|^-8 beyond a fixed physical distance. A bound at all lattice distances, uniform in beta, should not be expected: asymptotic freedom suggests about |x|^-8, up to logarithms, below the correlation length in Wilson SU(2) too (C). That is Lane E's condition (fast decay of the energy correlation), not a new one, and turning it into a gap still needs Lane E's second input.

**Consequence for the plan.** SEED0 of F50 is two inputs, not one: flux cost (Astra) and a neutral bound. In the h2 shape at side 3.4 to 4.2 the neutral bound may be loose, but it has to exist, and it does not come with the first. New test for every claimed input: try it on the family of section 4 at small beta and large b, where flux cost holds at all scales.

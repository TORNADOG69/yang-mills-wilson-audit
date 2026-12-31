# F52: flux cost does not control the neutral part

Lane F, 31 Dec 2026, 04:05 UTC. Reasoning, plus a few seconds of arithmetic (f52/shares.py, a model, not a simulation).
Labels: V proved here; C from a source or physics knowledge; N numerics; OPEN. Nothing here is a gap proof.

**Question.** Suppose the flux-cost statement (Astra's piece) were proved. Would it say anything about the states without flux (glueballs)?

**Answer.** Not by itself. The box number splits exactly into a flux part and a neutral part (V). In the class "SU(2) link variables, one-plaquette action, reflection positive", the flux part can be exactly 0 at every coupling and in every box while the neutral part is as large as we like (V). So a proof of the starting box needs a second input for the neutral part, and that input must use something special to the Wilson action.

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

## 4. The two halves are independent (V)

**Theorem.** Fix any box T x S and any eps > 0.
(a) There is a reflection positive one-plaquette action for SU(2) links with f(T) = 0 exactly and nu_0(T) >= 1/eps. There is also one with a nonzero fundamental coupling, with f(T) <= eps and nu_0(T) >= 1/eps.
(b) There is a coupling at which Z2 gauge theory has nu_0(T) <= eps and f(T) >= 7/8 - eps.

*Proof of (a).* Take the pure adjoint action, weight rho(U) = exp(-b s(U)) per plaquette, s(U) = 1 - chi_adj(U)/3 = (4 - (tr U)^2)/3 >= 0. Its character coefficients are nonnegative, so it is reflection positive and 𝒯 >= 0.

*Flux part.* rho(-U) = rho(U). A Z2 twist only changes signs of plaquettes, so Z_m = Z for every m, and f = 0 at every b and in every box. (In the Hilbert space: the kinetic step maps every function to one that is even in each link, so no state with flux survives.)

*Upper bound on lambda_0.* 𝒯 = e^{-W/2} K e^{-W/2} P, with W >= 0 the spatial action, P the gauge projection and K convolution by rho on each of the 3V spatial links. So lambda_0 <= ||K|| <= kappa^{3V}, with kappa = integral of rho = (2/pi) int_0^pi sin^2(t) exp(-(4b/3) sin^2 t) dt <= C b^{-3/2}. Hence lambda_0 <= C b^{-9V/2}.

*Lower bound on Z(T).* The box has VT sites and 4VT links, so 12VT dimensions. The constant diagonal fields with links exp(i a_mu sigma_3), together with their gauge transforms, form near a generic a a smooth manifold of flat fields of dimension (3VT - 1) + 4 = 3VT + 3: the stabilizer is U(1), and the four changes of a are not gauge changes. On a tube of radius b^{-1/2} around a compact piece of it, the action b sum s is bounded, and the tube has volume at least c b^{-(12VT - 3VT - 3)/2} = c b^{-(9VT - 3)/2}.

So 1 + nu(T) = Z(T)/lambda_0^T >= c b^{3/2}, with c > 0 depending on the box. Since f = 0, nu = nu_0, and nu_0 -> infinity as b -> infinity.

For the second statement add a fundamental term beta (tr U)/2 with beta > 0. On a finite lattice Z_m, Z and lambda_0 are continuous in beta (lambda_0 is a simple isolated eigenvalue). Fix b with nu_0 >= 2/eps at beta = 0 and take beta small. []

*Proof of (b).* Z2 theory, weight exp(beta(U_p - 1)). As beta -> infinity in a fixed box, 𝒯 tends to the projection onto gauge-invariant functions supported on flat spatial fields. Those are functions of the three signs of the holonomies: 8 dimensions, one state in each sector e. So w_e -> 1 for every e, i.e. nu_0 -> 0 and f -> 7/8. []

**Corollary (V).** In the pure adjoint theory z = z_0 >= (3/2) log b - C in each box of the z shape. So flux cost, even infinite flux cost at all scales, does not give a start (z <= .022) in any box chosen before the coupling. It cannot even bound z.

**What this does not say.** It does not say that Wilson SU(2) has flux cost without a neutral gap. The adjoint theory is itself expected to have a gap at every coupling, at a distance that grows like exp(const b) (C). What fails is the inference. In that theory the flux cost carries no information on the scale at which neutral states become massive.

**Why it happens.** Write U = z V with z = +1 or -1. In the Wilson theory Z_m/Z = average over V of the twist ratio of a Z2 gauge theory with couplings beta tr(V_p)/2 (V, by summing over z first; the average is with the marginal law of V). Flux cost says that the V field disorders z. Neutral correlations live in the law of V itself, and after z is integrated out that law is an SO(3) type theory whose gap still has to be shown (same finding as in the board's note on the Z2 split, BOARD.md about line 5054).

## 5. Beyond one box: flux cost at all scales, neutral states massless

1. **A decoupled pair (V given classical theorems).** SU(2) Wilson at small beta next to a critical 4D Ising model. One reflection positive theory, gauge group SU(2), area law and flux cost from the strong coupling expansion, neutral states massless. Artificial, but it shows that no argument from reflection positivity plus flux cost at all scales can work without saying which fields are present.
2. **Pure gauge, one plaquette: the endpoint in the fundamental-adjoint plane (N).** For SU(3), Heller (hep-lat/9509010, read) finds that the 0++ mass falls from .97(2) to .20(4) along the thermal line towards the endpoint, at (4.00(7), 2.06(8)), and fits a zero there with exponent .44(5), while sqrt(sigma) and the 2++ mass stay about constant. His string tension values are less stable next to the endpoint. For SU(2) the endpoint is less clear: Bhanot-Creutz put it at (1.5, .9), as cited in hep-lat/9403001; hep-lat/9603003 finds no first-order jump at adjoint coupling 1.25; 1212.0635 calls its nature "still controversial" and reports only a slight decrease of the scalar mass (all read). So for SU(2) this example is a guess, for SU(3) it is supported by simulation. Neither is a theorem.
3. **An asymptotically free example (hypothesis).** SU(2) with two massless adjoint flavours keeps the center symmetry. If it confines and breaks its chiral symmetry it has flux cost and massless pions. We have not checked the literature on which phase it is in.

Example 2 matters most: it sits in the same family of actions as Wilson's, has a finite flux cost, and has massless neutral states.

## 6. What would control the neutral part, given flux cost

| candidate | status |
|---|---|
| general positivity plus flux cost | impossible in one box (V, section 4); impossible at all scales (V given classical theorems, example 1) |
| a lower bound m_glueball >= c sqrt(sigma) | this is what is needed in physical terms: about c = 2.4 in the box of section 3 (N). No proof known to us. For SU(3) it fails along the line to the endpoint (N), so a proof must use where the Wilson axis lies |
| a bound on the specific heat (sum over x of the plaquette correlation) along the Wilson axis | excludes the endpoint kind of failure (C). It is one number, so weaker than a gap; going from it to decay needs a Simon-Lieb type inequality, not known for SU(2) gauge theory (C). OPEN |
| sum out the Z2 part first | leaves an SO(3) type theory with the whole gap question (section 4) |
| a direct bound on nu_0 in the box | same difficulty as the box number itself; no known method (F50) |

**Consequence for the plan.** SEED0 of F50 is two inputs, not one: flux cost (Astra) and a neutral bound. In the h2 shape at side 3.4 to 4.2 the neutral bound may be loose, but it has to exist, and it does not come with the first. New test for every claimed input: try it on the pure adjoint action, where the flux part is 0. An argument for the neutral part that never uses the fundamental coupling must also hold there.

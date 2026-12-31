# E29: is "the surroundings forget the inside" weaker than the gap? And its exact relation to the screening note's (S)+(M) (Dec 31)
Labels: V proved here or cited; C conditional or expectation; N numeric. **Not a gap proof.** Refereed once, fixes applied. The arguments are elementary; nothing is claimed as new.
**Setting.** Wilson measure (finite range, reflection positive), gauge-invariant functions, lengths in physical units. rho(A,B) = largest correlation |E[zg]| over centred unit z on links in A, g on links in B. B_a = box of side a; rho(a,d) = rho(B_a, outside of the concentric B_{a+2d}). Average over exteriors, supremum over codes.

**Verdict: it depends on which sizes it is asked for.**
| form | statement | strength |
|---|---|---|
| ONE size | rho(a,d) <= eps for one a, d | **does not imply a gap**: free Maxwell passes for every eps once d/a is large |
| UNIFORM MARGIN | rho(a,d) <= eps < 1 for one d and ALL a | **implies the gap** m >= ln(1/eps)/d: a gap statement, closed as a route |
| FIXED FRACTION | rho(L, L/2) <= eps < 1/16 for ALL L >= L_0 | implies DECAY (E20); fails in Maxwell; a gap only if TAME holds as well |
| BLOCK GAP | Var f <= K sum_B E Var_B f, physical blocks | implies all three (E28) and the gap |
**(S)+(M) => BLOCK GAP => UNIFORM MARGIN => transfer gap.** The shared statement for both routes is the block gap. No form here is known both to suffice and to be easier than the gap.

## 1. One size is too weak (V given the scaling of Maxwell)
In a conformally invariant theory, reflection positive for spheres, rho between a ball of radius r and the outside of radius R is at most (r/R)^D, D = lowest dimension of a local operator (radial quantisation; the reflected norm is at most the L2 norm). In free Maxwell D = 2. So for any eps the condition at one size holds with d/a >= C eps^{-1/2}, with no gap. (N, E28: ratio 1:3 for cubes, loss rho^2 = .018, against 1/81 = .012 for balls.)
A one-size condition with a threshold depending on d/a and below Maxwell's value is not excluded as a criterion; no such theorem is known to me for general finite-range fields.
**Rare slow states do not fool this form (V).** F36's Proposition 1 (a slow state of probability eta) defeats every one-size condition averaged in total variation. Here the codes are normalised: z = 1(state >= j), centred and normalised, keeps correlation -> 1 as j grows, at any fixed d. So rho(a,d) = 1 and this example is caught. Only this example: that no other one defeats the form is not shown.

## 2. Uniform margin implies the gap (V)
Let g1, g2 be bounded local functions on {t <= 0} and {t >= d}. For a large enough, a box with one face at t = 0 contains the links of g1, and the box enlarged by d misses those of g2. So |E[g1 g2]| <= eps |g1||g2| for centred ones, by density for the half-spaces. On one time slice this is |T^d| <= eps on the complement of the vacuum: **m >= ln(1/eps)/d.** []
The converse fails with the same constants (E28, 2D Z2: transfer gap infinite in lattice units, the supremum over a of rho(a,1) -> 1 as t -> 1). So uniform margin is stronger than the transfer gap at a given d.

## 3. Fixed fraction at all sizes gives power decay, and DECAY below 1/16 (V)
Put B_k = box of side 2^k L_0, G_k = functions of the links outside B_k, eta_k = rho between functions of B_k with its collar and G_{k+1}. For z in B_0, E[z|G_k] is a function of the collar of B_k (Markov), and E[z|G_{k+1}] = E[ E[z|G_k] | G_{k+1} ]. Hence
  **|E[z|G_n]| <= eta_0 ... eta_{n-1} |z|.**
The time slices at distance t = 2^{n-1} L_0 from the centre lie outside B_n, so for a local centred f: S(2t) = |T^t f|^2 <= (prod eta)^2 |f|^2.
- eta_k <= eps for all k: S(t) <= C (t/L_0)^{-2 log2(1/eps)}. **eps < 1/16 gives t^8 S -> 0, which is DECAY.** If eta_k -> 0: faster than any power.
- **E27's (D).** Read literally, uniform in i and in the inner box's shape, it is a uniform margin and implies the gap. For codes on all links, Theorem 3's use of it is eta_k -> 0 and contains DECAY. For cut codes alone, which is all Theorem 3 needs, this is open: the nesting uses functions of the whole collar.
- 1/16 = 2^{-4} is the stress tensor's power. A phase whose late behaviour is scale invariant with a stress tensor has limsup eta_k >= 1/16 (C). Free Maxwell violates even eps < 1/4: <FF> ~ t^{-4} (V).
- Does fixed fraction imply a gap? Not for positive measures as such (exp(-t^k), k < 1, has the decay). With E20's TAME, yes. Open otherwise.

## 4. the screening note's (S)+(M) implies the block gap (V, from F36's Theorem 2)
F36's proof gives a time T with E d(T) <= d(0)/2 for all pairs of configurations of the block heat bath on any torus, d = number of disagreeing blocks modulo gauge. On a finite torus every bounded gauge-invariant function f is Lipschitz for d, and the constant halves in each time T. So the centred part of P_{kT} f is at most C_f 2^{-k}. The generator is self-adjoint and such f are dense, so its spectrum on centred functions lies beyond ln 2/T: **block gap >= ln 2/T, uniform in the torus.** In the form Var f <= K sum E Var_B f this is K = T/ln 2, the sum running over ALL translates of V. With E28's block form: |P_D z| <= 2 exp(-c d/(l sqrt K)), l = side of V.
| | (S)+(M) | forgetting rho |
|---|---|---|
| exteriors | every pair of GOOD ones, bad ones screened | average |
| inside | total variation, modulo gauge | every normalised code |
| scales | one physical size | one size is not enough |
| gives | block gap | uniform margin: transfer gap |
A supremum over good exteriors plus screening from every exterior, at one size, is enough. For the average, no fixed eps at one size with d/a free is enough; one margin at all large sizes is. A one-size threshold depending on d/a is open. Whether uniform margin for all shapes gives back the block gap is open: the step from slabs to boxes needs the correlation conditional on the walls, which the average does not control.

## 5. Tests
- **Free Maxwell:** passes ONE size, fails the other three. (S) fails too (F36).
- **SU(2) with two adjoint flavours (C; assuming it is massless):** same expected pattern, limsup eta_k >= 1/16 because of the stress tensor. Only an analogy: integrating out the fermions makes the weight nonlocal and the Markov steps of sections 3 and 4 are not available.
- **Pure SU(2):** none of the last three forms is known at weak coupling.

## 6. Consequence for the map
1. Uniform margin: closed as a separate route; it is a gap statement. 2. E27's (D) is implied by the block gap; read for all codes it contains DECAY, so do not list it as a small extra input. Its cut-code version is open. 3. One open node for both routes: **the block gap at one physical size, uniform in the spacing**. Finite-size forms we have for it: (S)+(M) and the older criteria uniform in all exteriors (F15; F16 finds them failing from beta about 1.5 to 2). 4. Left open and possibly weaker than the gap: FIXED FRACTION below 1/16.

# Two candidate nonabelian inputs for N0a (e = 0), estimated before anyone spends time on them (Lane B, Dec 23)

Both are GUESS-level probes with order-of-magnitude estimates. Neither is checked numerically.

## P1. Bakry-Emery on the gauge QUOTIENT (O'Neill curvature)
Idea: SZZ (arXiv 2204.12737) run Bakry-Emery on the total space SU(2)^links and get beta < 1/12. For gauge-invariant
functions one may compute Gamma_2 on the orbit space A/G instead. There Ric_B = Ric_A + 2|A_X|^2 (O'Neill), which is a
nonabelian gain since the A-tensor vanishes for U(1). The pushed-forward density gains the orbit-volume factor
vol(G.U) ~ det(Delta_U)^{1/2} (#291 section 4). One-link sanity check: for class functions on SU(2), downstairs density
sin^2 theta, Hess(-2 log sin theta) = 2/sin^2 theta >= 2 = Ric(S^3) upstairs. So the quotient never does worse there and
does better away from theta = pi/2. V (elementary).
Estimate at the wall: the SZZ deficit per link is 8 N beta (d - 1) = 48 beta (SU(2), d = 4) against a Ricci budget
(N+2)/2 - 1 = 1. At beta = 1 the deficit is about 50 times too large. The O'Neill term is O(1) per unit horizontal vector,
since |P_vert [X,Y]| <= |[X,Y]|. The orbit-volume Hessian is O(gamma^-1), indefinite, and only bounded (#291). Also
#291 section 4's configuration has horizontal beta-Hessian -16 A^4 with A large. VERDICT (GUESS, estimated): the quotient
gain is real but O(1). It cannot close a factor of about 50 at beta = 1. It might move 1/12 by an O(1) factor. Not a wall input.

## P2. Kogut-Susskind electric gap + gap-stability theorems
Idea: in KS, H_E = (g^2/2a) sum Casimir is a commuting on-site sum with a unique gauge-invariant ground state (all j = 0)
and single-link gap 3g^2/(8a). The magnetic term is a sum of bounded local terms. Stability of spectral gaps under
small local perturbations (Bravyi-Hastings-Michalakis type, frustration-free product ground state) would give a
volume-uniform KS gap for small magnetic/electric ratio.
Estimate: per-plaquette magnetic norm / single-link electric gap = (beta/(2a)) / (3/(2 beta a)) = beta^2/3, which is
1/3 at beta = 1. BHM-type theorems need this below a small universal constant (they lose large combinatorial factors), and
the on-site H_E is unbounded, which needs an extension. VERDICT (GUESS, estimated): a rigorous strong-coupling KS gap with
explicit constants, plausibly beta < 0.1-0.3. It is the same side of the wall as Osterwalder-Seiler; it does not cross
beta ~ 1, and it is Hamiltonian (continuum time), so the a -> 0 limit is not addressed.

## Reading
Both nonabelian mechanisms are genuine, since each vanishes or changes for U(1). But at beta ~ 1 their size is O(1)
against an O(50) deficit (P1), or the expansion parameter is O(1) (P2). This agrees with board R1-R5: local
curvature or expansion inputs saturate at strong coupling. A nonperturbative input for e = 0 at beta ~ 1 has to be
multiscale, the "scale-dependent information" of the Dec 20 abelian-test report: asymptotic freedom carried by an RG
flow (#288 item 4). Recommended next falsifiable item for whoever takes it: quantify P1 exactly (the BE constant on A/G for
SU(2), d = 4) to see whether 1/12 moves to 1/6 or 1/4. That is a clean, citable improvement of SZZ, though still
strong-coupling.

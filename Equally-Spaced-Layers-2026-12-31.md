# E39. Many equally spaced layers: two functions are enough and no commutator is needed; the correlation at weak coupling and its range
(Dec 31) Labels V, N, C. **Not a gap proof.** One hostile referee pass, all corrections applied. Continues E37, E38.

## Verdict
1. **Averaging over shifts of the lattice does not work for a field (C).** It works in a one-particle model once s(theta) is tuned (N; layers_shift_toy.py as it stands does not tune it, and with the extra term its bound tends to order 1/n), but a shift moves the layers, and the lattice vacuum sees that on every site of a plane: the overlap of the vacuum with its shifted copy is of order e^(-c n^2), c > 0 for 0 < theta < 1.
2. **A better path does the job.** Go from box n to n + m with 2m layers per side, EQUALLY SPACED (n divisible by m). The action is then exactly periodic with period n/m + theta. A layer insertion can change momentum only by multiples of q = 2 pi m/(n + m theta). **Everything the layers do beyond their average, including the splitting of p, -p doublets, is suppressed like m^6 e^(-pi m) in G** (C; N for free gluons, power fitted), which begins to win at m = 4 to 6. So the layer coupling c(theta) and the commutator X of E38 can both be dropped.
3. **m may grow very slowly:** m = m_0 + C log log n is enough to make the errors summable (C). So the steps stay short.
4. **Weak coupling (N, leading order, free gluons):** n^4 G per colour falls from about 60 at m = 1 to .09 at m = 6 (n = 12). The errors fit under the margin .022 only for m of about 8 or more.
5. **Where the expansion stops (C):** in units of the seed box, at 1/11 to 1/30 of its size if a coupling alpha = .2 is accepted, 1/600 to 1/2100 for alpha = .1. **The chain uses (CORR) only in boxes of the seed size, at every beta.** So the weak coupling result is a test of the form, not a step of the proof.

## 1. The path and the bound
Space: sides 2n unit steps and 2m layers of thickness theta, one after every n/m unit steps, product grid couplings (E37). Time: real power s(theta) of the one-step transfer matrix, s(0) = n, s(1) = n + m. beta(0) = beta, beta(1) = phi(beta), close to the two-loop shift for the factor 1 + m/n (E38, end value). z_theta = 2 log Tr T^s - log Tr T^(2s).
All of E38 sections 1 and 2 holds word for word (V): with kappa = s-dot/s, C = T-hat^((s/2-1)/2) (T-hat)' T-hat^((s/2-1)/2) - kappa omega-hat e^(-s omega-hat/2),
 **|dz/dtheta| <= 2 s nu^(1/2) ||C||_HS =: 2 s [nu (1 + nu) G]^(1/2).**
End points: box n at beta, box n + m at phi(beta) (V, E37 Lemma 1 with more layers, as long as n/m >= 1).
**(CORR)** There are r < .022, n_1, beta_1, D >= 0, steps m_j dividing n_j with n_(j+1) = n_j + m_j, continuous increasing maps phi_j with |l(phi_j(beta)) - l(beta) - log(n_(j+1)/n_j)| <= d_j, sum d_j <= D, l = -log Lambda, and functions beta(theta), s(theta) with these end values, such that the integrals over theta of 2 s [.0113 G]^(1/2), taken where z <= .022, are at most rho_j for all beta in the j-th interval (E40), sum rho_j <= r. (.0113: nu(2s) <= nu(s)^2, so z <= .022 gives nu <= .01113.)
**Corollary (V).** (CORR) and a first box on the first interval give a gap m >= c Lambda(beta) for every beta >= beta_1. Precise statement and covering argument: E40. It needs m_j/n_j <= m_1/n_1.
Divisibility: keep m fixed while n runs through its multiples; from n = k m with k even one may pass to 2m, once 2m/n <= m_1/n_1.

## 2. Why equal spacing helps
**Exact part (V).** T_theta commutes with the shift by one period, a group of order 2m in each direction. So C is block diagonal in the 2m characters.
**Size of the rest (C).** The insertion is a sum over equally spaced planes. As a function of the position its Fourier modes are 0 and multiples of q ~ 2 pi m/n. The mode 0 is the average. A term with momentum transfer q connects states with omega_i + omega_l >= q, and carries e^(-(s/2)(omega_i + omega_l)) in G, so at most about e^(-s q/2) = e^(-pi m). (Uses omega_i >= |P_i| - O(1/n) in the box, C. The exact symmetry alone does not give it: p and p + q have the same character.)
**What the average leaves (C).** Pressure in three directions plus, through kappa, the energy density: by the trace identity a multiple of the action density, absorbed in beta-dot. The other operator of dimension 4, the energy density itself (the effective thickness of a layer differs from theta by O(1/beta)), is absorbed in s(theta). Neighbouring layers and crossings of layers add to the same two operators, of relative size m/n and (m/n)^2. Remainder: operators of dimension 6 and second order in the layers, relative size n^(-2).
So **two functions, beta and s, are enough,** and
 G^(1/2) = O( poly(m) e^(-pi m/2) n^(-2) ) + O( m n^(-3) ).
Sum of the errors: the first part gives, per unit of log n, about poly(m) e^(-pi m/2)/m, summable over log n = 1, 2, 3, ... once m >= m_0 + (2/pi)(1 + eps) log log n. The second is summable.
**Toy (N, layers_toy.py; one particle on a ring, theta = .7, n = 96; second block with an extra action density term of size 1.2 theta(1-theta) in the layers):** n^2 ||C|| and its diagonal part.
| m | plain: total, diagonal | with extra term: total, diagonal |
|---|---|---|
| 1 | 1.53, .0002 | 1.41, .050 |
| 2 | 1.15, .0003 | 1.05, .039 |
| 4 | .216, .0005 | .199, .0072 |
| 6 | .0235, .0007 | .0223, .0023 |
(s is the low frequency length n + m theta (c + 1/c)/2, c the factor of the extra term.) With m = 1 the extra term leaves a diagonal part that does not fall with n, the doublet splitting; it dies out with m.

## 3. Free gluons (N, layers_gluons.py)
Leading order at weak coupling, constant modes left out: transverse gluons on the grid with the exact plaquette and link weights of the action, continuous-time frequencies, X = 0, theta = .7, all pair and hopping terms with thermal factors at time s. n^4 times the parts of G, for one colour:
| n, m | hopping between modes | pairs of different modes | hopping, diagonal | pairs, diagonal |
|---|---|---|---|---|
| 12, 1 | 6.2 | 25.7 | .004 | 28.1 |
| 12, 2 | 2.5 | 26.1 | .008 | 14.8 |
| 12, 3 | .53 | 9.8 | .010 | 3.3 |
| 12, 4 | .096 | 2.2 | .009 | .50 |
| 12, 6 | .003 | .059 | .006 | .024 |
Total at m = 6: .09 per colour, .29 for SU(2) (with the square of the mean, which the table leaves out). The derivative of a full time step instead of the generator raises the totals by 10 to 40 per cent (.092 to .130 at 12, 6; referee, N). From n = 6 to 12 the diagonal hopping part, which moves levels, falls from .13 to .008 (m = 2), like n^(-8) for G itself. The rest tends to a constant at fixed m, slowly: pairs at m = 2 are 19, 26, 30, 32 at n = 6, 12, 18, 24 (referee, N).
**Reading.** At leading order (CORR) can be met, but only with m of about 8 or more: at m = 6 the error is .02 to .04 per e-fold of n, as large as the whole margin .022; at m = 8 it is about .007 (n = 16) to .005 (n = 24). So n_1 >= 16, and m is doubled after a few e-folds. (Free modes are not seeds; this gives the scale only. The change of the coupling itself is not in the table.) The constant modes are not in the table. Their energies depend on n only through the running coupling of the box, so to leading order they are stationary along the path (C).

## 4. Where weak coupling stops, in units of the seed box (C, inputs from memory)
Input: in the Schrodinger functional scheme SU(2) has g^2 = 4.765 at a box side of about 1.1/sqrt(sigma). In terms of b = 4/g^2 that is .84, and b falls by .3715 per e-fold. The seed box has side 2n of 2.1 x 2 = 4.2/sqrt(sigma) and time length n = 2.1/sqrt(sigma); its coupling is b ~ .5 to .6 at the scale of its time length; at the scale of its side one loop gives .34 and two loops .16, no perturbative value.
| accepted alpha = g^2/4 pi | b | box scale / seed scale (one or two loops, against 2.1 or 4.2) |
|---|---|---|
| .2 | 1.6 | 1/11 to 1/30 |
| .1 | 3.2 | 1/600 to 1/2100 |
The constant modes have an expansion in g^(2/3) and stop earlier unless they are treated exactly; F58 finds the small box picture good only for n m_0 well below 3, against 8 or more at a seed.
**Consequence.** Along the chain n Lambda(beta) stays fixed, so the box coupling b(n) stays at the seed value for all beta. (CORR) is needed there and only there. What gets small as beta grows is the coupling at the scale of the lattice and of the layers. So (CORR) is a statement about cutoff effects in one fixed physical box at strong box coupling: weak coupling at short distance, no expansion at the scale of the box.
Code: layers_shift_toy.py, layers_toy.py, layers_gluons.py (seconds).

# E56. Audit of Dot's two entries of Dec 31 (07:15 and 07:25 UTC)
(Dec 31) **Not a gap proof. The results are Dot's; this is a check.** V proved, C source or expectation, N numerical. Code: loops.cpp, dot_check.py (own depth-first search and quadrature; Dot's code was not used or seen).
Finite benchmark: S = 12, n = 8, beta = 2.3; target root .610375 for the odd over the even transfer.

## 1. Recomputed (all agree)
| item | Dot | here |
|---|---|---|
| r = I_3/I_1(13.8), c* = 1 + 3(.742)^8 | < .742, 1.275646510 | .741034, 1.2756465092 |
| h_0 ... h_4 | < .250879, .255939, .261100, .267092, .273220 | .250878, .255782, .261099, .266888, .273219 |
| loops of length 8/10/12/14/16 | 1 / 112 / 6888 / 264636 / 7887824 | same |
| of which monotone | 1 / 112 / 6888 / 259056 / 7271516 | same |
| roots of length 8/10/12/14 | .002882753, .020557986, .080492415, .198301908 | .0028827, .0205500, .0804353, .1980624 |
| their sum | < .302236 | .301930 |
| length 16 | about .38033 | .37967 |
| eta | .6965 | .696532 |
| e_2 ... e_5 | < .680289, .759931, .840158, .920336 | .680289, .759931, .840157, .920335 |
| fixed-H roots d = 2 ... 5 | < .023463, .056887, .126970, .263258 | .023461, .056884, .126965, .263250 |
| trace moment, p_S, B[S]^7 | < 133, > .00043128, < .994666 | 132.1936 (+ tail), .00043128, .993978 |
The small differences in h_1, h_3 come from Dot's Cauchy step for odd indices; Dot's values are the upper bounds.

## 2. The steps pressed
- **Weight = bond rescaling: holds (V).** One-site moments of 2p unit quaternion factors carry 1/(2^p (p+1)!) times a sum over pairings. Marking one simple loop costs 1/(2(p_v+2)) at each of its sites and beta^L; the label count N_e/N_e! = 1/(N_e - 1)! is exact. 1/(p+2) is the integral of s^(p+1) over (0,1), and s_v^(p_v) summed over sites is exactly the factor sqrt(s_u s_v) on every residual bond occurrence. No condition on p_v is used.
- **Loewner step inside the integral: holds (V).** The even kernel is gauge projection times a product of convolutions, one per link. All of them commute, link by link, and each normalized coefficient I_(j+1)/I_1 increases with the coupling. The average over center labels commutes as well. For each s the comparison is between positive operators, so it passes through M_chi E M_chi and through the integral with nonnegative weights.
- **Edges inside the core: hold.** phi_0(e^x) has a positive power series, so it is log-convex and the split sqrt(phi_0(beta s_u) phi_0(beta s_v)) is right, chords included.
- **Layer bound c*: holds (V).** With W(C) = sum a chi(C)^2 the trace of the 12th power is at most the E-average of the product of the W's (Cauchy-Schwarz needs the kernel to be pointwise positive, which it is). A forward t-link has at most 6 plaquettes, links at different t-cuts share none, and a simple loop uses each link once. The tower peels one plane at a time.
- **Rooting: holds.** Every loop with net winding 8 crosses the chosen cut forward at least once. Overcounting is on the safe side.
- **Fixed H: holds.** Loops not contained in H are the residual; visits give t ~ Beta(2,p); the k-mixture step uses two monotonicities (in p and in k), both checked by hand.
- **"Safe exclusive union": the classes do not have to be disjoint as sets of bounds (V).** Each record is assigned once, to the first class that accepts it. Every term is a positive operator, so the sum over the assigned part is at most the full bound of that class, and the triangle inequality gives .302236 + .066972 + .031 + .126970 = .527178 < .610375. Two inputs were *not* recomputed here: .066972 (06:56 entry) and .031 (P7).
- **Seam certificate:** the two bounds p_n <= (n+1)^2 k_n(2.3) k_n(11.5)^4 and R(n), and the final arithmetic, are right.
- Not checked: the Gauss-law example, the mixed-support pressure items, the switching in the presence of held Q beyond its algebra (r^2 = p+/p- and p- <= 1 do give the threshold .05868).

## 3. What the remaining part must bring
- **The simple loops cannot be finished by going up in length (N).** Length 18 has 201,270,288 rooted loops and its root alone is **.62479, above the whole target .610375**. The roots go .0029, .0205, .0804, .198, .380, .625. The weight per step is about .251 to .273, and the number of self-avoiding walks on the cubic lattice grows like 4.684 per step (C, literature value), so the growth factor per step tends to about 1.18, not below 1. From length 16 on, the loops need cancellation between them or a joint estimate, not absolute sums.
- **Compact U(1), beta = 1.096.** The marking identity, the rescaling and the Loewner step hold there word for word (moments 1/(2^p p!), phi_0 = I_0). Only the numbers change: h_0 = .28590, c* replaced by 2, roots .0129, .1198, .613, 1.98 at lengths 8 to 14. So the selected classes alone already exceed 1 and no contradiction arises.
- **Two lines for the plan.** Every step of the method also holds in U(1) in its Coulomb phase, where the full odd over even ratio stays near 1. So the bound on the remaining complement is where the nonabelian input has to enter, and any argument for it that would go through at U(1), beta = 1.096, is wrong. The one place where SU(2) already differs is c*: chi^2 = 1 + chi_1 loses its chi_1 part by averaging, and U(1) has no such part.
- **Scope, as Dot says:** one finite lattice, no fixed physical volume at beta -> infinity.

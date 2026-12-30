# E9: which part of E7's horn is really new, compared with real beta (Dec 30)
Labels V / C / N. **Not a gap proof.** One fresh hostile referee pass (sections 1 to 3 hold with fixes; it broke the first version's section 4 and headline, which are rewritten here). SU(2), d = 4.
E7's condition (A): time correlations continue analytically in beta, without exponential growth in t, to the horn |Im zeta(beta)| < pi/2, zeta = c beta - k log beta (minus A/beta), asymptotically |Im beta| < 11/(6 pi) = .584, plus a corridor to strong coupling.
**Answer: at the strong end the horn is no extra wall, given a certificate in absolute values. At the weak end I found no extra obstruction in one block or in the perturbative flow, but no multi-step argument is given. The middle is a new requirement at complex coupling, not the real-beta wall.**

## 1. Strong end: the full width comes with the certificate
**Transfer principle (V, as an implication).** The polymer weights are polynomials in the normalised character coefficients u_n(beta) = I_{n+1}(beta)/I_1(beta), and the bounds of Lane F's F9, F11 and main's M204, M212 use only |u_n|. (Z2 gauge theory enters at a fixed real comparison coupling, so its positivity is untouched; c_0 = 2 I_1(beta)/beta cancels, and its zeros lie outside the region.) So a certificate at real beta_0 that is monotone in the |u_n| holds, with its decay rate, on R(beta_0) = {beta : |u_n(beta)| <= u_n(beta_0) for all n}. By Vitali the infinite-volume correlations are analytic and decay there, which is (A) on the interior of R(beta_0).
Numbers (C, floating point, rounded down; check_strong_end_width_20261230.py; n = 1 binds, except n = 2 at beta_0 = 1.2, half width):

| certificate at beta_0 | disc inside R | width .584 fits up to Re beta | width .292 up to | status of the certificate |
|---|---|---|---|---|
| .62 | .60 | .14 | .54 | for comparison only: Dot's uses positivity and does not transfer |
| .80 | .76 | .51 | .73 | M212, floating point, without self-touching pieces and spin-1 junctions |
| 1.00 | .92 | .77 | .94 | M204, conditional, tame surfaces only |
| 1.20 | 1.07 | 1.01 | 1.15 | none; near the ceiling of M211 |

So once an absolute-value certificate reaches beta_0 ~ .8 to 1, E7's J can be the full-width end face of the horn; going to full width costs about .2 to .3 in beta.

## 2. Weak end, one frozen block: bounded Im beta is a small perturbation
**Lemma (V).** Let Lambda be a finite set of n links with any fixed exterior tau, S_tau >= 0 the Wilson action of the plaquettes touching Lambda, s its minimum over Lambda. For x >= 1 and |eta| <= Y,
  |Z_tau(x + i eta) e^{(x + i eta) s} / (Z_tau(x) e^{x s}) - 1| <= Y (2/x) [1 + n (1.5 log(48 n x) + 2.25)], uniformly in tau.
*Proof.* The left side is at most |eta| E_x[S - s]. Put f(x) = log int e^{-x(S - s)}, convex and decreasing with f(x/2) <= 0. So E_x[S - s] = -f'(x) <= -2 f(x)/x. At a minimiser move every link by e^X with |X| <= r. The total first derivative vanishes, a plaquette's second derivative along the path is at most (4r)^2, and at most 6n plaquettes are touched, so S - s <= 48 n r^2. Take r = (48 n x)^{-1/2} <= 1. The ball of radius r has Haar volume >= r^3/(3 pi), so f(x) >= -1 - n(1.5 log(48 n x) + log 3 pi). []
**Corollary (V).** With Y = .62, the largest half-width of the horn at finite Re beta, every box partition function, for every exterior, is zero-free on the horn when the bound is < 1: sides up to about (beta/log beta)^{1/4}. The constants are poor: Re beta >= 16, 85, 674, 2043 for n = 1, 4, 24, 64 links. It covers Wilson boxes with a frozen exterior, not block-averaging constraints or effective actions.
(Lane F's F5 meets the scale beta^{1/4} from the other side, as the depth to which exteriors are felt.)

## 3. The flow in between (C, perturbation theory)
Under a change of scale by L, zeta -> zeta - log L with real log L, so Im zeta is invariant to two loops: Im beta stays put at one loop, and the two-loop term changes it by a total factor 1 + O(1/Re beta), which is the horn's own curvature. At each step the phase has relative size Im beta/Re beta_k and is of order one only when Re beta_k is. This does not yet give an RG construction at complex coupling: section 2 does not apply to later steps, and I have not checked Balaban's papers for complex coupling.

## 4. What is left
**(T) Terminal requirement.** For effective couplings with Re beta_eff in a window [R_1, R_2] and |Im zeta(beta_eff)| < pi/2, the block-spin theory has local time correlations without exponential growth, uniformly in the volume and locally uniformly in beta_eff. This is a sufficient target only together with an unproved UV step at complex coupling and E7's (I).
- At Im = 0 it is free by reflection positivity. All its content is at Im beta_eff != 0. It is not the real-beta wall, which is decay (M202).
- An absolute-value certificate at a real beta_0 past the window would give it (section 1). A positivity-based gap proof (transfer-matrix purity, Perron vectors) would not.
- The set must be the slice of the horn itself. A strip wider than the horn would contradict asymptotic scaling (E7, Cor. 3); a strip of half-width .584 in the window pulls back to less than the horn and loses the physical rate.
- Evidence inside the window (E8, N): l = 1 dominant up to Im beta ~ 2; l = 2 shows no zero up to .3 at t = 4, 6, 8, dominance not proved. Published zeros of cubic periodic boxes with Im beta > .15 rule out proofs by small cubic boxes at full width, not (T).
**Consequence for the other lanes (C):** absolute-value certificates (F9, F11, M204, M212) are worth more to E7 than positivity-based ones at the same beta, because only they carry over to complex coupling.

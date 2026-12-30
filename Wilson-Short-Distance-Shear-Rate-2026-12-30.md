# E19: at short distances pure SU(2) does beat the massless rate, by a computed amount, and the size does not help (Dec 30)
Label **C throughout: perturbation theory from the literature, not a proof, NOT refereed. Not a gap proof.**
**Question.** E13: with m(t) = -S'/S for the shear, a massless theory has t m(t) -> p (p = 8 for the smeared shear). The gap needs t m(t) to grow without bound. What does SU(2) do at the shortest scales, where it can be computed?
**Input.** The stress tensor has no anomalous dimension, so S(t) = const t^{-p} (1 + c1 x(t) + O(x^2)), x = g^2(1/t)/(16 pi^2).
- Pure gauge: c1 = -(20/9) C_A. From the vacuum part of the shear spectral function of hot Yang-Mills at next-to-leading order (arXiv 1212.3818, eq. 4.1, as read by a fetch tool; -1/10 + (2/9) g^2 N_c/(4 pi)^2).
- Matter: the two-loop Weyl-squared coefficient in QED, (N_f + 2)/20 + (7 N_f/36) e^2/(4 pi)^2 (arXiv 1602.01076, same way), fixes the only other colour structure. The pure-gauge term from the first source fits the same formula. General: c = n_V/10 + d_F N_f/20 + n_V x(-2 C_A/9 + 7 T/36).
**Result.** dx/d ln t = 2 b0 x^2, hence **t m(t) = p - 2 b0 c1 x^2 + O(x^3).**
| theory | c1 | b0 | t m(t) |
|---|---|---|---|
| **pure SU(2)** | -4.44 | 22/3 | **p + 65.2 x^2** |
| 2 fundamental flavours (pions) | -1.50 | 6 | p + 18.0 x^2 |
| 1 adjoint Dirac flavour | -0.37 | 14/3 | p + 3.5 x^2 |
| 10 fundamental flavours | +1.22 | 2/3 | p - 1.6 x^2 |
| 2 adjoint Dirac flavours | +1.67 | 2 | p - 6.7 x^2 |
| Maxwell | 0 | 0 | p |
(check_short_distance_rate_20261230.py)
**Reading.**
- In pure SU(2) the shear decays faster than the massless rate from the first order on, and the excess grows with t. Both the nonabelian term (C_A) and asymptotic freedom (b0) are needed: it is their product. This is the first computed place where the pair named in E18 acts together.
- In both of E14's comparison theories the sign is the opposite one. The sign flips at T = 8 C_A/7.
- **It does not separate the gap.** SU(2) with two light flavours has the good sign and is believed to be gapless (pions). So the sign is a consistency check, not an input for a proof.
- **The size is tiny where the formula can be trusted:** .004, .017, .037 at alpha_s = .1, .2, .3. All of the growth of t m(t) must come from the strong-coupling scales, which is the same window as before (M221). Perturbation theory gives the direction and nothing more.

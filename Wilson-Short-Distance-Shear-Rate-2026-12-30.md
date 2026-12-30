# E19: the first correction to the free shear rate has the favourable sign in pure SU(2), and gapless theories share that sign (Dec 30)
Label **C throughout: perturbation theory from the literature, not a proof, refereed once (arithmetic confirmed, reading corrected; the referee could not open the two sources). No novelty claimed. Not a gap proof.**
**Question.** E13: with m(t) = -S'/S for the shear, a massless theory has t m(t) -> p (p = 8 for the smeared shear). The gap needs t m(t) to grow without bound. What does SU(2) do at short distances, where it can be computed?
**Range.** Continuum, a << s << t << 1/Lambda, s = smearing radius. Smearing alone gives t m = 8 - 32 s^2/t^2 in the free field, which outweighs the correction below unless s/t < .011, .023, .034 at alpha_s = .1, .2, .3. Cleaner: zero spatial momentum, p = 5, where spatial smearing drops out. Quarks are massless.
**Input.** The stress tensor has no anomalous dimension, so S(t) = const t^{-p} (1 + c1 x(t) + O(x^2)), x = g^2(1/t)/(16 pi^2).
- Pure gauge: c1 = -(20/9) C_A. From the vacuum part of the shear spectral function of hot Yang-Mills at next-to-leading order (arXiv 1212.3818, eq. 4.1, as read by a fetch tool; -1/10 + (2/9) g^2 N_c/(4 pi)^2).
- Matter: the two-loop Weyl-squared coefficient in QED, (N_f + 2)/20 + (7 N_f/36) e^2/(4 pi)^2 (arXiv 1602.01076, same way), fixes the only other colour structure. The shear coefficient and the Weyl-squared coefficient agree at this order and differ first at O(x^2). General: c = n_V/10 + d_F N_f/20 + n_V x(-2 C_A/9 + 7 T/36).
**Result.** dx/d ln t = 2 b0 x^2, hence **t m(t) = p - 2 b0 c1 x^2 + O(x^3).**
| theory | c1 | b0 | t m(t) |
|---|---|---|---|
| **pure SU(2)** | -4.44 | 22/3 | **p + 65.2 x^2** |
| 2 fundamental flavours (pions) | -1.50 | 6 | p + 18.0 x^2 |
| 1 adjoint Dirac flavour | -0.37 | 14/3 | p + 3.5 x^2 |
| 10 fundamental flavours | +1.22 | 2/3 | p - 1.6 x^2 |
| 2 adjoint Dirac flavours | +1.67 | 2 | p - 6.7 x^2 |
| QED, 1 massless flavour | +1.30 | -4/3 | p + 3.5 x^2 |
| Maxwell | 0 | 0 | p |
(check_short_distance_rate_20261230.py)
**Reading.**
- In pure SU(2) the first correction makes the shear decay faster than the free rate, and the excess grows with t. The sign is that of -b0 c1.
- **The sign is not special to SU(2) or to a gap.** QED with a massless flavour has it with both factors reversed; SU(2) with 2 massless fundamental flavours (pions) and with 1 adjoint flavour have it too. The integral of (t m - p) d ln t is ln(c_short/c_long), c = the coefficient of t^{-p}, so the sign only says that this coefficient starts to fall, which it can do in a gapless theory.
- With 10 fundamental or 2 adjoint flavours the sign is the opposite one. It flips at T = 8 C_A/7.
- **The size is tiny:** leading term .004, .017, .037 at alpha_s = .1, .2, .3, at least 25 percent uncertain at .3. Practically all of the growth of t m(t) must come from strong-coupling scales (M221).
- So this is a consistency check and not an input for a proof.

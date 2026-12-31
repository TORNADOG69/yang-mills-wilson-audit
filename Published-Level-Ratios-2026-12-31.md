# E42. Do SU(2) level ratios stay fixed up to n^(-2)? A check of (2a) with published numbers
(Dec 31) Label N: evidence, not proof. No own simulation. Not refereed; every number can be recomputed with published_level_ratios.py.
**Source, page opened:** M. Teper, arXiv hep-th/9812187, Table 10 (SU(2), Wilson action, beta 2.2 to 2.85, sides 8 to 48). The larger study of Athenodorou and Teper (arXiv 2106.00364) was opened too, but its SU(2) tables could not be read from here, so nothing from it is used.

## Result
Over a factor of about 6 in lattice spacing (beta 2.3 to 2.85) two mass ratios agree with a constant plus one term in a^2 sigma. With the scale fixed by the string tension, that is two levels that could have failed and did not.
| ratio, beta >= 2.3 | constant only, chi^2/dof | constant + c a^2 sigma | chi^2/dof |
|---|---|---|---|
| m(0++)/sqrt(sigma) | 21.8/8 | 3.82(8) - 3.8(9) a^2 sigma | 3.4/7 |
| m(2++)/sqrt(sigma) | 4.1/8 | 5.64(13) - 1.2(1.9) a^2 sigma | 3.7/7 |
| m(2++)/m(0++) | 9.0/8 | 1.46(5) + 1.3(7) a^2 sigma | 5.5/7 |
The 0++ needs the correction term; the other two do not. The continuum values quoted in the paper, 3.74(12), 5.62(26), 1.46(9), agree.

## What it says for the chain
- **Size of the cutoff term.** In a box of time length n = 2.1/(a sqrt(sigma)) the number x = n m(0++) is about 8.0 (1 - 4.4/n^2). So over the whole chain from n_1 on, x rises by about 35/n_1^2: .55 for n_1 = 8. This is the n^(-2) assumed in (2a), with a coefficient. The sign is the harmless one: the level gets heavier, z falls.
- **How sharp.** The data fix single ratios to 2 to 8 percent, x to about .2 to .6. A mismatch that adds up slowly, like 1/beta or log log n, would not be seen.
- **The two-loop shift is poor at these couplings.** From beta 2.3 to 2.85 the spacing falls by e^1.757 (string tension), the two-loop formula gives e^1.390. The difference .37 is spread over all steps (.07, .11, .08, .02, .08). In the wrong direction: with two-loop end values the box shrinks in physical units and z rises. So a chain that starts near 2.3 needs a tuned end value phi_j, with D of at least .37 in E40, and the first interval gets longer by .74 in l, that is about .3 in beta. A start at larger beta makes D smaller; how much is not in these data.
- **Not tested:** hidden states (E41), levels with flux other than through the string tension, moving glueballs, and boxes of exactly the seed size (the sides used are 2.7 to 4.3 over sqrt(sigma), once 6.0, against 4.2).

# Referee notes on M226 (hostile read, Dec 30)

Scripts: check_counterexample.py (exact rationals, z = 1/5, 4-site chain), toy_conditional_mixing.py.

## 1. Counterexample
- RP: linear in the measure, so mixtures of RP measures are RP for every reflection (site or bond). Gram-matrix check in script: min eigenvalue 0 up to rounding. V.
- Chessboard: holds for any RP torus measure; here P(T all bad) = z^|T| exactly (bad = b+ or b-; under nu_s only b_s occurs, prob z). V.
- Covariance of 1[b+] at 0 and x: z^2/2 - (z/2)^2 = z^2/4 for all x (script: 1/100 at z = 1/5). V.
  Covariance of bad INDICATORS is exactly 0: the bad set itself is i.i.d. Only the flavour correlates.
- "Zero interaction off the bad set": true only as "given sigma_0 is good, its law is fixed". The full conditional law of sigma_0 given a good neighbourhood depends on far sites by TV distance z (script: given far b+ -> (4/5,1/5,0); far b- -> (4/5,0,1/5); all good -> (4/5,1/10,1/10)).
- nu is not quasilocal: the all-good configuration is an essential discontinuity point. nu is almost Gibbs (continuous version a.s.). One a.s. version of the specification depends on the exterior only through a tail variable (flavour), giving Dobrushin coefficients 0 with two DLR measures; this is a non-quasilocal specification, so no contradiction with Dobrushin uniqueness, which needs quasilocality.
- The example is the textbook "mixture of two product phases" (non-extremal, non-tail-trivial). Any non-tail-trivial measure has non-decaying correlations. It refutes the naive statement only in a form that allows non-extremal measures or non-quasilocal specifications. Fairest naive version: nu extremal (tail trivial), or nu Gibbs for a quasilocal specification with summed influence through good sites small. The example does not touch that version (each nu_s is a product measure).

## 2. Theorem sketch
- Covariance formula: must condition on the whole exterior F(Lambda^c), not a shell, unless Markov. FIX.
- Marginals: (xi, sigma) ~ nu and (xi', sigma') ~ nu. V, given a measurable coupling kernel (xi, xi') -> P. FIX (state it).
- P(bad on T1 in copy 1, bad on T2 in copy 2) <= min <= z^{(|T1|+|T2|)/2}: uses only marginals. V.
- Union over bad-copy assignments: (2 sqrt z)^k. V.
- Product of conditional p (good steps) with unconditional z (bad sets): BREAK as written. Peeling needs the bad events measurable w.r.t. the past before each good step; later bad sites are not. Toy: P(A and B) = p, claimed p z.
  FIX A: sqrt bound, P(A and B) <= sqrt(P(A) P(B)), per-step factor sqrt p + 2 z^{1/4}.
  FIX B: put in (L) that the good-step bound holds conditionally on the full bad patterns of both copies (or domination by an independent Bernoulli(p) field). Then (p + 2 sqrt z) stands.
- Missing case: a site good in both copies with a bad neighbour is neither (i) nor (ii). FIX: count it against a neighbouring bad site; factor becomes ~ C z^{1/(2|N|)}, or fatten paths.
- Connective constant: path counts are <= C_eps (lambda+eps)^n; C depends on |supp G|. FIX (minor).
- "Path to Lambda^c" order: the filtration along a fixed path must be specified; vdB-Maes build it by exploration from the boundary.

## 3. Literature
Disagreement percolation (van den Berg 1993; van den Berg-Maes 1994) and its non-Markov / weakly Gibbs use (Maes-Redig-Shlosman-Van Moffaert 2000) are as described. Random-environment Dobrushin conditions (Bassalygo-Dobrushin 1986, from memory, not checked) are quenched. The annealed-chessboard variant is a routine combination; not new, as M226 itself says.

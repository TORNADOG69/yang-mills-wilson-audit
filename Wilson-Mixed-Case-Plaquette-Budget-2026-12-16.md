# Sharing the high-plaquette budget without double charging (2026-12-16)

Follow-up to [#160](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/160), [#169](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/169), and the relative background issue in [#164](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/164). This is an exact charging lemma conditional on the indicated local witness inequalities. It is not a uniform Wilson polymer estimate, a threshold computation, or a bound on the two-endpoint shear.

## Problem and exact statement

Case A (some plaquette in the witness box is above the cutoff) is currently charged to one largest plaquette. The proposal in #169 to use every plaquette in a small-displacement Case A block cannot simply be added to the existing Case B and large Case A charges: the new witness can overlap both. Here is a single allocation that permits all three simultaneously.

Write e_p = |U_p-W_p|²/2. Partition plaquettes into low and high according to the same strict cutoff convention as #160. Split the blocks into W and L. W contains Case B and those Case A blocks for which a local bound of the form

    b_Y ≤ sum_p |y_Yp| sqrt(2 e_p)

is established, with b_Y = (cos T_Y - theta_Y) delta_Y ≥ 0 in the stated near-identity chart of #160 when its nonlinear remainder is at most theta_Y delta_Y. Do not assume the latter for every Case A block. Let nonnegative numbers z_Yp dominate |y_Yp|, with column sums at most M; for each Y choose a single witness (for the maximally displaced link). For L retain the original #160 rule: there is one high plaquette p(Y) with e_p(Y) ≥ g_Y and each such plaquette is selected at most D times.

For a number tau strictly between zero and one set r_p = 1 on low plaquettes and r_p = 1-tau on high plaquettes, and put K_Y = sum_p |y_Yp|/r_p. Then

    sum_p e_p ≥ sum_{Y in W with K_Y>0} b_Y²/(2 M K_Y)
              + (tau/D) sum_{Y in L} g_Y.

If the witness vanishes its b_Y is zero. The statement is valid for finite volumes and arbitrary spatial patterns of W and L. It also holds for p-dependent tau_p: the second term is then (1/D) sum_{Y in L} tau_p(Y) g_Y. Case B only sees low plaquettes, so its K_Y does not increase at all. A small Case A witness with total mass K_low + K_high has K_Y = K_low + K_high/(1-tau), rather than a penalty on the entire witness.

## Proof

Weighted Cauchy–Schwarz gives b_Y² ≤ 2 K_Y sum_p |y_Yp| r_p e_p. Sum after dividing by 2 M K_Y and use the column cap. This pays at most sum_p r_p e_p. The selected high plaquettes have multiplicity at most D, so the large block charges pay at most sum_p (1-r_p)e_p. Add the two. This proof is an allocation of the positive quadratic term only; neither a sign nor a cancellation is inferred for the Bregman remainder.

For the constants in #160, D=5 and a legal choice is g_Y=(1/2) max(eps1², delta_ch,Y²/144.0024) for the original large Case A selection. The same witness column cap used for Case B must extend to the combined witness family, not be used once for each class. If its translates are uniform over all blocks as in #160, restricting the index set to W preserves the cap. For illustration, at tau=1/2 the worst witness cost denominator 2KM at most doubles (and Case B stays unchanged), while the large branch receives half its prior positive charge. This change alone does NOT show the large-branch remainder fits inside that half.

## Exact reproducibility check

An exact finite check uses integer amplitudes a_p=sqrt(2 e_p), rational weights r_p, computes b_Y=sum_p y_Yp a_p for nonnegative witnesses, and verifies the inequality above against the unsplit budget. For signed witnesses this is the hardest case at fixed magnitudes. The example below also verifies why independent charging is invalid: one high plaquette, one full witness, one selected large-block charge, M=D=1. Both separate arguments charge the entire energy. With tau=1/2 each takes half.

    from fractions import Fraction as F
    from itertools import product
    count = 0
    for a in product(range(4), repeat=3):
      for high in product((0,1), repeat=3):
        for w in product(range(3), repeat=3):
          for v in ((0,1,1),(2,0,1)):
            for j in range(3):
              if not high[j]: continue
              e = [F(x*x,2) for x in a]
              M = max(w[p]+v[p] for p in range(3))
              for tau in (F(1,4),F(1,2),F(3,4)):
                r = [1-tau*h for h in high]
                rhs = tau*e[j]
                for y in (w,v):
                  K = sum(F(y[p])/r[p] for p in range(3))
                  if K:
                    b = sum(y[p]*a[p] for p in range(3))
                    rhs += F(b*b)/(2*M*K)
                assert rhs <= sum(e)
                count += 1
    assert count == 124416

## Where this stops

The next unresolved estimate is a bounded-window relative-background witness with an explicit range of Case A displacements where the remainder is absorbable, followed by a bound on the negative remainder of the complementary large branch after reserving its share. #164 does not by itself give a transported nonlinear witness. Without these inputs there is no updated background-step threshold or cutoff-uniform decay of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64)'s normalized bare-shear ratio.


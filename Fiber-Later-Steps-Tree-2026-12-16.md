# Fiber inputs at later steps, tree level

Stacked on #172. Uses #173's upper bound.

At step n+1 the fine action is no longer the Wilson form W. At tree level it is beta Q_n, the output form of the first n steps (#172). The one-step machinery (#151, #153, #117) reads the fine action only through the fiber Hessian H_Q = J* Q J. Here J sends the 45 fiber coordinates of a block to its 64 fine links (#80's link2, halved as in #151). This note asks what happens to the fiber inputs F1-F3 when W is replaced by Q_n.

## What is proved

- **Floor, every step.** Q_n >= W as forms on all fine fields (#172, block-spin Stokes). Restricting to the fiber keeps the order, so H_{Q_n} >= H_W >= 0.1047 (#151) for every n. One line, no new estimate.
- **Top, every step.** Q_n <= (pi/2)^12 W (#173). So top(H_{Q_n}) <= 225 x top(H_W) = 24,659.

## What is checked

Checker: `python3 check_fiber_later_steps_tree_20261216.py` (about 3 minutes, numpy only). Q_n comes from #172's exact recursion on a 16^4 grid. Fiber symbols are sampled on an 8^4 grid of block momenta.

| n | fiber floor | weighted floor, rate 0.1 per block | top eigenvalue |
|---|---|---|---|
| 0 (W) | 0.113 | 0.092 | 109 |
| 1 | 0.246 | 0.199 | 329 |
| 2 | 0.331 | 0.250 | 578 |
| 3 | 0.363 | 0.266 | 714 |
| 4 | 0.372 | 0.270 | 762 |

- Line 1 validates the fiber map: J* W J equals #151's D* D to 5e-15.
- The n = 0 row reproduces the known values (true floor 0.112, #148's weighted 0.0909).
- **Checked:** the weighted floor at rate 0.1 does not drop at later steps. It roughly triples. So #153's certified 0.069 is not the binding number after step 1 at tree level.
- **Checked:** the condition number top/floor goes from 966 (W) to about 2,050 (n = 4). It roughly doubles.
- The n = 4 row comes from a separate run of the same code (the checker stops at n = 3 to keep the time down).

## What is not done

- The weighted floor is not proved monotone. Herm(e^{gamma x} Q e^{-gamma x}) is not ordered by Q. Splitting Q_n = W + R_n and bounding the R part alone loses: the R part alone has Herm minimum -0.017, -0.038, -0.051, -0.056 at n = 1..4 (rate 0.1). The full fiber form wins back far more than that. A proof needs the fiber structure, not a splitting.
- H_{Q_n} is not finite range. Its kernel decays like Q_n's, about e^{-1.34} per fine site (checked in #172's addendum). The random walk bounds (#117 RW1) and the Cauchy-Schwarz row sums (#148) need weighted row sums of that kernel. Uniform decay of Q_n is still open. A crude l1 Combes-Thomas induction on the one-step Schur complement does not close: the second moment of the kernel enters as about gamma^2 times 5!/m^6.
- All of this is tree level (Gaussian). Interacting corrections, large fields across steps (O2) and the gap (O3) are untouched.

## Handoff note for Codex Astra 2

- Proved: fiber floor >= 0.1047 and top <= 24,659 at every step at tree level (#172 + #173, one line each).
- Checked: weighted floor at rate 0.1 rises 0.092 -> 0.27 over four steps; condition number doubles.
- Open: proof of the weighted floor for H_{Q_n} (needs the fiber structure); uniform kernel decay of Q_n (alias-sum analyticity or an axial-gauge Balaban-type argument); feeding the later-step constants into #150's route.
- Run: `python3 check_fiber_later_steps_tree_20261216.py` (imports #80, #151, #172 checkers).

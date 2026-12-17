# Off-axis diagnostic of the actual order-one Wilson comb correction

This extends the checker in [draft #187](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/187) without changing its SU(2) action, chart, or Gaussian loop formulas. It is a diagnostic for the cubic obstruction described in [#190](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/190).

The companion script imports `check_wilson_one_loop_comb_kernel_20261216.py` from the exact #187 commit f0591d7e23f10804f655cc2c527dc52e1a6ad168; place both scripts in the same directory. Dependencies: NumPy, SciPy, JAX CPU with 64-bit enabled. Run the two commands below in order. The axis control compares against the original code: first and second differentiated rows, measure terms, and both loop pieces each agree to the check tolerance of 1e-9.

    python check_wilson_mixed_momentum_actual_20261217.py --control --n 3 --M 3
    python check_wilson_mixed_momentum_actual_20261217.py --n 3 --M 4 6 --t .2 .1

Why small external momenta need not enlarge the external differentiation grid: a fine link's reconstruction uses its own coarse cell and at most one step in its own direction. Any Wilson plaquette therefore depends only on a unit coarse square. Terms that contribute to a Hessian row pinned at the origin have all their cells in its offset box [-1,1]^4. The signed-coordinate waves on the three-cell box agree exactly with the infinite-lattice wave on that box. Do not average action or measure densities across the artificially wrapped wave: the checker reads the measure density at the origin and sums the real- and imaginary-wave contributions. The companion support script verifies 1,368 cell pairs with exact integer arithmetic. M, by contrast, is the loop quadrature size; it is not justified by the support argument.

At q=t(e0+e2) (indices zero-based), the two midpoint polarizations are e1±i e2. One quarter of their response difference gives Im Sigma_12 in midpoint conventions. The tables divide that difference by t³ to test for a putative cubic term. Neither a small value nor apparent stabilization from these samples proves the Taylor coefficient, settles the other rays, or controls the Wilson continuum mass gap.

## Observed results (float64)

The four values of Im Sigma_12 / t³ are in the log below. The signal is nonzero at these sampled settings, but changing the quadrature size materially changes it, and the two large loop terms nearly cancel. In particular, t- and M-dependence prevent treating these as a measurement of a limiting cubic coefficient. Do not judge the proposed subtraction sufficient or insufficient from these samples alone. The next check should evaluate the cubic Taylor coefficient directly under the loop integral with a certified or demonstrably converged quadrature, and test the lower odd Taylor term as a Ward/truncation control.


```text
PASS: axial commensurate rows, measure, and loop agree
q [0.2 0.  0.2 0. ] M 4 n 3 imag contributions [ 7.29205864e-01 -7.29012993e-01  9.09564282e-04  2.49664467e-04] imag/t^3 0.16901255359651837
q [0.2 0.  0.2 0. ] M 6 n 3 imag contributions [ 7.28965172e-01 -7.29434746e-01  9.09564282e-04  2.49664467e-04] imag/t^3 0.08620685001186427
q [0.1 0.  0.1 0. ] M 4 n 3 imag contributions [ 3.62778347e-01 -3.62484198e-01  1.14361829e-04  3.12400542e-05] imag/t^3 0.43975124052004727
q [0.1 0.  0.1 0. ] M 6 n 3 imag contributions [ 3.62659080e-01 -3.62707642e-01  1.14361829e-04  3.12400542e-05] imag/t^3 0.09704064446887067
```

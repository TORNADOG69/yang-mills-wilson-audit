# The same-base plane tensor leaves a cubic residual in the comb test

Follow-up to #187, #192, #193 and #194. **Floating-point quadrature evidence, not a certified enclosure and not a mass-gap result.**

For midpoint momentum k=t(e0+e2), #193 showed that pairing the six plaquette components at the same base site contributes (C[01,02]-C[12,02])/2 to the t³ coefficient in Im Sigma[1,2]. This is one concrete lattice realization of the plane-tensor subtraction discussed in #187, not every such realization. We computed both real quadratic inputs directly, and compared to the direct cubic in #192 at the same integration grids.

| M | C[01,02] | C[12,02] | Actual cubic | Same-base cubic | After subtraction |
|---|---:|---:|---:|---:|---:|
| 4 | -0.03984220470 | +0.00146286261 | +0.07899354164 | -0.02065253365 | +0.09964607530 |
| 6 | -0.03769854874 | +0.00006699465 | +0.08287329223 | -0.01888277170 | +0.10175606392 |
| 8 | -0.03757556878 | +0.00000276538 | +0.08338787673 | -0.01878916708 | +0.10217704381 |

At M=8 cancellation would require C[12,02] ≈ -0.20435, rather than the measured +0.00000277. The result is stable enough to be useful numerical evidence against this concrete stencil: subtraction increased the positive residual on the tested ray. The small C[12,02] is not claimed to vanish identically. The explicitly odd local subtraction constructed in #193 is not tested or refuted by this calculation. No conclusion follows about iteration or the continuum interacting shear bound.

## Reproduction and checks

The runner differentiates the axial response through degree two, using real sum and difference polarizations and dividing their response difference by four. The quadratic second-variation term combines Q(w1) with [Q(w0+w2)-Q(w0-w2)]/2 for each of the real and imaginary waves. Loop inverse jets use convolution through order two; retained color blocks use the checks in #192. There is no small external-momentum difference quotient. Independently, the phase sign and axial extraction were checked by evaluating the full curvature symbol on 80 random symmetric plane tensors at t=10^-4 (maximum error of the normalized relation 7.52×10^-10).

Put the following pinned dependencies alongside the two new Python scripts:

- #187 at f0591d7e23f10804f655cc2c527dc52e1a6ad168: check_wilson_one_loop_comb_kernel_20261216.py
- #191 at 49ce9f8d083d2a92dde4a9e50fb8025c9e5ea283: check_wilson_mixed_momentum_actual_20261217.py
- #192 at 99a814cd93bc9704fd6147dd3db869369bb9bfc4: check_wilson_cubic_taylor_actual_20261217.py

Run the axial evaluator for `--axis 0 --M 4 6 8` and `--axis 2 --M 4 6 8`. Run the #192 cubic evaluator for `--M 4 6 8`. Pass the three stdout logs in that order to the comparator. The accompanying log records the actual runs and comparison.

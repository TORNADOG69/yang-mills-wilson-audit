# Exact integer extraction of the identity flat-fiber Wilson symbol

This resolves the floating-point input caveat in [#79](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/79). It concerns the identity-background one-color, one-step Hessian of the normalized factor-two comb-path block map, not the nonlinear Wilson transfer or the continuum mass gap. The axis and corner claims below are those of #79; the new result is the exact extraction of their input Laurent symbol.

## Exact local construction

Use one scalar color: at identity the three colors decouple and have identical copies of this construction. Write each fine site as $2Y+r$, $r \in \{0,1\}^4$. Set the internal comb-tree link tangents to zero. The path from $2Y$ to $2Y+r$ steps through the coordinates in increasing order; hence its tree links are precisely those with $r_\mu=0$ and all coordinates after $\mu$ zero. There are 15 such links. For each $\mu$, choose the crossing link at $2Y+e_\mu$ in direction $\mu$ as the pivot. This leaves $64-15-4=45$ coordinates per block, ordered lexicographically by $(r,\mu)$.

At identity the left tangent of a product is the signed sum of its link tangents. The derivative of quaternion normalization on these imaginary tangents is the identity. Consequently the fixed-block constraint is exactly that the sum of signed traversals over its 16 paths vanish. The source and destination combs use only tree links. Each longitudinal two-link segment crosses one coarse boundary. The pivot for this constraint is used twice, once for each initial parity in direction $\mu$ with all transverse parities zero. No other pivot occurs in the constraint: all other crossings have nonzero transverse parity. Thus twice the eliminated pivot tangent is the negative of the remaining integer stencil. Twice each free link tangent has coefficient 2 on its own coordinate, and twice the tree tangent is zero.

A fine plaquette differential is the signed sum of its four link tangents. Let $C_s$ be the (96\times45) integer matrix mapping the free tangents at coarse offset $s$ into twice these differentials for the $16\cdot 6$ plaquettes anchored in the origin cell. The Hessian normalization is $H=J^*J$ for $J$ the unscaled plaquette differential with the pivot eliminated, as in [#78](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/78). Translation invariance gives the exact coefficient formula
$$
4 K_d=\sum_{s-t=d} C_s^{\mathsf T}C_t .
$$
Here $K_d$ is row cell $d$, column cell zero. No finite-torus fit, rounding, inversion, or root finding is used to obtain $4K_d$. In particular the quarter-integrality is structural, and $K_{-d}=K_d^{\mathsf T}$.

## Checks and scope

`python3 check_wilson_integer_flat_kernel_20261213.py` builds the matrices exactly with the standard library: 33 nonzero offsets, coarse sup range one, and 4,829 nonzero integer entries. Sign convention: the symbol for these coefficients is $h(k)=\sum_d e^{-ik\cdot d}K_d$, matching #78 and #79.

The optional `--replay-79` uses #79's checker on the exact extraction. Place its `check_exact_symbol_zeros_20261213.py` (head `14fafb5db25ebc32c3fe9229b93a3563fe75c76d`) and #78's `check_flat_harmonic_parity_20261213.py` (head `546b85b79874ee52c0b518bb3ce7c621c393b591`) alongside this checker, with NumPy and SciPy installed. The adapter replaces the floating kernel generation; exact small integers divided by four are exactly representable, and the subsequent axis and corner checks run in rational/algebraic arithmetic as in #79. Its randomized root-count diagnostics are separate from the exact identities and exact corner counts.

Still open: the strip bound at general real transverse momenta, any corresponding winding-resolved control of the nonlinear Wilson remainder, and the cutoff-/volume-uniform physical shear correlation estimate in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64). This note does not infer any of these from the one-loop symbol.

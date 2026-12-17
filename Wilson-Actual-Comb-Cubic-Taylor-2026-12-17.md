# Direct cubic Taylor coefficient for one diagonal of the Wilson comb

Follow-up to [#187](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/187), [#190](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/190), and [#191](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/191). This computes the first and third Taylor coefficients of a *finite quadrature* of the same one-loop calculation. It does not estimate derivatives by finite differences in external momentum.

At external momentum q=t(e0+e2) in zero-based indexing, use midpoint polarization e1+i e2. At each order k=0..3 expand every phase by (i x)^k/k!, expand the linear minimizing field by solving the triangular coefficients of H(t)L(t)=-M(t)p(t), and assemble real and imaginary local waves as in #191. The first differentiated row map is linear in those waves, so it acts term by term. For the second row and each measure term, write the real quadratic map as Q(w)=B(w,w). For odd degree d=1,3 each pair i<j with i+j=d contributes 2B(w_i,w_j)=[Q(w_i+w_j)-Q(w_i-w_j)]/2. Sum over real and imaginary waves. No fitting or division by small powers of t is involved.

The internal propagator series solves G0=H0^-1 and Gj=-G0 sum_(k=1)^j Hk G_(j-k). Convolve these Taylor series with the vertex series, retaining first and third order. For the odd terms, the conjugate midpoint polarization at t equals the original polarization at -t after integration by the reality symmetry; the symmetric periodic quadratures preserve the p->-p variable substitution. Thus the desired imaginary off-diagonal coefficients are minus one-half the odd response coefficients for the positive circular polarization. The bubble matrix operations exploit the residual color rotation: the first derivative has only the skew two-by-two transverse color block, while the second derivative is diagonal in color. The checker verifies these deletion identities against full differentiated rows at absolute tolerance 1e-10 before reducing the loop matrices.

To reproduce, put this script with the pinned #187 checker (commit f0591d7e23f10804f655cc2c527dc52e1a6ad168) and the #191 mixed-momentum checker, then run:

    OPENBLAS_NUM_THREADS=1 python check_wilson_cubic_taylor_actual_20261217.py --M 4 6 8 10

The samples are float64. A small linear term is a control, not imposed in the procedure. The cubic samples resolve only one entry on one ray; no global quartic remainder or mass gap follows. For a proof of a nonzero infinite-volume value, one sufficient method is a bound B on the cubic integrand in a complex strip of width s for each internal momentum coordinate. Fourier aliasing bounds an M-per-axis trapezoid error by B[(1+2/(exp(sM)-1))^4-1]. A usable verified strip bound for the actual combined integrand is not supplied here.

## Observed results (float64)

| M | linear coefficient | cubic coefficient |
|---:|---:|---:|
| 4 | 0.003608019475 | 0.07899354164 |
| 6 | 0.000142217933 | 0.08287329223 |
| 8 | 5.286671301e-06 | 0.08338787673 |
| 10 | 1.865967617e-07 | 0.08342730938 |

At M=4 and 6, the two-term reconstruction agrees with the independent small-t evaluations in #191 up to bounded normalized fifth-order error in all four samples:

| M | t | (sample minus linear+cubic)/t^5 |
|---:|---:|---:|
| 4 | 0.2 | -0.00453687 |
| 6 | 0.2 | -0.00554726 |
| 4 | 0.1 | -0.00442486 |
| 6 | 0.1 | -0.00544411 |

The linear contamination drops from 0.003608 to 1.87e-7 as the grid is refined, while the cubic estimate settles near +0.0834 in this entry and convention. This is numerical evidence for an odd cubic contribution. If confirmed with error bounds, a counterterm even in midpoint momentum cannot cancel it. No conclusion is drawn about an implementation of the plane-tensor subtraction that already carries odd phases. The next task is to certify this loop integral and check the lattice stencil of the proposed subtraction against the complete cubic jet.

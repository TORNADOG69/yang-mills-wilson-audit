# Plateau-free Wilson shear test (18 December 2026)

**Proved:** exact transfer identity and a counterexample to a finite-period inference. **Conditional:** ordered-limit spectral application to the registered shear of [#64](../pull/64). Neither supplies an interacting Wilson decay bound or a continuum mass-gap proof.

Let S be a positive self-adjoint transfer normalized to norm one, A a self-adjoint insertion, B_T(t) = Tr(S^t A S^(T-t) A), and b a positive integer shift. For b <= t <= T-b define D_b(t) = B_T(t-b) + B_T(t+b) - 2 B_T(t). Whenever the traces exist (positive buffers in infinite-dimensional applications),

    D_b(t) = Tr(S^(t-b) X S^(T-t-b) X*),   X = [S^b,A].

Proof: in the transfer eigenbasis the term indexed by i,j is |A_ij|^2 s_i^(t-b) s_j^(T-t-b) (s_i^b-s_j^b)^2. Expanding the square yields the three traces. Thus the contrast is nonnegative and removes every equal-energy pair, including exactly degenerate excited pairs. No inference about decay follows merely from this identity. Division by the common thermal partition function leaves it unchanged. A lattice realization must use the same smeared insertion and avoid time-support overlap in the three readings.

## Sharp obstruction to returning directly to the raw finite-period ratio

Take S = diag(1,1,1/2), with real symmetric A having A_01=A_10=1, A_02=A_20=epsilon, and all other entries zero. The operator is odd under diag(1,-1,-1), so oddness does not eliminate the plateau. At T=8, b=1, B(t)=2+epsilon^2 (2^(-t)+2^(-(8-t))). The filtered ratio D(4)/D(3) is 4/5 for every epsilon>0, while the raw B(4)/B(3) tends to 1 as epsilon tends to zero. To require a unique top eigenvector, replace the second eigenvalue by 1-epsilon^2; taking it to 1 at order epsilon^2 makes its contrast of order epsilon^4, and the same two limiting ratios hold. So a good filtered ratio alone cannot certify the earlier raw finite-period ratio of [#207](../pull/207).

## Ordered-limit use

Take the #64 normalized ordered limit at all three fixed physical separations first, with a fixed physical shift b and positive insertion buffers. For C(t)=integral exp(-t E) dmu(E), the limiting contrast reweights the positive measure by 2(cosh(b E)-1). It removes a zero atom and preserves the infimum of the positive support, even if positive energies accumulate at zero. For 0 < D_b(s) < infinity, the contrast normalized there is a Laplace transform of a probability measure tilted at s. If it decays as O(exp(-M(t-s))), any nonzero measure in [0,M-delta] contradicts that estimate; thus the positive shear threshold is at least M. The conversion to a full gap of at least M/2 uses only the hypotheses of #64. Do not interchange these steps with a separate normalization by a finite-lattice contrast that could vanish in the limit. In a vacuum-centered channel with no atom at zero, C(t)=sum_(k>=1) k D_b(t+kb), by the geometric-series identity and Tonelli; this equality is only for the ordered-limit Laplace transform, not the periodic torus.

## Minimal exact Python check

	samples = 0
	for x in range(1,6):
	 for y in range(1,6):
	  for b in range(1,6):
	   for i in range(5):
	    for j in range(5):
	     t,T = b+i,2*b+i+j
	     B = lambda k: x**k*y**(T-k)+y**k*x**(T-k)
	     d = B(t-b)+B(t+b)-2*B(t)
	     assert d == (x**b-y**b)**2*(x**i*y**j+y**i*x**j)
	     assert d >= 0 and (d == 0) == (x == y)
	     samples += 1
	assert samples == 3125
	S = lambda t: 2**t+2**(8-t)
	D = lambda t: S(t-1)+S(t+1)-2*S(t)
	for k in range(1,31):
	 W = lambda t: 2**(2*k+9)+S(t) # multiply B by 2^(2k+8), epsilon=2^(-k)
	 assert 5*D(4) == 4*D(3) > 0
	 assert W(3)-W(4) == 8

**Next unresolved estimate:** obtain a fixed-physical-rate decay bound for the normalized filtered correlation of the actual interacting Wilson measure, with a nonvanishing ordered-limit contrast at the reference separation. The commutator identity alone does not bound the marked low-energy weight.

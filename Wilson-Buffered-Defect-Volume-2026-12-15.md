# Uniform sparsity of buffered Wilson defects in every mesoscopic box

December 15, 2026 (IST). Follow-up to [#129](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/129). The earlier result bounded the diameter and separation of individual shrinking-threshold defect components. Here we bound their collective buffered volume in every sufficiently large box simultaneously. This is an unconditional geometric estimate relative to the cited finite-volume theorem, not a bound conditional on the exterior field.

## Statement and proof

Use the even SU(2) Wilson torus of side M=P/a at fixed physical side P, s=log(1/a), and beta=(s_G+o(1))s with s_G>0. A face is marked if its plaquette Frobenius distance from identity is at least delta=beta^(-1/4). Let lambda=beta*delta^2/384=sqrt(beta)/384, r=floor(exp(lambda/32)), and B=ceil(exp(lambda/16)). The buffer is the union of periodic lattice sup balls of radius r centered at the bases of all marked faces. Both a*r and a*B tend to zero.

[Eriksson's Theorem 22](https://airr.science/papers/ARR-2026-1WB4SZRASM92JBWR/ARR-2026-1WB4SZRASM92JBWR-v1.pdf#page=11) gives P(all faces in J marked) <= exp(-lambda*|J|) for any prescribed faces. Its hypotheses are checked for this delta in #129; the threshold is O(sqrt(beta) log beta), and M is even. No independence is assumed.

For a periodic axis-aligned cube with m sites along each side, its r-neighborhood contains at most v=6(m+2r)^4 candidate faces by base, including wrap and repeated orientations. If X is the number of marked candidate faces, the factorial-moment bound gives P(X>=k) <= binom(v,k) exp(-lambda*k) <= (e*v/k)^k exp(-lambda*k) for 1<=k<=v, with probability zero if k exceeds v. Choose

    k = ceil(max(e*v*exp(-lambda/2), 32*s/lambda)).

The tail is then at most exp(-lambda*k/2) <= a^16. The M^4 possible cube origins and at most M possible sizes give probability at most P^5*a^11 that any of these per-box envelopes fails. This counts every translate and side length, not just one fixed partition. The deterministic neighborhood cardinality min(M,m+2r)^4 was separately checked by enumeration in 120 four-dimensional cases, including periodic seams.

Outside this event the buffered fraction in a cube is at most (2r+1)^4*k/m^4: any covered site was reached from a face base in the expanded cube, and one such face covers at most (2r+1)^4 sites. Uniformly for B<=m<=M we have m>=r and

    buffered fraction <= C [ exp(-3*lambda/8) + (1+s/lambda)*exp(-lambda/8) ]
                      = O(exp(-lambda/16)).

Indeed r^4 <= exp(lambda/8), m^4 >= exp(lambda/4), and s/lambda=O(lambda) on the chosen schedule. Neither the constant nor the fraction bound depends on the position or the side of the cube. For the probability estimate the physical period is held fixed. This extends #129 from connected component geometry to a simultaneous count of the volume covered by all buffered components. It also bounds the whole torus fraction by taking m=M.

## What this lets us discard, and what it does not

As in #127 and #129, the registered shear denominator is at least C_(P,eps)*a^(8+eps) at fixed sufficiently late P, and the two weighted endpoints have bounded sup norms at fixed separation and period. Restricting both numerator and denominator to the above good event gives relative errors O_(P,eps)(a^(3-eps)) in these units; for 0<eps<3 they tend to zero. Boundedness of the original fixed-separation normalized ratio then preserves its mesh limit. The period limit is taken only afterward.

This discards the rare histories in which buffered volume is excessive. It does not erase the actual defects on the remaining histories: the deterministic volume fraction exp(-c*sqrt(log(1/a))) is much larger than the polynomial normalization a^(8+eps), so crude absolute deletion is insufficient. The remaining task is a bound on the signed, normalized contribution or a multi-scale comparison that controls what one buffered region can transmit to another. No iteration of #126 or continuum mass gap is claimed.

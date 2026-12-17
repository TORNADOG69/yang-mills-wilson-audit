# A finite-partition certificate for the low-absolute-energy Wilson shear channels

17 December 2026. Exact finite isotropic SU(2) Wilson transfer and a conditional consequence for the #64 ordered ratio. Follows #196, #198 and #199. Neither input trace estimate is proved in the scaling regime.

## A three-trace certificate for the two necessary cubic types

On the fixed spatial lattice let T be the positive physical one-step Wilson transfer in any fixed normalization, with largest eigenvalue lambda0. Let P_V project onto the sum of all T1 and T2 isotypic spaces, of both inversion parities; call lambda_V the norm of T on that subspace. Write Z(k)=Tr(T^k) and Z_V(k)=Tr(P_V T^k). These are ordinary and character-twisted finite-cylinder partition functions. The representation projection of partition functions is established lattice practice; see [Della Morte and Giusti](https://arxiv.org/abs/1012.2562). The certificate below uses one-sided inequalities at finite lengths, not a long-time fit.

Every nonzero eigenspace in V is a sum of cubic triplets, so lambda_V^n<=Z_V(n)/3. Also Z(m+n)<=lambda0^n Z(m). Combining the two gives the all-normalizations bound

    (lambda_V/lambda0)^n <= Z_V(n) Z(m) / [3 Z(m+n)].

For any trial rate g>0, if the right side is <=exp(-g n a), it certifies that every state of either cubic type has physical energy at least g above the vacuum. No assumption on the dimension or normalization of the Hilbert space is used. With m=n the right-hand side is the sector population Z_V(n)/Z(n) times the thermal effective dimension Z(n)^2/Z(2n), divided by three. This shows explicitly why a small cubic-sector population alone would be insufficient. The comparison uses the **same spatial** box and lattice action; m and n may be separate physical time lengths on compatible meshes.

## Why these two types suffice for the low-absolute-energy part of every shear channel

By #198 each allowed matrix element of the actual bare X has at least one endpoint in V. It follows from the certificate that if |E_r-E_s|<=epsilon<g and X_rs is nonzero, then **both** E_r and E_s are >=g-epsilon. Thus there is no low-absolute-energy part of the dangerous window to estimate separately, even for the five off-diagonal symmetry pairs. This is not an assertion about the low spectrum of A1, A2 or E on their own.

Let B(D)=||X exp(-D H)||_HS^2 for H=-a^-1 log(T/lambda0), as in #196. Here X can be any common normalization of the finite signed slab. Use the positive baseline weights |X_rs|^2 exp(-2D E_s) directly; the symmetrized version of #196 has the same |E_r-E_s| distribution. For D=L-4 and an additional buffer tau>0, every pair in the window loses at least 1-exp[-2tau(g-epsilon)] of its contribution to B when the right buffer is lengthened. Hence

    mu([0,epsilon]) <=
        [1 - B(D+tau)/B(D)] / [1-exp(-2tau(g-epsilon))].

This applies to the full signed shear, not just the T1 and T2 self-pairs. The estimate requires the relative trace difference, not a bound on the unweighted number of excited states.

## A measurable upper bound for the relative difference

Define B_raw(D)=Tr[X^* X T^(2D/a)] with the same X at both lengths. Put k=2tau/a, and let U_k be any upper bound for lambda0^k. For example U_k=Z(qk)^(1/q) for a positive integer q, by positivity of the transfer eigenvalues. Then a sufficient upper bound on the preceding numerator is

    1 - B_raw(D+tau) / [U_k B_raw(D)].

It is invariant under T -> c T and independent of the normalization of X. One can also use the vacuum-symmetry projection in Z(qk) when that sector is known to contain the top state. Large q tightens the upper bound at fixed lattice; no uniform tightening as a->0 is assumed. If using **normalized** Wilson expectations, restore the ordinary partition factors at both time lengths before forming B_raw.

If the first trace certificate yields one fixed g>0 on all eventual meshes and extracted spatial periods, and the last displayed upper bound tends to zero in the prescribed cutoff-first order for some fixed tau>0, then #196 and #64 give m>=g/2. Indeed for every epsilon<g the corresponding low-difference mass vanishes; the #64 spectral implication applies, then epsilon increases to g. The new statement is a sufficient two-input certificate, not evidence either trace input holds for weakly coupled four-dimensional Wilson theory. In particular a fixed-mesh large-time fit cannot substitute for either uniform input.

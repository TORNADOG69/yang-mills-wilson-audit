# A two-sided certificate for the finite Wilson shear watchpoint (2026-12-18)

Scope: a transfer identity and conditional error bound, not a mass-gap proof. The aim is the normalized registered shear of [PR #64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64/files). This is separate from the local block-response obstruction in [PR #1](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/1) and from the energy-window moments in [PR #197](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/197).

Let H be a nonnegative transfer Hamiltonian (vacuum energy subtracted), b>0, and O a self-adjoint shear insertion. Absorb the two insertion-free arcs u,w into the pre-step weights: B(u,w)=sum_ij exp(-u E_i-w E_j)|O_ij|^2. Let mu be these weights divided by B(u,w)>0, and set p=exp(-b E_i), q=exp(-b E_j), A=p^2+q^2, v=(p-q)^2/A, r=1-A/2. Assume u,w>=b whenever the shortened arcs are used below, and sufficient buffers to apply the exact insertion representation. Partition functions must NOT be separately introduced into the raw trace ratios.

The mark-weighted deficit V=E_mu[v] uses only differences because v=1-sech(b|E_i-E_j|). For a time step b toward the center starting at distance h>=b from center, after pairing (i,j) and (j,i), the exact step deficit D integrates 1-cosh((h-b)Delta)/cosh(h Delta), Delta=|E_i-E_j|. Since exp(-b Delta)<=cosh((h-b)Delta)/cosh(h Delta)<=sech(b Delta), we have V<=D<=sqrt(2V). The final inequality follows from v=(1-t)^2/(1+t^2), t=exp(-b Delta), and Cauchy-Schwarz. These assertions concern the same pre-step marked law.

Finite positive-time calculation: take f_N=(1/2)sum_{k=0}^{N-1}r^k. Then f_N=(1-r^N)/A. The quadratic trial E_mu[(p-q)^2 (2 f_N-A f_N^2)] equals V_N=E_mu[v(1-r^{2N})]. Thus V_N<=V and V_N increases to V pointwise by dominated convergence at each fixed cutoff. Its evaluation requires only a finite polynomial in p,q and hence nonnegative added arc times. Dyadic increments are nonnegative, but small increments alone cannot bound the missing part: when A goes to zero at fixed p/q, v stays fixed while any fixed N gives vanishing V_N.

A separate shortened-arc measurement closes the finite-cutoff error bar if it is affordable: r^{2N}<=exp(-NA), so A^s r^{2N}<=(s/(eN))^s for s>0. Using A>=2pq gives the explicit bracket

    0 <= V-V_N <= (s/(2 e N))^s B(u-sb,w-sb)/B(u,w),

provided u,w>=sb and the shorter trace is finite. In particular, s=1 yields the rational bound B(u-b,w-b)/(4N B(u,w)). This adds a genuinely independent way to certify truncation error without declaring that a plateau is convergence. A uniform bound on that raw ratio together with a uniform lower bound on the actual finite-slab certificate would control the normalized earlier watchpoint, in a diagonal known to converge to the #64 ordered limit. Neither is established for the physical Wilson trajectory.

Obstruction to a naive uniform error bound: tensor an independent spectator H_s with the transfer and use O times identity. V and the exact step deficit D are unchanged, but the shortened-arc ratio gains Z_s(u+w-2b)/Z_s(u+w). For M independent two-level spectators with gap epsilon>0 this factor is [(1+exp(-(u+w-2b)epsilon))/(1+exp(-(u+w)epsilon))]^M. It grows exponentially at fixed period, even with a positive spectator gap. Thus this test is useful as a finite check; a relative estimate that cancels spectator free energy, or a different uniform certificate, remains necessary.

Minimal exact checker (Python 3, no dependencies). It checks the trial identity and rational pointwise bounds on 576 exponent pairs/depths; the analytic argument above, not this grid, proves the estimates.

    from fractions import Fraction as F
    from itertools import product
    grid = [F(i,12) for i in range(1,13)]
    for p,q in product(grid,repeat=2):
        A=p*p+q*q; r=1-A/2; C=(p-q)**2; v=C/A
        for N in (1,2,5,10):
            f=sum((r**k/2 for k in range(N)),F(0))
            vN=C*(2*f-A*f*f)
            assert vN==v*(1-r**(2*N)) and 0<=vN<=v
            assert v-vN<=F(1,2*N)/A
            assert 1/A<=1/(2*p*q)

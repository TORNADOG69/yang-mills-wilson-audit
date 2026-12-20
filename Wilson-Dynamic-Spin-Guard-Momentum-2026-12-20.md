# Dynamic guard spin truncation and fixed-physical transverse momentum tightness

20 December 2026. Follow-up to #247, #265–266 and #268. Same-period finite-network propagation of the actual free guards and an ordered physical-momentum reduction, independently audited. Neither result proves the required late translation loss or mass gap.

## 1. Truncate every free transfer step, not the mark itself

Use #266 notation: normalized or unnormalized elementary positive physical transfer T, n even compatible ring steps, Z=Tr T^n, gauge-invariant link-reflection transfer That=UTU* from the polar factor of Kβ^(1/2)M. The registered marked cell A is transformed to Ahat=UAU*. Jhat=That^s Ahat That^r, with positive INTEGER free guards s,r≥1 and s+r=n/2−n/k, k compatible even repeat count. R_k=(Tr|A|^k/Z)^(2/k). Let Q=Q_J0 project onto spin networks with every cut-link label j≤J0. By #265–266, with N the number of cut links, v(J0)=c min(J0²/β,J0),

||That^(1/2)(I−Q)||_(2n)≤√(C N) exp(−v(J0)/2) Z^(1/(2n)),

and the same for the adjoint. That^(1/2) Q is unitarily equivalent in singular values to B*Q of #266 (B=Kβ^(1/2)M). Norms of unrestricted free powers are ||That^u||_(n/u)=Z^(u/n).

Define T_Q=Q That Q and J_Q=T_Q^s Ahat T_Q^r. This corresponds to inserting Q at every guard slice, including endpoints and both sides of the marked cell. The resulting dynamics on Ran Q is genuinely finite-dimensional at every free step. It does not truncate the inside of the marked cell Ahat, where the supplied separated repeated Schatten norm might be lost by arbitrary splitting.

Telescope over replacing each Q by I; there are at most n+O(1) insertions. Each summand has exactly one Q_bad adjacent to at least one free half-step (this includes both A-adjacent projectors since s,r≥1). Pair it with that half-step, bound every other Q by operator norm≤1, and use Schatten Hölder with reciprocal exponents totaling (s+r)/n+1/k=1/2; a split half-step contributes 1/(2n). There is NO shorter-period normalizing trace. This yields

||Jhat−J_Q||_HS/√Z≤C n√N exp(−v(J0)/2) √R_k.      (1)

Thus choose J0≥C'[√(β log(C'' n² N/ε²))+log(C'' n² N/ε²)] for error≤ε√R_k. At fixed physical n a and cut size with β=O(log(1/a)), J0=O(log(1/a)) at fixed ε, despite truncating every free step. The rank remains exp[O(N log(1+J0))]; this is not a cutoff-uniform computational complexity or physical compactness claim.

Apply the same telescope without a mark: ||That^(n/2)−T_Q^(n/2)||_HS/√Z≤C n√N exp(−v/2); tracing n full steps and using reciprocal sum 1 gives |Tr T^n−Tr T_Q^n|/Z≤C n√N exp(−v/2). Positive compression also gives Tr T_Q^n≤Tr T^n by eigenvalue min-max. When mapping back to the site representation by U*, HS approximation of both K and J controls bounded direct pairings ∫JK B/Z by Cauchy–Schwarz, and normalized |K|² or |J|² densities by L1 Cauchy–Schwarz when their reference norm is nonzero with the appropriate relative error. This does NOT show pointwise positivity of the compressed kernel or stability of J_Q/K_Q on marked-heavy rare rows; do not divide by an uncontrolled denominator. The compressed operator is positive semidefinite, not a claimed classical Wilson Markov kernel. The exact old K may still be used when approximating only the numerator in antipodal L².

## 2. Actual marked physical momentum tightness at FIXED separation

Use the transverse geometry of #247 with original fixed compact reflected source, positive external guards and a fixed spatial transfer separation x. At compatible finite ring and mesh, translation by lattice spacings along the transverse physical axis acts unitarily on the actual Hilbert–Schmidt mark W; call the unitary V_s (adjoint action of translations on marked kernel). The real transverse correlation is C_a,P(s)=Re〈W,V_s W〉/Z=∫ cos(sp) dσ_a,P(p), where σ is the symmetric positive spectral measure of that unitary representation, supported in the fundamental Brillouin interval p∈[−π/a,π/a] with discrete finite-ring momenta. Its total C_a,P(0) is nonnegative; all normalizations are those of the registered fixed source. Here the physical period P is n a; P and the source placement are held fixed when taking mesh first.

Take a fixed even nonnegative φδ∈C_c^∞(R) of integral one concentrated within |s|≤δ (small enough for the shifted source family to keep its compact separated support and period suitability). Then

a Σ_l φδ(al) C_a,P(al)=∫ [Σ_{q∈Z} φhatδ(p+2πq/a)] dσ_a,P(p).

This is Poisson summation with the usual Fourier convention φhat(p)=∫φ(s)e^(isp)ds; aliases q≠0 are uniformly O_M(a^M) on the entire fundamental Brillouin interval for any fixed δ and M, since |p+2πq/a|≥(2|q|−1)π/a and φhat is Schwartz. There is no alias control for varying δ without a separate estimate.

The LEFT side really is a registered smeared correlation limit: the discrete translated-source test h_(δ,a)=aΣ_l φδ(al)h(·−al) converges to h_δ=∫φδ(s)h(·−s)ds in the Fréchet space C_K^∞ of a common compact separated support K. At each suitable fixed physical period, PublicWilson.Converges gives convergence of the normalized registered row as a linear functional on every fixed test on this space. Uniform boundedness gives equicontinuity on this space, so replacing h_(δ,a) by h_δ costs o(1) at fixed P. This avoids assuming any derivative convergence rate, any bare polynomial coefficient lower, or uniformity in P. Then take the increasing-volume limit at fixed δ. Smooth compatible source registration is required; a sharp-time delta or a cutoff-dependent window is a different assertion.

Choose Rδ sufficiently large (e.g. C/δ for a fixed rescaled bump) that φhatδ(p)≤1/2 for |p|≥Rδ, while φhatδ≤1 everywhere. Hence

σ_a,P{|p|≥Rδ}≤2[C_a,P(0)−aΣ_lφδ(al) C_a,P(al)]+o_mesh(1) C_a,P(0).

Through the ordered limits a first, then P, normalize by the positive continuum registered C_x(0) if needed. The right side tends to 2[C_x(0)−∫φδ(s)C_x(s)ds]. Taking δ↓0 gives zero by continuity of the separated smooth correlator. Thus the actual marked transverse spectrum is tight in FIXED PHYSICAL momentum at every fixed separation, without assuming a mass gap. This conclusion is stronger than knowing finitely or countably many aligned translations: for example take a_n=(n!)^−2, p_n=2π n! in its Brillouin interval for large n, and a symmetric unit mass at ±p_n. For every fixed rational h, h is eventually aligned and cos(h p_n)=1, although all the momentum escapes. Integrated smooth tests rule out this alias mechanism. Pointwise convergence of true continuum characteristic functions for every real h to a function continuous at zero would instead give tightness, but that is not the aligned-only argument.

Under #247's continuum radial identification C_x(s)=C(√(x²+s²)) with nonzero positive-energy spectral weight, fixed x>0 and fixed nonzero physical t give C_x(0)−C_x(t)>0. The preceding tightness lets a finite physical momentum band capture a positive part of that loss (tail contribution ≤2 times omitted mass). At fixed suitable finite P there are finitely many momentum labels below a fixed threshold; binning on a fixed finite physical interval changes the loss at most C0 |t| times bin width. Nothing here is uniform as x=c t²→∞: even in a positive-mass free theory the typical transverse momentum shrinks like 1/t, so a band separated from zero at fixed physical momentum would miss the relevant mass. The actual target is a lower loss on the scaled displacement/low momentum sector at arbitrarily late times, not tightness at one fixed x.

## 3. Coherent coarse-channel loss, not diagonal label probabilities

For any orthogonal coarse-channel projection Qc on the HS mark space commuting with V_t, the loss splits exactly

||(I−V_t)W||²=||(I−V_t)Qc W||²+||(I−V_t)(I−Qc)W||².

Discarded channels never cancel a retained loss. If a spatial block atlas projection C is not translation invariant, take its translated copies C_z=V_z C V_z^−1; their average is a positive contraction commuting with V_t. Then ||(I−V_t)W||²≥average_z ||C_z W−V_t C_(z−t)W||² (use C_z²=C_z). These are comparisons of shifted atlases, not treating a fixed coarse dictionary as translation invariant. If W is approximated in HS by (1), the loss amplitude error≤2||W−W_Q||. For long shifts t=nb_phys, triangle along unitary translates gives ||(I−V_t)W||²≤n²||(I−V_b_phys)W||². Accordingly a fixed relative error in the long-shift loss can certify a small-step scaled lower; it need not be o(1/n) as would be needed for a direct tiny difference.

A coherent finite tester dictionary Bα with Gram Gαβ=〈Bα,Bβ〉 and overlap dα=〈Bα,(I−V_t)W〉 gives projected loss d*G^+d exactly (Moore–Penrose on the Gram support). A verified positive lower against the FULL norm would suffice; no need to establish full retained norm first. Diagonal spin probabilities alone cannot see signs: if V swaps e1,e2 and W=(e1−e2)/sqrt2, all basis probabilities are unchanged while loss is 4. This is why channel lower bounds must be coherent or otherwise specifically tied to the actual source. Even spin-1/2 ports that fuse to block singlet may have exponentially many internal intertwiners; bounded fine spins, a total block charge, and small gauge-link energy do not select the actual marked channel.

**Open:** find such physically useful finite coherent coarse response uniformly at the late scaled watchpoints of #247, with the actual registered source and required phase/limit comparison. No mass gap.

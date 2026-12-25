# Direct actual low/far covariance cross by one Parseval, no support enumeration

**Proved analytic conditional on previously independently audited harmonic loop diagonal and spatial density inputs; standalone exact rational arithmetic passed.** Finite isotropic β=1 on 3³ Wilson spatial cube. This bounds the actual *one-way covariance cross squared HS* between all nonconstant labels degree≤ℓ and all labels degree≥d>ℓ, not only pure/simple labels. It does not bound the omitted intermediate self/cross or imply continuum.

Let μ be actual spatial probability density relative to product Haar. Gauge-invariant real normalized PW basis φ_a, kinetic λ_a=Π_e r_{n_e}(1), m_a=E_μ φ_a. Define L (1≤degree≤ℓ), H (degree≥d), C_LH=Σ_{a∈L,b∈H} λ_a λ_b Cov_μ(φ_a,φ_b)^2. Since the a component is centered, Cov=⟨μ(φ_a−m_a),φ_b⟩_Haar. For r=r1 upper and fixed center charge q, λ_b≤r^{d_q}, d_q=d or d+1 depending on actual charge parity (on odd side3 total degree parity equals popcount(q)). Orthogonality under center forbids cross between different q. Bessel inequality on high basis gives
 C_LH(q) ≤ r^{d_q} Σ_{a∈L,q} λ_a ∫ μ² |φ_a−m_a|².
Let P_{ℓ,q}=sup_U Σ_{a∈L,q} λ_a |φ_a(U)|², and A=Σ_a λ_a m_a²≤.118 from actual neutral mean bound. Mean vector zero in nonneutral center sectors. Pointwise Euclidean triangle bounds centered vector weighted norm by √P_{ℓ,q} + 1_{q=0}√A. Therefore
 C_LH ≤ D_μ Σ_q r^{d_q}(P_{ℓ,q}+1_{q=0}(A+2√(P_{ℓ,0}A))),
 D_μ=∫μ²≤3.491×10^9 (previous independently certified full density upper3.490246065×10^9).
No assumption of independence, sign cancellation or PSD cross orthogonality within charge. Basis countable Bessel justified because finite low labels and μ² integrable, PW functions bounded; finite subsets monotone.

Pointwise first-kinetic pin P_{ℓ,q}: prior harmonic-STF through-restoration proof bounds each label block diagonal by Π F_{n+1} times labeled NB pairings sum divided by Π n_e!. It is independent of λ power. Use *first* kinetic weight. At β1 t=.281, exact Bessel intervals certify r1<t, 2r2=.078450209039...<t², 2 r3/r2=.246938628287...<t. Adjacent Bessel ratios decrease in n (prior audited Riccati ordering), Fibonacci successive ratio≤2; induction from n2 gives r_n F_{n+1}≤t^n for every n. Thus same four-color primitive NB gas det(I−t B_NB)^−2 is a coefficientwise upper of the actual weighted first-kinetic diagonal. No infinite series evaluated outside its spectral radius; truncate coefficients only through ℓ≤27 (finite exact polynomials). Charge decomposition uses signed seam twists and Walsh inversion exactly, as original STF proof preserves each edge's traversal parity. Hence P_{ℓ,q}≤Σ_{k=1}^ℓ h_{k,q} t^k. Explicit integer recurrences use periodic 3³ signed adjacency spectra, Bass formula and exact Walsh nonnegativity/integrality/parity guards. 
Standalone `check_r7_low_far_cross_parseval.py` uses exact Fraction outward arithmetic; prints ell,d,charge-resolved upper units10^-18,simpler universal cap units10^-18. Key independently reproducible author exact outputs:
- ℓ≤9, d≥28: .000000443351787618
- ℓ≤12, d≥28: .000001978276081952
- ℓ≤14, d≥28: .000004416121420954
- ℓ≤18, d≥28: .000021236268064508
- ℓ≤20, d≥28: .000045945694928751
- ℓ≤27, d≥30: .000029878350317517
- ℓ≤14, d≥26: .000076544976941911
For a full high-tail cutoff one can split lower basis into ≤14 and 15–27 (or other) and use this direct bound on the low part plus separate PSD Cauchy with actual self upper on remaining lower block; do not subtract unknown actual upper bounds. Multiply one-way cross by2 once in total E. If using entirely different threshold, recompute both tail self and direct cross without double counting.


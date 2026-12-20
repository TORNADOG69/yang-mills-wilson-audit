# Spatial transverse chord tests for the registered Wilson shear

20 December 2026. Base 9179cb5. Uses [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64), [#214](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/214) and their stated continuum hypotheses. This is a finite sign certificate and a continuum spectral-edge diagnostic, not a Wilson mass-gap estimate. No replacement of the selected bare polynomial is made.

## 1. Positive spatial transfer measure

Use lattice axis 3 as transfer direction instead of axis 0. Use the same real registered J12 shear polynomial and the reflected radial smear of #64, even under axis-3 reflection. On a compatible periodic mesh place the two reflected marked blocks with positive transfer steps and disjoint free arcs d1,d2. Let C_x(s) be their correlation at true center separation x along axis 3 and transverse shift s along axis 0. Both arcs must be outside the source supports. Translate just one marked block tangentially; use identical marks and arcs throughout. There is no coincident insertion at s=0.

In the usual physical slice, transverse translation U commutes with the positive spatial transfer T (use aligned steps). The thermal trace has the form Z^(-1) Tr(T^d1 M U^s T^d2 M* U^(-s)), where M is the marked-block kernel and its reflected partner is M*. Its real part is a cosine transform C_x(s)=∫ cos(sp) dσ_x(p) of a finite positive measure: expanding in simultaneous transfer/translation eigenvectors gives weights Z^(-1) λ_i^d1 λ_j^d2 |M_ij|². Equivalently this is a Hilbert-Schmidt translation Gram of W=T^(d1/2) M T^(d2/2). The reflection mean of the fixed shear vanishes. These steps require the actual reflected source registration and periodic guards, not finite-lattice continuous rotations.

Fix a physical b>0 on the admissible grid, n=t/b an integer at least 8. Set C_j=C_x(jb), l=2−2cos(bp), L_k=∫ l^k dσ_x. Then

- L1=2(C0−C1),
- L2=6C0−8C1+2C2,
- L3=20C0−30C1+12C2−2C3.

All three are nonnegative transfer norms. For L1>0 put dν=l dσ_x/L1, M2=n²L2/L1, M4=n⁴L3/L1. The signed temporal second difference F_b(t,x)=C_x(t−b)+C_x(t+b)−2C_x(t) is exactly −L1 Eν cos(tp).

## 2. Four-reading sign certificate at finite cutoff

For every real y, cos(y) ≤ 1−(2/5)y²+(21/1000)y⁴. To prove it write z=y². The majorant is ≥1 when z≥400/21. On [0,20] subtract the alternating degree-eight upper Taylor bound for cosine, valid globally by repeated integration from cos≤1. The difference is z P(z)/1008000, with P(z)=100800−20832z+1400z²−25z³. On the five intervals [a,a+4], a=0,4,8,12,16, the four Bernstein coefficients of 3P are respectively:


deflection | coefficients
--- | ---
0–4 | 302400, 219072, 158144, 114816
4–8 | 114816, 71488, 45760, 32832
8–12 | 32832, 19904, 19776, 27648
12–16 | 27648, 35520, 51392, 70464
16–20 | 70464, 89536, 111808, 132480

These are obtained by evaluating 3P(a), 3P(a)+4P'(a), 3P(a+4)−4P'(a+4), 3P(a+4). All are positive, proving the bound.

Wrap θ=bp to [−π,π]. Then cos(tp)=cos(nθ) exactly, even when momenta alias. Put Y=2n sin(θ/2). Its second and fourth moments under ν are M2,M4. The inequalities |θ−2sin(θ/2)|≤|θ|³/24 and |θ|≤(π/2)|2sin(θ/2)| give

Eν cos(tp) ≤ 1−(2/5)M2+(21/1000)M4+π³ M4^(3/4)/(192n²).

In particular, if M2≥59/10 and M4≤61, n≥8, then F_b(t,x)>(21/1000)L1>0: the polynomial part is ≤−79/1000; using π³<32 and 61³<22⁴ the error is <11/(3n²) ≤ 11/192. This sign implication uses four short transverse readings at the same spatial separation. It requires no derivatives in the fine mesh, no observation noise, and no raw thin loop pilots.

If each C_j has certified absolute error at most e, the absolute errors of L1,L2,L3 are at most 4e,16e,64e; ratios require a positive certified denominator. In particular multiplying by n⁴ amplifies cancellation errors. The exact certificate is not a claim of effective numerical precision.

## 3. Ordered continuum calibration

Under #64/#214 and their stated stress-identification hypotheses, rotations in the (0,3) plane fix J12 and the radial smears. Thus at separated continuum centers C_x(s)=C(√(x²+s²)), where C(r) has a positive Laplace representation ∫e^(−rE)dμ(E), after absorbing the original fixed separation into the spectral measure. The shear has nonzero positive-energy weight and no vacuum atom by those hypotheses. The same normalization is used in all ratios. Let m*=inf supp(E dμ), the averaged positive-energy edge, which may be zero even if no zero-energy atom exists. Exponential tilting at x of E dμ concentrates at m*, with every fixed positive moment converging; this follows by comparing the tail above m*+ε with a positive interval below m*+ε/2 and dominating numerator moments at an earlier positive separation.

Positive Gaussian subordination of e^(−Er), E>0, expresses C_x(s)=∫e^(−x²v−s²v)dρ(v) using the kernel E/(2√π) v^(−3/2)e^(−E²/(4v)) dv. All integrations and differentiated moments below are at separated positive radii. Conditional Fourier momentum given v is Gaussian N(0,2v). With A_j=∫v^j e^(−x²v)dρ, the identities −C'=2xA1, C''=4x²A2−2A1, C'''=12xA2−8x³A3, C''''=12A2−48x²A3+16x⁴A4 yield A2/A1=O(1/x), A3/A1=O(1/x²), A4/A1=O(1/x³) and 2xA2/A1→m*, 4x²A3/A1→m*², 8x³A4/A1→m*³. They follow by dividing by −C', which is positive, and applying the E-weighted tilted moment convergence. This avoids division by a vanishing limiting mean energy in the gapless case.

For k=1,2,3 the global estimate 0≤(bp)^(2k)−l^k≤(k/12)|bp|^(2k+2) and Gaussian moments give L_k=(2k−1)!!(2b²)^k A_k+O(A_(k+1)), with b fixed. Consequently at x=c t², c>0 fixed and t=nb→∞,

M2→3m*/c, M4→15(m*/c)².

If m*>0, choosing c=m*/2 gives limits 6 and 60, strictly inside the certificate. If m*=0 both limits are zero. These limits do not presume an isolated spectral atom or a gap. They hold in the continuum phase average of #64, not by rotational symmetry of a fine finite lattice.

A simpler two-reading target is also exact in the ordered continuum. Since ψ(r)=−(log C)'(r)→m* by the ordinary exponentially tilted energy measure (no vacuum atom), and √(x²+b²)−x∼b²/(2x),

n² L1/C0 = 2n²[1−C(√(x²+b²))/C(x)] → m*/c.

Thus any strictly positive lower bound on this ratio along arbitrarily late watchpoints at a fixed c>0 suffices for a positive averaged shear edge. The phase continuity/full-support comparison and shear-to-full-spectrum transfer of #64 then give a positive selected mass gap. In the finite spatial transfer representation L1/C0 is ||U_b W U_b^(-1)−W||²_HS / ||W||²_HS.

For each fixed n and compatible x choose the extracted periods sufficiently late, then sufficiently fine meshes at each period. Take the mesh limit and then period limit for each fixed pair; only then let n grow. Nonzero continuum separated denominators give eventual finite positivity, but no effective cutoffs. All proposed lower bounds on the actual Wilson ratios remain open. A free gapless spectral shell permitted by #214, C(r)∝r^(−6), has n²L1/C0→0 at the indicated quadratic spatial scale. Also a tiny gapless conserved shell admixture can preserve finitely many strict massive certificates while changing the asymptotic edge to zero. Positivity and finite successful checks therefore do not settle the gap.

## 4. Alternative three-reading extrapolation

When t=3d on the same grid, k(s)=−F_b(s,x)/L1 is the characteristic cosine under ν. The identity cos(3θ)=1−9z+12z²−4z³, z=1−cos θ, gives k(3d)≤10−15k(d)+6k(2d). Sharpen using μ1=1−k(d)>0, μ2=(3−4k(d)+k(2d))/2 and E[z³]≥μ2²/μ1: k(3d)≤1−9μ1+12μ2−4μ2²/μ1. A negative upper bound certifies F_b(t,x)>0. This alternative needs growing transverse shifts, not microscopic derivatives. The bound is sharp among unconstrained positive cosine laws with those two moments (two-point z law); quantized momenta or the filter may exclude the extremizer.

**Open dynamical input:** a source-relative lower bound on actual registered spatial shear translation loss, either the two-reading lower bound or an adequate chord-weighted intermediate momentum band bound, with the required order of limits. No new physical decay or mass-gap proof is claimed. The positive transfer, polynomial inequality, and continuum calibration were independently checked; the Bernstein arithmetic was evaluated exactly.

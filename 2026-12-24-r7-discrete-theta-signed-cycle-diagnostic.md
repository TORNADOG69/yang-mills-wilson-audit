
# Positive doubled-kernel and signed four-cycle diagnostic for the discrete-theta seed
2026-12-24. Exact general trace identity; new route to certify the scalar theta defect without falsely treating its twisted path integral as positive. Finite cutoff only; no actual small MI/sign-cycle estimate or continuum gap.

Use the auxiliary positive transfer direct sum ℐ_θ=⊕_b (T_b|_{electric e=b^dual}) from the discrete theta note. Represent each charge projection on full raw Haar-link space (gauge-variant or wrong-charge states killed). Let K=⊕_b P_{e(b)}T_b^k, K real symmetric PSD and HS on disjoint union of eight magnetic-copy boundary spaces X with measure counting times normalized raw Haar. This is true for every time direction with a same-row rectangular shape. Kernel can change sign, even though operator is PSD. Normalize S=K/||K||_HS, A(x,z)=|S(x,z)|, nonnegative real symmetric HS kernel (not assumed PSD). Set J(x,z)=A(x,z)^2, μ its equal endpoint marginal; ∫J=1. Define I=D(J||μ⊗μ)≥0 and u=√μ (||u||_2=1).

## 1. Exact four-cycle decomposition
With independent integration over x,y,z,w, let
  p_A=∫ A(x,z)A(y,z)A(y,w)A(x,w)=Tr A^4 >0.
Its integrand is nonnegative and integrable by HS Hölder. On its support define ε(x,y,z,w)=sign[S(x,z)S(y,z)S(y,w)S(x,w)] ∈{−1,+1}. Off support assign either sign. Let p_- be probability of ε=−1 under positive four-cycle law with density the integrand/p_A. Then
  Zθ(4ka)/Zθ(2ka)^2 = Tr S^4 = p_A(1−2p_-).
In particular p_-<1/2 (S≠0 PSD) but this a priori does not give a uniform separation from 1/2. Charge sign and any choice of quotient section cancel on a four-cycle: changing any one endpoint by a center operation multiplies both incident S factors by the same ±1, or both are zero; the density and cycle sign are invariant separately under endpoint gauge/center actions. Magnetic copy labels remain as actual variables; no discard of their entropy.

The positive magnitude kernel has Rayleigh on u satisfying
  ⟨u,A u⟩=Aff(J,μ⊗μ)≥exp(−I/2),
by Jensen under J. The largest singular value of A is at least this, hence p_A≥exp(−2I) (A need not be PSD). Therefore
  dθ(2ka) ≤ 2I −log(1−2p_-).
A verified same actual row seed bound I≤i0, p_-≤ε0<1/2 with 2i0−log(1−2ε0)≤.022 suffices to feed the all-axis directional bootstrap in every axis; for example i0=.005 and ε0=.005 imply .010−log(.99)<.021. This is a genuine sufficient diagnostic in terms of positive doubled kernel and positive four-cycle weights even though the original projective path mixture can be negative. All numbers refer to the actual signed charge-projected half-transfer; replacing it by unprojected neutral cut, ordinary Wilson law or pointwise absolute value BEFORE projection does not certify this criterion. If every sign factors separately as f(x)g(z), then p_-=0, but arbitrary sector degeneracy is still detected by I.

With auxiliary gap already established independently, a sublinear weak entropy budget and sign penalty sublinear in P suffice for NT-like thermal comparison; alternatively neutral-only NG plus neutral doubled entropy as in separate RTC note is weaker and needs no sign cycle. No vacuum assumption in this identity.

## 2. An alternate four-cycle check using independent endpoint samples
Let under μ^{⊗4} define sign-cycle failure probability ε_μ, with sign at zeros fixed arbitrarily. For two anchors x0,z0 choose two signs f(x)=sign S(x,z0), g(z)=sign S(x0,z)sign S(x0,z0). The μ² probability of mismatch sign S(x,z)≠f(x)g(z), averaged over independent μ anchors, is exactly ε_μ; anchors exist with mismatch ≤ε_μ (or approach the infimum), no requirement f=g. Since ||A−u⊗u||_HS²=2−2Aff≤I,
  ⟨f u, S(g u)⟩ ≥ Aff−2∫_{mismatch} A u(x)u(z)
                 ≥ 1−I/2−2ε_μ−2√(I ε_μ)
                 =1−(√I+2√ε_μ)²/2.
Each input has unit norm, so top singular value of S is at least this number L whenever positive. S PSD implies λ_max same. Thus log normalized auxiliary trace at t=2ka ≤−2log L and dθ(t)≤−4log L. This alternative may avoid sampling the positive four-cycle law directly, but it requires sign information even where |S| tiny or zero (e.g. distinct magnetic blocks), and can be weaker. No claim that generic charge signs are factorizable in invariant variables. It is legitimate to optimize the extension of signs off support, since mismatch at zeros weighted by A vanishes; do not assume this automatically gives small ε_μ.

## 3. Exact replay tests and comparison to neutral
For finite real PSD matrices normalized by HS, all sums reduce to arithmetic; Tr(S^4) identity holds also for general real matrices after using the correct Gram product. The projective theta path counterexample in discrete-theta note §10 shows why sign costs cannot just be omitted. Unlike that path-sign obstruction, individual K entries can have signs that are harmless gauge conventions, precisely why four-cycle product rather than single entry sign is used. A direct-sum of multiple equal rank-one blocks has p_-=0 but purity <1 and mutual information =log number of blocks. A PSD signed rank-two Gram may have genuine negative cycles, so replacing K by |K| can falsely increase purity. All normalization is spectral exact, not a Monte Carlo method. Next task: establish actual small I plus p_- or direct signed Gram defect at one physical same-row seed; still gap-strength.


## 4. Wilson-specific repair: the magnitude operator has the same top norm (sign-cycle check unnecessary)
The general signed diagnostic above is valid but **overstrong for this particular auxiliary theta transfer**. Actual center character projection provides a stronger complete bound. For every magnetic b write the unnormalized charge-projected half-kernel as
  K_{b,e}(x,z)=(1/8)Σ_{t}(-1)^{e·t} T_b^k(g_t x,z).
The ordinary kernel T_b^k is positive; hence pointwise
  |K_{b,e}(x,z)|≤ K_{b,0}(x,z)=(1/8)Σ_t T_b^k(g_t x,z)≥0.
For a real or complex f,g, integrate against magnitude and use |f|,|g|; it follows that || |K_{b,e}| ||op≤||K_{b,0}||op=λmax(T_b)^k. The last equality uses the actual strictly positive finite-cutoff Perron eigenvector invariant under the electric flips. All-axis twist partition comparison Z_b≤Z_0 and fixed-transverse time→∞ gives λmax(T_b)≤λmax(T_0), as in the discrete-theta note. The auxiliary sum contains b=0,e=0, whose kernel is itself nonnegative and reaches λmax(T_0)^k. Thus on disjoint union of magnetic blocks, **|| |K| ||op=||K||op=λmax(T_0)^k**, exactly. This is a genuine Wilson sector comparison (not generic PSD or magnitude invariance).

Using normalized magnitude A and its positive Rayleigh test on u as before, now directly
 λ0(S)=||A||op≥⟨u,A u⟩=Aff(J,μ⊗μ)≥e^{−I/2}.
Consequently
  log[Zθ(2ka)/λmax(T_0)^{2k}]≤I,
  dθ(2ka)≤2I.
There is **no separate sign-cycle premise**. The signed four-cycle identity additionally gives p_-≤(1−e^{−2I})/2≤I because p_A≤||A||HS^4=1 and Tr S^4≥λ0(S)^4≥e^{-2I}. The positive doubled magnitude kernel can be used solely through its entropy. Since λ0(S)^2≤w_0=Z^el_{0,0}(2ka)/Zθ(2ka), small I also forces w_0≥e^{-I}; this directly controls auxiliary dyonic contamination without assuming it independently.

For any direction, take even short period 2k and otherwise actual same-row transverse dimensions, use I≤.011 on the finite seed shape to get zθ≤.022. Identity is not an estimate of that I. Actual neutral covered by positive magnitude base block, no special magnetic projection normalization assumption. The theta projective PATH mixture is still signed (§10 in prior note); J here is the squared projected HALF-KERNEL law, entirely different positive distribution. The earlier sign-cycle and anchor conditions can be useful for arbitrary signed transfers without pointwise neutral domination or without common top block, but are not required here.

### Why top-block comparison matters
For general PSD real K, small magnitude MI is not sufficient. Take q=2^m and real dimension r=q²; vectors indexed by c,a,b∈F_q, with components on (x,y)∈F_q² equal to q^{-1}(-1)^{Tr(cxy+ax+by)}. For each fixed c there is an orthonormal basis (sum additive character over x,y). For distinct c,c' inner product has magnitude 1/q, since summing over y enforces one unique x. Let G be Gram of q such bases (ambient N=q³, rank r=q²). G PSD has nonzero eigenvalues q (multiplicity q²), because concatenation of q orthonormal bases is tight. Normalize HS² =q⁴. Its squared-entry joint law has uniform marginals 1/q³. Diagonals have total mass 1/q and likelihood ratio q², cross bases entries likelihood ratio1, same-basis offdiag zero. Thus I=(2 log q)/q→0 whereas normalized spectral purity Tr(G^4)/(Tr G²)^2=1/q²→0. This is a fully real finite Gram counterexample with no Wilson claim; it proves the pointwise sector domination plus common uncharged top block cannot be replaced by abstract PSD. Unlike this Gram, our Wilson auxiliary transfer always includes a neutral reference attaining the top of the magnitude operator.

**Audit posture:** independent review of original §§1–3 sign-cycle identity and Gram example PASS; Wilson common-top repair pending independent check at writing.


**Independent audit PASS of §4.** Each selected charge kernel magnitude is dominated by its same-magnetic neutral kernel; lambda0 of every magnetic background is bounded by the untwisted Perron value through fixed-transverse long-time trace comparison. The untwisted-neutral direct summand saturates the magnitude norm; the general MUB counterexample checks. Therefore actual theta half-kernel I alone suffices; no independent sign-cycle term required. Actual physical I remains open.

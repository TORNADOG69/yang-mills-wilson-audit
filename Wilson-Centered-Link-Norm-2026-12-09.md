# A pointwise norm bound for the centered temporal SU(2) Wilson plaquette

On a finite spatial torus in four-dimensional Wilson theory, vary the temporal coupling β>0 of one link in one transfer step, keeping the spatial multiplier and the other temporal couplings fixed. Let T be the physical transfer divided by its Perron eigenvalue. For the signed local response B=∂ₑT, put r=I₂(β)/I₁(β) and let J be the physical vacuum mean of half the trace of the marked temporal plaquette. Then

    r ≤ J ≤ 1,
    −(J−r)T ≤ B ≤ (1−J)T + (1−r)I,
    ‖B‖ ≤ 2−J−r ≤ 2(1−r) ≤ 3/β,
    ‖BΦ‖² ≤ (1−r)² − (1−J)².

All four bounds are pointwise in the marked coupling. Their constants are independent of spatial size, spacing, other positive couplings and spin. Φ is the unit Perron vacuum. The negative of B inserts the vacuum-centered plaquette deficit. The bounds apply in particular to the mixed block and every compression onto excited states, including degenerate levels. The norm has units of response per unit of the dimensionless local coupling.

## Spin score and vacuum subtraction

Use temporal gauge and normalized link Haar measures. Write A=MKM, with the trivial-character eigenvalue divided out of each temporal convolution, S=K^(1/2)M, κ=‖A‖, T=A/κ. The positive spatial half-weight M is gauge invariant. The central convolutions commute with local gauge transformations of a slice. On physical endpoint functions the temporal-gauge kernel gives the projected matrix elements. Independent averaging over endpoint gauges, if used, is performed **after** inserting or differentiating the plaquette weight.

The normalized scalar on link spin m/2 is q_m=I_(m+1)/I₁. Let Lₑ have eigenvalue d_m=∂β log q_m on that spin. If f is a unit vector, w_f=Sf/‖Sf‖ and p_f(m)=‖P_(e,m)w_f‖², then

    ⟨f,Bf⟩ / ⟨f,Tf⟩ = Σ_m d_m [p_f(m)−p_Φ(m)].

Indeed ∂ₑA=S*LₑS and ∂ₑ log κ=⟨w_Φ,Lₑw_Φ⟩. The denominator is positive by injectivity. These are bounded sandwiched forms even though the unsandwiched score grows with spin. At fixed β, the factorial decay of the link multipliers dominates d_m≤m/β. For an eigenspace of T the formula gives its entire compressed first variation by polarization. No choice of differentiated eigenvectors enters. [Earlier derivation and cylinder control](Wilson-Cylinder-Centered-Plaquette.md)

For the estimates use the **raw** transfer Aᵘ with temporal density exp(βs), where s=Re Tr(UₑVₑ⁻¹)/2. Its Perron eigenvalue is κᵘ, and Aᵘ/κᵘ=T. The scalar removed on the marked link was Z(β)=2I₁(β)/β with Z′/Z=r, so J=∂ₑ log κᵘ=r+Σ d_m p_Φ(m). Equivalently J is the mean of s under the symmetric probability law μ(dU,dV)=Φ(U)Aᵘ(U,V)Φ(V)dU dV/κᵘ. Its slice marginals are π=Φ² Haar. Hence J≤1.

Each d_m is nonnegative. In detail r_k=I_(k+1)/I_k obeys r_k′=1−r_k²−(2k+1)r_k/β and has positive derivative near zero. At a first zero of its derivative, r_k″=(2k+1)r_k/β²>0, which excludes such a zero. The product q_m=∏_(k=1)^m r_k gives the claim. Thus (Aᵘ)′≥r Aᵘ in form order, by tensoring with the other positive temporal factors and sandwiching with M on the physical space. For β>3/2 the difference r−(1−3/(2β)) has positive derivative 3/(4β²) at any zero, and starts positive at 3/2. The lower bound on r is automatic for smaller β. [Bessel recurrences](https://dlmf.nist.gov/10.29) · [Weak-coupling tail proof](Wilson-Weak-Coupling-Susceptibility-Tail-2026-12-08.md) · [Physical transfer construction](https://doi.org/10.1007/BF01614090)

## Two positivity properties give the norm estimate

Let D insert x=1−s, with kernel x Aᵘ(U,V)/κᵘ compressed to the physical space. Differentiation gives D=T−(Aᵘ)′/κᵘ and B=(1−J)T−D. The character inequality implies D≤(1−r)T in form order. Independently, x≥0 makes its **integral kernel** nonnegative. For every complex gauge-invariant f, |f| is also gauge invariant. Consequently

    |⟨f,Df⟩| ≤ ⟨|f|,D|f|⟩ ≤ (1−r)⟨|f|,T|f|⟩ ≤ (1−r)‖f‖².

Self-adjointness gives ‖D‖≤1−r. This argument permits negative eigenvalues of D. Combining its upper form bound and lower norm bound proves the two-sided inequality for B and the advertised norm. Finally BΦ=−(D−⟨Φ,DΦ⟩)Φ. Subtracting the squared mean from ‖DΦ‖² gives the mixed-block estimate. It is compatible with the exact strict inequality ‖BΦ‖>0 for positive spatial action. No resolvent or inverse spectral gap was used. [Vacuum-mixing obstruction](Wilson-Vacuum-Mixing-Obstruction-2026-12-08.md)

For an eigenspace with eigenvalue λ=exp(−aE), the centered logarithmic slopes, interpreted as eigenvalues of its compression of B/λ, lie in [−(J−r), (1−J)+(1−r)exp(aE)]. This controls their size even near a degeneracy. Dividing by the dimensionless energy aE would require further cancellation. In particular it gives no pointwise bound on ⟨BΦ,(I−T|Φ⊥)⁻¹BΦ⟩ uniform in the box. The three-state near-crossing example has finite absolute slopes and a divergent slope divided by aE. These conclusions are compatible. [Excited-state contrast obstruction](Wilson-Excited-Contrast-Obstruction-2026-12-09.md)

The same character comparison controls large deficits in a transfer *form*, including signed endpoint states. For 0<t<β let D(u) insert the indicator of x≥u, u≥0. The kernel is nonnegative, and the pointwise majorant exp(t(x−u)) shifts the marked **raw** coupling to β−t. Since q_m increases, the normalized convolutions obey K(β−t)≤K(β). Restoring the trivial character and using the fixed M gives

    |⟨f,D(u)f⟩| ≤ exp(−tu) exp(t) [Z(β−t)/Z(β)] ⟨|f|,T|f|⟩.

Integrating (log Z)′=r≥1−3/(2β) between the two couplings gives exp(t)Z(β−t)/Z(β)≤(1−t/β)^(−3/2). In particular ‖D(u)‖≤2^(3/2) exp(−βu/2), by taking t=β/2. This is for the single temporal plaquette and arbitrary physical endpoint vectors. The shifted coupling is used only in the proof, with the original κᵘ in the denominator throughout. It demonstrates why ordinary vacuum tails alone, as in the [buffered counterexample](Buffered-Transfer-Obstruction.md), would miss an essential comparison.

## An exact local conditional law at common coupling

Suppose the six temporal links incident at one endpoint v of e have the same coupling β. Set R=I₂(6β)/I₁(6β). Then J≤R and the same argument gives the sharper bound ‖B‖≤(R−J)+(R−r). This step exhibits explicitly which part of the local conditional law survives centering.

To see it, hold U fixed and average the V endpoint over a gauge rotation g at v. The graph has six distinct incident edges and no self-loops. The physical endpoint functions, M(V) and Φ(V) are invariant. All other temporal factors are fixed. In unit quaternion coordinates the six real half-traces after rotation have the form g·u_i, each u_i a fixed unit four-vector (a trace with an inverse rotation is still a linear functional of g). Thus W=Σu_i is the source and the conditional Haar density of g is proportional to exp(β g·W). Its mean is r₁(β|W|)W/|W| with r₁=I₂/I₁, as follows by rotation invariance and differentiating Z. At W=0 the mean is zero. The conditional mean of the marked trace is therefore

    σₑ = r₁(β|W|) uₑ·W/|W|,       |σₑ| ≤ R.

The inserted Haar average is legitimate by change of variables in V. The conditional expression replaces s in forms with invariant endpoint functions, with the orbit weight Z(β|W|) included. In particular J≤R. For D_R inserting R−s, orbit averaging gives a nonnegative kernel on such endpoint forms. The character order gives D_R≤(R−r)T. Applying the same modulus argument proves ‖D_R‖≤R−r, then B=(R−J)T−D_R proves the assertion. This uses the exact local Wilson law in a slab rather than a bound on the change of an eigenvector.

## Cylinder test and the scale of the full norm

On the exact 1+1D circle of N links, Φ is constant, J=r, and B on the m character equals q_m^(N−1) q_m′. In particular BΦ=0. At fixed N the order 1/β in the *full* norm is necessary for this control family. For a sequence of integers with (m+1)/√β→k>0, evaluate the derivative holding the spin fixed at each β. Under the one-link Haar angle law proportional to exp(β cos θ) sin²θ dθ, let h_m=sin((m+1)θ)/[(m+1)sin θ]. Then q_m=E h_m and q_m′=Cov(h_m,cos θ).

With u=√β θ the rescaled density converges to the radial law of a standard three-dimensional Gaussian. The unnormalized rescaled integrand after removing constants is bounded by u² exp(−2u²/π²), since 1−cos θ≥2θ²/π² on [0,π]. Also |h_m|≤1 and β(1−cos θ)≤u²/2, giving dominated convergence for the covariance. In the limit h_m→sinc(ku), q_m→F(k)=exp(−k²/2) by angular averaging of the Gaussian Fourier transform. Since E[u² sinc(ku)]=(3−k²)F(k) by its negative Laplacian, βq_m′→k²F(k)/2. Hence

    β q_m^(N−1) q_m′ → k² exp(−Nk²/2)/2 > 0.

These test states have aE→Nk²/2, so their physical energies diverge when a→0. Low-energy cylinder states satisfy the stronger relative comparison in the cylinder note. In four dimensions the spatial weight changes the physical eigenvectors and the tilted spin distributions of both the vacuum and excitations.

## A single remaining calculation for the local response

There is a precise way to test whether the additive scale above can be replaced by a relative low-energy bound. In the two-slice law μ let h(U)=E[s−J | U]. This is gauge invariant by the simultaneous gauge symmetry. For f=Φg, symmetry of μ gives

    ⟨f,Bf⟩ = ∫ h |g|² dπ − ½ Eμ[(s−J)|g(U)−g(V)|²].

The second term has absolute value at most (1+J)⟨f,(I−T)f⟩. This follows by expanding the square, including its real cross term for complex g. Thus on the excited band P=1_(0,E*](H), a relative bound for the compressed multiplication form of h is equivalent, up to the explicit additive constant 1+J in the relative bound, to one for PBP. On the cylinder h=0. With spatial Wilson action, Φh=BΦ and h has mean zero but can be nonzero. The calculation for the next pass is to estimate the Rayleigh quotient of the conditional multiplication by h against I−T on this band, using the formula h(U)=E[σₑ−J | U] after orbit averaging and retaining M(V)Φ(V). For a relative bound it is the oscillation of this conditional mean in low-energy states that matters. Its range bound above leaves an additive error. Even a relative *local* bound would still require propagation to a macroscopic time and a continuum comparison. The [separate scaling check](Wilson-Periodic-Trace-Bridge-2026-12-09.md) spells out that dependency.

Run `python check_centered_link_norm_20261209.py` for numerical character and sign checks. The inequalities above use the full spin spectrum analytically.

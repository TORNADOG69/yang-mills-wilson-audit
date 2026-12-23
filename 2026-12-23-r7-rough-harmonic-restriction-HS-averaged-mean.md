# Uniform Hilbert–Schmidt interior restriction of rough harmonic curvature fields and averaged effective Gaussian mean energy

## Scope and conclusion
A genuine additional effective-law ACCEPTANCE theorem for the averaged conditional mean, without pointwise Green or smooth coefficients. Finite nondegenerate cubical 4D lattice, uniformly elliptic selfadjoint curvature form A on raw plaquette cochains, finite interaction range r0 FIXED in lattice units, λ I≼A≼Λ I with fixed 0<λ≤Λ. Coefficients may be arbitrary rough local inhomogeneous, no smallness or translation invariance needed. Consider centered Gaussian link field on gauge quotient with precision d1* A d1 (fix flat/harmonic zero modes or restrict to curvature space), and exterior conditioning outside an active cubical interior of radius comparable L, with sufficient interaction collar. Then its conditional mean curvature g satisfies
**E ||g||²_{central cube} ≤ C(λ,Λ,r0,guard ratios)**,
uniform transverse width and L, despite possible pointwise singularities. Proof uses a uniformly Hilbert–Schmidt restriction on harmonic curvature space by three nested Caccioppoli/coarse approximation shells. This resolves the averaged mean-energy premise in prior distributed smooth-source Gaussian reset, for such a genuine Gaussian effective law. It does not prove actual nonlinear RG law Gaussian comparison or bounded curvature covariance, and deterministic/history-dependent mean shifts need separate control.

## 1. Local harmonic curvature spaces and a linear potential with discrete H¹ bound

For a cubical box B_R of side O(R) in 4D, use absolute cubical cochain complex: all vertices/edges/faces/cubes inside box including boundary cells, standard incidences. Let H_A(B_R) be space of 2-cochains g that are closed (d2 g=0 on every included 3-cell) and weakly A-harmonic in interior: ⟨A g,d1 v⟩=0 for every compact local 1-cochain v whose curl support and A interaction neighborhood lie inside B_R. More precisely coefficients of A are restriction of one common global finite-range operator and tests have a collar of width r0+constant; extend g by zero outside when evaluating such tests, which cannot affect result. Restriction to smaller box preserves these properties. Norm ordinary plaquette ℓ². This describes actual conditional mean curvature on boxes safely inside active region.

There is a LINEAR local choice of potential u on all edges of B_R satisfying
d1 u=g, d0* u=0, ||∇_disc u||₂²≤||g||₂².
Proof: absolute cube contractible, so Hodge Laplacian Δ_abs,2 has zero kernel (H²=0). This follows also tensor product of interval complexes: degree2 has at least one degree1 positive factor; absolute 0 Laplacian Neumann, absolute 1 Laplacian strictly positive. Set v=Δ_abs,2^-1 g, u=d1* v. Since d2 commutes with Hodge Laplacian and d2g=0, d2 v=0 (harmonic 3-cochains absent). Thus d1u=(Δ2−d2*d2)v=g. d0*u=0 by chain complex identity. Energy <u,Δ_abs,1 u>=||d1u||²+||d0*u||²=||g||². In tensor product representation Δ_abs,1 is sum of coordinate scalar path Laplacians with one degree1 edge-axis factor and remaining degree0 vertex-axis factors. Their quadratic forms contain ordinary interior nearest-neighbor differences of every component (edge-axis degree1 additionally has boundary terms), so total discrete nearest-neighbor gradient ≤that Hodge energy. This uses no weighted elliptic regularity; u is an unweighted local potential for any closed g. No boundary condition on g needed beyond full closedness in box.

## 2. Caccioppoli on curvature from its local potential, valid rough finite-range A

Let inner box B_r⊂B_R separated by distance t≥C(r0+1). Choose smooth scalar cutoff χ on cell centers, equals1 on B_r and supported inside B_R with collar ≥r0+constant, nearest differences ≤C/t. Write χ_1 multiplication on edges, χ_2 on faces. Discrete product identity
d1(χ_1 u)=χ_2 d1u+B_χ u,
where coefficients of B_χ are signed differences χ_edge−χ_face, operator norm ≤C/t (bounded incidence). For squared cutoff exact
d1(χ_1²u)=χ_2² g+2χ_2 B_χ u+C_χ u,
with C_χ coefficients (χ_edge−χ_face)² times incidences, norm ≤C/t². All support safely within box. Row/column finite-range of A and bound ||A||₂≤Λ imply ||[A,χ_2]||≤C(Λ,r0)/t by Schur bound (entry norm≤Λ, at most bounded neighbors). Work with restricted A on box extended zero, SPD inherited, commutator unchanged in relevant supports.

Weak harmonic equation for compact test χ_1² u:
0=⟨A g,d1(χ_1²u)⟩.
Thus
λ||χ_2 g||²≤⟨Aχ_2g,χ_2g⟩
=−2⟨χ_2 A g,B_χ u⟩−⟨A g,C_χ u⟩+⟨[A,χ_2]g,χ_2g⟩.
Use ||χ_2 A g||≤Λ||χ_2 g||+C t^-1||g||, operator bounds on Bχ,Cχ and commutator:
λ||χg||²≤C t^-1(||u||+||g||)||χg||+C t^-2||g||||u||.
Young absorbs half left, giving
||g||_{B_r} ≤ (C/t)(||u||_{B_R}+||g||_{B_R}).
This is a rough finite-range curvature Caccioppoli estimate with an extra ||g|| term due local coefficient commutator, harmless below (coarsening length≥1). No derivative of A or pointwise regularity assumed. If t small relative fixed range, use restriction norm≤1.

## 3. Single-shell restriction has uniform singular values O(j^-1/4)

Take fixed-fraction nested boxes B_r⊂B_R, gap t≥cR and sufficiently large R relative range. Restriction T:H_A(B_R)→H_A(B_r) has norm≤1. For any integer h∈[1,R], partition each staggered 1-form component grid of u on B_R into disjoint rectangular consecutive blocks of side at most h (shorter boundary blocks allowed); number component blocks ≤C(R/h+1)^4≤C'(R/h)^4. Impose that the mean of each such block of u is zero. Since u is linear in g, these are linear constraints on harmonic g, codimension at most m_h=C'(R/h)^4 (possibly much less; no independence needed). On this kernel, standard discrete rectangular block Poincare gives
||u||₂≤C h ||∇_disc u||₂≤C h ||g||₂.
(For a singleton block mean zero makes that value zero, consistent.) Caccioppoli then gives ||Tg||₂≤C (h+1)/R ||g||≤C h/R ||g||.
By singular-value minmax, σ_{m_h+1}(T)≤C h/R. Optimizing h≈R (C_1/j)^1/4 rounded UP, for nontrivial j≥constant, ensures m_h<j with C_1 chosen large. Rounding term 1/R≤C j^-1/4 for any nonzero singular value (domain dimension≤C R⁴); small j use norm≤1 and h=R. Thus
σ_j(T) ≤ C j^-1/4
for all j≥1 (zero extend beyond rank), uniform R and rough coefficients. This is an approximation-number argument, not an elliptic pointwise regularity statement.

## 4. Three shells give uniform Hilbert–Schmidt restriction

Choose four nested boxes B_{R0}⊃B_{R1}⊃B_{R2}⊃B_{R3} (here radii labels unrelated rate R in older notes), all radii comparable L, each gap fixed positive fraction L and >range collar. Outer B_R0 safely inside original active interior, R3 is desired central core. Each restriction T_i between harmonic spaces satisfies §3, and composition T is actual restriction of harmonic g from outer to core (intermediate restrictions stay harmonic by local weak formulation). For singular values of linear maps between Hilbert spaces,
σ_{a+b−1}(UV)≤σ_a(U)σ_b(V),
by minmax: choose codimension b−1 domain where V small, and intersect preimage of codimension a−1 small-U subspace (extra codimension≤a−1). Apply twice:
σ_{3j−2}(T3 T2 T1)≤∏_i σ_j(T_i)≤C j^-3/4.
Monotonicity yields σ_k(T)≤C k^-3/4 for all k, so
||T||_HS²=Σ σ_k²≤C Σ k^-3/2≤C'.
Uniform L and all rough A satisfying same ellipticity/range constants. Small boxes where three fixed collars don't fit have bounded dimension O(r0^4) and trivial trace bound absorbed. This gives finite averaged interior degrees of freedom even though pointwise harmonic gradients can have singularities with rough coefficients. It avoids any false uniform pointwise Green bound; the checkerboard obstruction is compatible with total squared energy trace.

## 5. Apply to actual centered effective GAUSSIAN conditional mean

On finite gauge quotient Gaussian law with curvature F=d1 X, precision d1* A d1 selfadjoint positive on quotient, covariance
Cov(F)=d1(d1* A d1)^† d1*≼λ^-1 P_global≼λ^-1 I
by variational relative comparison to d1*d1 (kernel flat modes fixed or quotient, curvature unaffected). Assume centered F (mean0, or subtract known deterministic mean separately). For exterior O fixing raw links outside active cube, g=E[F|O] is the Gaussian conditional mean curvature. Its minimizing active field satisfies A-harmonic weak equation for compact interior variations; F closed linearly, so g closed. If gauge coordinates chosen differently, curvature conditional law unaffected assuming physical-compatible exterior as usual. Therefore g_R on outer interior cube belongs to H_A(B_R) almost surely. Its mean zero and law of total covariance imply
Cov(g_R)≼Cov(F restricted B_R)≼λ^-1 I
as operators on plaquette vectors, hence also on H_A(B_R). The core mean is T g_R. Exact trace:
E||g_core||² = Tr(T Cov(g_R) T*) ≤ λ^-1 ||T||_HS² ≤ C.
This is the desired order-one TOTAL central mean energy, i.e. average plaquette mean-square O(L^-4) over core volume, without pointwise estimate. It is uniform even arbitrary rough finite-range A and arbitrary exterior size; no distribution of individual boundary traces assumed. This plugs directly into prior distributed smooth-source active-mask Gaussian estimate (linear projection term uses global core norm) or RMS local-anchor averaged variant. Pointwise central mean bound does not follow, and rough checkerboard counterexample does not contradict this trace theorem.

For annealed marked histories h, if conditional on each h the effective Gaussian law is centered with a deterministic A_h having uniform λ,Λ,r0 and the same geometric collar, perform the argument within each h: E[||g_{h,core}||²|h]≤C. Averaging histories retains bound, independently of how rough coefficients vary between histories. If conditional means of histories differ (deterministic nonzero center), apply to centered fluctuation within each h and separately bound energy of that mean; no automatic cancellation when annealing. If one conditions on fewer observations than (O,h), conditional Jensen can only decrease centered mean norm provided curvature coordinates and center are consistently compared.

## 6. Exact sufficient non-Gaussian effective-law acceptance condition (not proved actual RG)

The HS restriction statement is deterministic. Any random harmonic curvature field g_R (not necessarily Gaussian), centered with covariance operator ≼C I on outer interior plaquette space, satisfies E||g_core||²≤C'||T||_HS². Thus in an actual effective-law conditional Gaussian comparison it suffices to control covariance operator of the harmonic proxy rather than its pointwise mean. For instance:
- If actual scaled local curvature F_R is centered with uniform covariance operator ≼C I, its exterior conditional mean inherits this by Jensen/law of total covariance.
- If that actual mean differs from a deterministic-A harmonic Gaussian proxy g_R by an L² error in OUTER plaquette vector norm ≤C (or o(1) for a sharp comparison), then covariance operator of g_R bounded by twice those bounds (Cauchy), and centered core energy≤C by HS theorem. Any deterministic mean of g_R must be treated separately (if symmetry gives zero, fine).
- If only core approximation known, can use direct core error once outer covariance bound on proxy established elsewhere.

Raw typical exterior scalar energy bound alone is insufficient to bound covariance operator; existing #36 positivity moments for original plaquettes do not directly give arbitrary signed scaled curvature Gram in rough effective law. Actual effective source/measure still needs a conditional chart with density error, local source residual approximation, effective active mask or local block conditional structure and final observation kernel. The theorem closes the averaged MEAN input at the genuine centered Gaussian effective level, not actual non-Gaussian RG transfer.

## Next test
Use marked distributed Gaussian history model's actual A_h range/ellipticity/centering data to apply §5 to each history. Then identify actual effective RG handoff conditions guaranteeing the centered local curvature covariance operator and conditional Gaussian approximation, rather than deriving them from single-plaquette moments. If histories carry nonzero conditional means, isolate core deterministic shift energy. No physical crossover or continuum gap claim.


## 7. Non-Gaussian convex curvature-chart acceptance with bounded conditional mean-force defect

A stronger sufficient effective-law criterion avoids assuming the conditional mean is exactly Gaussian harmonic. It is conditional on an actual positive chart law, not a statement for the full compact Wilson law. Suppose gauge-quotient linear coordinate z is distributed on a finite-dimensional full affine space with smooth confining density e^{-S(z)}, S(z)=½⟨d1 z,A d1 z⟩+V(z), where A is fixed uniformly elliptic finite-range curvature form as above. Suppose Hess S(z)≽λ_c d1* d1 for all z in the quotient (d1 injective after zero modes fixed), and actual curvature F=d1z centered. Exterior conditioning is by linear raw coordinates leaving compact active tangent variations within the block. Assume valid conditional integration by parts for these variations (whole space smooth confining is sufficient; truncated chart requires explicit boundary treatment, not silently zero).

**Covariance input via Brascamp-Lieb.** For any linear curvature test ⟨k,d1z⟩, covariance inequality gives
Var ⟨k,d1z⟩ ≤ E⟨d1* k,(Hess S)^-1 d1* k⟩ ≤λ_c^-1||k||².
The last step uses positive order inversion on gauge quotient and d1(d1*d1)^†d1* orthogonal projection. This is the standard strongly-log-concave covariance inequality; can justify via Poisson/Bochner: for centered linear f solve weighted scalar Poisson L u=f, integrated identity E(Lu)²=E||∇²u||²+E⟨∇u,Hess S ∇u⟩, and weighted Cauchy in Var f=−E⟨∇f,∇u⟩ yields the displayed bound. Finite-dimensional smooth uniformly convex confining assumptions ensure the relevant solution/approximation; boundary flux in a cut-off nonlinear chart cannot be discarded. Thus actual conditional mean g=E[F|O] centered, covariance op≤λ_c^-1.

**Mean-force defect.** For compact relative active variations v, conditional integration by parts E[∂_v S|O]=0 gives
⟨A g,d1 v⟩ = −⟨s_O,v⟩,
s_O = E[∇V(z)|O] restricted as linear functional on active variations.
On some outer cubical block inside active interior, assume averaged conditional force dual norm
E ||s_O||²_{d,*} ≤ C,
||s||_{d,*}=sup_{v compact relative, ||d1 v||₂≤1} |⟨s,v⟩|.
Null gradients must be annihilated by s, which follows already from displayed stationarity if all such variations allowed; restrict quotient otherwise. Sufficient condition s=d1* r_O with E||r_O||²≤C (on required collar), or more general direct dual bound. Solve relative weak particular problem for u_p with no exterior tangent:
⟨A d1 u_p,d1 v⟩=−⟨s_O,v⟩.
Finite-dimensional Lax-Milgram on quotient, coercivity λ, gives g_p=d1u_p with ||g_p||₂≤λ^-1||s_O||_{d,*}. Extend as closed relative curvature to outer interior, and g_h=g−g_p is locally closed and A-harmonic there. Since g centered, stationarity implies E s_O=0 as functional, hence linear solve gives E g_p=0 and g_h centered. Cov(g_h) op≤2 Cov(g)+2 Cov(g_p) op≤2λ_c^-1+2 E||g_p||²≤C. Apply three-shell HS restriction to g_h, then add g_p:
E||g_core||²≤2 E||g_h,core||²+2 E||g_p||²≤C.
Thus averaged conditional mean energy follows for this actual nonlinear law from a convex covariance chart and an O(1) conditional dual-force budget. Neither exact quadratic conditional mean nor pointwise Green needed.

For intuition, if local scaled interaction defect has divergence-form force r(F) with per-plaquette square expectation O(β^-1) (e.g. scaled cubic derivative of size β^-1/2 F² with fixed fourth moments), Jensen gives E||r_O||²≤C β^-1 L^4 on a size-L block, bounded in microscopic regime. This is only an example of the required force estimate, not assumed for actual effective Wilson powers or nonlocal polymer remainder. If V depends on potentials rather than just curvatures, one must directly bound the active dual force; global relative Hessian norm alone does not bound its inhomogeneous linear part. If deterministic/history-dependent F mean nonzero, subtract centered equation with s−E s for fluctuations and separately pay its central deterministic energy; symmetry/centering must be verified. On truncated nonlinear charts, include true conditional boundary flux or return to the earlier Gaussian approximation acceptance criterion. No claim actual RG supplies globally convex chart or this dual budget.


## 8. Why typical scalar exterior energy is insufficient; alternate score covariance acceptance

Simple exterior-data model: choose sign σ=±1 balanced and prescribe boundary data as restriction of a deterministic affine Abelian vector potential whose curvature is one fixed constant color/orientation 2-form times σ. In homogeneous Maxwell interior, this constant curvature is closed and co-closed, hence conditional harmonic mean exactly the chosen constant (uniqueness of relative energy minimizer). Every local mean-curvature magnitude bounded, scalar squared energy constant per face, so even an exponential product bound exp(C |A_faces|) for scalar local energies is compatible with this exterior mixture. Nevertheless E||g_core||² grows like L⁴ and covariance has a coherent rank-one eigenvalue ∼L⁴. This is not the exterior marginal of a centered genuine Gaussian Maxwell (nor a Wilson counterexample), and shows precisely why typical scalar boundary/plaquette energy alone cannot replace the covariance premise of HS theorem.

One alternative sufficient way to certify operator covariance without a globally convex Hessian is a directional score identity. In a finite linear gauge-quotient chart, given curvature test k, solve dual v with d* A d v=d*k. Relative energy gives ||dv||≤λ^-1||k|| and <A F,dv>=<F,k> for curvature F=d z on the quotient. If the actual centered law/vector field permits this directional score S_v and provides
Var(S_v)≤C||dv||²,
||S_v−<A F,dv>||_{L²}≤C'||dv||
uniformly for all such tests, then Var<F,k>≤C''||k||² by triangle of centered L² norms. For a full smooth confining linear chart, exact weighted IBP E(∂_v S)^2=E∂²_v S gives the score variance bound from an action Hessian upper directional bound, without a lower convexity assumption. The second estimate is actual nonlinear-force/coordinate remainder. This could feed the HS mean theorem if conditional harmonic/defect equation also established. On compact or truncated gauge charts, true boundary/Haar score terms and existence of admissible v with controlled support must be proved; a compact padded extension for rough A is not automatic. This is an alternate precise covariance acceptance item, not established by original scalar deficit moments or by local Dini resolvent alone.


## 9. Exponentially or sufficiently polynomially local curvature form: truncate and subtract tail-force particular field

Finite interaction range can be relaxed for an effective polymer Hessian. Let global deterministic selfadjoint curvature matrix A satisfy λI≼A≼ΛI and uniform weighted row (hence column) moment, e.g.
sup_i Σ_j e^{α dist(i,j)} ||A_{ij}|| ≤ C, α>0,
or sup_i Σ_j (1+dist(i,j))^p ||A_{ij}||≤C for fixed p>2.
Here matrix indices are local plaquette/color components and dist is raw lattice cell-center distance. Consider centered Gaussian conditional mean g harmonic under FULL A in active interior, Cov(g)≼C_0 I as before. Truncate A_r to pairs at distance≤r, symmetric; tail R=A−A_r has operator norm ≤row tail ≤Ce^−αr or Cr^−p by Schur. For r≥fixed threshold A_r≽λ/2 and uniform upper. Crucially first row/column moment Σ dist||A_r,ij|| bounded independent r.

Choose r=C_r log(2L) in exponential case (C_r large) or r=L^γ with 2/p<γ<1 in polynomial case, so r=o(L) and L⁴ ||row tail||²≤C (indeed o(1) with strict constants). Use an outer cubical interior box away from original active boundary. For compact relative tests v inside it, full harmonic equation gives
⟨A_r g,dv⟩=−⟨R g,dv⟩.
Define particular g_p=d u_p by relative variational solve with A_r and this right side. Its energy ≤C||Π_faces R g||², where Π selects faces of the outer box (d v supported there). Unlike using global ||g|| over huge volume, take expectation via operator covariance:
E||Π R g||²=Tr(Π R Cov(g) R* Π) ≤ C_0 ||Π R||_HS²
≤ C_0 (#outer faces) (max row ℓ1 tail)^2 ≤ C L⁴ tail² ≤C.
Here g centered; finite volume arbitrary, all tail columns allowed. Hence E||g_p||²≤C and g_p centered by linearity. Then g_h=g−g_p closed and A_r-harmonic on outer interior for compact tests; covariance op≤C as previous particular-force argument.

Apply three-shell HS restriction to A_r, with constants UNIFORM r: the Caccioppoli commutator in §2 only uses bound ||[A_r,χ]||≤C/t from first row/column moment (|χ_i−χ_j|≤C dist/t), not the finite range size itself. For testing χ²u, leave collar r+constant; all shell gaps fixed fractions L≫r, so same Caccioppoli and coarse approximation dimension estimates with uniform constants for large L. Thus HS trace bound E||g_h,core||²≤C, add particular field. Small L where chosen r not ≪L have bounded dimension (constants depend on locality parameters), trivial covariance trace bound absorbed. This proves the rough Gaussian averaged mean theorem for exponentially local and weighted-moment p>2 local effective curvature forms, with no small relative perturbation. No actual RG Hessian row decay or curvature covariance hypothesis established here.

The same tail-subtraction method applies to harmonic proxy with bounded covariance and already controlled conditional force defect; combine forces in L². For noncentered g, covariance trace estimate controls only fluctuations; tail of deterministic mean and its core energy require separate deterministic bound. This is relevant to annealed defect histories if each conditional Hessian shares uniform locality and centering (or separately controlled shifts).


## 10. Random coefficient strengthening: unconditional second-moment bound suffices without per-history centering

The singular-value HS proof uses a harmonic subspace depending on A, hence with random A correlated to g one cannot directly combine its history-dependent singular vectors with merely UNCONDITIONAL covariance. A different deterministic coarse-shell recurrence avoids that issue.

Assume random uniformly elliptic finite-range A (same constants/range), g random closed A-harmonic on common outer cube, and unconditional SECOND MOMENT operator E[g g*]≼C I (centering unnecessary if this stronger moment bound holds). The local absolute potential U_R:g↦u in §1 is a FIXED linear operator independent A, with ||U_R||op≤CR by absolute Hodge floor (also on all 2-cochains using d*Δ2^-1). The coarse block averaging projection P_h on u components is fixed too, rank≤C(R/h+1)^4. For arbitrary g, not only its mean-zero-block kernel,
||u−P_h u||≤C h||∇u||≤C h||g||.
Caccioppoli across a shell gap t gives deterministic
||g_inner||≤C(h+1)/t ||g_outer|| + C/t ||P_h U_R g_outer||.
Choose h=floor(δ t) with δ small and t≥T0 large (relative range and chosen δ), so first coefficient≤q as small fixed positive as desired. By unconditional second-moment bound on restriction of g,
(E||P_h U_R g||²)^(1/2) ≤ C||P_h U_R||_HS ≤ C R (R/h+1)².
For all boxes radii comparable L this gives random L² recurrence
b_inner ≤ q b_outer + C (L/t)^3,
b_R=(E||g||²_{B_R})^(1/2), constants uniform A. Importantly map P_h U_R and its trace bound are independent of the random coefficients.

Pack nested shells from outside toward central core with geometrically INCREASING widths t_i comparable T0 a^{i−1}, a>1 fixed, i=1..m chosen maximal with total widths≤fixed fraction L. Last width comparable L for large L, L/t_i≤C a^{m−i}; all radii remain comparable L. Choose q<a^-3 by δ small and T0 large. Initial b_0≤C L² from second moment bound and dimension. Iterate:
b_m≤q^m C L² + C Σ_i q^{m−i} a^{3(m−i)} ≤C
because m≈log_a L and q a³<1. Final restriction to desired core only decreases norm. Thus same averaged mean energy conclusion even for random A correlated with g under unconditional SECOND-MOMENT operator bound, no per-history singular subspace comparison. This can absorb noncentered histories if their TOTAL second moment (not merely covariance) is bounded; coherent deterministic shift energy otherwise still separate.

For random exponentially local A, truncate range r~log L as §9 but do not use deterministic row covariance trace with random R_h. Uniform exp row envelope gives pointwise
|(tail g)_i|²≤[Ce^-αr] Σ_{dist>r} C e^-αdist |g_j|²,
so unconditional site second moments bound its expectation ≤C (1+r)^3 e^-2αr. Sum O(L⁴) rows, choose r large constant log L, get local particular field energy O1 as before, and g_h second-moment operator bounded (Cov g given plus E||g_p||²). For random weighted row moment p, the weighted sup bound E|(tail g)_i|²≤C Σ_{dist>r}(1+dist)^-2p E|g_j|²≤C r^{4−2p}, so p>4 suffices choosing r=L^γ with 4/(2p−4)<γ<1. This is a conservative random-coefficient condition; deterministic A or conditional covariance per history needs only p>2 from §9. First row moments uniform in truncation. For shell recurrence take T0 comparable large constant times r, so m≈log_a(L/r); choose q even smaller, with −log_a q>max(3,2/(1−γ)) in polynomial case (log r in exponential harmless). Then q^m L² bounded and geometric low contribution same. Thus random local coefficients can be handled with unconditional second moment and suitable uniform locality. Actual effective law still must furnish that operator bound; scalar typical energy or per-face moments alone insufficient.

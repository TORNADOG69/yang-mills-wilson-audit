# Dyadic-scale hole filling for rough harmonic curvature fields in four dimensions

## Scope and result
Uniformly elliptic selfadjoint finite-range curvature form A on 4D raw plaquette cochains, λI≤A≤ΛI, interaction range r0 fixed (or first moment uniformly bounded with suitable collar). Closed g with δ A g=0 weakly in interior cubical domain. No pointwise Green/Hölder regularity or small perturbation assumed. There is q<1 such that restriction of harmonic fields across a fixed scale ratio contracts ENERGY by q, by a controlled shell potential on the 4D cubical annulus. Combined with previous uniform Hilbert-Schmidt first restriction, the centered Gaussian conditional mean energy on core of radius r inside original harmonic radius R obeys C(r/R)^α (with range cutoff), enough to make averaged mean nuisance small by a large fixed guard ratio. This is a genuine rough local Gaussian/harmonic acceptance theorem, not actual RG coefficient claim. Exponential locality treated by small-force truncation in expectation, not a deterministic nonlocal restriction assertion.

## 1. Quantitative shell potential by gluing rectangular absolute potentials

Take integer R sufficiently large. Outer cube B_{4R} in lifted Z⁴, shell Aplus=B_{4R}\interior(B_{floor(R/2)}), cubical subcomplex including inner/outer boundary cells. Cover by eight rectangular slabs
U_{i,s}={x∈B_{4R}: s x_i ≥ floor(R/2)}, i=1..4, s=±.
Opposite slabs for one axis disjoint. All other finite intersections are rectangular boxes with side lengths comparable R (including triple and quadruple), hence contractible, vertex count≥cR⁴. Nerve is join of four two-point sets S⁰, homeomorphic S³; H²(nerve;R)=0. Shell geometric realization is cubical annulus homeomorphic S³×interval, so H¹=H²=0. Cells align integer cube boundaries. Assume g closed on the full outer cube; its restriction closed on every slab.

For each i (index the eight slabs), choose absolute-cubical Coulomb potential u_i on U_i with d1 u_i=g and d0* u_i=0, as in previous harmonic HS note. Absolute Hodge floor on rectangular 1-forms ≥cR^-2 (one degree1 interval factor positive, remaining vertex factors Neumann), hence
||u_i||_{ℓ²(U_i)}≤ C R ||g||_{ℓ²(U_i)}≤C R E,
E=||g||_{ℓ²(Aplus)}.
On overlap U_i∩U_j, u_i−u_j closed 1-form, contractible rectangle H¹=0 gives scalar potential f_ij with d0 f_ij=u_i−u_j. Choose mean-zero on overlap, f_ji=−f_ij. Ordinary scalar Poincare on rectangular vertex product gives
||f_ij||₂≤C R ||u_i−u_j||₂≤C R² E.
On each triple overlap, c_ijk=f_ij+f_jk−f_ik constant since d0 zero. Its magnitude bounded by overlap cardinality^-1/2 times sum of scalar norms, ≤C R^-2· R² E=C E. Alternating constants c form nerve 2-cocycle (δc=0 on each nonempty quadruple by telescoping). Since H² nerve zero, choose alternating edge constants a_ij with δa=c, using fixed finite linear right inverse so |a_ij|≤C E. Replace f_ij by f_ij−a_ij. Then exact cocycle f_ij−f_kj=f_ik on triple overlaps, derivative unchanged and ||f_ij||≤C R² E (constant adjustment times sqrt overlap count ≤C R² E).

Glue on middle shell A_mid={R≤||x||∞≤3R} as cubical annulus. Take discrete smooth partition λ_j on its vertices subordinate to slabs with margin: e.g. nonnegative smooth functions ψ(s x_i/R) zero for argument≤3/4, positive/equal1 at ≥1, divide by finite sum (≥1 since max coord≥R). Then λ_j≥0, sum1, nearest difference≤C/R, and nonzero at either endpoint of a unit edge implies both endpoints lie in U_j for large R (support margin from threshold R/2). On vertices of U_i∩A_mid set b_i=Σ_j λ_j f_ij, term0 where λ_j0, f_ii=0. Cocycle on triple intersections yields b_i−b_k=f_ik on common vertices. On an edge lying in U_i, each term of d0 b_i bounded via
d(λ_j f_ij)=λ_j shifted · d f_ij + (d λ_j) f_ij
with usual endpoint choice. Terms involving nonzero λ at either endpoint are defined on overlap by margin. Thus finite sum
||d b_i||₂≤C R E + C R^-1 R² E≤C R E.
Every edge/face in A_mid is contained in some slab: take a vertex with max signed coordinate≥R, all other vertices of that unit cell retain signed coordinate≥R−1≥R/2. Define u_shell on each such edge by u_i−d b_i, consistent across overlaps because d(b_i−b_k)=u_i−u_k. On each face d u_shell=g using containing slab. Norm over shell bounded by finite sum:
**||u_shell||_{ℓ²(A_mid)}≤C R ||g||_{ℓ²(Aplus)}.**
All constants independent R. Small R below fixed margin not needed for asymptotic; adjust scale threshold. This is the quantitative annulus right inverse without invoking an unproved discrete annular Hodge floor.

## 2. Gauge-adjust whole-cube potential to use only shell norm

Whole B_{4R} contractible, choose any potential u_full with d1u_full=g (previous absolute potential is one). On A_mid, u_full−u_shell closed 1-form. Since cubical annulus A_mid has H¹=0 (deformation retract S³), it equals d0 b for scalar b on its vertices. Extend b arbitrarily to all outer cube vertices (no quantitative bound on extension is needed). Replace u_full by u=u_full−d0 b_ext. Then d1u=g on whole cube by d1d0=0; on every shell edge u=u_shell exactly. u in inner region may be large; the test below uses its values only where cutoff changes.

Choose scalar smooth cutoff χ evaluated on cell centers, equals1 for ||x||∞≤1.5R, zero for ||x||∞≥2.5R, nearest differences O(1/R); derivatives support in middle shell with margin. For interaction range r0≪R and all incidence shifts, compact test χ_1²u supported safely inside B4R (1 denotes edge multiplication, 2 face). Exact d1(χ_1² u)=χ_2² g+2χ_2 B_χ u+C_χ u with B_χ coefficients signed χ_edge−χ_face, C_χ squared difference; supported where local χ changes, hence only shell u values, and operator norms O(1/R),O(1/R²). Thus
||B_χ u||≤C R^-1||u_shell||≤C E,
||C_χ u||≤C R^-2||u_shell||≤C R^-1 E.
Weak harmonicity ⟨Ag,d1(χ_1²u)⟩=0 gives
⟨Aχ_2g,χ_2g⟩ = −2⟨χ_2Ag,B_χu⟩−⟨Ag,C_χu⟩+⟨[A,χ_2]g,χ_2g⟩.
Each pairing's nonzero coordinates in middle transition shell, and A row neighborhood still inside Aplus for sufficiently large R. Restricted ||Ag|| on those coordinates ≤Λ||g||_{Aplus}=ΛE (extend remaining g by zero for those rows). [A,χ_2] supported only interacting pairs where cutoff differs, both inside Aplus by finite range and margins, norm≤C/R from uniform row/col first distance moment (for fixed range and bounded coefficients automatic). Hence absolute RHS ≤C E². Coercivity λ gives
λ||g||²_{B_{R/3}} ≤ λ||χ_2g||² ≤ C ||g||²_{Aplus}.
Use B_{R/3} rather than touching B_{R/2} to make face sets strictly disjoint, avoiding shared inner-boundary cells. Since Aplus disjoint from that inner cube,
||g||²_{B_{R/3}} ≤ C' (||g||²_{B_{4R}}−||g||²_{B_{R/3}}).
Thus **||g||²_{B_{R/3}} ≤ q ||g||²_{B_{4R}}, q=C'/(1+C')<1.**
Uniform contraction across fixed radius ratio approximately12, with rounding collars absorbed (one may use ratio16 conservatively). Constants depend ellipticity and uniform first distance moment/range margin, NOT R or coefficient roughness. No Caccioppoli bound on u inside needed, and no cost for gauge extension. This topological hole-filling uses H¹,H² of shell zero in dimension4; higher/lower dimensions where shell has relevant cohomology need separate treatment.

## 3. Iterate restriction and combine with Hilbert-Schmidt first shell

For concentric boxes of outer radius R_big and core radius r≥C r0 (nondegenerate), choose integer sequence shrinking by fixed factor≥12 (make scale rounding conservative, e.g. factor16) until comparable r. Each restriction harmonic space norm squared contracts by same q. Monotone restriction at end. Thus
||g||²_{B_r} ≤ C ((r+C r0)/R_big)^α ||g||²_{B_Rbig}
for α>0 determined by q and ratio. This is a deterministic energy decay of harmonic curvature interior as fraction of outer box, NOT pointwise regularity. Compatible with rough checkerboard singular solutions: their energy still decays positive power on small interior balls.

Prior rough-harmonic-restriction-HS note proves Hilbert-Schmidt norm of restriction from B_Rbig to fixed inner fraction B_{Rbig/2} uniformly C by three Caccioppoli approximation shells. For centered Gaussian mean curvature covariance op≤C0 within harmonic outer space, first restrict to that fraction giving E||g||²≤C. Then deterministic energy contraction further to r:
**E||g||²_{B_r} ≤ C ((r+C r0)/R_big)^α.**
Alternatively combine op norm with Hilbert-Schmidt norm directly. For random rough local coefficients with only unconditional second-moment bound, use previous fixed potential/increasing-gap recurrence to get E outer-fraction energy≤C, then same deterministic hole-filling pointwise for each realization. This is the requested extra guard-ratio suppression: core radius comparable L, original active guard radius GL, large fixed G yields O(G^-α) averaged mean energy (provided box and range margins fit). No per-history pointwise Green needed. True actual nonlinear source still requires effective covariance/harmonic premises.

## 4. Exponential locality via truncated harmonic particular, not deterministic full nonlocal assertion

For centered Gaussian mean under exponentially local A (or prior random-coefficient uniform row envelope with second moments), truncate A at range r0=C_N log R_big as in HS note. Tail forcing relative particular g_p has E||g_p||²≤R_big^-N for arbitrary fixed N choosing C_N large: deterministic/conditional covariance row-HS trace L⁴e^-2α0r0; random correlated case exponential row envelope gives extra polynomial r0³ only. A_trunc SPD, first distance moment uniform, and harmonic g_h=g−g_p in outer region. Apply HS and deterministic hole-filling to g_h with shell margins R≫r0 (constants uniform via first moment in commutator and same ellipticity). Then
E||g||²_{B_r} ≤ C ((r+C r0)/R_big)^α + C R_big^-N.
For r≫logR_big, desired guard-ratio power; smaller core bound at r'=C logR_big. This is averaged estimate, not a deterministic restriction bound for full infinite-range harmonic fields without far input. Weighted polynomial locality similarly choose tail/truncation scales where previous covariance/tail estimates give small energy; hole-filling only down to above truncation radius, no claim beyond.

If actual nonlinear force defect particular field energy merely O(1), harmonic contribution suppressed by guard ratio but unsuppressed O(1) error remains; for nuisance o(1) need actual defect energy small (e.g. microscopic nonlinear scale under separately verified conditions). Deterministic/history mean shifts also separate unless unconditional second moment controlled.

## Next task
Use this guard-ratio averaged mean suppression in distributed effective Gaussian contact lower/upper where original scale core is smaller fixed fraction of conditional exterior block. It supplies a tunable power with large fixed guard ratio even rough local A, but coefficients/density/source calibration of actual crossed effective law remain unproved. Independent audit requested.

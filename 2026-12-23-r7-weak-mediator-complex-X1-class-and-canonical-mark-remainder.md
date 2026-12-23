# Weak mediator analytic X1 class: uniform complex strip, canonical coupling and quadratic marked remainder

23 December 2026. Actual vertex-mediated positive label class with weak incidence factor a=1+ψ, ||ψ||∞≤δ, t(z)=1+ε u_z, u_z∈[0,1], βε≤B fixed. Strengthens real quasi-local polymer representation to uniform holomorphic group/energy strip and derivative norms. Canonical coupling extraction makes mediator correction quadratic in scaled coupling width on locally small-field contour, with explicit exterior buffer caveat. No generic H* gap implication.

## 1. Normalized complex single-label measure and exact strip width
Complexify SU(2) to SL(2,C), E(U)=1−tr(U)/2 analytic (real on SU2). Write w(U)=e^(−β E) b(t), t=βε E, b(t)=Σ_z π_z e^(−u_z t). For any complex t with |Im t|≤θ<π, phases of summands lie in arc length≤θ. Rotate by midpoint of arc; real part of sum ≥cos(θ/2) Σ π_z e^(−u_z Re t). Thus b nonzero and normalized complex label measure
 π_t(z)=π_z e^(−u_z t)/b(t)
has total variation norm ≤sec(θ/2), independent Re t and π. Holomorphic in open strip, log b branch continuous from real positive (strip simply connected). For compact labels same integral argument.

Explicit group strip: polar U=P V with V∈SU2, P positive det1, eigenvalues e^±r, P=cosh r I+sinh r n·σ, V=v0 I+i v·σ, real quaternion coords v0²+|v|²=1. Then tr(U)/2=cosh r v0+i sinh r n·v, so |Im E(U)|≤sinh r. For complex fine links with ||U_e||op,||U_e^-1||op≤e^η, any plaquette product has polar parameter r≤4η. If B>0 and choose η≤(1/4)arsinh(π/(3B)), then |Im t_p|≤B sinh(4η)≤π/3; TV≤2/sqrt3. Choose strict smaller η for analytic open margin. If B=0 labels no gauge dependence. This does not bound e^(−β E) itself uniformly (baseline action extensive), only normalized label correction as required. Left/right complex group perturbation in smaller link strip gives fixed Cauchy radius in Lie directions (norm exp perturb controlled), independent beta, since B fixed.

## 2. Holomorphic incidence polymer norm
For arbitrary independent t_p in strip |Im t_p|<θ (Re unrestricted), integrate labels as in prior note: exact correction Z_med(t)=E_{prod π_t,ν} ∏_{incidence}(1+ψ). For complex measures expectation algebraic finite integrals; independence remains. Expand connected incidence edge polymers γ with weight z_γ(t) holomorphic depending on touched plaquette t_p. Each touched vertex label positive prior norm1; each plaquette label TV≤cθ=sec(θ/2). Number touched plaquettes ≤|γ|, so
 |z_γ(t)|≤(cθ δ)^|γ|.
Graph degree Δ=24, connected edge-set count rooted vertex ≤Δ^(2m). Choose fixed κ>0 and δ with Δ² cθ δ exp(2+2κ)≤1/4. Then KP condition uniform COMPLEX strip as prior (a(γ)=|V(γ)|≤2m). Cluster log converges normally on compact parameter subsets, equality to exact correction analytic near δ=0 and continuation by convergence, zero-free correction within strip (standard abstract polymer KP). Group by gauge plaquette footprint X, retain cluster sizes if desired; 
 sup_p Σ_{X∋p} e^(κ'(|X|+diam X)) sup_t |Ψ_X(t)| ≤ C δ
for Ψ_med=−log Z_med=ΣΨ_X, κ'>0 fixed small. All constants beta/volume independent, sup includes product strip t variables. Spatial footprint diameter bounded by incidence total edges. On real gauge variables original vertex-mediated law remains positive and PSD transfer termwise; analytic polymer representation alone not used to infer RP.

Cauchy in independent t_p disks of radius r0=θ/4 on smaller strip |Im t|≤θ/2 gives first/second derivatives per cluster bounds C/r0^k sup, repeated derivative factorial as usual. In particular uniform Hess matrix absolute row/column sums and spatial tails:
 sup_p Σ_q |∂_p∂_q Ψ_med(t)| ≤C δ,
 sup_p Σ_{q:dist(p,q)≥R} |∂_p∂_q Ψ_med(t)|≤C δ e^-κ'' R.
Indeed each contributing cluster includes p,q, multiply rooted norm by |X| and distance weight absorbed spare exponential. Same for higher fixed derivatives with summed other indices and factorial-dependent Cauchy constants. In group link-strip coordinates derivatives on smaller η strip likewise analytic by composition t(U), bounded sup Cauchy in each affected link Lie parameter; rooted norm survives finite incidence multiplication and |X| factors. This verifies actual analytic X1-style small interaction norm for explicit weak mediator class. Not general complex gauge action or marked source cluster with arbitrary density.

## 3. Canonical coupling extraction and quadratic remainder in width
Effective gauge action
 S(E)=β Σ_p E_p −Σ_p log b(t_p)+Ψ_med(t), t_p=βε E_p.
At all plaquette t=0, homogeneous isotropic mediator gives ℓ=∂_{t_p}Ψ_med(0) independent p (finite rectangular torus still orientation permutations may not be global symmetry if unequal sides; then orientation-dependent ℓ_p constant within each orientation, allowed canonical per orientation; cubic symmetric torus ℓ common). |ℓ|≤Cδ. Single-site derivative −log b′(0)=bar u=∫u π. Canonical coefficient β_c,p=β[1+ε(bar u+ℓ_p)]. Equivalently differentiate original fully integrated label weight at E=0: β_c,p=β E_prior[t(z_p)] where prior includes corner factors and zero gauge energy, hence β≤β_c≤β(1+ε) exactly. This is correct canonical coupling, not merely independent mixture slope if mediator present.

Mediator correction remainder after subtract constant and linear tangent globally:
 R_med(t)=Ψ_med(t)−Ψ_med(0)−Σ ℓ_p t_p.
Taylor along straight 0→t within smaller strip, use row/column Hess bound Schur:
 |R_med(t)|≤C δ Σ |t_p|² =C δ ε² Σ |β E_p|².
Single plaquette class remainder −log b(t)−bar u t similarly O(Σ|t|²), coefficient O(1) not δ. Thus GLOBAL unmarked small-polymer norm is Oδ, first energy derivative Oδβε, second Oδ(βε)², and after canonical extraction on weak-field configurations mediator part genuinely quadratic in coupling width. On microscopic complex Gaussian energy contour Σ|β E|≤CL4 K, obtain upper Cδ ε² L8 K² if all relevant variables small or dealing with full finite local chart action.

## 4. Conditional exterior buffer needed for local marked insertion
Actual conditional action holds exterior U fixed; only incident plaquettes A vary with active links (others passive fixed). Nonlocal Ψ_med clusters may connect A with arbitrarily distant fixed plaquettes. Subtract outside constant at t_A=0. Define local canonical-subtracted mediator correction
 R_{A,ext}(t_A)=Ψ_med(t_A,t_ext)−Ψ_med(0,t_ext)−Σ_{p∈A}ℓ_p t_p.
Taylor active variables:
 |R_{A,ext}|≤Σ_A |t_p| |∂_p Ψ_med(0,t_ext)−ℓ_p|+Cδ Σ_A |t_p|².
Compare derivative at exterior to all-zero by straight interpolation of fixed t_ext (real, bounded |t_q|≤2B). Hess decay gives, if fixed exterior plaquettes within distance r of A satisfy |beta E_q|≤K,
 sup_{p∈A}|∂_p Ψ_med(0,t_ext)−ℓ_p|≤Cδ(ε K + B e^-κ'' r).
Thus on actual complex local contour with Σ_A |beta E_p|≤CL4K,
 **|R_{A,ext}|≤C δ ε² L8 K² + C δ ε B L4 K e^-κ'' r**.
The ε² L4 K² near-exterior linear term absorbed first. Choose buffer r≥C log(1/ε) (or logβ with ε lower enough; if ε=0 correction zero) so remote term same quadratic order. If ε extremely tiny, r may exceed available padding; alternatively retain explicit remote term. Annealed #36 for mediator class controls good buffer probability by union selected faces; r=O(logβ) negligible relative L=beta^small for typical ε polynomial. No need actual labels conditional tails.

Without buffer, exterior-induced linear slope depends on fixed t_ext; only O(δ ε Σ_A β|E|) bound, not Oδ ε². This is substantive: canonical extraction around all-zero does not remove arbitrary exterior-dependent local class slope. One can choose boundary-dependent canonical coefficients instead, but then common reference/projection comparisons require tracking these variations. Retaining full labels is prior alternative with exact local weighted Wilson.

## 5. Actual marked contour use and scalar comparison
For conditional interpolation from canonical Wilson action to full mediator annealed effective action with SAME observed likelihood/C, real tail coercivity survives exactly: differentiate S(E) with respect to any real varied E_p given remaining values, derivative β E_label[t(z_p)|all E]∈[β,β(1+ε)]. Hence difference conditional local action from value at E_A=0 between βΣ_A E and β(1+ε)Σ_A E. Canonical coefficients in same interval; convex interpolation inherits lower/upper. Conditional good competitor and old outer-tail estimates apply. On local holomorphic contour (A variables small t, exterior real), base class remainder O(ε² L8K²), mediator extra R_Aext above. If these o(1), uniform relative Gaussian contour/zero-free for bounded-density marks as before, or deform actual insertion ΔS separately to bound actual width-proportional mark difference. Insertion of mediator correction alone after canonical extraction has bound O(δ ε² L8K² + δε L4K e^-κr) on main/side contour, normalized absolute mass C; compact real tail bound O(δεβ L4) (via first derivative row bound and active t max) times superpoly. Thus actual marked derivative correction quadratic in ε times δ UNDER buffer, not merely Oδ unmarked. Single-site class part independently Oε². For complex source J on fixed bounded-density mark disk, integrate interpolation and Cauchy actual log difference as prior. No full conditional source analytic radius for sharp marks or rough passive data.

This establishes actual analytic small-polymer class membership with explicit strip and width-dependent local mark correction for weak mediator family. It does not prove robust gap of base homogeneous class at fixed beta_B, actual RG action membership, source contacts at physical scale, or any generic H* implication. All label/corner interactions fixed homogeneous family, canonical extraction as specified. No continuum mass gap.

## 6. Alternative boundary-adapted canonical slope (no buffer, different reference)

For fixed exterior t_ext choose local coefficients beta_p(C)=∂_{E_p}S(0_A,E_ext), p∈A, rather than all-zero homogeneous beta_c,p. Exact positive posterior gives beta_p(C)∈[beta,beta(1+ε)], and difference from homogeneous canonical slope ≤C δ beta ε (only mediator dependence on exterior). Then subtract exact exterior-constant and this local linear tangent: mediator remainder ≤C δ Σ_A |t_p|² with no buffer mismatch, base mixture remainder likewise OΣ|t_p|². Thus local conditional holomorphic contour with this boundary-adapted canonical inhomogeneous reference is possible on good fine chart even with rough far exterior; it is h-independent given C and has exponentially quasi-local dependence on exterior via Hess tails. But this is NOT same homogeneous global action: slope varies with C, and comparing/dropping it requires explicit width-proportional local-history insertion (or truncate exterior dependence with controlled tail). For actual RG handover demanding fixed homogeneous coupling, prior buffer or equivalent argument remains necessary.

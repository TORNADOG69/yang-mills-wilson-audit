# R7: sparse even-star signed Ising and local representation controls

December 23, 2026. **Continuum gap and physical source-marked connected response remain open.** Exact sparse star reduction and the conditional long-range neutral counterexample independently reviewed; the representation and heat-time lemmas are finite-cutoff only. Source-conditioned posterior mixture and Fisher criterion are exact candidate tools, not an actual Wilson uniform bound. Any new candidate proof must control the interacting source-marked connection with correct normalization, not just an auxiliary sign network or an unmarked prior.

# Exact all-irrep electric sandwich bound, random heat times, and neutral linked-product limitation

Status: rigorous local operator recoupling inequality for heat-kernel and Wilson electric transfer at arbitrary positive times/couplings, with fused registered-source norm control in electric reference. Includes quantitative bounded-crossover single-plaquette activity and exact obstruction to multiplying those activities without linked scalar subtraction. No full interacting source-relative contraction, no continuum-gap claim. Complements the literature scout's random-time/annulus note (not duplicating its disk bounds).

## 1. Exact one-edge intertwiner identity (all irreps, no recoupling multiplicity)

On L²(SU2) let K be a positive central convolution operator with scalar eigenvalues r_n≥0 on highest-weight n Peter–Weyl subspaces (dimension d_n=n+1 each irrep). For heat kernel with generator Δ/2 on unit S³, r_n(t)=exp[−t C_n], C_n=n(n+2)/2=2j(j+1) with j=n/2. For normalized Wilson kernel, r_n=I_{n+1}(β)/I_1(β), r_0=1, 0≤r_n≤1. K commutes with right and left regular group actions. Consider the auxiliary irrep V_l and the unitary pointwise multiplication W_l on L²(G;V_l):
 (W_l f)(U)=D^l(U) f(U).
Let right regular action R_g f(U)=f(Ug). Then exact conjugation
 W_l^* R_g W_l f(U)=D^l(g) f(Ug).
Hence W_l^* K W_l is the same central multiplier r_m on the total coupled right representation R⊗D^l. It COMMUTES with original K because K central on R and independent of ancilla. On original n Peter–Weyl sector the possible total irreps m are precisely n⊗l fusion labels, |n−l|≤m≤n+l and n+l+m even. Thus the positive operator
 (K^{1/2} W_l K^{1/2})^* (K^{1/2} W_l K^{1/2})
   = K^{1/2} W_l^* K W_l K^{1/2}
has exact scalar eigenvalues r_n r_m in those joint sectors, and
 **s_l(K):=||K^{1/2} W_l K^{1/2}|| = sqrt(sup_{m∈n⊗l} r_n r_m).**
All relevant sectors occur (right irrep n with left multiplicity d_n). This is an exact equality, not a bound multiplied by dimension/intertwiner counts. For inverse-oriented multiplication W_l^*, the sandwich is adjoint and has same norm.

For heat time t, minimize C_n+C_m over n+m≥l and allowed parity; convex monotone Casimirs give min at n=floor(l/2), m=ceil(l/2) (sum exactly l, hence fusion allowed). Therefore
 s_l(t)=exp[−t(C_floor(l/2)+C_ceil(l/2))/2].
For Wilson r_n decreases in n: Bessel ratio I_{n+1}/I_n is expectation of x∈[-1,1] with density proportional e^{βx}(1−x²)^{n−1/2} by integrating derivative of (1−x²)^{n+1/2}; positive and <1. Thus max product occurs with n+m=l (for any larger sum choose n'≤n,m'≤m with n'+m'=l, still admissible), so
 s_l(Wilson)=sqrt(max_{0≤n≤l} r_n r_{l−n}).
In particular s_1=√r_1; s_2²=max(r_2,r_1²). No unproved Bessel log-concavity needed. For any l>0 s_l≤√r_1 since one of n,m nontrivial. For l odd the coupled parities opposite, consistent with the electric odd-edge argument below.

## 2. Exact plaquette operator inequality at nonuniform heat times

On a spatial slice graph use tensor product electric operator K_all=⊗_e K_e with arbitrary central multipliers per link. Gauge-invariant electric transfer includes projection onto local gauge invariants; each central K_e commutes with corresponding independent left/right transforms, hence K_all commutes with gauge projection. Multiplication by gauge-invariant normalized plaquette class function φ_l(U_p)=χ_l(U_p)/d_l also preserves this subspace. It is enough to bound unrestricted Hilbert operator; projection cannot enlarge norm.

View φ_l as normalized trace over one auxiliary V_l of ordered product W_l(U_e) or adjoint for the four oriented distinct links e of p. Other link factors are spectators, each K norm≤1. Since K_e acts only on its link and commutes with other W operators (though common ancilla matrices need not commute with each other), one can factor the sandwiched product exactly inside normalized partial trace:
 K_all^{1/2} M_{φ_l} K_all^{1/2}
 = spectator K ⊗ (1/d_l) Tr_{V_l} [ordered product_{e∈p} K_e^{1/2} W_l(U_e)^{orientation} K_e^{1/2}],
where spectator notation simply means commuting unaffected tensor factors. Normalized partial trace has operator norm≤1 as map (average diagonal compressions in orthonormal ancilla basis). Submultiplicativity then gives
 **||K_all^{1/2} M_{φ_l} K_all^{1/2}|| ≤ ∏_{e∈p} s_l(K_e).**
This uses full nonabelian intertwiner structure but no branching factor d_l^4. At nonuniform heat times it equals bound exp[−(C_floor+C_ceil) Σ_{e∈p}t_e/2]. For l=1 fundamental, e^{−(3/4)Σ t_e}; actual Wilson homogeneous K gives r_1². This also follows directly from parity: multiplication by odd l flips representation center parity on each of four links, so input parity pattern maps to its complement, orthogonal domain/range blocks, one odd representation per edge across sandwich. The all-irrep one-link identity is strictly stronger.

This applies conditionally to the actual positive random-heat-time representation from Hartman–Watson/Hariya as reconstructed by literature scout (r_n=E_prior e^{−C_n T}). For each fixed collection of electric times, inequality is deterministic. Alternatively directly use the averaged Wilson electric convolution above. IMPORTANT: E[K_t^{1/2} M K_t^{1/2}] is generally not equal to (E K_t)^{1/2} M (E K_t)^{1/2}; no such random-time factorization is used. Time marginal in full Wilson joint law is Z(T)-tilted, so one cannot average conditional operator bounds as if all paths/sources fixed independently of T. The direct Wilson multiplier inequality sidesteps that issue for one electric factor.

## 3. Quantitative local magnetic activity, not linked convergence

Normalized Wilson plaquette W_β(U_p)=Σ_{l≥0} d_l² r_l φ_l(U_p) with l=0 coefficient 1. The single-plaquette sandwiched nonconstant operator has bound
 a_sand(β) = Σ_{l≥1} d_l² r_l (max_{0≤n≤l} r_n r_{l−n})²
for homogeneous electric Wilson K at same beta (four edge factors). Leading l=1 term 4 r_1³, much smaller than raw 4 r_1. At β=1, this term is ~.055430; l=2 ~.001175. Total rigorous rational interval .056611 < a_sand(1) < .056613. At β=2.5 interval .642596 < a_sand(2.5) < .642598. These are upper bounds for one local centered operator norm, not exact norm equality for the whole plaquette sum or a polymer weight.

Reproducible directed rational check: q=β/2 ∈{1/2,5/4}. Compute I_n via terms b_k=q^(n+2k)/(k!(k+n)!), recurrence b_{k+1}/b_k=q²/[(k+1)(k+n+1)]. Sum k=0..19 for lower, upper add b20/[1−q²/(21(21+n))]. Divide lower numerator by I_1 upper and upper by I_1 lower to bound r_n. For l=1..10 take max products of lower/upper ratios separately and sum d_l² r_l M_l². Tail l≥11: B_n=2q^n/(n+1)! bounds r_n for n>=6 by Bessel series and I_1≥q (exp[q²/(n+2)]<2); M_l≤r_ceil(l/2)≤B_ceil(l/2). Bound first tail term 12² B_11 B_6², multiply 8/7 since successive terms ratio≤1/8 (B decreasing, d² product ratio q(l+2)/(l+1)²≤1/8 at l≥11). Rational tail <1.30e−20 (β1) and <1.84e−11 (β2.5). Exact bounded rational arithmetic verifies stated intervals. At beta≈1 this is close to a naive reciprocal plaquette-neighbor count, but there is no justified criterion that converts this particular sandwiched norm to a connected polymer probability; at β2.5 it is not even small in that crude sense.

## 4. Actual fused registered polynomial operator bound and normalization distinction

Use fixed P_q finite Peter–Weyl expansion and coefficient norm A(P) from preceding note (pinned #64 SectionData, abstract D_e). For each normalized matrix coefficient sqrt(d_n) D^n_{ab}, the multiplication operator is sqrt(d_n) times an ancilla matrix compression of W_n; hence one-edge sandwich norm≤sqrt(d_n) s_n. For a product basis coefficient on distinct edges factor exactly. Summing all coefficients yields
 **||K_all^{1/2} M_P K_all^{1/2}|| ≤ Σ_{n,α,β}|C_{n,αβ}|∏_e sqrt(d_{n_e}) s_{n_e}(K_e).**
This is uniform in spectator slice size and accommodates arbitrary actual fused source labels. For a gauge-invariant Haar-mean-zero P supported in a nonwrapping spatial subgraph of the lattice, each surviving label support is nonempty and has no degree-one vertex. On the ordinary nonwrapping lattice it contains a cycle of length>=4, thus >=4 nontrivial edges. Homogeneous Wilson s_n≤sqrt(r_1) for n>0 gives bound ≤r_1² A(P). For unequal heat lower t0 analog ≤e^{−3t0} A(P). This specialization requires a spatial-slice polynomial or an explicitly decomposed slab insertion; the actual #64 P includes temporal links in its fixed physical stencil, so cannot assert it automatically without slab decomposition. General fused coefficient bound applies to the links where independent electric multipliers actually act; it does not grant such multipliers on all arbitrary temporal/source links.

In the electric-only reference with vacuum constant 1, normalized source excitation ||K^{1/2}P||²=Σ|C|²∏_e r_{n_e}; this is exact and positive for finite β. The previous bound can be compared to it by weighted Cauchy–Schwarz with finite constant
 (Σ_{n,α,β}∏_e d_n s_n²/r_n)^{1/2}
on fixed cap support; uniformly finite on any compact β interval bounded away from zero. Also the prior polynomial-in-beta local Wilson variance estimate controls A(P) relative to actual LOCAL std dev with only polynomial overhead. Neither is the actual interacting filtered near-forecast or same-period reference. No identification or lower bound for that denominator is claimed.

## 5. Linked simultaneous insertions: exact fused boundary bound and scalar obstruction

One cannot multiply the above single-plaquette sandwiched bounds when many magnetic factors share the same electric heat on a link. Concrete check: take fundamental φ_1(p)=χ_1(p)/2, and two identical plaquette insertions. As heat time t→∞, K→constant projector P0; P0 M_{φ_1} K ... single centered expectation zero, but
 P0 M_{φ_1²} P0 = (E_Haar φ_1²) P0 = (1/4) P0,
while product of two individual sandwich upper bounds e^{−6t}→0. Exact local fusion χ_1²=χ_0+χ_2 generates the scalar. Thus multiplicative damping would be false even for two insertions, and shared links of distinct plaquettes likewise admit a fused singlet. The elementary Haar vacuum subtraction works here: φ_1²−1/4=3φ_2/4, so its sandwich norm is ≤(3/4)[max(r_2,r_1²)]². But this is electric Haar subtraction, not the interacting connected-source subtraction across all support polymers.

There is an exact product bound without double-counting heat using only the TRUE fused center parity boundary: for product M=∏_{p∈A} M_{φ_{l_p}}, define E_odd={e:Σ_{p incident e} l_p odd} (with multiplicity of insertions). M flips center parity on those edges and preserves it on others. Decompose full Hilbert into parity patterns; output pattern for each input uniquely XOR E_odd, mutually orthogonal blocks, ||M||≤1. Therefore
 ||K_all^{1/2} M K_all^{1/2}||≤∏_{e∈E_odd} sqrt(r_1(e)).
This holds for arbitrary overlapping magnetic factors simultaneously. It is weaker when E_odd empty (closed even surfaces, e.g. cube boundary), where scalar fusion may transmit without an odd electric Casimir. The full fused spin-network expansion of a centered product could restore nontrivial-link s_n factors termwise, but its coefficient norm grows with connected support and no intermediate-beta uniform estimate is obtained. Disjoint link components factor exactly, permitting cancellation of independent spectators; intersecting components are the genuine linked problem. Need connected-source subtraction BEFORE absolute values to cancel scalar vacuum factors, not generic multiplication of one-plaquette activities. Random-time short-cluster rarity only helps where such support permits separate heat allocation; it cannot suppress the invariant scalar fusion directly.

## 6. Exact cylinder check and remaining scope

For a slab consisting solely of temporal heat plaquettes with arbitrary per-link times, integrating temporal vertical links is the gauge projection of the product central electric kernels. Invariant spin networks are eigenvectors with eigenvalue ∏_e e^{−t_e C_{n_e}}, independent of intertwiner multiplicities. This extends the literature one-annulus check to arbitrary fixed fused spatial network; without magnetic insertions there is exact neutral kinetic attenuation (smallest nontriv nonwrapping cycle has four fundamental labels). For a nonbranching cylinder extruding a fixed fundamental plaquette along a simple path in its two perpendicular directions, side area 4L and two normalized fundamental caps; exact distinct-face connected sphere monomial has weight r_1^{4L}/4 (signed replica factor×2), consistent at leading beta with the earlier 1/1024 cube coefficient. Such simple path classes are summable at beta<=2.5 (branching <=3 per perpendicular plane step and r_1≈.5072 giving 3 r_1^4<.2). This does not justify summing *all* Wilson spin foams or isolating a true positive tube probability; branched/intersecting surfaces and spatial magnetic factors are the actual missing terms.

Concrete next falsifiable assignment: derive a linked connected expansion using the exact all-irrep sandwich only once per electric slice and a fused magnetic support norm after subtraction of all scalar vacuum networks in that slice, with source boundary labels from §4. Quantify whether the resulting component activity plus temporal branching admits a convergence bound at beta≈1 and through 2.5; check same-plaquette double-insertion scalar obstruction and cube normalization. Neither small local operator norm nor random-time rarity alone gives this expansion or physical reference comparison. No continuum claim.

## 7. Actual marked posterior heat-time envelope for fixed labels

The random-time representation can be used safely for the deterministic local norm envelope, without treating the time marginal as iid. For fixed U, posterior T_p independent with density K_t(U_p)η̃_β(dt)/W_β(U_p). Put κ_l=(C_floor+C_ceil)/2, so s_l(t)=exp(−κ_l t). Use K_t(U_p)≤K_t(I)=Σ_{n≥1}n² exp[−(n²−1)t/2], Wβ(U_p)≥e^(−β)/z0, η̃=e^(−t/2)Θdt/I1, z0=2I1/β. Exact Hartman–Watson transform and Tonelli give
 E[s_l(T_p)|U] ≤ min(1, (2/β)e^β Σ_{n≥1} n² I_{sqrt(n²+2κ_l)}(β)).
At β∈[1,2.5], l≥16, ν=sqrt(n²+2κ_l)≥l/2 and ν≥n/2+l/4. Bessel series upper I_ν(β)≤(β/2)^ν exp[β²/(4(ν+1))]/Γ(ν+1), Stirling lower Γ≥(ν/e)^ν, implies I_ν≤C(8/l)^ν. Therefore E[s_l(T_p)|U]≤C'(8/l)^(l/4) by summing n²(8/l)^(n/2), uniformly l≥16, all U in this crossover. For fixed small l>0, the scout's posterior short-time bound P(T<t0|U)≤p_short gives E s_l≤p_short+(1−p_short)e^(−κ_l t0) (or min of this and previous bound). For any fixed collection of distinct plaquettes with prescribed labels l_p, conditional independence of posterior times gives E[W prod_p s_{l_p}(T_p)]≤EW prod_p bound(l_p) for arbitrary W≥0 depending only on U (gauge invariance not required for this posterior identity). The same applies to independent copies with corresponding fields and posterior times. This is actual marked high-representation suppression for a FIXED deterministic sandwich envelope; it does not turn T-dependent recoupling amplitudes, optimized labels or conditional source forecasts into independent time factors. Nor does it suppress l=0 fused scalar labels. A linked connected expansion that uses each prescribed time only once and keeps these amplitude dependencies controlled is still missing.


---

# R7 random heat-time posterior ordering and even-star recoupling
Exact finite actual SU2 Wilson latent model, as established in 2026-12-23-r7-cycle-rank-annulus-and-random-heat-time.md. No physical-gap proof.

## 1. Sharp worst-field posterior time order
Write group angle θ∈[0,π], K_t(θ) SU2 heat kernel from identity for generator Δ/2 on unit S³. The radial angle diffusion has generator ½∂²+cotθ∂. On the open interval it is Doob sinθ-transform of ordinary Brownian motion killed at the two endpoints. (sinθ eigenvalue −1/2, so transform semigroup is e^{t/2}(sin y/sin x)q_t(x,y) w.r.t. dy.) Each transition density p_t(x,y) relative to its speed measure is TP2: p_t(x1,y1)p_t(x2,y2)≥p_t(x1,y2)p_t(x2,y1) for ordered x1<x2,y1<y2. Primary Karlin–McGregor, Coincidence probabilities (1959), Pacific J Math 9,1141–1164, https://msp.org/pjm/1959/9-4/pjm-v9-n4-p13-p.pdf; alternatively for killed interval Brownian the determinant is the noncrossing two-particle density by path reflection at first meeting; positive separate sin factors preserve TP2. Take x1→0 using heat kernel continuity (angle entrance), so p_t(x,y)/p_t(0,y) nondecreasing in y for x>0. K_t(y)=p_t(0,y) relative to radial Haar measure. For t2>t1, Markov semigroup gives
 K_{t2}(y)/K_{t1}(y)=∫p_{t2−t1}(0,dx) p_{t1}(x,y)/p_{t1}(0,y),
 nondecreasing in y. Consequently T posterior η̃_β(dt) K_t(θ)/W_β(θ) is monotonically likelihood-ratio ordered in θ, hence stochastically increasing. This establishes for every s≥0 and u0>0,
 E[e^{−sT}|U_p=g]≤E[e^{−sT}|U_p=I],    P(T<u0|U_p=g)≤P(T<u0|U_p=I).
No iid marginal-time assumption. By the exact Hartman-Watson Laplace transform, sharp worst-field Laplace bound
 M_s(β)= (2/β)e^{−β} Σ_{n≥1}n² I_{√(n²+2s)}(β).
In particular, for any fixed distinct plaquettes p and nonnegative s_p, product expectation conditional on all U (and averaged any positive U-dependent mark) is ≤∏ M_{s_p}(β). This applies independently to each replica's latent times too. If exact recoupling provides a nontrivial total-spin cost on each active plaquette, this is directly useful. No cost merely from parity.

## 2. Certified quantitative upper bounds at selected β
Since I_{√x}(β) is Laplace transform of positive Hartman-Watson density, log convex in x. For integer n and s with 2s integer, let m=floor√(n²+2s), k=n²+2s−m², d=2m+1. Then
 I_{√(n²+2s)}(β)≤I_m(β)^{(d−k)/d} I_{m+1}(β)^{k/d}.
Exact rational algorithm: choose Q=10^30. For β=a/b with integers a,b, upper numerator U_m=Σ_{r=0}^{16} ceil[Q a^{m+2r}/((2b)^{m+2r} r!(m+r)!)] + ceil[2Q a^{m+34}/((2b)^{m+34}17!(m+17)!)]. Tail factor2 is valid for β≤2.5 since next-term ratio ≤(2.5²/4)/[18(m+18)]<1/2. Find least integer V≥0 with V^d≥U_m^{d−k}U_{m+1}^k by binary search (V=U_m if k=0); then I_fractional≤V/Q. Sum n²V through n=30, add 1000 numerator units (10^-27) for tail: n≥31, I_ν≤I_n for ν≥n here by Bessel series gamma monotonic and derivative of log Gamma≥log(n−1)>log(β/2) (log convex), then n²I_n≤2n²(5/4)^n/n!, first n=31 contribution <2.37×10^-28 with ratio thereafter <.043. Lower numerator E=Σ_{r=0}^{24} floor[Q a^r/(b^r r!)] gives e^β≥E/Q. Final compare 2b(sum)/(a E) by exact rational arithmetic. Executed exact BigInt integer powers and sums for the grid. Conservative upper bounds:
 β=1: M_1.5<.313 (separate Q=10^24, n≤20 check), M_3<.115, M_4<.063, M_6<.021, M_8<.008, M_12<.0011.
 β=1.25: M_3<.155, M_4<.090, M_6<.033, M_8<.013, M_12<.0024.
 β=1.5: M_3<.195, M_4<.120, M_6<.049, M_8<.021, M_12<.0043.
 β=2: M_4<.180, M_6<.085, M_8<.042, M_12<.011.
 β=2.5: M_4<.239, M_6<.125, M_8<.067, M_10<.037, M_12<.021.
Bounds certified only listed β values; extension to interval can use numerator at upper β (monotone each Iν by series), denominator at lower β with sufficiently fine rational grid. Exact max M_s(β) need not be approximated by prior r_j and differs substantially.

## 3. Why even-star type1 parity does not force positive total SU2 Casimir
The heat averaging identity for any tensor of representation factors acted by the same SU2 element g is ∫K_t(g)ρ(g)dg=Σ_J e^{-2J(J+1)t} P_J, total spin projectors (including conjugate representations for appropriate orientation). For two same-oriented fundamental factors, ½⊗½ = 0⊕1, and invariant antisymmetric ε spans J=0 (pseudoreal conjugate fundamental gives similar). Hence twice the local fundamental charge does NOT alone force cost e^{-4t}; singlet remains exactly undamped. Concrete actual paired-Haar corner paths A,B independent SU2 Haar (two disjoint replica length-two transports) and X=A−B, which is replica-odd. Haar second moment gives
 E[X_ab X_cd] = ε_ac ε_bd,
 since E U_ab U_cd = ½ ε_ac ε_bd and mixed means vanish. This is nonzero singlet on each index pair. Note under swapping the two matrix factors both left and right antisymmetry combine to positive symmetry, so merely saying same-sign even-star factors are symmetric as a pair does not eliminate this singlet. The exact SU2 Haar contribution can carry replica-even propagation without positive total Casimir. This is a local algebraic obstruction to assigning e^{-4t} from even-star parity alone, not a full-lattice no-gap example. Need actual contracted source tensor projection killing every singlet or alternative cancellation.

Scale agent type1 coupling J_p=(β/2)Re[(A−B)(C−D)] with independent raw paired Haar corner paths A,B,C,D on one plaquette. E|A−B|²=E|C−D|²=2 and isotropy gives E(Re[(A−B)(C−D)])²=1, hence raw E J_p²=β²/4. Conditional disorder can include J near2β, e.g. A=C=I,B=D=−I and neighborhoods. Thus not possible to pointwise replace tanh|J| by small M_s: exact heat mixture conditions on independent times per original U,V plaquette, breaks simple linear Wilson log-coupling before time averaging, and unequal replica times can break swap symmetry. A fresh normalized tensor identity is necessary to multiply M_s along actual type1 connective paths. Current positive result is sharp posterior damping once a proven nonzero Casimir exists. No uniform neutral source contraction.


---

# R7: exact sparse even-star replica Ising reduction, lifted center constraints, and strong conditional obstruction

Dec 23 continuation. Actual independent SU(2) Wilson replicas on even bipartite periodic lattice, β in crossover [1.5,2.5]. Exact source-neutral sparse posterior graph, sharper than min-weight activated-plaquette hypergraph. Conditional long-range scalar counterexample, not annealed nondecay; actual neutral shear decay and continuum mass gap remain open. No repo writes.

## 1. Exact star grouping and source parity (general gauge-neutral source, not only locally center-even)

Each unoriented link has a unique even endpoint. The even star is the set of all links incident to that vertex, so even stars partition links. In prior Z4 orbit data C=(n,|q|,[M~]), link label k∈Z4 acts on pair by (U,V)→(−V,U) for +1. Choose arbitrary reference link in each even star v and write k_e=h_e+t_v mod4 with h_reference=0. This is a bijective reparametrization of labels; conditional on C,h, t_v have uniform Z4 reference independently before Wilson weights. Simultaneous shift t_v+2 multiplies BOTH replica links incident to v by −I, precisely local center gauge in each replica, independent of original link orientation. Thus any actual gauge-invariant single-replica f, and δ=f(U)−f(V), are invariant under t_v+2 at every v, so functions only of σ_v=(−1)^(t_v) conditional C,h. Shift all t_v+1 takes globally (U,V)→(−V,U); on bipartite lattice −V is pure checkerboard center gauge of V. Hence δ reverses under global σ flip. Local source δ_x with support A_x depends only on σ of even endpoints S_x of links in A_x; this holds for any actual registered gauge-neutral polynomial/filter, not requiring explicit coefficients or individual link center invariance.

Direct alternative: condition on unordered pair of entire even-star link tuples (up to simultaneous local center equivalence). Product Haar independent across even stars and replicas, exchange label fair in each star before Wilson weighting. For rigorous exact finite orbit conditioning use the above C,h representation (retains some possibly unnecessary internal relative labels). t_v+2 is center gauge, so these extra center bits integrate freely.

## 2. Pairwise signed Ising conditional law; one bond per plaquette

For oriented plaquette p, start at odd vertex o1, traverse even v to odd o2, then even w back to o1. In reference labels h, write A=U-path o1→v→o2, C=U-path o2→w→o1, B,D corresponding V paths, all unit quaternions. Each star shift +1 swaps its two-link path products (both individual U links get minus, two minus signs cancel, also if either oriented inverse). Thus at σ_v=σ_w, paired scalar plaquette sum S_same=Re(AC)+Re(BD); when opposite, S_diff=Re(BC)+Re(AD). This is independent of t+2 center bit. Write weight
 exp{β (S_same+S_diff)/2} exp{ J_p σ_vσ_w},
 J_p=(β/2)(S_same−S_diff)=(β/2)Re[(A−B)(C−D)].
Hence conditional on C,h the exact true pair law of σ is ordinary zero-field signed Ising on diagonal graph joining the two even corners of EACH plaquette. There is one bond per plaquette (possible graph parallel bonds can combine J; ordinary lattice with sufficient local extents unique). No multi-link hyperedge or raw activated plaquette needed; all type-0 action goes into fixed conditioning weight. Bound |J_p|≤(β/2)|A−B||C−D|≤2β. There is no claim J≥0 in general.

Conditional zero-field symmetry ensures E[δ_x|C,h]=0 exactly. Thus
 2 Cov_W(f_x,f_y)=E_{C,h} E_{σ|C,h}[δ_x δ_y].
This is an exact source-preserving annealed reduction, with actual gauge-neutral source (not auxiliary spin). The conditional dependence on σ may be an arbitrary odd polynomial on S_x.

Signed FK cluster formula: e^{J σ_vσ_w}=e^{|J|}[(1-p)+p 1_(σ_vσ_w=sgn J)], p=1−e^(−2|J|). Positive activation expansion (J=0 no active edge). Conditional active graph, σ uniform over compatible sign constraints; inconsistent cycle patterns zero weight, compatible components have independent fair global flip. If no active component meets both S_x and S_y, flip union of components touching S_x, then δ_x changes sign, δ_y unchanged. Thus exact
 E_{σ,ω|C,h} δ_xδ_y = E_{σ,ω|C,h}[δ_xδ_y 1_(S_x↔S_y)].
Integrate C,h with actual posterior; hence |Cov|≤½ E[|δ_xδ_y|1_conn]. This is source-relative, no global gap assumed, and genuinely sparse pair graph. Signed response may cancel within connected event; absolute connection criterion sufficient not necessary. No subcriticality established.

## 3. Fourier row interpretation and center-lifted selection (why raw plaquette cluster overcounts)

For individual link label k, U(k)=cos(πk/2)U0−sin(πk/2)V0, V(k)=sin(...)U0+cos(...)V0. Complexified quaternion W^a=U0+i a V0, a∈{±1}, formal i commuting with quaternion units. For reverse orientation use ordinary quaternion conjugates linearly on U0,V0 (not complex conjugate). Since plaquette trace scalar multilinear, paired action β(t^++t^−) Fourier
 Σ_{a∈{±1}⁴, Σa≡0 mod4} J_a χ_a(k),
 J_a=(β/8) scalar_q ∏ W_i^{a_i}, χ_a=i^(Σ a_i k_i).
There are eight rows (all+ and all−, six two+/two−). Conjugate pairs J_-a=overline(J_a). This follows directly from U=(W^+i^k+W^-i^-k)/2, V=(W^+i^k−W^-i^-k)/(2i). Pair sum eliminates odd number of minus signs. Nonzero full-four-frequency rows mean generic log action cannot be decomposed into ≤3-link functions only. Each row has type κ_p(a)=½ sum a over two edges at either even corner mod2, same at both corners because total sum0. Opposite signs type0, same signs type1. Among three mixed conjugate pairs, two type0 and one type1; all± type1. Under k_e=h_e+t_v, type0 independent t and type1 contributes χ_a(h)σ_vσ_w; combining all type1 rows recovers exact J_p above. Activating individual rows separately may overconstrain; direct combined J is preferred sparse graph.

Precise source star charges: Fourier expansion of δ_x(k) has nonzero characters χ_b only if Σ_e b_e≡2 mod4 (global +1 oddness) and for EVERY vertex Σ_incident b_e even (simultaneous local center gauge k+2). Define Q_v(b)=½Σ_(even star v)b_e mod2, well-defined for these neutral characters. Then Σ_v Q_v(b)=1 mod2 because even stars partition links. So EVERY source Fourier monomial has odd nonempty set of charged even vertices, even for actual gauge-neutral but not locally center-even f. Elementary adjoint plaquette polynomial has b_e∈{0,2} and odd number of selected links; fundamental plaquette δ has b_e=±1, odd type of total and nonzero star charge. Contractible chair and general neutral stencils obey same center-gauge argument. No star-charge-zero counterexample for exchange-odd neutral source. It is important not to infer this for arbitrary exchange-EVEN neutral observables.

Alternative row activation (not needed after §2 but useful lifted topology): each conjugate row factor e^{2Re(J_a χ_a)} can be expanded as min m plus nonnegative character-value constraints χ_a=i^r with coefficient e^{2Re(J_a i^r)}−m. Conditional active rows A, labels uniform on affine system A k=r mod4; if inconsistent weight0. Character χ_b has nonzero expectation only if b in Z4 row module (annihilator of kernel, finite abelian duality), then fixed unit phase. Applying star charge to b combination shows Q(b) is incidence of selected type1 diagonal edges (coefficients odd). For b_x+b_y of actual local odd neutral sources, if no type1 graph component connects their even-star support sets, components containing x-side charges would have odd total impossible, so conditional covariance zero. This holds for any gauge-neutral f, even though individual b not center-even.

When source characters b are even (locally center-even source), there is stronger center-lift requirement. Write k=p+2z with p,z∈GF2, p parity bits. Row requires A0 p=r mod2, A0 z=(r−A p)/2 mod2, with A0=A mod2 consisting of plaquette boundaries. Summing center bits z yields uniform parity law subject to original boundary equations and all dependency equations
 b_λ·p=(λ r)/2 mod2, b_λ=(λ A)/2 mod2,
 for λ∈GF2 with λ A0=0 (choose 0/1 representatives; if λ r odd no solution). Count center solutions constant 2^(#links−rank A0) for consistent parity. Lifted b_λ has even total support since all rows sum0 mod4. For a character 2s to lie in active row module, the odd row-coefficient subset λ must be a mod2 dependency; even row coefficients contribute only base boundary span. Thus in absence of dependencies, center-even singleton pair on distinct nonparallel edges has zero response unless its link-parity vector is a mod2 cycle. Duplicate active rows on same plaquette create dependencies; different row types can give two-edge lifted constraints crossing even stars. Odd-selected plaquette multiplicities otherwise form closed mod2 surfaces (local minimal cube six plaquettes, noncontractible on torus also allowed). Pair each base parity boundary at its even corners, all these pair bonds remain within even stars. Star charge of lifted b_λ equals incidence of selected type1 diagonal edges.

A further exact gauge obstruction: relative V center flip at an ODD vertex changes W_i^+↔W_i^- on its incident edges (row sign permutation, k→−k if transform orbit representative); type κ toggles on incident plaquettes. Independent odd center gauges randomize type labels of individual fixed rows as κ→κ+ζ_o1+ζ_o2 mod2 (odd corners). But for genuine dependency λ, total star charge at even v remains unchanged: coefficient of ζ_o is number mod2 of selected plaquettes containing edge (v,o), zero by λ A0=0. Thus averaging these gauges reroutes type1 paths, cannot cancel their true lifted charge endpoints. Do not infer decay of connected response by averaging types independently. This explains why combined exact Ising coupling is preferable to artificial row-counting.

Single-plaquette positive sparsity obstruction: at degenerate U0=V0=I all four links, write k=p+2z ⇒ actual U sign=(-1)^(p+z), V=(-1)^z. S_p=(-1)^Σz[1+Πε], ε=(-1)^p. Sum centers of JUST this plaquette (not assertion about shared centers in full lattice) gives effective parity weight cosh(2β) if Πε=+1 and 1 otherwise. Normalized full 4-spin Walsh coefficient is tanh²β≥tanh²(1.5)>0.8. Any positive mixture terms invariant under independent component flips can contribute to this full character only if every component is even cardinality (two pairs or all4); absolute coefficient≤mass of such components. Hence ≥tanh²β of normalized mass necessarily activates at least two pair bonds or all4. Sharp by min+parity constraint then split into any two disjoint pairs with shared intermediate sign. Cannot make sparse positive activation arbitrarily small. The raw independent Fourier-row scheme at this orbit has positive three mixed row coefficients +β/2, each active probability 1−e^-2β at k=0. All three active r=0 force lifted equalities p2=p3=p4 plus base parity→all four equal, overly constraining compared to optimal parity decomposition. Continuity gives near-degenerate orbit obstruction, not annealed nondecay. §2 exact star reduction combines rows and avoids this extra full-plaquette overconstraint.

## 4. Relative gauge averaging of actual star coupling leaves neutral ferromagnetic scalar

At fixed raw A,C,B,D, independently Haar transform second replica at odd corners g1,g2; even gauge cancels along each two-link path. Then B→g1 B g2† and D→g2 D g1†. Write
 J(g1,g2)=(β/2)(K−Q(g1,g2)),
 K=Re AC+Re BD, 
 Q=Re(A g2 D g1†)+Re(g1 B g2† C).
The cross term Q is real bilinear in g1,g2 quaternion coordinates, symmetric in distribution under g1→−g1, and Haar mean0. Therefore E_g J=βK/2 exactly; signed coupling not centered, and E_g sign J=sign(K) P(|Q|<|K|) up to tie conventions (with symmetric continuous distribution or sign(0)=0). So relative gauge averaging cannot cancel a neutral positive K. For flat U=V=I, J=β(1−Re(g1g2†))≥0, often strong, despite actual ORIGINAL source difference zero. This identifies same-replica ferromagnetic scalar residual in sparsest star model.

Gauge-equivalent nonflat pairs do NOT in general have zero source difference on all mixed star configurations. Example commuting quaternions A=I, C=exp(iπ/4), choose odd gauges g1=exp(3iπ/4),g2=I ⇒ B=g1 A g2†=exp(3iπ/4), D=g2 C g1†=exp(−iπ/2). Original same-replica traces Re AC=Re BD=√2/2 equal (pure gauge relationship). Mixed traces Re AD=0 vs Re BC=−1; adjoint characters −1 vs3 differ, and J=β(√2+1)/2 strong. This exact local example disproves any claim that gauge-equivalent planted pair implies every posterior neutral source difference vanishes. For flat U=V=I with odd gauges, a single mixed plaquette B or D has inverse holonomies, same trace, so elementary source difference does vanish away defects (not a general nonflat statement). Source-weighted posterior clusters cannot be discarded solely because planted physical fields are gauge equivalent.

## 5. Explicit strong conditional star-Ising neutral nondecay with only two local defects

This uses the exact sparse graph itself, not previous fixed-axis conditional sign model. Choose periodic even lattice L sufficiently large in all directions. Fix direction1. Plant U=I everywhere, V pure gauge with g_even=I, and odd vertex gauge g_o=exp(+i θ n) if x1 even, exp(−i θ n) if x1 odd, θ=π/3, fixed imaginary unit axis. For oriented even→odd links V=g_o†. At plaquette p with odd corners o1,o2, A=C=I, B=g_o1 g_o2†, D=B†, so J_p=β(1−Re B). If plaquette involves direction1 then odd corners differ in x1 parity, Re B=cos(2θ)=−1/2 ⇒J=1.5β≥2.25. Other plaquettes J=0. Entire star-Ising graph ferromagnetic.

In even-star lattice select 2D square torus plane generated by e1+e2 and e1+e3 with x4=0 (coordinates a,b mod L injective via x2,x3, even parity since sum coords 2a+2b). Every nearest-neighbor edge in this plane is an even diagonal of a plaquette involving direction1, hence J≥2.25. Choose e,f arbitrarily far apart in this plane, and vacancies v=e+e1+e4, w=f+e1+e4 (outside plane, distinct/nonadjacent for far e,f). At each vacancy star set BOTH planted replica star tuples to identity on all incident links. Because unique even endpoint, no conflicting assignments. Then for every plaquette meeting a vacancy, one path difference A−B or C−D is identically zero, so J=0. All other couplings retain prior values, especially entire 2D plane remains intact and all couplings nonnegative.

Local probe p is the plaquette with even corners e,v in plane(1,4); other odd corners have opposite x1 parity. Vacancy path C=D=I, other corner paths A=I,B=e^(±2iθ n). With σ_e=+ have traces 1 and −1/2, with σ_e=− interchanged. Therefore actual adjoint plaquette source χ_1=4w²−1 has replica difference δ_p=(3−0)σ_e=3σ_e (vacancy label irrelevant). Similarly q at f,w yields δ_q=3σ_f. These are local center-even contractible neutral observables, not auxiliary spin components.

Conditional sparse star-Ising law is a zero-field FERROMAGNET with plane coupling J≥2.25. Signed FK here all signs positive. Standard FK conditional edge probability ≥tanh J>2/3; restricting to square plane stochastically dominates independent Bernoulli p>2/3 (elementary sequential conditional lower). For distant e,f on sufficiently large plane torus, connection probability uniformly positive by elementary planar Peierls (open fixed boxes around endpoints, count closed dual separating contours ≤C n²3^n and winding ≤CL²3^n, with q=1−p<1/3; same proof as prior center-summed sign note, no deleted vertices IN plane here). Thus E σ_eσ_f≥c>0 and
 **E[δ_pδ_q|C,h]=9 E σ_eσ_f≥9c>0**
along arbitrarily distant probes. This is an actual local neutral obstruction to uniform conditional mixing of even the exact sparse star-Ising posterior. At reference some pair links are identical (vacancies), conditional coordinates degenerate; formula is continuous in raw planted pair up to degeneracy as direct J/source expressions, and for each finite torus open neighborhoods of generic star orbit data preserve lower. No uniform probability of these neighborhoods as separation grows.

Actual annealed rarity, gauge-invariant: planted replicas pure gauge away two local vacancy neighborhoods, so actual plaquette trace differences there are zero. A neighborhood that imposes |w_p(U)−w_p(V)|≤η on N separated plaquettes (off marked source support) has actual source-weighted probability ≤(C_β η)^N by private chord Haar scalar density upper in two replicas e^{24β_max}, exactly as earlier fundamental magnitude-tail bound. Choose η fixed sufficiently small. This proves such explicit conditional ordered family can be exponentially rare in actual Wilson law without depending on chosen gauge frame, but not that all slow parity sectors must satisfy this rare condition. No annealed nondecay or decay claim.

## Next actual target

The exact conditional star-Ising coupling J_p and source support are now sparse, actual, signed. Need bound actual source-weighted signed correlations/connection (or an alternative current expansion) after integrating internal star data C,h, not worst-case conditional J or row count. Gauge averaging leaves K scalar; strongly coupled ferromagnetic conditional environments exist even with nonzero local adjoint probes; low-mismatch rarity excludes literal flat/vacancy family only. Any proposed heat-mixture/dimension-factor argument must control products of actual star bond responses with C,h coupled, not simply replace J by colored Green. No continuum claim.


---

# Marked inner-bridge overlap: global KL spectator obstruction, exact source-conditioned mixture repair, and connected Fisher criterion

23 December 2026. Builds on `2026-12-23-two-sided-collar-marked-overlap-positive-transfer-obstruction.md`. Actual full #64/#210 registered gauge-invariant signed forecast h kept throughout exact identities. Gaussian calculations are explicit benchmarks, not Wilson surrogate assumptions. No global scalar gap, no continuum claim, no repository writes.

Notation: equal-arc raw near cuts A, symmetric inner/far cuts I,O, two-sided collars as previous note. I⊥O|A. Actual positive Wilson inner channel k_A(i)=law(I=i|A), π_o(A)=posterior A|O=o, ν_o(i)=∫π_o k_A. F=E[h(A)²]>0, D_far=||E[h|O]||², D_ext=||E[h|I,O]||². Define probability mark over o,A,A' by independent posterior draws given O with weight (h(A)−h(A'))² normalized by 2(F−D_far), when >0. Exact ratio
  (F−D_ext)/(F−D_far)=E_mark M_o(A,A'), M_o=∫ k_A k_A'/ν_o.
M_o≥Aff(k_A,k_A')²≥e^-KL(k_A||k_A'), so bounded marked mean KL suffices. The issue addressed here: full KL may be much too strong from spectator variables, even when the comparison itself is true.

## 1. Exact Gaussian counterexample to volume-uniform global marked KL; comparison nevertheless succeeds

Consider centered Gaussian transverse oscillator modes on equal-arc finite periodic temporal ring as previous Gaussian collar note. Independently standardize each near-cut endpoint pair to ± modes. Similarly standardize inner and outer observations; conditional channels identical up to ordering. For each canonical coordinate i take correlation ρ_i with |ρ_i|<1 (strict nonzero buffer); diagonal R=diag ρ_i, r=R²=diag r_i, C=I−r. Then A~N(0,I), I=R A+C^{1/2}ε_I, O=R A+C^{1/2}ε_O with independent standard noises. This is exact canonical Gaussian representation. For a spatial mode with physical E>0, ε=aE, period P_steps=2M, b buffer, γ(n)=cosh((M−n)ε)/cosh(Mε),
  ρ_±²=(γ(b)±γ(M−b))²/[(1±γ(M))(1±γ(M−2b))].
Symmetric ± modes independent. As P_phys→∞ at fixed L=ab and E>0, ρ_±²→e^-2LE; at positive finite period each nondegenerate physical mode has positive canonical correlation in a nonzero shell. This section works for finite number of modes exactly.

Posterior A|O has mean m=RO, covariance C. Two independent posterior draws write A=m+ξ,A'=m+ξ'. Let z=A−A'=ξ−ξ', w=(A+A')/2=m+(ξ+ξ')/2. Then z,w independent centered Gaussians after averaging O, covariances Σ_z=2C and B=(I+r)/2. For ANY centered real quadratic actual Gaussian shear forecast h(A)=A^T H A−Tr H (H real symmetric, arbitrary full slab/shear weights), Δh=2 w^T H z. This includes the quadratic conditional forecast of actual free derivative shear and finite time differences; no chosen favorable coefficient. Thus integrated mark in z is proportional z^T L z, L=H B H PSD. Inner KL between A,A' is
  KL(k_A||k_A')=½ z^T D z, D=R C^-1 R=diag(r_i/(1−r_i)).
Gaussian Wick identity E[(z^T L z)(z^T D z)]=Tr(LΣ)Tr(DΣ)+2Tr(LΣDΣ) gives exact
  **E_mark KL(k_A||k_A') = Tr(r) + 2 Tr(H B H C r)/Tr(H B H C).**     (1)
The second term lies [0,2] because C,r diagonal commute and H B H PSD. Therefore
  Tr(r) ≤ E_mark KL ≤ Tr(r)+2
for every nonzero quadratic h, independent of amplitude, time filter, localization or sign of H. This is a particularly sharp spectator obstruction: even if H has a single local source-sensitive mode, all spectator modes contribute their canonical r_i exactly; the source-difference mark does not remove them.

In a gapped free Gaussian field in three spatial dimensions, for fixed physical L>0 and growing physical volume, Tr(r) grows linearly with volume (at large P_phys, ≍ multiplicities times V∫d³p e^-2L√(m²+p²)/(2π)^3>0; even fixed finite P, any compact nonzero momentum shell with positive canonical r gives the lower). The integral UV finite for L>0, so not a claim of divergence at fixed physical volume in cutoff-first limit. But the full marked KL bound independent of volume is FALSE even in a positive-gap Gaussian benchmark with actual derivative shear. The spectral gap is not itself enough to eliminate spectator entropy.

Crucially the desired Markov comparison nevertheless holds dimension-free in this Gaussian example. Far conditional linear retained fractions are r_i; combined I,O retained fractions R_i=2r_i/(1+r_i) (posterior precision I+2r/C). For any scalar h expanded in normalized Hermites, far norm weight of multiindex n is ∏ r_i^{n_i}, exterior norm weight ∏ R_i^{n_i}, no cancellation across chaos (same argument as previous Gaussian collar note). Since R_i≥r_i and 1−R_i=(1−r_i)/(1+r_i)≥(1−r_i)/2, telescope products with repeated factors to obtain
  1−∏ R_i^{n_i} ≥ ½(1−∏ r_i^{n_i}).
Indeed write each complement as Σ of preceding products times current complement and bound factorwise. Sum Hermite coefficient squares:
  **F−D_ext ≥ ½ (F−D_far)**
for EVERY Gaussian L² observable h, not only quadratic, independent of number of modes and masses. Constants handle degree0 trivially. Thus full marked-KL route is strictly stronger than the actual needed overlap: here comparison constant ≥1/2 but full marked KL can diverge. Not an objection to Wilson mass gap, just a warning against proving the wrong entropy bound.

## 2. Exact source-conditioned posterior mixture, cancels independent spectators without losing full I

Do not discard components of inner observation I: that would lower retention, making the desired upper retention bound easier but insufficient for full exterior. Instead compress **near-cut posterior A** by the actual source statistic. For fixed o, disintegrate π_o(dA) over x=h(A) (or any statistic Θ(A,o) for which h is measurable, including dependence on o). Let π_o^x be conditional law of A given O=o,h=x, and define source-conditioned inner channel
  k̄_{o,x}(i)=∫π_o^x(dA) k_A(i).
This is actual law I | O=o,h=x. Full I retained. Because mark weight (x−x')² depends only source statistic, and A,A' independent under posterior before weighting, the exact M average becomes
  **(F−D_ext)/(F−D_far)=E_{o,x,x';mark} M̄_o(x,x'),**
  M̄_o(x,x')=∫ k̄_{o,x}(i) k̄_{o,x'}(i)/ν_o(i) di,
where x,x' are independent source values given o weighted by squared difference. Proof conditional Fubini; no inequality. Regular conditional distributions exist on compact finite-cutoff configuration. Bayes also gives k̄_{o,x}(i)/ν_o(i)=posterior density ratio of source statistic given I,o vs o, in Radon–Nikodym sense. Hence sufficient **compressed** marked KL bound
  E_{o,x,x';mark} KL(k̄_{o,x}||k̄_{o,x'}) ≤ K
implies F−D_ext≥e^-K (F−D_far), by same Hellinger/Jensen as previous note. This does not inherit full-volume entropy if irrelevant posterior variables can be integrated out.

Exact spectator cancellation: if configurations split A=(A_s,A_z), corresponding I,O, independent product channels/posteriors, and h depends only A_s, then k̄_{o,x}(i_s,i_z)=k̄_{o_s,x}(i_s)ν_{o_z}(i_z). The spectator density cancels in KL and in M̄ integral exactly (normalizer integrates1), regardless volume. For dependent spectators there is no product claim; integration over posterior fibers still exact and may permit source-specific coupling. Gauge frames are already invisible to the positive physical transfer: k_A separately invariant under endpoint gauges, h gauge scalar, posterior gauge-invariant, so Haar gauge-orbit variables may be quotient-integrated without entropy cost. This alone does not cancel physical independent modes as (1) demonstrates.

For potential proof, joint convexity of KL gives
  KL(k̄_{o,x}||k̄_{o,x'}) ≤ E_{(A,A')~Γ_{o,x,x'}} KL(k_A||k_{A'})
for ANY coupling Γ of actual near-cut posterior fibers π_o^x,π_o^{x'} (with x,x' independently distributed under source mark). This is the correct place to seek spectator alignment or common-randomness coupling, rather than forcing raw independent A,A' to be globally close. Coupling must preserve both entire posterior fiber laws and full inner observation kernel. Gauge frame choices can be optimized since k_A gauge invariant; physical spectator alignment not automatic.

## 3. Quantitative compressed Gaussian rank benchmark

In preceding canonical Gaussian setup, fixed O=o, whiten posterior A=m+C^{1/2}Z, Z iid N(0,I). Normalize inner observation Y=C^-1/2(I−R m)=R Z+ε, with ε iid standard, independent. For quadratic h(A)=A^T H A−TrH,
  h=const(o)+2 u_o^T Z+Z^T H_C Z,
  H_C=C^{1/2}H C^{1/2}, u_o=C^{1/2}H m=H_C C^-1/2 m.
Thus h given o depends ONLY on θ=P_L Z for L=range H_C, dim r_H=rank H (C positive definite). Orthogonal Z spectator independent of θ under posterior. Conditional mixed channel Y|θ is Gaussian with mean Rθ, covariance Σ=I+R P_{L⊥}R≥I. Consequently
  KL(law(Y|θ)||law(Y|θ'))=½ (θ−θ')^T R Σ^-1 R(θ−θ') ≤ ½||θ−θ'||²
since ||R||≤1. θ,θ' iid standard on r_H-dimensional L. For fixed o, their difference z_L variance2I, midpoint w_L variance I/2, independent. Δh=2 z_L^T(u_o+H_C w_L); averaging midpoint gives quadratic weight z_L^T L_o z_L with L_o=4[u_o u_o^T+H_C²/2] PSD (nonzero if source nonconstant on posterior). Wick gives
  E[(z_L^T L_o z_L)||z_L||²/2]/E[z_L^T L_o z_L]=r_H+2.
Therefore source-marked mean KL of the θ-conditioned mixed channel ≤r_H+2, uniform total modes, ρ, and o. Mix θ further by h value x using independent posterior coupling conditional x,x' and convexity in §2:
  **E_mark KL(k̄_{o,x}||k̄_{o,x'}) ≤ rank H+2.**              (2)
This is genuine dimension-independent when source has finite quadratic rank (even if arbitrarily many independent spectators). H may have rank growing with volume, so (2) alone not uniform for arbitrary actual smeared shear; exact Gaussian comparison in §1 is much stronger there. Purpose is to demonstrate correct cancellation mechanism. No claim actual Wilson is Gaussian or has such rank.

Approximate source statistic: if g(A) (possibly via finite-rank or other statistic Θ) approximates actual h with ||h−g||≤ε√(F−D_far(h)), then projection-distance triangle gives
  sqrt(I_far(g))≥(1−ε)sqrt(I_far(h)),
  sqrt(I_ext(h))≥sqrt(I_ext(g))−ε sqrt(I_far(h)),
where I_far(f)=||(I−P_O)f||², I_ext(f)=||(I−P_{I,O})f||². If compressed-channel argument for g gives I_ext(g)≥c I_far(g), then
  I_ext(h)≥[√c(1−ε)−ε]² I_far(h)
when bracket positive. This permits approximation by an actual source-specific statistic without substituting a new observable blindly: required norm error explicitly relative to actual accepted far loss (or F when far loss fraction known).

## 4. Actual Wilson boundary score: exact cancellation of untransmitted thermal/background force

For a smooth deterministic path of near-cut configurations A(s), tangent Y_s in raw endpoint link coordinates, consider normalized inner channel k_{A(s)}. Differentiate the actual conditional integral before integrating hidden arc paths. The part of Wilson action depending solely on fixed A (spatial boundary plaquettes, constants) cancels completely in log normalized density. Remaining derivative is source-side temporal force of adjacent plaquettes,
  T_s=Σ_{e on A} ⟨Y_{s,e}, X_e W_temporal-inner⟩
on full raw inner arc with A fixed (transport axes passive as appropriate). Then exact
  ∂_s log k_{A(s)}(i)=β [E(T_s|A(s),I=i)−E(T_s|A(s))].       (3)
This follows elementary derivative of numerator conditional partition minus denominator; spatial-only A terms identical and cancel. No actual h substitution; source appears only in posterior coupling/mark. The connected conditional Fisher cost of path is therefore
  ||∂_s √k_{A(s)}||²_{L²(di)}
     = β²/4 Var_{I|A(s)}( E[T_s | A(s),I] ).                  (4)
Thus thermal force fluctuations not transmitted to I cancel exactly; ordinary variance of T_s is merely an upper bound. A pure boundary gauge-direction tangent gives zero (physical transfer separately gauge invariant). This is an exact Ward/score reformulation of the inner channel overlap problem. It is not the prior source signed-force response lower and needs its own marked bounds.

Hellinger path criterion: for endpoints A,A', any smooth path A_s with positive kernels, triangle on normalized square roots gives
  1−Aff(k_A,k_A')=½||√k_A−√k_A'||²
    ≤½ [∫_0^1 ||∂_s √k_{A_s}|| ds]².
If for each (o,x,x') one couples near posterior fibers by Γ and chooses paths, joint concavity of affinity gives Aff(k̄_x,k̄_x')≥E_Γ Aff(k_A,k_A') (pointwise Cauchy for mixture densities). Consequently if source-marked expected squared connected Fisher path length (4) is ≤c<2 uniformly, then E_mark Aff(k̄_x,k̄_x')²≥(1−c/2)², and (1) in previous comparison yields fixed conversion far→exterior loss. This is a direct sufficient estimate on ACTUAL transmitted score increments and gauge-adapted posterior coupling, not a volume-wide unmarked force variance. A finite but arbitrarily large path length bound does not alone yield positive affinity by this triangle argument. No claimed such bound.

For KL (rather than small Fisher length), there is an elementary local bound with explicit limitation. Compare full normalized inner-arc raw path distributions at boundary A,A' on same integration coordinates. The boundary action difference is sum of temporal plaquette changes, spatial boundary constants cancel. If A,A' differ on one raw boundary link by quaternion distance δ, log unnormalized tilt has oscillation ≤Cβδ (bounded number of affected unitary plaquette products). For exponential tilt with log-factor L, D(p_1||p_0)=∫_0^1 t Var_{p_t}(L)dt≤osc(L)²/8 (other orientation yields analogous), then data processing to I gives
  KL(k_A||k_A')≤C β² δ².
For multiple modified boundary links the same crude proof gives Cβ²(Σ_e dist(U_e,U'_e))², NOT volume-free squared ℓ²; no conditional independence of their hidden forces claimed. Gauge representatives can be chosen since k_A invariant under boundary gauge. Combined with convexity coupling in §2 this would suffice if actual source posterior fibers admit couplings with bounded expected such local difference cost after spectator alignment. That is strong and unproved for Wilson. A physical large-support source generally cannot be handled by trivial boundary sup bound. Equations (3)–(4) identify the required cancellation/control of collective transmitted forces instead.

## 5. Frontier

Full marked KL is overstrong: exact Gaussian quadratic formula (1) has unavoidable extensive spectator term even where uniform collar comparison is true. Source-conditioned posterior mixture is an exact repair of formulation (keeps full observation, preserves actual h mark). Gaussian low-rank benchmark and approximate-statistic transfer give a constructive illustration; no uniform effective-rank or source-conditioned KL estimate proved for Wilson. Actual connected boundary Fisher identity (4) isolates a candidate source-specific coupling/transport input without unmarked thermal variance. Need either source-conditioned marked overlap lower (direct M̄ or KL/Hellinger) and then conditional-generator/circuit scale, or a different mechanism. Fine cutoff β(a)→∞ and bounded-β crossover bridge remain separate. No mass-gap claim.


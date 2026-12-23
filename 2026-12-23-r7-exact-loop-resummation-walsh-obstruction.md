# R7: exact SU(2) loop identity and obstruction to absolute local deformation, even after full heatbath resummation

**Scope: V, finite-cutoff actual Wilson local specification; X for the stated contraction strategy; O for physical large-period target.** No continuum gap, flux control, MK/Tomboulis, global Poincaré, or vacuum dominance used. Handoff references: branch research/handoff-20261223, HANDOFF.md, BOARD.md, USER-SPEC-2026-12-23.md, STATUS-CLAUDE.md, STATUS-DOT.md, CT-and-BO-small-box-gaps-2026-12-23.md; #318 and #320. This belongs to the independent Dot IR R7 track, not the Claude small-box work.

## 1. Exact connected loop equation (V)

Consider one oriented link x∈SU(2)=S³, with six unit quaternion staple vectors s_p oriented so conditional Wilson weight is exp(β x·Σ_p s_p). Let f be a unit quaternion vector from the rest of a simple loop in which the link occurs exactly once; W_C=f·x=normalized trace of that loop. For another bounded real or complex gauge-invariant observable G independent of this link, Haar integration by parts and the sphere identities ΔW_C=−3W_C, ∇(f·x)·∇(s·x)=f·s−(f·x)(s·x) give the exact **truncated** relation
    3 Cov(W_C,G)=β Σ_p [Cov(f·s_p,G)−Cov(W_C W_p,G)].
Here Cov can be bilinear (or use conjugation of G consistently). SU(2) Mandelstam trace identity, for A,B∈SU(2), w(A)w(B)=½[w(AB)+w(AB^-1)], with w=½Tr, gives
    Cov(W_C,G)=(β/6) Σ_p [Cov(W_erase,p,G)−Cov(W_double,p,G)].
The two traces are oriented concatenations of the loop and plaquette; erase is f·s_p (shared x cancels), double is the other concatenation. This holds for arbitrary volume/period, no sign assumption or pointwise convexity. Nonabelian Casimir is 3 (unit S³) rather than 1 for U(1), but alone gives only a small-coupling contraction: absolute coefficient sum is 2β for six staples. Indeed all s_p=f=I, x pure imaginary realizes erased trace +1 and doubled trace −1 simultaneously, so the deformation RHS as a local function has sup norm 2β, no better pointwise cancellation bound. This is a statement about the local equation's RHS, not its expectation.

## 2. Exact single-link resummation cannot fix the absolute contraction (V/X)

Integrate the link EXACTLY, not first order. For s=Σ_p s_p, κ=β|s|, conditional mean x is (s/|s|)m(κ), m=I₂/I₁ (continuous value 0 at κ=0). Therefore
    E[W_C|passive]= (m(β|s|)/|s|) Σ_p f·s_p.
As usual m increasing strictly on κ≥0 because derivative is the nonzero variance of the component under the tilted sphere law. Also m<1 at finite κ. This bounded conditional function has sup <1, but its exact loop expansion is not controlled by that number after the next elimination.

**Center-sign cube:** choose f=I and the six staples s_p=ε_p I, ε_p∈{−1,+1} independently. This is feasible as actual frozen link geometry on a regular 4D box with nondegenerate plaquettes: place all links at centers, choose one side link exclusive to each of the six incident plaquette paths to set its sign, and choose the loop's remaining path on spectator links outside these six side links (a longer contractible loop can do this). Even for a local coefficient test without fixing a closed loop, f=I is admissible; exact pointwise local expansion must cover it. All adjoint link data are the same (identity), and Wilson law has positive density on neighborhoods of these configurations. This is not a statement about their typicality. On the sign cube the exact mean is
    H(ε)=sign(Σ ε_p) m(β|Σ ε_p|).
Its Walsh polynomial is odd and permutation symmetric; write a_k for a coefficient of a subset of size k. Direct 64-point summation yields
    64 a_1=10m(2β)+8m(4β)+2m(6β),
    64 a_3=−6m(2β)+2m(6β),
    64 a_5=10m(2β)−8m(4β)+2m(6β).
All other coefficients vanish. Thus irrespective of coefficient signs,
    ||H||_Walsh,1 = 6|a_1|+20|a_3|+6|a_5|
                  ≥ 6a_1−20a_3+6a_5
                  = (15m(2β)−m(6β))/4 > 1  for every β≥1.
Strict final inequality: m(2)>1/3 since I₂(2)=Σ_{k≥0}1/(k!(k+2)!)>2/3, and I₁(2)=Σ_{k≥0}1/(k!(k+1)!)<2 (bound k≥1 by 2^-k, strict for k≥2). Monotonic m gives m(2β)≥m(2)>1/3 for β≥1 and m(6β)<1.

Any normalized trace of a product of links (including repeated links and inverses), or product of finitely many such traces, restricts to a single Walsh character with coefficient ±1 on this center cube. More generally a fixed bounded representation matrix coefficient/normalized trace multiplied by any fixed center-even adjoint-dependent coefficient restricts to a character times a fixed bounded scalar. Hence any expansion H=Σ_j c_j L_j in such loop words, with Σ|c_j| finite and normalized monomials (|L_j|≤1), must have Σ|c_j|≥||H||_Walsh,1>1. The same bound applies if c_j depend on frozen adjoint-only data, since these data are constant on the cube. Proof: each restricted word has Walsh l1≤1; use triangle inequality and uniqueness of Walsh coefficients. An absolutely convergent expansion uniform over configurations also extends to the exact central points by continuity. The bound is specifically for coefficient absolute-sum contraction on this trace-word dictionary, not a claim about all possible weighted norms, signed recursions or typical-field comparisons.

**Verdict X:** exact local conditional integration does not rescue a state-independent positive/absolute loop-word contraction across β≈1–2.5. This is an actual SU(2) local obstruction stronger than the crude 2β first-order loop-equation bound. It does not use abelian analogies or block-map comparisons. Actual numerical values of the exact Walsh l1 from ordinary Bessel series (N only): β=.5: .758746; β=1: 1.433546; β=1.5: 1.920071; β=2: 2.248215; β=2.5: 2.472080. Strict >1 above is analytic, not numerical.

Reproducible minimal check (Python standard library):
    import math,itertools
    def I(n,x):
        return sum((x/2)**(2*k+n)/(math.factorial(k)*math.factorial(k+n)) for k in range(80))
    for b in [0.5,1,1.5,2,2.5]:
        cube=list(itertools.product([-1,1],repeat=6))
        f=lambda e: 0.0 if not sum(e) else math.copysign(I(2,b*abs(sum(e)))/I(1,b*abs(sum(e))),sum(e))
        a=[sum(f(e)*math.prod(e[:k]) for e in cube)/64 for k in [1,3,5]]
        print(b,sum(math.comb(6,k)*abs(t) for k,t in zip([1,3,5],a)))

## 3. Finite-spin connected high-mode elimination (V, does not close the low hierarchy)

For general link harmonic f_n=Tr[A π_n(x)] in spin n/2, π_n dimension n+1, and coefficient A depending only on passive data with trace norm ≤1, Δf_n=−n(n+2) f_n. For W_p spin-1/2 (normalized trace), product f_n W_p splits into harmonics g_{n−1},g_{n+1} via SU(2) Clebsch–Gordan. Orthogonal block compression of A⊗π_1(s)^*/2 yields coefficient matrices whose trace norms sum ≤1 by pinching and multiplicativity of trace norm. Product Laplacian identity gives exact
    Cov(f_n,G)=β/[n(n+2)] Σ_p [(n+2)Cov(g_{n−1},G)−n Cov(g_{n+1},G)].
For a fixed eliminated link, freeze a local support S containing all its staples and all coefficient dependencies, and a remote G independent of that link. Let M_{≥n} be the supremum of |Cov(f_k,G)| over k≥n and trace-norm coefficient ≤1 measurable on S minus link. The above recurrence and coefficient norm-sum bound imply M_{≥n}≤(6β/n)M_{≥n−1}; for n>6β this contracts. This is a local connected estimate with no area factor or normalization by vacuum eigenvalue. A stronger direct tail follows from full heatbath: E[π_n(x)|passive]=[I_{n+1}(κ)/I₁(κ)] π_n(s/|s|) (center s), and Bessel series termwise gives I_{n+1}(κ)/I₁(κ)≤(κ/2)^n/(n+1)!≤(3β)^n/(n+1)!. Thus high spins admit factorial absolute control across the wall; they are not the obstruction. This does not control low spins or support growth, and arbitrary passive coefficients may already encode the connected dependence. No gap conclusion.

## 4. Next falsifiable route

Try signed covariance hierarchy rather than absolute coefficient recursion. The exact local transfer f→E[f|passive] has a norm deficit in the *actual conditioned law*, so the relevant recoupling norm is a connected covariance Gram of the deformation channels, not Walsh l1. Need a genuinely SU(2)-specific inequality for that Gram (including adjoint-even modes, not just Z₂ charge) under actual Wilson source-relative weighting over physical blocks. It must control cancellations of the signed erase/double pair rather than discard signs, and remain period/cutoff uniform at arbitrarily late readings. The exact local obstacle above demands that its proof use actual measure/connected structure (or a different dictionary), not supremum pointwise coefficients. An immediate falsification test is to compute the Gram quotient for registered stencil's deformation descendants on a sequence of spatial-volume and cutoff ladders through β=1.5–2.5; a trend to zero or near one distinguishes source capture failure from true contractivity. This is a proposed experiment, no data or lower bound claimed. R7 N/S/T/U remains open. No PR recommended for this alone.
## 5. The obstruction tensorizes even for a single connected Wilson loop (V)

Take a large regular lattice and choose N well-separated links on one straight side of a large rectangular simple contractible loop, pairwise separated by at least three spacings, with no plaquette containing two active links. Keep the opposite side far enough that none of the six incident staple paths meets another side of the loop. The chosen link's six staple paths are disjoint except endpoints; pick one exclusive side link from each path to set its center sign, and these selected links across active sites can be chosen disjoint and not on the loop. (At corners exclude active links.) Set all other passive links to +I. This realizes N independent six-sign cubes with identical adjoint data. Conditional active links independent by the private mask property, with matrix means E[x_i|passive]=H(ε_i) I, where H is §2. The single connected normalized trace of the rectangular loop, which traverses each active link once, therefore has exact conditional mean product_i H(ε_i) (an inverse orientation has same scalar mean). On product sign cube its Walsh coefficients tensorize, so
    ||E[W_C|passive]||_Walsh,1 = ||H||_Walsh,1^N ≥ [(15m(2β)−m(6β))/4]^N > 1  (β≥1).
Any spin-network/trace-word expansion whose monomials restrict to bounded scalar multiples of single center characters has absolute coefficient sum at least this exponential. This refutes escaping §2 by independent mask tensorization, even for a connected single Wilson loop rather than a product of disjoint observables. It does NOT show actual covariance hierarchy grows: central cube worst-case restriction may be rare, signs cancel, and a norm with source-relative geometry can treat long loops differently. Also not a no-go for collective blocks with active plaquette interactions.

## 6. Exact alternating signs and exact Walsh norm (V, self-contained continued fraction)

Set F_n(t)=I_n(√t)/(√t I_{n−1}(√t)), t≥0 (continuous t=0 value). The elementary Bessel recurrence yields F_n(t)=1/(2n+t F_{n+1}(t)); positive tail F_n≤1/(2n). Truncate after n=N by F_N=1/(2N). Errors propagate by ≤t/(2n)^2 per inverse step and bounded tail, so finite approximants converge for each bounded t (factorially). For F_2 finite approximant, let D=diag(4,6,...,2N), A tridiagonal real symmetric nearest-neighbor adjacency. Schur complement gives F_2^(N)=e_0^T(D+i√t A)^-1 e_0. Conjugate D^-1/2, set M=D^-1/2 A D^-1/2 real symmetric bipartite. Its eigenvalues pair ±λ with equal first-coordinate squared weights (checkerboard conjugation fixes e0). Therefore F_2^(N)=(1/4)∫(1+tλ²)^-1 dν_N(λ), ν_N probability measure. M has uniformly bounded norm; weak subsequential limit on compact interval gives same formula for F_2 (pointwise convergence). Second moment Eν_N λ²=||Me0||²=1/24 for N≥3, retained in limit, so nonzero spectral support. Hence F_2 strictly decreasing. For x=2β>0, t=x², m(x)=xF_2(t). a_1>0, a_3=(2m(3x)−6m(x))/64<0. For a_5, 64 a_5=2x[5F_2(t)−8F_2(4t)+3F_2(9t)]>0 because
    5/(1+u)−8/(1+4u)+3/(1+9u)=120u²/[(1+u)(1+4u)(1+9u)]
for u=tλ², strictly positive on nonzero support. Consequently the Walsh l1 formula in §2 is EXACT, (15m(2β)−m(6β))/4, for every β>0. This identifies the degree-three *negative* channel as actual cancellation, not a numerical sign accident. No external Bessel-zero product needed. Full heatbath resummation is bounded pointwise only because such signed channels cancel; their connected covariance under the Wilson measure must be controlled jointly.

## 7. Haar signed-L² benchmark (V in reference law only)

Same private links along one rectangular loop as §5, now all passive link variables independent Haar, NOT physical spatial/4D Wilson law. Each staple product Haar by exclusive side link; the six products per active link and across masks mutually independent (condition common passive links if needed, each exclusive side link still independently Haar). Sum s has isotropic direction independent of radius; r=m(β|s|), Q=s/|s| Haar quaternion almost surely. The exact conditional Wilson local mean replacing each active matrix is r_i Q_i. Since passive loop connectors lie outside chosen staple side links, Q_i independent of them and of radii, so 
    E_Haar |E_W[W_C|passive]|² = (1/4) ρ(β)^N, ρ(β)=E_{s_j iid SU(2) Haar} m(β|Σ s_j|)^2 < 1,
while all-link Haar E W_C²=1/4. The trace product is Haar after integrating one Q_i, and r_i independent gives equality. Thus the same mask can be exponentially EXPANSIVE in Walsh l1 and exponentially CONTRACTIVE in Haar L². This exact benchmark points to actual connected covariance/Gram rather than absolute loop coefficients. Similar reference contraction holds on U(1), so it is not R7 nonabelian input by itself, and Wilson reweighting cannot be replaced by Haar. Need an actual source-relative signed Gram estimate surviving physical volume and β wall, not a comparison via extensive density ratio.

Independent adversarial audit PASS (detail specialist): 64 cube coefficients reproduced, strict m(2) and monotonicity proof, tensorized sign realization on connected rectangle, continued fraction Schur and spectral second moment, exact coefficient signs. Scope pointwise dictionary obstruction, not true typical-law or all signed expansions.

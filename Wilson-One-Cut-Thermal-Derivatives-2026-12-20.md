# Thermal derivative and innovation moments of the actual one-cut Wilson forecast

20 December 2026. Follow-up to [#250](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/250), [#255](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/255) and [#258](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/258). Fixed aligned physical period and positive external guards. P below is the even integer lattice-step count. s+r=P−ℓ, ℓ=P/k, k even≥4, J=T^s A T^r, w=diag T^P, Z=Tr T^P, μ=w dHaar/Z, m=diag(J)/w, R_k=(Tr|A|^k/Z)^(2/k). A is the actual registered marked cell. T is positive projected transfer extended by zero on full link-Haar Hilbert space. β≥1.

## 1. Evaluation weights

For fixed invariant derivatives D^j at one link (j=1,2), let B_j=D^jT and w_j=diag(D^jT^P(D^j)*)=||D^j T^(P/2)(x,·)||². The half-kernel derivative is a conditional first-slab score polynomial of size β^(j/2) times a fixed polynomial in the local βd_p (#255). Jensen in the half bridge, then conditioning on x in the original homogeneous ring, gives ||w_j/w||_b≤C_b β^j for every fixed finite b by #36. #255's even trace gives ||B_j||_{S^P}≤C_jβ^(j/2) Z^(1/P). Diagonal w derivatives hit both endpoint first slabs, and conditional Jensen gives ordinary ||Dw/w||_b≤C_b√β, ||D²w/w||_b≤C_bβ. Derivative ratios on zero w_j use zero convention since evaluation rows then vanish; equivalently restrict supported finite spectral compressions and pass to limit. Imaginary heat powers contract on support. All interpolation below is analytic heat-power interpolation, not non-even entrywise Schatten domination.

## 2. Balanced placement, one pad ≥P/2

Assume r≥P/2 or swap endpoints. For a derivative on the long endpoint, evaluating T^(P/2) with a derivative in its long-side vector gives Cauchy square bound for the differentiated numerator divided by w:

    |numerator/w|² ≤ (w_j/w) diag(N)/w,   N=T^s A T^(2r−P) A* T^s.

The second factor has L^q(μ)≤R_k for q>1 near one by #250 balanced diagonal interpolation. Hölder with the ordinary evaluation-weight moments and exponent slack gives L^p norm O(β^(j/2)√R_k), some p>2.

For a derivative at the short endpoint, Cauchy instead gives squared numerator ratio ≤diag(B_j T^(s−1) A T^(2r−P) A* T^(s−1) B_j*)/w. Write d=1+(P/2−1)(1−1/q)≤s with q>1, C′=T^(s−d) A T^(2r−P) A* T^(s−d). Interpolate the weighted diagonal map h_d=diag(B_j T^(d−1) C′ T^(d−1) B_j*)/w_j, measure μ_j=w_j dHaar/Z. At q=1 and d=1, Schatten Hölder gives ||h||_{L¹(μ_j)}≤Cβ^j Z^(2/P−1)||C′||_{S^{P/(P−2)}}. At q=∞, d=P/2, eval vectors give norm≤||C′||∞. Thus analytic interpolation gives

    ||h_d||_{L^q(μ_j)} ≤ Cβ^(j/q) Z^(−1/u)||C′||_{S^u},
    1/u=(1−2/P)/q.

The remaining factors of C′ have reciprocal exponents 2/k+(2s−2d+2r−P)/P=(1−2/P)/q, so Z^(−1/u)||C′||_u≤R_k. To convert to ordinary μ, put r_j=w_j/w and use |r_j h_d|=(|h_d|r_j^(1/q)) r_j^(1−1/q) with Hölder at any q0<q and ordinary moments of r_j. Then ||r_j h_d||_{q0}≤C_P β^j R_k. Square root gives short-end derivative L^{2q0} O(β^(j/2)√R_k). Mixed second derivative uses a first derivative on each endpoint: use the differentiated long evaluation vector and the short interpolation, multiply both ratios before reverting to μ with slack. Its squared bound costs β²R_k. No negative powers of transfer are used.

## 3. Both pads exceed P/4 with fixed physical slack

For one differentiated end use h=diag(B_j T^(b−1) C′ T^c)/√(w_j w) and measure μ*=√(w_j/w)μ. At p=1, b=1,c=0, trace/Schatten gives norm≤C β^(j/2)Z^(1/P−1)||C′||_{S^{P/(P−1)}}. At p=∞, b=c=P/2, eval gives norm≤||C′||∞. Interpolate θ=1−1/p: b=1+(P/2−1)θ,c=Pθ/2,1/u=(1−1/P)/p. Choose p>2 sufficiently near 2 with b≤s,c≤r, spending one elementary step at the derivative end. Then C′=T^(s−b) A T^(r−c) has remaining exponents summing to 1−(b+c)/P=1/u. Thus ||h||_{L^p(μ*)}≤Cβ^(j/(2p))√R_k. Multiply by √(w_j/w), convert to μ with Hölder slack as above, and get β^(j/2)√R_k. For mixed first derivatives at both ends use B_1 and adjoint B_1 on two sides, geometric mean of the two derivative eval weights and matching weighted measure. L1 endpoint b=c=1 costs βZ^(2/P−1) via two S^P factors; L∞ b=c=P/2 is eval; inverse domain exponent (1−2/P)/p. Same Hölder conversion yields β√R_k. These arguments apply to real or mixed fixed unit invariant directions, finitely many per link.

For fixed compatible k≥4 the long-pad and both-quarter cases cover fixed aligned geometries; at k=4, an exact quarter/half boundary is balanced, but sequences approaching it with only microscopic slack on neither side do not provide a uniform p>2 by these proofs. k≥6 gives overlap of regimes. Require fixed physical positive pads and actual supported exponents, not silently rounded or shrinking guards.

## 4. Derivative and redraw moments of the actual one-cut forecast

Diagonal derivatives sum endpoint derivatives and mixed terms. Apply quotient rule, ordinary moments of w-derivative scores, and #250's actual m L^p with some positive slack. Thus for some p>2 at fixed P and genuinely aligned pads, along sufficiently fine meshes,

    ||D_e m||_p ≤ C_P √β √R_k,    ||D_e²m||_p ≤ C_P β √R_k.       (1)

Constants need not be uniform over P or source placements. For conditional single-link vMF concentration κ=β|S| the Poincaré constant ≤C/(1+κ). One proof at κ large takes t=q·mode, L=Δ+κ∇t·∇ and positive W=e^{aκ(1−t)} for 0<a<1. Then −LW/W=a(1−a)κ²(1−t²)−3aκt≥cκ on t≤1/2, and ≥−3aκ globally. Ground-state IBP gives ∫(−LW/W)g²≤∫|∇g|². Subtract cap mean, use the convex-cap Neumann estimate Ric+Hess(−κt)=(2+κt)g≥κ/2 on t>1/2 to control the cap, then the Lyapunov bound controls its complement. Small κ compare to Haar. L^p centering follows by applying L² Poincaré to positive/negative parts to power p/2 about a median (support at most 1/2) and Hölder; ||g−Eg||p≤C_p(1+κ)^−1/2||∇g||p.

For full exterior F freezing every link except e, apply conditional centering. Strong staples |S|≥c give factor β^-1/2; weak staples imply Σ incident d_p≥6−c, ordinary probability exponentially small in β by #36. Use derivative exponent slack to absorb their missing β^-1/2 through Hölder. Hence for some p0>2,

    ||m−E[m|F]||_{p0} ≤ C_P√R_k.                          (2)

Ordinary and angular one-link redraw increments satisfy the same bound with constant factor by triangle and identical Wilson marginals. This is FULL spectator innovation, NOT centering given only other cut links. For a rare event in the actual one-cut redraw law of probability η, its squared innovation mass ≤C_P R_k η^(1−2/p0). Without a sum-localization theorem this is per link, not summable automatically.

Conditional ordinary heatbath generator L_e=Δ_e+β∇_e(S·q)·∇_e. Fixed local plaquette estimates give drift ||β∇(S·q)||_b≤C_b√β by #36. Equation (1) and Hölder therefore yield ||L_e m||₂≤C_P β√R_k. Conditional integration by parts and Cauchy give

    E Var(m|F) ≥ c_P β^-2 (E|∇_e m|²)^2/R_k.               (3)

This improves the cutoff cost of the earlier ordinary gradient criterion for the **one-cut** mark; it is not a gradient lower. Full exterior variance is at most ordinary cut-rest variance, not conversely. Three independent checks audited interpolation placements, mixed derivatives, evaluation weights, vMF cap and generator argument. No extension to the full two-cut quotient without source-specific approximation or marked joint score bounds. **No continuum mass-gap proof.**

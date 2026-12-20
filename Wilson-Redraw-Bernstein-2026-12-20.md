# Bernstein concentration for the actual selected Wilson redraw innovation

20 December 2026. Follow-up to [#248](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/248), [#249](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/249), [#252](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/252) and [#36](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36). No claim of distant shear decay.

## 1. Actual sparse-block redraw

Let H=Σ_o w_o P_q(o,U), where P_q is the same finite-stencil selected polynomial of #248, with finite real weights. Choose separated fixed-size active link blocks B_i as in #249, so no plaquette nor source stencil meets two active blocks. Freeze their common complement F. Conditional on F, H=H_F+Σ_i H_i, with independent active blocks. Let U' be obtained by conditionally independent redraw of all B_i; each full marginal U and U' is the actual Wilson law. Put Δ_i=β(H_i(U)−H_i(U')), Δ=ΣΔ_i, X=β(H−E[H|F]). Define b_i as the sum of |w_o| of anchors whose source touches B_i; b=max b_i, V=Σ b_i². By the fixed local envelope of #248 there exist plaquette sets A_i of at most s faces, overlap ≤m independent of lattice, such that |Δ_i|≤C0 b_i Y_i, Y_i=X_i(U)+X_i(U'), X_i=Σ_{p∈A_i}βd_p. Zero-weight blocks can be omitted. The A_i need not be independent and may include frozen faces.

For |t|b≤c=1/(8mC0), independent conditional symmetric pairs give

    E exp(tΔ)=E ∏_i [1+E(cosh(tΔ_i)−1 | F)].

Expand over subsets I. The conditional expectations can be multiplied as the conditional expectation of the product of the cosh-minus-one factors since Δ_i are independent given F. The deterministic bounds cosh z−1≤z²exp(|z|)/2 and y²≤C_eta exp(eta y), eta=1/(8m), give each product upper bound (C t²)^|I|∏ b_i² exp[(Σ_{i∈I}Y_i)/(4m)]. Cauchy–Schwarz on the two copies (not independence under the full law) bounds the exponential expectation by E exp[(Σ_{i∈I}X_i)/(2m)]. The coefficient per face is ≤1/2; by #36 and −log(1−u)≤2u for u≤1/2, this is ≤exp(3s|I|/(2m)). Sum all subsets:

    E exp(tΔ) ≤ ∏_i(1+C t² b_i²) ≤ exp(Ct²V).                  (1)

Conditional Jensen integrating U' gives E exp(tX)≤E exp(tΔ)≤exp(Ct²V). Hence both have two-sided tail ≤2exp[−c' min(u²/V,u/b)] for all u>0. Constants depend only on local stencil and block overlap. In particular for the fixed smooth smear #249 with N comparable equal weights, thermal innovation standard deviation is of order |γ|√N/β, and this Bernstein upper tail complements its lower variance. This is an *integrated* estimate, not uniform conditional on arbitrary full spectator histories: a one-link zero-staple exterior can give O(1) conditional noise for local nonconstant probes.

## 2. Cut-weighted extension

Let G(C)≥0 be any cut-measurable weight of positive finite total mass, with C⊂F. Use the normalized tilted law ν=G μ/E G. The conditional kernels given F are unchanged; U,U' have the same tilted marginal. Suppose all A_i are eligible fully mutable faces in an embedded comparison box with arbitrary pins including all cut links inside, and let K=72βL³+24βf or the smaller one-sided MGF comparison cost of #252. In the exponential bound for each nonempty subset use #252 and tower conditioned on only the box exterior/pins, NOT the full sparse-redraw exterior F (which may freeze many A_i faces). This yields e^K exp(3s|I|/(2m)); the empty term remains 1. Thus

    E_ν exp(tΔ), E_ν exp(tX) ≤ 1+e^K[exp(Ct²V)−1] ≤ exp(K+Ct²V).    (2)

The same two-sided Bernstein tail pays K in its exponent, useful only at scales beyond √(KV) or Kb. Integrating the capped tail gives for fixed p≥1, ||Δ||_{L^p(ν)}, ||X||_{L^p(ν)} ≤ C[√((K+p+1)V)+(K+p+1)b]; not uniform variance if K grows. For a dense comparison box with L≫β, f=O(L³) and N comparable to L⁴ local equal-weight marks, K/N→0, so fixed nonzero deviations per active mark are exponentially suppressed uniformly under arbitrary cut weighting. This is not the physical normalized shear forecast. All deficit-envelope faces must be eligible in the comparison specification, and a common K must cover every nonempty subset.

## 3. Square tilts and scope

For a bare local source P_q or another R with normalized fourth moment (ER⁴)^(1/2)/ER²≤C, Cauchy–Schwarz yields (1) with a constant prefactor under R² tilt on half the t range (the tilt may shift the mean). For its own innovation-square tilt #249 supplies this bounded ratio for the selected dense smear. Do not claim a general full uncentered smear-square tilt.

X and Δ are orthogonal to all exterior-measurable marks, so local innovation noise remains separate from the late reflected baseline. The conditional means may still add coherently. #252 does not control pinned-touching deficit envelopes or the joint hard endpoint relation. No uniform separated correlation contraction follows. Three independent checks reviewed the conditional expansion, Wilson moment envelope, replica comparison, tilt measurability and constants.

**The continuum mass gap remains unproved.**

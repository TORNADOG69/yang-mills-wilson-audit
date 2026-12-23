# Improved growing radius for actual matched microscopic source Gram

23 December 2026. Direct refinement of pinned conditional Laplace quantitative loss, preserving local compact twist/Ward proof unchanged. Strongest two-sided actual Wilson source Gram from recent notes extends to L=floor(beta^epsilon), any fixed 0<epsilon≤1/100 on sufficiently padded accepted tori (R=L³ nonwrapping). All physical caveats unchanged.

## 1. Better center estimate from minimizing action
Short cubical passive+active tree: Hessian H on active cotree tangents λ_min≥c L^-8, active/pass Hess blocks H,D,H_pass uniformly bounded above by local incidence. Passive good log vector w scaled √beta obeys ||w||≤C L^4√K, K=C_M log beta (from loop fillings ≤CL² plaquettes and #36). Gaussian center Cw=−H^-1 D w. Prior conservative bound ||Cw||≤CL^12√K lost whole inverse H. Since full quadratic plaquette energy is PSD and minimizer, complete square:
 Q_act(z,w)=1/2(z−Cw)^T H(z−Cw)+1/2 w^T(H_pass−D^T H^-1D)w.
Schur complement nonnegative, hence ||H^1/2 Cw||² =w^T D^T H^-1 D w≤w^T H_pass w≤C||w||². Therefore
 ||Cw||≤C L^4||w||≤C L^8√K.
No new probabilistic assumption.

## 2. Tighter truncation and errors
Choose R0=C_* L^8 sqrt(log beta) with large constant depending good K threshold and geometric constants. Global tree coercivity beta V_active≥c L^-8||z||²−C L^4K; denominator lower beta^-d/2 exp(−C L^8K), d≤CL^4 (same small-chart lower). Hence actual tail ||z||>R0 ≤exp[−c C_*² L^8 log beta+C L^8K+C L^4 log beta] ≤exp(−c' L^8 log beta) by suitable C_*. Gaussian mean bound now ≤R0/4, covariance op≤CL^8, trace≤CL^12, so Gaussian tail similarly exp(−c R0²/L^8 + O(L^4))≤exp(−c' L^8 log beta). Works uniformly shifted passive w in same good balls. On truncation, local action Taylor error δ≤C beta^-1/2 R0³+C beta^-1 R0² (Haar Jacobian). Linear conditional curvature moment error ≤C beta^-1/2 R0^4+C beta^-1 R0³; quadratic polynomial moment error ≤C beta^-1/2 R0^5+C beta^-1 R0^4, plus superpolynomial small tails. These are precisely prior proofs with smaller truncation. At epsilon≤1/100:
 beta^-1/2 R0^5=O(beta^-1/2 L^40 polylog beta)=o(L^-5),
 beta^-1/2 R0^4=o(L^-3).
Thus adequate for actual compact-taper lower with τ=L^-2 and temporal b≥1 (signal τ² b/L≥L^-5), and for conditional upper of Q centered differences after multiplying beta^-1.

## 3. Compatibility with actual local twist/Hodge bounds
No other estimates in earlier notes force epsilon≤1/220:
- Actual mean-zero annulus difference Hodge Ward at R=L³: score Taylor error relative β^-1/2 bL^-3 is O(β^-1/2 L^26), Hessian error relative main O(β^-1/2 L^22); residual non-Abelian error relative O(β^-1/2 L^18). All vanish ε≤1/100.
- Local compact twist finite-s Hess correction O(L^10 polylog)/βL² and score residual L^7/(√beta L) vanish. Mean-zero magnetic tests use b=L in above Hodge proof.
- Common-frame comparison loop over padding R gives error O(R²/beta)=O(L^6/beta), negligible versus β^-1/2 bL^-3.
- Full-taper shift entropy H correction ratio L^6/√beta and BCH errors negligible. With τ=L^-2, BCH graph error relative temporal signal bounded by earlier crude β^-1/2 polynomial L (short-tree estimate exponent at most 31+1), still vanishes. Better center estimate may sharpen further but unnecessary.
- Good-set bad probability beta^-M and deterministic or moment bounds absorb any fixed polynomial using large M.

Therefore on accepted torus with p and spatial sides large enough for nonwrapping R=L³ padding, actual exterior-projected source Gram matching lower/upper remains
 c beta^-2 L^-8 Wφ² ≤Var(E[Σφ P_x|O])≤ C beta^-2 L^-8 Wφ²,
 c beta^-2 b²L^-10 Wφ² ≤Var(E[Σφ(P_x−P_{x+b})|O])≤ C beta^-2 b²L^-10 Wφ²,
for central nonnegative φ, 1≤b≤cL, fixed #64 polynomial and appropriate pin geometry, now L≤beta^(1/100). All prior proof scope (actual Wilson positive transfer, root-frame, conditional exterior projection, not RG physical variables) applies. Physical radius still vanishes. To substantially improve powers further need sharper pinned Hessian/conditional high-dimensional Laplace, not merely local compact twist.

## 4. Further improvement: projected full-good competitor, epsilon≤1/80

Instead of passive good defined only by its own log/energy bounds, use projection of full-good shell set onto passive variables: a passive configuration belongs if it has at least one active realization with every filling/affected plaquette beta E≤K. This is measurable (compact projection of closed good set in finite local coordinates) and has probability≥1−beta^-M by original #36 good event. For each such w choose any good competitor z0 (no measurable selector needed). Tree fillings bound ||z0||≤CL^4√K as all cotree logs bounded CL²√K pointwise. Actual scaled plaquette log ≤C√K; linearized curl at that realization differs by ≤C L^4 K/√beta per plaquette via BCH, negligible for epsilon≤1/80. Thus Q_act(z0,w)≤CL^4 K (number plaquettes CL^4), improving prior w-only bound L^8K. Gaussian minimizer Cw satisfies Q(z0,w)−Q(Cw,w)=1/2||H^1/2(z0−Cw)||²≤Q(z0,w). Therefore ||Cw−z0||≤CL^4·L²√K=CL^6√K, and ||Cw||≤CL^6√K. Conditional denominator lower now integrate scaled z coordinate unit boxes centered z0: quadratic action≤CL^4K by competitor curl norm and bounded incidence, Taylor remainder O(beta^-1/2 (||z0||+√d+||w||)^3)=o(1) at ε≤1/80, Haar Jacobian also. Thus denominator≥beta^-d/2 exp(−CL^4K). Global coercive tail with R0=C_* L^6√logβ gives −cL^-8 R0²=−c C_*² L^4 logβ swallowing denominator and entropy d logβ. Gaussian tail likewise since mean≤R0/4. Conditional moment errors same formulas with this R0, quadratic error β^-1/2R0^5=O(beta^-1/2 L^30 polylog)=o(L^-5) for epsilon≤1/80. Lower compact-taper shifts of full good configurations with τ=L^-2 and max|v|≤CL² displace every raw cotree link by ≤C/√beta and plaquette deficit remains O(K/beta), so shifted passive configurations again admit full-good competitor (enlarge K constant). Thus upper and lower Laplace conditions valid. All other prior proof exponents checked in §3 still hold at epsilon≤1/80 (most restrictive Hodge relative error β^-1/2 L^26). Consequently matching actual unsigned and first temporal-difference conditional running source Gram extends to L≤beta^(1/80) under same geometry and physical caveats. This improvement crucially uses existence of good active filling, not assumed typical conditional minimizer curvature.

# Clean local cut laws do not close a block: a covariance criterion

Dec 15, 2026. Applies to the exact Wilson cut representation on plaquette-disjoint selected links, with a specified clean restriction. The sufficient block estimate is proved for the Gaussian reference; its hypothesis is not established for 4D Wilson. A separate counterexample concerns the class of cut kernels, not the actual Wilson interior measure.

## 1. Exact block law and its Hessian

Fix the other links on both cuts. Let I be m spatial links in one cut, with no spatial plaquette containing two of them and no temporal plaquette containing two marked links. Each marked q_e in S³ has four spatial staples with sum A_e, and one temporal staple v_e per half. Neither A nor the map from interior to the v's depends on a marked q. Dropping constants, the exact density in q is

    exp(β Σ_e q_e·A_e) K(q)^2,     K(q) = ∫ exp(β Σ_e q_e·v_e) dν(v).

The joint latent law ν is not a product in general. A fixed support restriction of ν independent of q retains this formula, with both copies given the same restriction. Fix the e-th quaternion radial axis at A_e/|A_e|, and write q_e=(s_e,z_e/√β), s_e=sqrt(1−|z_e|²/β). Use the convex product of balls |z_e|<R and restrict v_e to radius R'/√β about the radial axis. Suppose |A_e|≥4−d/β with d fixed. If the support restriction has positive ν mass, define ν_z by tilting ν by K's exponential. Its score vector L has e-th 3-vector

    L_e = √β v_(e,perp) − v_(e,0) z_e/s_e.

The Hessian of log K is the expected Hessian of the exponent plus Cov_(ν_z)(L). Haar chart density is proportional to ∏s_e^(-1). The deterministic contribution to the log density Hessian is block diagonal:

    −(|A_e|+2 E_(ν_z) v_(e,0)) [ I/s_e + z_e z_e^T/(β s_e³) ]
        + Hessian_z_e(−log s_e).

The Hessian of −log s is I/(β s²) + 2 z z^T/(β² s⁴). Since v_(e,0)≥1−(R')²/(2β), each deterministic block is ≤−(6−C(R,R',d)/β) I. Consequently, if uniformly on the chart

    ||Cov_(ν_z)(L)||_op ≤ 3−η,     η>0,

then the negative log density has Hessian at least (2η−C/β) I. For sufficiently large β, its Poincaré constant in z is ≤1/η by the convex-domain strongly log-concave Poincaré inequality. On each scaled chart the inverse metric is β(I−zz^T/β), so the Poincaré constant for SU(2) gradients is O(1/(βη)), independent of m. In particular it suffices to bound the summed off-diagonal covariance blocks in block row norm plus the diagonal operator norm by 3−η.

The condition controls all linear combinations of hidden torques, not merely each torque's variance or magnitude. It does not itself bound how large the actual signed shear is, remove the chart restriction, or imply physical-time decay.

## 2. Exact positive check in the quadratic Wilson reference

In temporal gauge consider a finite Gaussian half-slab with fluctuations x_t and half action

    (1/2) Σ_t ||x_(t+1)−x_t||² + (1/2) Σ_(t≥1) x_t^T B_t x_t,

where B_t≥0 is the spatial curl quadratic form (or any positive semidefinite form), x_0 is fixed and the far end is free or fixed. There may also be fixed exterior values: fixing coordinates removes rows and columns and may add linear terms. The precision Q in the interior always satisfies y^T Q y≥||y_1||² because of the first temporal bond, for variations with y_0=0. The full Q is positive definite on the finite slab by anchoring that bond and all following differences. Therefore

    b^T (Q^(-1))_(11) b
      = sup_y [2 b·y_1 − y^T Q y] ≤ ||b||².

So the full first interior slice score covariance is ≤I, even before restricting to the selected links. The full cut precision on a plaquette-disjoint subset is at least 4I: the spatial curl form restricted to that subset is diagonal 4I in three spatial dimensions and the two halves together contribute 2I−2(Q^(-1))_(11)≥0. In particular a proof in the actual Wilson setting only needs to preserve a margin below 3, not prove an exact ≤1 inequality. A local Gaussian approximation to individual links does not establish this matrix inequality, and the Gaussian reference does not give a positive full 4D mass gap.

## 3. Natural-scale cap clean counterexample

Take A_e=4q0 for m links, all using local frames (q0,w), w orthogonal to q0. Pick fixed c>0 and β large. Let the joint latent ν be the equal mixture of two *common signs*, with every v_e=cos(c/√β) q0 + ε sin(c/√β) w, ε∈{−1,+1}. Thus all hidden staples are within c/√β of q0. Restrict every q_e to the geodesic cap R/√β for any fixed R>0. For any e, its site conditional under this entire cut law has Poincaré constant O(1/β) uniformly in other sites by the clean local comparison. Set h=β sin(c/√β), Y_e=h(q_e·w), S=Σ_e Y_e. The exact joint cut law is proportional to

    cosh²(S) dλ_β^{⊗m},
    dλ_β(q) ∝ 1_cap(q) exp(β(4+2cos(c/√β)) q·q0) dHaar(q).

λ_β is symmetric in Y. Put M_β=E_λ exp(2Y)>1 since Y is not constant. The normalizer is (M_β^m+1)/2. The conditional half predictor of the sign ε is f(q)=tanh S. It has mean zero and
    Var(f)=(M_β^m−1)/(M_β^m+1).
The gradient numerator after multiplying by cosh² S is at most m h², since |∇_q(q·w)|≤1 and the integrand retains only sech² S. Thus the best constant γ in γ Var(f)≤E|∇f|² is bounded by

    γ ≤ 2m h²/(M_β^m−1).

This barrier is exponential in m even after natural weak-coupling scaling: M_β tends to the expectation of exp(2c z_1) in the Euclidean radius-R ball with density proportional to exp(−3|z|²), strictly greater than 1, and h²/β→c². At z=0 the posterior sign is fair and the score covariance has eigenvalue m h²/β, exactly the collective direction absent in an entry-by-entry clean analysis.

This does not assert such lockstep latent staples occur in a 4D Wilson ensemble. It rules out using the clean cap bound and one-link estimates alone to claim a block bound for arbitrary half laws. In the actual Wilson problem the next target is a dimension-uniform bound, or an appropriate signed weighted substitute, for the covariance of latent staple scores conditioned on the cut. The quadratic reference explains what precision inequality to try to preserve.

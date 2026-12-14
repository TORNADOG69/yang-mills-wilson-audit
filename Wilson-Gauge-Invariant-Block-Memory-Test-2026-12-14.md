# Conjugation-invariant growing-block memory with bounded local defects

14 December 2026. Follow-up to [#109](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/109). Its fixed-axis witness was not invariant under residual color rotations. Here a relative orientation survives the symmetry projection. This is a test of assumptions on the Wilson-type posterior, not an example of the actual Wilson vacuum or a counterexample to the mass gap.

## A rotation-invariant test law

Split a plaquette-independent link set into groups A,B of k links. Use unit quaternions x_i,y_i; write x_i=(x_i0,x_i⊥) with x_i⊥ in R³. Let R_β=4+√(1−1/β). Multiply the Wilson kinetic product exp(βΣ_i x_i·y_i) by H(x)H(y), where

    H(x)=exp(β R_β Σ_i x_i0) (1/2) Σ_(η=±1) ∫_(n∈S²) exp(√β n·[Σ_A x_i⊥ + ηΣ_B x_i⊥]) dn.

Here dn is normalized. The spatial tilt is 4e, e the identity quaternion; the remaining mixing consists of Wilson-strength unit vectors (√(1−1/β), n/√β) on A and (√(1−1/β), ηn/√β) on B. In each branch the tilts are products and the mixture is smooth and positive. All weights and the row transfer commute with simultaneous conjugation; the transfer is positive by the tensor expansion of the kinetic factors as in #109.

Let f(x)=sign(U_A(x)·U_B(x)), where U_C=(√β/k)Σ_C x_i⊥. This is invariant under simultaneous conjugation. For a fixed identity exterior whose retained links connect all vertices, this is the residual gauge group. Equivalently the links can first be transported to a common base point by a retained tree: use the holonomy obtained by following the tree from the root to the link, crossing it and following the tree back. The holonomies transform by conjugation at the root. The scalar product of their summed imaginary quaternion parts is invariant. Such a retained exterior is possible: take e.g. first-direction links at one first coordinate and with even transverse coordinates, on a large even torus. No two share a plaquette and at least one link across each cut in the first direction is retained. Simultaneous inversion of the B links on the two slices preserves the joint law but reverses f. Its zero set is Haar null; hence f is mean zero with norm one.

## Branch alignment and exponential memory

Condition on the two prior variables (η,n) and (η',n'). The k link pairs in each group are iid: the tilt directions are (n,n') on A and (η n,η' n') on B. For one pair at directions (p,q), the scaled transverse variables ξ,ζ have a uniform Gaussian limit with precision [[6I,−I],[−I,6I]], linear terms p·ξ+q·ζ and limiting means (6p+q)/35,(p+6q)/35. The common-normalizer formula is

    log Z_β(p,q) = c_β + (p·q)/35 + o(1),

uniformly in unit p,q. To justify this apply the chart argument of #109: subtract β(1+2R_β) from the exponent, bound it by C−cβ[(1−x₀)+(1−y₀)] uniformly in p,q by Cauchy and completing a square, and use dominated expansion on northern charts; outside either chart the integral is exponentially small. This also gives uniform exponential moments for the scaled coordinates and uniform fixed-order moments of both spatial and temporal scaled deficits. The Gaussian formulas follow by inverting the displayed matrix. Uniformity follows from bounds independent of p,q and compactness of their parameter space (or uniform Taylor expansion on bounded chart regions).

Put t=n·n'. When ηη'=−1, the branch weight is [Z_β(t)Z_β(−t)]^k and the linear dot terms cancel in its log. For ηη'=1 and t≥3/4 the log weight exceeds 2k c_β by at least (3/2)k/35−o(k); this cap of relative orientations has probability 1/8. Bounding the two normalizer errors by 1/1000 each gives Pr(η≠η')≤8 exp(−k/35) for large β, since (3/2)/35−4/1000>1/35.

When η=η', on either slice the conditional mean in B is η times that on A by the exact transverse sign symmetry. The limiting A means have length at least 1/7 for all n,n'; for large β the lengths are at least 1/8. The four sample means (A and B on both slices) deviate from their respective means by at most 1/40 except on an event of probability C exp(−c k), uniformly in directions. Indeed each centered coordinate has a uniform bound log E exp(tξ_centered)≤C₀t² for |t|≤1 from the uniform exponential moments, so the iid Chernoff bound at a fixed small t controls each coordinate, and a finite union controls the Euclidean norm. On this event f takes the sign η on both slices: for a mean of length r≥1/8 the signed dot product is ≥r²−2r/40−1/40²>0. Thus Pr[f(X)≠f(Y)]≤C' exp(−c' k) for some universal c'>0. Choose fixed K large enough that c'K≥3 and take k=ceil(Kβ). The test form <f,(I−T)f>=2 Pr[f(X)≠f(Y)] is then O(exp(−3β)), which is o(a) for β=(11/(3π²)+o(1)) log(1/a); I−T² is bounded by 2(I−T). All fixed local scaled deficit moments remain bounded under the mixtures; |f|²=1 so the trial-state weight does not alter those moments here.

## What survives and what is still missing

A common color rotation no longer removes the obstruction: it cannot reverse the angle between two groups. Local moment estimates and residual gauge invariance, even together, therefore cannot replace connected control of the actual Wilson posterior in a growing block. The trial law is not the original Wilson ground-state law, and f is not the fixed local shear in #64. The calculation says which extrapolation fails, not that Wilson shear decays slowly or that the mass gap is false.

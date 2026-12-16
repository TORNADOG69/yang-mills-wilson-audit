# All-depth twist bound with odd and exponentially local interactions
Dec 16, 2026. Follow-up to [#178](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/178), with the flat quadratic fibers of [#176](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/176) and [#177](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/177).

**Claim.** In #178's Euclidean fiber model the all-depth bound |F_n''(θ)| ≤ C V exp(-c M) needs neither X↦-X symmetry nor a strict finite range for the added interactions. It holds for the exact integral, under the uniform convexity and lifted locality hypotheses below. The point is to control nonzero local means without a factor growing with the volume. This is still a conditional model result, not claimed for the true iterated Wilson density.

## Assumptions and local moment lemma

Keep the #178 twisted quadratic action, with uniform exponentially summable lifted kernel. Local additions are C² potentials U_P on lists of fiber variables at lifted sites P (allowing distinct arguments that coincide after periodization). Each list has an anchor, and arguments are rotated to the anchor by the seam transports along coordinate paths whose twisted coordinate proceeds monotonically. U_P is invariant under simultaneous adjoint rotations in its arguments, but need not be even. Let r_P be the maximum lifted lattice distance of any argument to the anchor and b_P=|P|. Assume
```
B_P = ||DU_P(0)|| + sup ||D²U_P||,
sup_x sum_(P containing x, with multiplicity) e^(η r_P)(1+b_P)^2 B_P ≤ A.
```
The incidence is on torus sites, including all folded argument occurrences. Additive constants U_P(0) can be subtracted. Take the full Hessian S'' ≥ a I>0 uniformly in the field, period, depth and seam angles. The displayed budget supplies a nonnegative symmetric exponentially summable envelope h_xy for the block Hessian, since any two arguments of P are at circle/torus distance at most 2 r_P. It also gives a uniform site bound g=||DS(0)||_∞. For a fixed ring this family is C² by absolute convergence of values and derivatives on bounded sets (the angles add only polynomial factors in r_P, covered by reducing η), and differentiation under the Gaussian upper tail is valid.

Write m_x=E X_x, v=sqrt(d_f/a), where d_f is the cell coordinate dimension. Brascamp–Lieb gives ||X_x-m_x||_(L²)≤v. Integration by parts gives E DS(X)=0; this yields
```
||DS(m)_x|| ≤ E||DS(m)_x-DS(X)_x|| ≤ v sum_y h_xy.
A_m = ∫_0^1 S''(t m) dt,    A_m m=DS(m)-DS(0).
```
A_m≥a I and has the same locality envelope. Conjugate A_m by the lattice-index weight exp(γ dist(·,y)) for each fixed column y. Weighted Schur bounds give a perturbation of norm O(γ), independent of volume; choose γ so the norm is ≤a/2. The inverse kernel then satisfies ||(A_m^-1)_xy||≤(2/a) exp(-γ dist(x,y)). Its absolute row sums are bounded uniformly because balls for the periodic l1 metric grow no faster than on Z⁴. Applying the inverse on ℓ∞ to the equality above gives
```
sup_x (E|X_x|²)^1/2 ≤ v + ||A_m^-1||_(∞→∞) (g + v sup_x sum_y h_xy).
```
In particular, no global parity, zero-mean assumption or sup norm of the sampled field is needed. Uniform convexity alone without localized Hessian and bounded force at the origin does not yield this argument.

## Two seams and exponentially local potentials

Place the cuts at opposite positions; let D be their separation minus one lattice step. For each P all anchor paths lie in the lifted range from the anchor's twisted coordinate minus r_P to that coordinate plus r_P. A patch affected by both cuts has r_P≥D/2, so its mixed derivative is a tail term. A patch of radius r_P<D/8 affected by one cut has all its argument sites within 2r_P of that cut. The retained score gradients at the two cuts are therefore separated by at least D/2. The orthogonal slab rotation again relocates one seam exactly to the other; invariance is under simultaneous rotations (no sign symmetry is used).

For clarity on the summability: each angle derivative of an argument multiplies its norm by at most C(1+r_P); the mixed second derivative by at most C(1+r_P)^2. The local moment lemma gives ||(X_y)_(y in P)||_(L²) ≤ C sqrt(b_P), even with repeated arguments. On this vector, ||DU_P||≤B_P(1+||X_P||). The expected mixed term is thus bounded by C B_P (1+b_P)(1+r_P)^2. The field-gradient L² norm of a first score, per argument occurrence, is bounded by C B_P (1+b_P)(1+r_P), using D²U_P and the same moment; summing incident terms bounds it per site. The displayed lifted budget absorbs those polynomial factors while keeping exponential tails in r_P. Thus E|S_st|≤ C V exp(-c D), retained score-gradient norms are at most C sqrt(V), and removed gradient norms at most C sqrt(V) exp(-c D). The quadratic long jumps obey the independent estimates of #178. Apply the weighted Helffer–Sjöstrand inverse as in [#178](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/178) and [Helffer 1998](https://doi.org/10.1006/jfan.1997.3239) to F''=E S_st−Cov(S_s,S_t). For bounded small M the same unweighted moment and covariance bounds give |F''|≤CV, with a change in C.

For an actual odd rotation-invariant example use a small multiple of det[v_1,v_2,v_3] exp(-sum_i ||v_i||²) in a local transported triple. The adjoint action of SU(2) is proper orthogonal, so this is invariant under simultaneous rotations; it is odd under inversion and has a cubic Taylor term. All its derivatives through second order are bounded, so finite overlap and a small enough coupling preserve the uniform floor. This is a constructed example, not identification with the Wilson cubic.

**Checks.** The checker uses deterministic quadrature for an asymmetric strongly convex model, verifies the integration-by-parts and segment-mean estimates, and checks the odd rotation-invariant triple on rotated inputs. These are finite diagnostics. The actual obstructing task remains to bound the true iterated small-field remainder including the constrained lift and Jacobian in the stated norms, and to control boundary failures and large fields in the signed observable. No claim about [#64 Eq. (6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) or a mass gap.


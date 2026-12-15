# A gauge-uniform winding obstruction for the Wilson replica seam (2026-12-16)

**Scope.** Exact finite periodic four-dimensional SU(2) Wilson geometry. This rules out a pointwise seam-contraction route even after optimizing the residual spatial gauges, on an explicitly described family. It is not a probability estimate, does not contradict a mass gap, and does not establish the ratio bound in [#64, section 4, equation (6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64). It complements the winding-memory example in [#142](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/142).

## 1. Nonflat, all-gauge lower bound

Identify SU(2) with unit quaternions. For one non-wrap temporal seam take the temporal links to be identity. Write u_e,a_e for the lower and upper spatial link on bond e in one copy, and v_e,b_e in the other, after an arbitrary relative gauge h_x on spatial vertices, applied identically to both adjacent slices so that temporal links stay identity. All original plaquette traces and all conjugacy angles of spatial Wilson loops are unchanged by this gauge. The half log-weight difference against exchanging the upper spatial links at this seam has contribution

    D = (β/2) Σ_e (u_e−v_e)·(a_e−b_e).

For a true finite periodic separating cut one may also have other seams; this note controls just one contribution. Define E as the sum over these temporal faces of 1 minus the normalized real plaquette trace, in both copies. With M0=Σ||u−v||² and M1=Σ||a−b||², polarization gives

    4D/β = M0 + M1 − Σ ||(a−u)−(b−v)||² ≥ M0 + M1 − 4E.

Indeed ||q−p||²=2(1−q·p) on S³, and ||X−Y||²≤2||X||²+2||Y||². Now, on each slice choose *any* edge-disjoint family of spatial loops. For loop l, let m_l denote length and δ_{s,l} be the absolute difference between its two conjugacy angles in [0,π]. The bi-invariant angular metric has distance from the identity equal to that angle. Its triangle inequality for products gives δ_{s,l}≤Σ_{e in l} d(U_e,V_e), in either edge orientation. Since ||U−V||≥2d(U,V)/π, Cauchy–Schwarz gives a contribution at least 4δ_{s,l}²/(π² m_l) to M_s. Disjointness prevents reusing the norm. Therefore the following holds simultaneously for **all** relative gauges preserving the temporal links on the seam:

    D ≥ (β/π²) Σ_{s=0,1} Σ_{l on slice s} δ_{s,l}² / m_l − β E.

This nonflat estimate is useful only if winding mismatch beats the *actual* temporal plaquette deficits. E can dominate in Wilson samples; no ensemble lower bound is assumed.

## 2. Sharp order and scope

On the spatial L³ torus, take the first copy trivial and the second with constant exp(θX/L) along x1 and identity on other directions, 0<θ≤π, ||X||=1, on both adjacent slices. All seam temporal plaquettes are identity, E=0. Each of the L² disjoint x1 loops has mismatch θ. The boxed estimate above gives D≥2βθ²L/π² in every relative temporal gauge. The displayed representative already has D=β L³(1−cos(θ/L))≤βθ²L/2. Thus the **optimal** pointwise seam cost still grows linearly in L at fixed θ and β; apparent O(L²) costs from piling the twist onto wrap links are not intrinsic.

If both local sources can vary on off-seam link sets, those links may be changed without affecting D. Thus the obstruction is not inherently restricted to configurations with zero endpoint insertion. This is an existential statement about particular fields, not a bound on their equilibrium probability. The nonflat inequality also shows why each finite example persists under sufficiently small perturbations of the neighboring slices.

## 3. Why pointwise alignment is not a covariance estimate

Other configurations can have both signs of D in the same relative gauge orbit. On an even spatial torus put all lower links of U equal to 1 and all upper links equal to c=3/5+(4/5)i. Reverse these in V. At h=1 each face gives D/β=−2/5. Apply the static checkerboard center gauge to V; each spatial link changes sign, and each face now gives D/β=8/5. The gauges are connected by paths in SU(2) at the odd vertices, so some intermediate frame has D=0. This example is exact and does not change physical Wilson-loop traces. Selecting that frame separately for each pair does not establish that the original two-copy integration or the swap-orbit conditional law is preserved. In particular one cannot replace tanh(D) in a covariance identity by the pointwise optimized value.

**Checks.** The two checkerboard face values follow from rational quaternion dot products. Separately, 600 random finite arrays on side lengths 4, 6 and 8 numerically checked the polarization formula and the loop mismatch lower bound; those are algebra diagnostics, not lattice sampling or a rigorous numerical estimate. The proofs above do not use those checks.

**Remaining estimate.** Control the source-weighted sign cancellations under the actual Wilson two-copy measure, with constants in physical units and relative to the separated shear baseline of #64. Neither a worst-case seam estimate nor a best-fit gauge per snapshot supplies that control.

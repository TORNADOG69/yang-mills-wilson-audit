# Actual first-step microscopic orientation-bad cluster tail with retained local shells

23 December 2026. Uses audited natural-scale contractive Hodge joint annulus theorem plus actual predictor-framed finite-patch contour/moment interface. Establishes exponentially rare connected clusters of a specific source-normalization orientation-bad event in augmented local-shell setting. Not all Wilson large fields, not physical-scale RG, not plain coarse action H*. Conservative L≤beta^(1/60), fixed local block/predictor geometry, constants independent global torus and number tested blocks. Independent audit needed.

## 1. Local orientation variable and fixed coloring
Coarse centers on L-grid (compatible nonwrapping torus). At each center choose pinned active cube radius C_act L with connected passive shell, central fixed finite retained predictor patch, all ancestors central, local actual StepData noise. Source marks bounded-density smooth four-volume as framed contour theorem. For block i let O_i exterior passive sigma (conditional quantities depend only boundary shell by plaquette Markov), W_i predictor-framed noisy outputs with mandatory passive-root alignment O(L), Q_i=[V_i]=[W_i] coarse gauge orbit. Let G_i(O_i,W_i) be good passive full-filling existence and scaled retained logs cutoff C_M sqrt(logβ), same prior complex contour.

Gaussian posterior mean curvature g'_i (restricted to union central source/support/measurement entries as needed) deterministic function of passive w_i,W_i via linearized posterior. Define positive
 X_i = 1_{G_i} exp(c ||g'_i||²) + 1_{G_i^c},
 Z_i = E[X_i | O_i,Q_i].
This is local shell+coarse quotient function: conditional interior law given O_i depends only shell, local predictor/noise footprints inside, and X_i formulas same (G_i passive good projection and W cutoff local). It is orientation averaging monitor from renormalized log theorem. On {Z_i≤M0}, determinant-renormalized clipped generating R_{C_i}−1 bounded C M0 |J|, hence pointwise zero-free log radius c/M0 for fixed smooth marks (actual clipped proxy, not unclipped).

There is fixed finite coloring of L-grid so blocks of same color have disjoint all active interiors, predictor/noise supports, padded paths of natural-scale annulus network, plus margin preventing a plaquette sharing active links. This uses fixed-padding network; growing R=L³ would lose color count. Relative chart local fine patch C_act L fits fixed color geometry; moment theorem joint tests can be applied to all centers via network, but for conditional independence select same-color disjoint blocks. Coarse shared link/site tags absent between these disjoint retained patch supports by spacing.

## 2. Joint posterior mean exp-square on disjoint selected blocks
Select any m such blocks. Common exterior O_S of union active interiors retains local shells. Actual Wilson conditional law factors over active interiors (every plaquette containing active links belongs one interior), and local coarse tags/noise independent per block. Thus joint laws suitable for conditional Jensen with common O_S.

Original conditional Gaussian harmonic means g_i on good passive data: scaled local curvature g_{i,p} approximates sqrtβ times conditional annulus Y_{i,p}=E[Σk B|O_S] with pointwise uniform o(L^-2) (or prior δ precision) on projected good. Same as O_i by Markov since annular support inside relevant active interior. For union central entries count O(L^4),
 ||g_i||₂² ≤ C L^-4 Σ_p |L² g_{i,p}|².
Natural-scale network joint exp-square for arbitrary normalized annular tests, conditional Jensen on common O_S, then Jensen weighted choices of anchor/component per block yields
 E exp(c Σ_i 1_{G_i} ||g_i||²) ≤C^m.
Good indicator may include W, but bound by proxy nonnegative without indicator plus small uniform error on good. No need independence of shell data.

Retained scaled logs w_i=√β log W_i near identity. On joint data G_i, ||w_i||≤C_M sqrt(logβ) by cutoff. Need joint exp² on G, not merely individual. Define full fine-good event F_i that all original plaquettes in its local fine predictor/chart footprint have βE≤K=C'_M logβ. On F_i, short tree logs ≤CL²√K per link, norm ≤CL4√K, predictor strict branch good and actual coarse Q_tree tangent equals B_i F_scaled plus uniform small error (path Taylor, fine log-vs-linear common transport; β^-1/2 poly L negligible at ε≤1/60). B_i rows finite sums of thick curvature kernels mass L², sup L^-2, so normalized k'/L² in arbitrary compact annulus test class. Actual root-frame aligned coarse noise central vMF independent after predictor transform; scaled principal noise logs η have uniform exp² globally (κ/β compact, deficit ≥c|logZ|², normalization ~β^-3/2). Product group geodesic norm gives ||w_i||≤C(||B F_actual||+||η||+o(1)) on F_i, irrespective W cutoff. Joint network actual curvature test tails + independent noise (or Hölder) then bound exp² of these safe predictors across selected blocks by C^m.

On F_i^c but G_i (retained good), exp(c||w_i||²)≤β^(c C_M²) per block. Joint bad F_i event for any selected subset costs ≤β^-M' per block by selecting one offending plaquette in each disjoint fine footprint and #36 joint product mgf, choosing C'_M large. Expand expectation over exact subset of failed F_i; bound deterministic cutoff factors on failures, safe predictor exponent on remaining, combine with bad-event probability by Cauchy-Schwarz. For c small, β^(c C_M²−M'/2)≤1; sum subsets ≤C^m. Thus
 E exp(c Σ_i 1_{G_i} ||w_i||²)≤C^m.
No unsafe independence of F_i and predictors; Hölder used. Noise tail outside small chart can be included in F_i failure with independent vMF tail, or group log norm bound globally as above sufficient.

Gaussian posterior g'_i=g_i+C_i B_i^T(...)(w_i−B_i g_i), update l2 norm≤C(||w_i||+||g_i||), fixed noise count and κ/β compact. Combine prior two joint budgets by Hölder:
 **E Π_i X_i=E exp(c Σ_i 1_{G_i}||g'_i||²)≤C^m**.
All constants uniform selected disjoint set, original homogeneous Wilson, no gap assumption.

## 3. Orientation-bad events and connected cluster count
Because local conditional law given O_i depends only local shell, and selected interiors/retained outputs factor conditional O_S, upon also conditioning on each coarse orbit Q_i the separate block framed variables remain conditionally independent (standard product conditional distributions under componentwise measurable observations). Thus with C_S=σ(O_S,{Q_i}),
 E[X_i|C_S]=Z_i,
 E[Π_i X_i|C_S]=Π_i Z_i.
Average and prior joint moment:
 **P(∀ selected i:Z_i>M0)≤M0^-m E Π Z_i≤(C/M0)^m.**
Here C_S includes O_S; no assertion this identity holds if shell dropped or coarse observations share links/tags. Z_i function of own shell+quotient, so event defined consistently regardless selected set.

For arbitrary finite set S of distinct coarse centers, choose color with ≥|S|/K_color many (K_color fixed), all-bad event implies all that subset bad. Hence
 P(∀i∈S orientation-bad)≤(C/M0)^(|S|/K_color).
Number nearest-neighbor connected lattice animals of size n containing fixed site ≤(2d)^(2n) by depth-first traversal encoding (d=4). Choose M0 fixed huge so (2d)^2 (C/M0)^(1/K_color)<1. Then probability orientation-bad component containing fixed block has size≥n bounded C' e^-c'n, uniformly eligible tori (macroscopic wrap only animal counting, no local pad wrap). Every good orientation block has clipped renormalized pointwise log radius c/M0 fixed. Same can union with separate chart bad events if joint bounds for those retained cutoff failures established under real StepData; projected passive bad already joint beta^-M by full-good implication. This is first-step microscopic local orientation-data cluster control, not an assertion entire coarse effective law has uniform analytic norm or all large-field sectors subcritical.

## 4. Scope and missing physical handover
The mechanism uses actual Wilson joint annulus tails at natural scale and finite-padding coloring, actual predictor-framed stochastic kernel, local shell conditional independence, and specific orientation monitor Z_i. It does not supply full marked cluster expansion after dropping shell: then conditional orientation expectations across blocks need not factor, and effective coarse law can have new interactions. Nor does it control large-field geometrical gauge defects, topology, arbitrary mark sets or later block laws. Radius L is tiny polynomial beta, vanishes in physical units. This is a rigorous candidate input to weak-coupling SCM-sf/LF-style source-mark bookkeeping, not proof M53 robust gap H* or continuum mass gap. Independent audit requested.

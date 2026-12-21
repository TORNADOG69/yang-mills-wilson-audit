# Actual Wilson localized cut-gradient obstruction

21 December 2026. Fixed physical periodic extents, mesh a, beta~L=log(1/a). Actual source-linked result, conditional on the established ladder projective screening and temporal-local iteration estimates (#230, #310 and earlier audits). This disproves a proposed inference from global near-fixed gradient to the conditional physical forecast; it is not a counterexample to the continuum mass gap.

## Setup

Let P_i=E[·|E_i] be finitely many separated all-time spatial ladder projections of the original Wilson law, A their average. Optionally add P_sp integrating all temporal links given all spatial histories: the conditional temporal law factors by starting time slice, the projection exactly preserves the remote raw-cut forecast, and enlarges temporal support by bounded layers. Covering all spatial links gives ladder-only fixed space all temporal history T; its centered invariant source posterior is superpolynomially small by the earlier temporal posterior lemma. With P_sp augmented, the fixed space is constants. Throughout superpoly means O(a^M) for each fixed M at fixed physical parameters.

Let F be the actual centered, bounded, polynomially normalized finite-stencil smeared/filtered source, with polynomial initial Sobolev norm. Let C be the original reflected cuts, h=P_C F and N=||h||² with polynomial lower bound at the physical reading. The source lies in a nonwrapping temporal slab with a positive physical guard to both cuts. Choose C' a polynomial-size collar separated from the source by strictly positive physical margin. Take k=a^{-theta} (rounded), 0<theta<1, r_a=L² log(2+L), k r_a=o(a^{-1}). The existing temporal-local construction gives bounded F^(j) with sup<=||F||infty, supported on the source slab enlarged by j(r_a+O(1)), satisfying ||A^j F-F^(j)||₂ superpoly uniformly j<=k. All enlarged slabs stay separated from C'. The iteration estimate also gives ||P_C A^k F-h||₂ superpoly.

## Remote score covariances

For a cut-collar link e with invariant derivative D_e, the full score S_e=D_e log mu has |S_e|<=C beta and depends on fixed adjacent plaquettes only. For each inactive ladder mask, condition on E_i. Active trajectories are independent. The score depends only on finitely many nearby trajectories in its collar, while F^(j) can depend on all trajectories but within its remote source slab. Under the ordinary good-exterior event of #230, source-slab marginals on affected trajectories change by superpoly TV uniformly under conditioning on collar score-support pins, since both ring arcs have fixed positive guard tiled by good projective windows. Other trajectories are unchanged. Product TV and boundedness of F^(j) give a superpoly difference of its conditional expectation with/without these pins. The bad-exterior ordinary probability is superpoly, so ||Cov_i(F^(j),S_e)||₂ is superpoly uniformly e,j,i. For added P_sp, inactive spatial e's score uses temporal links only in adjacent starting layers disjoint from the reference source, and temporal slice independence makes this covariance exactly zero. Temporal e is integrated and its derivative vanishes. No spatial independence of the full temporal slice is needed.

## Actual evolved vector, not just local approximant

At finite lattice, conditional smoothness and Haar Sobolev density justify D_e P_i f=P_i D_e f+Cov_i(f,S_e) for inactive e, and zero for active e. Write D_e A=A_e D_e+B_e, where A_e is the averaged inactive projectors, ||A_e||<=rho_e=1-p_e for covered e, and ||B_e||<=C beta. Even though F^(j) need not be smooth, the actual f_j=A^j F is smooth; the approximant is used only in the covariance bound. Since ||f_j-F^(j)||₂ is superpoly, B_e f_j is superpoly. Initial D_e F=0 on C'. Iterate from zero over polynomial k, and sum squared over polynomially many collar coordinates, obtaining ||nabla_C' A^k F||₂ superpoly. Under ladder-only A, subtraction of P_T F does not affect spatial derivatives; under augmented A the centered F has zero static projection. Log-convexity of u_j=||A^j F-P_1F||² gives u_(k+1)/u_k>=(u_k/u_0)^{1/k}; retained h, polynomial initial norm and lower N imply average auxiliary Dirichlet loss of bounded A^k F-P_1F <=C L/k times its squared norm. Thus actual nearly invariant bounded vectors have nonzero cut forecasts but negligible direct cut gradients.

## Hard near-band upgrade

Let rho=1-min p_e<1 on covered links, fixed lambda0 in (rho,1). By the inverse-band Sobolev lemma of #312, f_hi=1_[lambda0,1](A)F lies in H¹ per covered coordinate, derivative <=C beta||F||. Hence f_lo=F-f_hi lies in H¹ with polynomial norm. Its low-band evolution derivative obeys

||D_e A^k f_lo||<=rho^k||D_e f_lo||+C beta sum_{s=0}^{k-1}rho^s lambda0^{k-1-s}||f_lo||,

which is superpoly for polynomial k. Let delta=L²/k, f_mid=1_[lambda0,1-delta)(A)F. The same inverse-band lemma gives ||D_e A^k f_mid||<=C beta exp(-k delta)||F||, superpoly. Static derivatives vanish on covered coordinates (spatial for ladder-only; all for augmented). Thus the genuine nonstatic hard-band vector

G=A^k 1_[1-delta,1)(A)F

satisfies ||P_C G-h||₂ superpoly, average mask loss <=delta||G||², and

||nabla_C' G||₂ / sqrt(N) = superpoly

on all covered collar coordinates. The N normalization is legitimate by its polynomial lower bound. Any deterministic physical smooth direction with polynomial ell² norm has superpoly response as well. This is independently audited for the stated first-order gradients, both bounded iterate and hard-band projection. It does not assert the hard-band vector itself is bounded.

## Exact marginal response term

Any full conditional centered detector D wholly active outside F's support satisfies E[F D]=0 exactly. If D is measurable on a thick collar C', its overlap with P_C' F is exactly zero. This includes local full-staple Stein scores even when they have nonzero overlap with the bare source on the source slab. Thin-cut projection changes the detector.

For smooth thin-cut V, marginal score S_C=E[S_e|C], L_C V=P_C L_full V. Exact IBP gives for one unit derivative (sum for several)

<G,L_C V> = -E[D_e G D_e V] - E[(G-P_CG)(S_e-S_C) D_e V].

The second term is the missing off-cut score covariance; the small global direct derivative does not control it. For mask P_i, let R_i=C intersect E_i, Q_i=E[·|R_i]. The source screening gives h approximately E[P_i F|C], while Q_i h=E[P_iF|R_i] exactly. Thus the active-cut innovation comes from the inactive-history posterior's dependence on active cut variables. If P_i D=0, then D_C=P_C D obeys Q_i D_C=0 by tower but need not satisfy P_i D_C=0. The cross-projection covariance must be controlled. No inference of marginal conditional gradient or late uniform physical contraction follows from the global gradient estimate alone.

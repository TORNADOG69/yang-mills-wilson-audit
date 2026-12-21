# Wilson auxiliary near-band cut gradients

21 December 2026. For the finite isotropic SU(2) Wilson law at fixed physical period and extents, this proves a dimension-free gradient upper estimate for the actual source-linked near-fixed spectral vector of the auxiliary projection sampler; it is not a physical transfer gap proof.

## Set-up and source retention

Let P_i = E[·|E_i] be the finite admissible spatial ladder masks, where E_i is the inactive exterior, and A = m^{-1} sum_i P_i. Each covered link e is integrated in a fraction p_e >= 1/m of masks. Use the earlier iterated-screening construction: for F the centered actual source and C the original cuts, h=P_C F, N=||h||², k r_a=o(a^{-1}), r_a=ceil(log²(1/a) log(2+log(1/a))), and delta=C log(1/a)/k, the near-band vector G=A^k 1_[1-delta,1)(A)F retains P_C G=h+o(sqrt N). This uses the temporal-only fixed-posterior estimate and polynomial source normalization. At fixed cutoff, all conditional projection operators and inverses restricted to this spectral interval are bounded. No uniform physical lower estimate is assumed.

One can augment spatial ladder masks by proper-color single temporal-link masks covering all temporal coordinates. The conditional law of temporal links given spatial links separates by time layer, and the proper coloring ensures the integrated links share no plaquette. For any source separated from cut pins, these projections leave its cut conditional expectation unchanged and preserve temporal locality up to a bounded layer enlargement. With coverage of every coordinate, the intersection of inactive sigma-fields is trivial modulo the strictly positive product-Haar density, so the only fixed vectors are constants. The vector estimate below needs conditional sparse score covariance; do not replace the proper colors by the global interacting temporal-slab integration for spatial derivatives.

## Strong Sobolev estimate

Fix a link and a left-invariant unit derivative D_e. For inactive mask i, differentiating the smooth conditional density gives

D_e P_i f=P_i D_e f+Cov_i(f,S_e), S_e=D_e log(mu).

For active masks D_e P_i f=0. The inactive identity extends from smooth to coordinate Sobolev functions by density and closedness at each finite lattice. S_e is bounded in absolute value by C beta, since only a bounded number of plaquettes contain e. Write A_e=m^{-1}sum_inactive P_i, B_e=m^{-1}sum_inactive Cov_i(·,S_e), C_e=A-A_e. Then ||A_e||<=rho_e=1-p_e, ||C_e||<=p_e, C_e f is e-independent, and

||B_e f|| <= C beta [<f,(I-A)f>]^{1/2}.

Let g belong to the spectral band [1-delta,1], with delta<p_e. H_j=A^{-j}g is defined on this band and ||H_j||<=(1-delta)^{-j}||g||. The exact noncommuting telescoping identity is

g=A_e^j H_j+sum_{ell=0}^{j-1} A_e^ell C_e A^{j-1-ell}H_j.

The first term tends to zero in L². Each summand starts from the e-independent input C_e A^{-1-ell}g. Iterating the inactive derivative formula bounds its derivative norm by C beta ell rho_e^{ell-1} p_e (1-delta)^{-1-ell}||g||. Summing gives a preliminary uniform Sobolev bound C beta p_e/(p_e-delta)^2 ||g||. Weak compactness and closedness of D_e show g is Sobolev even though no regularity was imposed on the original spectral vector.

Now unfold the actual recurrence D_e A=A_e D_e+B_e:

D_e g=A_e^j D_e H_j+sum_{s=0}^{j-1} A_e^s B_e A^{-1-s}g.

The first term tends to zero by the preliminary bound applied to H_j, and each inverse-band vector has Dirichlet loss at most delta times its squared norm. Therefore

||D_e g|| <= C beta sqrt(delta)/(p_e-delta) ||g||.

## Dimension-free aggregate across the full fixed spatial cut

Condition on E_i for each ladder mask. The active ladder trajectories are independent. Every inactive link score on one fixed spatial slice depends on O(1) nearby active trajectories, with a bounded number of such scores incident to each trajectory at that slice. Conditional centered score covariances vanish for disjoint active supports, so the score Gram matrix has bounded row degree and entries bounded by C beta². Its operator norm is at most C beta², independently of spatial volume. Proper-color temporal masks have the same argument with independent active links. Conditional covariance duality with a unit vector of coefficients therefore yields

sum_{e inactive on slice} |Cov_i(f,S_e)|² <= C beta² Var_i(f|E_i).

Include all three Lie directions (constant multiplicity), integrate and average masks using vector Cauchy. For the vector B=(B_e)_e,

||B f||_{L²(ell²)} <= C beta [<f,(I-A)f>]^{1/2}.

The diagonal vector operator (A_e)_e has norm <=1-min_e p_e. At each finite cutoff every coordinate derivative has already been shown to exist; the finite vector norm preliminary bound can depend on the cutoff, but its initial recurrence term vanishes as j tends to infinity before the cutoff limit. Apply the vector recurrence using the operator bound above, with fixed mask count and delta<=min p_e/2, to obtain

||nabla_cut g||_{L²(ell²)} <= C beta sqrt(delta) ||g||_2.

In particular this holds for G, the actual cut-retaining near-fixed band vector. Thus beta^{-1}||nabla_cut G||² <= C beta delta ||G||² with a constant independent of cut area. This is an upper gradient estimate for auxiliary near-fixed states and is not an assertion of a spectral gap of A or of the physical transfer.

## Physical-scale limitation

On a three-dimensional cut a physical smooth rotation has link angle theta_e=a f_e, hence ell² norm typically O(a^{-1/2}). The dimension-free derivative estimate only bounds such a directional derivative by C beta sqrt(delta/a)||G||. The available locality budget k r_a=o(a^{-1}) and delta=C log(1/a)/k do not make this small. Nor does the estimate compare ||G|| to sqrt(N) in the required way. A source-relative collective physical lower response or a stronger localization/normalization estimate is still necessary. This note is independently audited for the stated finite-lattice and cut-vector estimates; no global all-time gradient claim is made here. In particular it does not prove D(u+b)<=q D(u), q<1, in ordered continuum/infinite-volume late watchpoint limits.

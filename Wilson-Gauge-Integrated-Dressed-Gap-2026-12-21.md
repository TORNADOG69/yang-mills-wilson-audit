# Gauge-integrated dressed face compression: uniform gap at beta=1

Scope: actual symmetric SU(2) Wilson transfer on open face-glued spatial 1x1 strips. This proves a uniform relative spectral gap for its gauge-invariant fiberwise dressed COMPRESSION. It is not a gap of the full strip or the continuum theory. Independent audit passed. Follow-up to #294 and #296.

## 1. Local Perron constant overlap and improved Gram estimate

For each longitudinal four-link bond b with transverse endpoint fields U,V fixed let L_b=M_b K_L^{1/2}, B_b=L_b L_b*, Bhat_b=L_b* L_b, and Z_b=||M_b1||²=z_1^4 W(U,V). Use the center-even sector forced by the center gauge flip of all vertices left of the bond on the open strip. Let phi_b be the positive normalized left Perron vector, Lambda_b its eigenvalue, psi_b=L_b* phi_b/sqrt(Lambda_b) the normalized right Perron vector. Define Q0=I−|1><1|.

The absolute even complement bound ||Q0 Bhat_b Q0||/Z_b<.474 follows from the improved local degree-two Gram certificate: P2 consists of single quaternion harmonic quadratics and two-site bilinears. Remove the fourth twisted edge of the C4 ring, leaving the stationary open O(4) chain. The closing normalized density ratio is bounded by e/[1.125(1−.01566)]<2.455. Orthogonal O(4) scalar, antisymmetric, and symmetric-traceless representations reduce the P2 Gram to 6,6,10 dimensional matrices; use normalized representatives 2 q_i·q_j, sqrt(8)(q_i1 q_j2−q_i2 q_j1), sqrt(8)(q_i1 q_j2+q_i2 q_j1), sqrt(24)q_i1q_i2. The antisymmetric absolute rows are bounded by the symmetric pair principal block. For independent Haar initial q0, propagate monomial moments from right to left by degree-d spherical harmonic convolution, using gamma1≤1/4,gamma2≤1/24,gamma3≤1/192,gamma4≤1/1920 and positive monomial majorants; normalized coefficients sqrt8<2.83,sqrt24<4.9. The exact rational scalar row bound is <2.411 and symmetric row bound <2.522; in particular row <2.53. Together with closing ratio this yields ||P2 M_b² P2||/Z_b<6.212. The reproducible finite polynomial certificate is the accompanying local even Gram research note; the preceding #294 Gaussian L4 estimate alone only gives .720. On Q0, K_L has total-label-two multiplier ≤r² and higher even multiplier ≤r^4, r=49/204. By B*B norm equality and Z_b>1.5767, the sharper bound is r²·6.212+r^4 exp(4)/1.5767<.474. This is relative to Z_b, not only to Lambda_b.

The original-beta two-time estimate #296 gives ||Q0 Bhat_b 1||/Z_b<.267/.986<.271. Constant diagonal equals Z_b. The 2x2 compression onto the constant and normalized Q0 psi_b retains its top eigenvector, with diagonals 1 and ≤.474 and cross norm ≤.271. Hence p_b=|<1,psi_b>|² >= (1+.526/sqrt(.526²+4*.271²))/2>.848. Choose positive phase a_b=<1,psi_b>; write psi_b=a_b(1+eta_b), eta_b perpendicular to constant, ||eta_b||²<.180=c. Also .848 Z_b≤Lambda_b a_b²≤Z_b by spectral positivity and Lambda_b≥Z_b.

Each endpoint's four independent vertex gauge actions rotate the four longitudinal variables by left or right multiplication and act transitively. Thus the orthogonal complement of constants carries no joint trivial representation under either endpoint group. The local Perron vectors transform covariantly by uniqueness and positivity.

## 2. Charged average on a transverse square

For fixed old and new transverse classes, use representatives (I,I,I,U) and (I,I,I,U'). Relative vertex gauge variables g0,...,g3 have normalized density

    sigma(g)=W(U,U')^-1 k(g1 g0^-1)k(g2 g1^-1)k(g3 g2^-1)k(U g0 U'^-1 g3^-1),

where k is normalized beta1 Wilson kernel and W=sum_m gamma_m^4 chi_m(U)chi_m(U'^-1), |W-1|<.01566, |log W|<.016. Distinct squares have independent relative gauge variables conditional on class sets. For any nontrivial product representation of the four gauge groups, integrate a charged vertex first. Its two terms give vMF concentration κ=|s1+s2|≤2. Its nontrivial Fourier norm is ≤gamma1(κ); other factors are unitary. The operator averaged over the actual square law has norm ≤E_sigma gamma1(κ) on the complement of the joint trivial representation, by the product-irrep decomposition.

The relative quaternion u of the two staple centers has, after integrating the charged and opposite vertices, density proportional to k*k(u) k*k(A u B) for fixed twists and possible inversion. Let f=k*k−1; ||f||²₂=Σ(m+1)² gamma_m^4=η0<.01566. Haar E t=0, ||t||₂=.5. Cauchy bounds the two linear terms and product term in E_sigma t(u) by (sqrt(η0)+η0)/(1−η0)<.144. So E κ²<2.288. Bessel recursion gamma1(κ)≤κ/[4+κ²/(6+κ²/8)]≤sqrt(x)/(4+x/6.5), x=κ². This function is increasing concave on [0,4] (derivative product of decreasing positive factors). Jensen gives uniform charged operator norm α≤sqrt(2.288)/(4+2.288/6.5)<.348.

## 3. Exact gauge-integrated interval gas

Use the orthogonal fiberwise dressed projector tensor_b |phi_b(U)><phi_b(U)| of #294, which commutes spatial gauge projection by covariance. Physical compressed scalar variables are just transverse face classes. Its kernel contains bare temporal product W, onsite half-weights, spatial-bond factors sqrt(Lambda_b(U)Lambda_b(U')) a_b(U)a_b(U'), and the product average Xi=E_sigma prod_b(1+h_b). Here h_b=<eta_b(U),rho_x(g_x)rho_(x+1)(g_(x+1))eta_b(U')>, |h_b|≤c, and the right Perron overlap has factored into a_b(U)a_b(U')(1+h_b); the original overlap is positive. The actual gauge variables are independent by square only conditional on classes.

Expand prod(1+h). A maximal consecutive interval I of ell selected bonds has z_I=E prod h_b. Intervals of disjoint vertex supports factor exactly. Each endpoint square of an interval appears in just one h factor; its eta vectors lie entirely in the nontrivial representation complement for that endpoint. Conditional integration gives α per endpoint, including ell=1 by commuting endpoint actions. Interior actions are unitary, so

    |z_I| ≤ α² c^ell ≤ A c^ell, A=.122, c=.180.

No independent-charge assumption was made at shared interior squares. Xi is exactly a hard-core interval partition on the spatial line of vertices, intervals of size n=ell+1≥2, with support on n current and n next-slice class variables. Activities may be signed; Xi is positive.

## 4. Exact negative-majorant Dobrushin row

Use homogeneous negative activities −A c^(n−1). On N vertices Z_N=Z_(N−1)−Σ_{n=2}^N A c^(n−1) Z_(N−n), Z0=Z1=1. Generating function (1-cz)/(1-(1+c)z+c(1+A)z²). Let λ± be roots of λ²−(1+c)λ+c(1+A)=0. Then Z_N=C λ+^N(1−bρ^N), C=(1−λ−)/(λ+−λ−), b=(1−λ+)/(1−λ−), ρ=λ−/λ+. At A=.122,c=.18 rational square-root bounds give b<.035, .213<ρ<.214.

Hard-core connected Ursell coefficients have sign (−1)^(k−1) by rooted spanning-tree partition. Therefore −log Z_N for the negative majorant sums all absolute connected cluster weights. Absolute convergence also follows without a thermodynamic assumption: for arbitrary complex activities in a strict slight enlargement of the bound, prefix ratio R_j=Xi_j/Xi_(j−1) has |R_j−1|≤.03 by recurrence since A c/(1−.03−c)<.03. Thus the log is analytic on an enlarged scalar activity disc, and sign property ensures absolute convergence at target activities.

Union of a connected cluster is contiguous. With w_n total absolute log cluster weight of specified minimal span n, −log Z_N=Σ(N−n+1)w_n. Second difference yields

    w_n=Σ_{k≥1} b^k/k ρ^{k(n−2)}(1−ρ^k)².

Separate k=1 from k≥2 to bound by .035(.787)²(.214)^(n−2) + [.035²/(2*.965)](.214²)^(n−2). Each site is in at most n placements of a span n on one slab, with at most 2n−1 other variables. Mixed log finite differences ≤4 times the absolute cluster weights, and conditional TV ≤tanh(osc/4)≤osc/4. So the Dobrushin row per slab is ≤Σ n(2n−1)w_n<.245525 by geometric sums. Two adjacent slabs cost <.49105.

The spatial slice prefactor Lambda_b a_b² in [.848 Z_b,Z_b], Z_b=z1^4 W, gives log range <−log(.848)+.032<.197; each of two spatial-neighbor TV differences ≤half this range. Bare temporal W contributes ≤.032 across two neighbors, onsite factors irrelevant. Total effective Dobrushin row <.49105+.197+.032<.721. Interactions can be spatially long but span only one adjacent time slab. For each fixed finite strip length, Dobrushin path-length comparison and temporal period→infinity give temporal covariance decay ≤C(f,L) .721^t. Test bounded centered slice eigenvectors divided by the positive scalar Perron vector, obtaining a relative excited ratio ≤.721 uniformly in spatial length.

## 5. Scope

This is the genuine gauge-invariant orthogonal DRESSED COMPRESSION of the actual symmetric transfer, with its varying local Perron overlaps retained. It does not make that subspace invariant. The excited longitudinal sectors still have to be summed and normalized relative to the true physical transfer; no full strip gap or continuum mass gap is established.

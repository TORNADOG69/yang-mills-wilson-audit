# Registered marked Wilson thermal derivatives and mesoscopic local retention

21 December 2026. Base 9179cb5. Conditional results on the actual registered finite-period schedule, **not a proof of positive mass gap**. This note uses the pinned calibration and ordered-limit assumptions and translated-mark estimates in Astra's Wilson-Translated-Marked-Tails-2026-12-21.md. These inputs, including the ordinary joint plaquette deficit comparison in #36 and the spatial test-function differences in #244, must be retained. No claim for arbitrary boundary marks or a simultaneous infinite-period limit is made.

## 1. Thermal Sobolev estimates

Use fixed physical period P and mesh a, n=P/a even, H=n/2, K=T^H, J=T^s A T^r with positive endpoint guards s,r>=1, s+r+ell=H, Z=Tr T^n, h=J/K and cut law K^2 Haar/Z. A is the actual registered filtered separated cell, k=n/ell compatible even, R=(Tr|A|^k/Z)^(2/k), N=||h||_2^2=||J||_HS^2/Z<=R. Write mu for the original full-ring Wilson measure and nu=w mu=|h|^2 mu/N. For every deterministic fixed finite plaquette set B, the marked tail input is E_nu exp(theta sum_B X_p)<= (1+o(1))(1-theta)^(-3|B|/2), theta=1/128, X_p=beta(1-ReTr U_p/2). In particular the temporal denominator in #282/#285 satisfies Z^-1 int |J|^2 K_theta/K <= ((1-theta)^(-3/2)+o(1))N. All derivative orders and numbers of involved links below are fixed under refinement.

For a fixed unit-speed Haar derivative D the differentiated adjacent-slab action contributes at order j a polynomial in local X_p times beta^(j/2): first deficit derivatives are O(sqrt(d_p)) and higher ones are bounded. The differentiated numerator estimate of #255 extends to fixed j by bounding each such polynomial by a small exponential tilt, using #36 in the even n-fold trace and same-period Schatten Holder. Thus ||D^j J||_HS/sqrt(Z) <= C_j beta^(j/2) sqrt(R). The temporal gauge integrations remain included in the original transfer kernel.

Set c_i=binom(j,i) K D^(j-i)(K^-1). Then K D^j h=sum_i c_i D^i J. Ratios D^qK/K are conditional expectations of adjacent-slab action derivative polynomials. The marked tail and conditional Holder yield ||J D^l(|c_i|^2)||_HS/sqrt(Z) <= C beta^(j-i+l/2) sqrt(N). Haar integration by parts gives

    int |c_i|^2 |D^i J|^2 = (-1)^i Re sum_{l=0}^i binom(i,l) int bar(J) D^l(|c_i|^2) D^(2i-l)J.

Each term divided by Z is bounded by C beta^j sqrt(NR). The quotient therefore obeys ||D^j h||_2^2<=C_j beta^j sqrt(NR). The same argument uses bounded linear combinations on a fixed finite set of links, and polarization gives second derivatives; commutators are first derivatives or zero on different links.

For W=(1+sum_B X_p)^m of fixed order and full-ring density p, integrate by parts in the full path law:

    E_mu W |D^j h|^2 = (-1)^j Re sum_{l=0}^j binom(j,l) E_mu bar(h) p^-1 D^l(Wp) D^(2j-l)h.

Here ||h p^-1 D^l(Wp)||_2<=C beta^(l/2) sqrt(N) directly from marked tails. Iterating first at W=1 and at successively larger but fixed derivative orders, then applying the weighted version, proves for fixed q>=2

    E_mu W |D^j h|^2 <= C_{j,m,q} beta^j N^(1-2^(-q)) R^(2^(-q)).

Constants may grow with q; no q-to-infinity limit or sum over the full growing cut is justified.

For the angular redraw of #255 with an eligible free off-cut spectator, let r^2=1-(q_e dot S/|S|)^2 for the link and its total staple. The elementary inequality r^2<=C sum_incident d_p follows by separating |S|>=3 from |S|<3; degenerate fibers contribute zero. Geometry gives |Delta_ang h|^2<=C(r^4 |Hess h|^2+r^2 |grad h|^2). The weighted bound above yields E |Delta_ang h|^2<=C_q N^(1-2^(-q))R^(2^(-q)). The angular integration by parts and averaged ellipticity of #255 now imply

    E Var_ang,e(h) >= c_q (1+beta)^(-2) (E |grad_e h|^2)^2/[N^(1-2^(-q))R^(2^(-q))].

This improves the earlier beta^(-6) bound to beta^(-2) per fixed link. A sum over many links retains an explicit count penalty. The needed collective lower response is not proved.

## 2. Mesoscopic Gibbs marginal consistency

Assume H(nu|mu)<=9L, L=log(1/a), and ||w-tau_z w||_1<=C_P a|z|_1, as in the translated-mark theorem. Let B be a deterministic block of active links and partial B its interaction collar. Their combined spatial diameter in sites is d; temporal extent may be full period. Write P_B for ordinary conditional expectation over B given its collar. For real bounded f on B and its collar let G=f-P_B f. Among shifts in an R-site spatial cube one can take M>=c(R/d)^3 whose padded supports and active interaction sets are separated, for R sufficiently larger than d and R<=cP/a. Given the exterior of their union, the translated G_z are independent centered variables bounded by 2||f||_infty, so conditional Hoeffding bounds log E_mu exp(s sum_z G_z)<=2 s^2 M ||f||_infty^2. The entropy inequality applied with both signs bounds their average under nu by C sqrt(L/M)||f||_infty. Translating back costs at most C_P a R ||f||_infty. Optimizing R yields

    TV(nu_{B,partial B}, nu_{partial B} mu_{B|partial B}) <= C_P min(1,(ad)^(3/5) L^(1/5)).

This holds on the original ring; it does not compare full-exterior conditionals of the marked law.

## 3. Resolvent improvement

The fourth spatial differences in #244, ||(tau_i-I)^4 h||_2<=C_P a^4 sqrt(N), imply first and second differences at order a and a^2 by spectral interpolation. Take L_a=a^(-2) sum_i(2-tau_i-tau_i^(-1)) and g=(1+L_a)w. Product differentiation gives L_a|h|^2=2 Re(bar(h)L_a h)-a^(-2) sum_{+-i}|tau_i h-h|^2, hence ||g||_1<=C_P and ||g||_infty<=(1+12/a^2)e^(9L). Its resolvent kernel k_z is a positive probability and satisfies sum k_z^2=n_space^(-3) sum_p(1+4a^(-2) sum_i sin^2(pi p_i/n_space))^(-2)<=C_P a^3 in three spatial dimensions. Color translations into Q<=C d^3 classes with separated active supports and collars (or use one plus the cardinality of their padded support difference set). For F=sum_z k_z tau_z G, conditional Hoeffding and Holder across classes show log E_mu exp(sF)<=C s^2 Q ||G||_infty^2 sum k_z^2. Each signed part g_+/- has bounded mass and unnormalized entropy O_P(L), by the preceding bounds. Apply the entropy inequality separately to each and use selfadjointness:

    |E_mu wG|=|E_mu gF|<=C_P sqrt(Q a^3 L)||G||_infty.

Taking the bounded-test supremum improves the marginal TV bound to C_P min(1,(ad)^(3/2) sqrt(L)). In particular d<=a^(-alpha), fixed alpha<1, gives vanishing error; no uniform infinite-period constant is asserted.

Limitation: on independent fair signs x_i the positive mark h=(1+c product_i x_i)/sqrt(1+c^2), 0<c<1, has bounded density, permutation symmetry, and identical proper-coordinate marginals, yet each one-coordinate conditional redraw removes variance c^2/(1+c^2). Local marginal consistency alone does not imply a small collective gradient or full-exterior retention. This is an abstract comparison, not a Wilson counterexample.

The calculation establishes conditional fixed-order thermal bounds and mesoscopic consistency. A cutoff-uniform positive fraction of actual propagated shear lost under a physical step, the reverse unequal-arc quotient, the beta~1 mixing bound and the continuum mass gap remain open. No uniform D(u+b)<=qD(u) with q<1 is claimed. Do not merge main.

# Fixed analytic Wilson stencils: thermal noncollapse and vacuum rare-event control

20 December 2026. Continuation of #36, #248–250, #259 and #260. Actual SU(2) Wilson law; no assumption of a mass gap or independent plaquettes. This is a uniform result for fixed local analytic classes, not a claim about the whole propagated registered shear.

## 1. Fixed gauge chart and marginal lower bound

Take a fixed finite connected contractible spatial patch embedded without periodic identification in each sufficiently large rectangular torus, a deterministic spanning tree, and m fixed off-tree active links. Include a fixed finite set A of plaquettes filling the fundamental tree cycles of these links and every plaquette incident on the active links in the full Wilson lattice. These finite fillings must exist in the chosen patch (exclude flat global winding loops). Fix the tree and all links other than the chosen active off-tree links. Tree-gauge frames then depend only on frozen variables, and active-link Haar measure remains product Haar. Identify the tree-gauged off-tree links with q in SU(2)^m.

For β≥1 the Wilson deficit comparison #36 equation (1) implies E exp((β/2) sum_{p∈A} d_p)≤2^(3|A|/2), and in particular the event G that all these deficits are at most K/β has probability at least 1/2 for suitable fixed K. On G, each gauge-fixed active link has geodesic distance to I≤C sqrt(K/β) by its finite tree filling: each cycle holonomy is a product of conjugated filling faces, and bi-invariant triangle inequality applies. This is only a fixed-stencil statement.

Write z for all frozen links, G_z for the original good section, and p_z for the conditional active density in tree-gauge coordinates. For any q in G_z and q' with each scaled log |sqrt(β) log q'_i|≤R, the active-link displacements are O_{K,R}(β^-1/2). Each affected face was initially near identity and has at most four altered factors. Its new deficit is O_{K,R}(β^-1) by the group angle triangle inequality. Thus conditional action differences are bounded by C_{K,R} uniformly in z, β and torus volume. For every such q',

p_z(q') ≥ exp(-C_{K,R}) p_z(q)  for all q∈G_z.

Integrate over G_z, whose Haar volume is at most C_K β^(-3m/2), using the Haar S^3 cap volume. Then integrate z:

p(q')≥ c_{K,R} β^(3m/2) E_z P(G_z|z) ≥ c_R β^(3m/2).

This avoids assuming every frozen environment is good or has a uniform conditional good probability. The scaled logarithm chart Y_i=sqrt(β) log q_i therefore has a Lebesgue density bounded below uniformly on any fixed bounded ball for sufficiently large β (Haar Jacobian in this ball is comparable to β^(-3m/2)). Conditional one-link von Mises–Fisher density has supremum ≤C(1+β)^(3/2), since its staple norm is at most six. Successively conditioning on a subset and using the tower property bounds the joint Haar density above by C^m β^(3m/2) as well. This upper bound is not necessary for the lower argument.

Globally the principal angle may be used (choose an arbitrary logarithm at -I, a Haar-null set). Finite tree fillings imply sum_i |Y_i|²≤ C β sum_{p∈A}d_p, using angle²≲deficit on the full compact group and the group triangle bound. All fixed scaled moments and a Gaussian-square exponential moment follow from #36 uniformly.

## 2. Auxiliary fixed-mesh vacuum, not reordered target limits

At each fixed finite spatial torus and coupling, positive gauge-invariant Wilson transfer T has a unique strictly positive leading eigenfunction ψ, normalized in L²(Haar). Normalize its eigenvalue to one. The finite-period cut marginal is diag(T^P)/Tr T^P. Strictly positive continuous kernel on the compact physical cut and the trace-class transfer give convergence of these cut laws to ψ² Haar as P→∞ at EACH fixed cutoff. This follows from trace-norm convergence to the rank-one leading projection. #36 and the chart estimates hold uniformly in the auxiliary rectangular temporal period, so their inequalities pass to this cutoff-wise vacuum. All fixed cutoff chart tests are bounded or can use truncation; density lower bounds pass by testing nonnegative continuous functions. This auxiliary limit proves estimates for ψ² at each cutoff, NOT convergence of the target fixed-physical-period Wilson readings with the limits reversed.

## 3. Uniform moment equivalence for analytic local function spaces

Let V be any fixed finite-dimensional space of analytic gauge-invariant functions of a fixed embedded stencil; use a fixed enlarged filling patch and the above tree chart for all its variables (take all needed off-tree links active for the marginal density argument). Gauge fixing identifies V with a space of analytic functions on connected SU(2)^m. The map to the analytic germ at the identity is injective: a function vanishing to all orders there vanishes on the connected manifold. The decreasing filtration by order of vanishing therefore terminates in finite dimension. Choose a fixed basis f_i adapted to this filtration, with orders d_i and leading homogeneous jets Q_i. The Q_i in each degree are linearly independent (choose bases of successive quotients), and leading jets in different degrees are jointly independent as polynomials. Put M=max_i d_i.

On each fixed scaled chart ball, β^(d_i/2) f_i(exp(Y/sqrtβ)) converges uniformly to Q_i(Y). The density lower bound makes their Gram matrix uniformly positive for large β; the limiting polynomial Gram on the fixed ball has strictly positive minimum eigenvalue. For f=Σ c_i f_i, let b_i=c_i β^(-d_i/2). Hence

||f||_2² ≥ c Σ |b_i|²,

under either ordinary cut law or the cutoff-wise vacuum. No restrictions on β-dependent coefficients. Taylor vanishing near identity and compactness away imply |f_i(q)|≤C_i (Σ angle(q_j)^2)^(d_i/2) for every q (order zero is just boundedness). Thus globally

|f|²/||f||_2² ≤ C (1+X)^M,   X=β sum_{p∈A}d_p,

where #36 bounds P(X>x)≤C_A exp(-x/2). It follows by integration that ||f||_p≤C p^(M/2)||f||_2 for p≥2, uniformly for large β and volume. Including constants in V gives the centered version with ||f-E f||_2=sqrt Var f and arbitrary coefficient sequences. If M=0 the right side is bounded uniformly; nonzero functions smooth but flat at identity do not necessarily obey this theorem.

A sharper rare-weight consequence: for any 0≤W≤1 measurable on the full law, with δ=E W, layer cake gives

E[(1+X)^M W]≤ ∫_0^δ (1+2 log(C_A/u))^M du ≤ C δ log^M(e/δ).

Use 0 for δ=0. Consequently E[|f|²W]≤C ||f||_2² δ log^M(e/δ). For a cutoff-wise vacuum cut weight use the corresponding vacuum law; the entire proof only needs its spatial cut deficit moments for the finite fillings. The thermal version also applies to a rare event in a joint redraw law if the relevant configuration marginal is Wilson, as the proof depends only on the marginal tail of X and the event probability.

## 4. Quantitative #260 row-angle approximation gate

Use #260 notation K=T^H=ψ⊗ψ+K_exc, w=diag K²=ψ²+r, Z=Tr K², j=Jψ. Write v=j/ψ under the cutoff-wise vacuum ν_0=ψ² Haar. The exact row-angle term normalized by Z is I=Z^-1 E_(ν_0)[|v|² R], R=r/(ψ²+r)∈[0,1]. Its mean obeys δ=E_(ν_0)R≤∫r=Z−1. Let A>0 be the separated positive anchor; suppose a proxy g∈V satisfies ||v−g||_(L²ν_0)≤η sqrt A and ||v||²≤ZD (as in #260, with D the actual normalized marked norm). By the triangle inequality in the weighted L² norm and the previous section,

sqrt(I/A) ≤ η/sqrt Z + C (sqrt(D/A)+η/sqrt Z) sqrt(δ log^M(e/δ)).

This is a sufficient MODULUS, not a proof of the approximation. To get row recovery also control the far-column norm ||J_exc||/sqrt(ZA) from #260, and respect the ordered mesh/period limit. If η→0, D/A bounded, and the needed thermal excess and column term tend to zero, the row-angle error goes to zero. Neither these ordered conditions together nor the existence of such a proxy for the registered distant shear follow from this local estimate.

The finite chart bound cannot identify the physical source from its bare leading Taylor jet. Conditional projection can kill the leading term, leaving only the locally small remainder. For instance, independent centered thermal-scale X,Y with F=X+(Y²-EY²), G=X and conditioning on Y give relative bare L² error→0 but relative forecast error exactly one. This illustrates the distinction, not a counterexample in isotropic Wilson. Even a normalized sum of N independent Gaussian quadratic modes with finite positive separated norm may retain only b/N of its norm on any fixed b-coordinate chart. The actual selected polynomial is finite-stencil microscopically, but its physically propagated forecast need not be.

## 5. Optional growing-chart scope and exact limitation

For b active cut links with bounded-size local tree fillings, freeze every frame-tree link and assume bounded filling/incident-face multiplicity. The same proof works with an aggregate good event Σ βd≤C b (probability ≥1/2 by #36) and product target box of bounded |Y_i|. Good inputs satisfy Σ |Y_i|²≤C b; every target in the box changes aggregate angle-square by O(b/β) and affected action by O(b). Haar volume of the corresponding joint ball is ≤exp(Cb) ∏∫exp(-β angle²)dH≤(C β^-3/2)^b. Thus scaled density on the product box is bounded below by exp(-Cb). For fixed total-degree d polynomials, a tensor Legendre basis on that box yields norm equivalence with cost at most exp(Cb/2) C_{p,d}(b+p)^(d/2), via the polynomial reproducing kernel bound C_d(1+b+||Y||²)^d. This exponential growth cannot be ignored at fixed physical period when b grows with cutoff. Separate disjoint-source variance lower bounds may improve it for particular additive pilots, not all analytic classes.

The open input is still source-relative approximation of the full propagated cut function (or another Wilson-specific row-angle estimate) at the physical separated-shear scale. No continuum mass-gap claim.

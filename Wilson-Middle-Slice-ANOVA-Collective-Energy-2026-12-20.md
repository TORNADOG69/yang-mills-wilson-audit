# Middle-slice conditional product and collective Wilson excitation bounds

20 December 2026. Actual finite isotropic SU(2) Wilson theory, complement to #276–277. This is a valid many-link estimate for bounded interaction order, and an exact effective-order criterion for general functions. It is not yet a bound on the propagated registered shear or a uniform physical gap.

## 1. The middle slice eliminates the vacuum posterior

Use the positive unprojected transfer T=M K M as in #276, Perron vector psi and root lambda0. Restrict the tested functions to the invariant sector when invoking the physical Hamiltonian. Let (V,U,W) be three consecutive stationary Doob slices. Their joint Haar density is

    psi(V) T(V,U) T(U,W) psi(W) / lambda0².

The factors psi(U) have canceled exactly. Therefore, conditioned on V,W, the middle slice U has local spatial Wilson weights M(U)² and independent nearest-time electric interactions. Color spatial links into Nc colors such that no two of one color belong to the same spatial plaquette. Nc is bounded by the degree of the finite plaquette-conflict graph, independent of volume and cutoff (ordinary nondegenerate tori). For color I and pins F_I=(V,W,U_outside_I), all active links in I are conditionally independent, each with its exact Wilson vMF law. Define E_D=1/2 E|f(U)−f(V)|², equal to <psi f,(1−T/lambda0)psi f>.

For each color take orthogonal conditional product ANOVA f=sum_{S subset I} f_S, with each nonempty component centered in all its coordinates. Let H_S=E||f_S||² under pins and product law. Then

    sum_{S nonempty} H_S = E Var(f|F_I) ≤ E Var(f|V) ≤ 2 E_D,
    sum_{e in I} E Var(f|V,W,U_except_e) = sum_{S nonempty} |S| H_S.

The first uses nesting of conditional projections and the V-measurable predictor f(V). If f is a sum of arbitrary coordinate functions each involving no more than D links, all H_S vanish for |S|>D. In particular this is true for bare fixed-stencil polynomials and their translation sums; it need not hold for a propagated kernel or vacuum quotient. Thus the middle-slice sum is at most 2D E_D per color.

## 2. Comparison to single-link ground conditional influences

At fixed U_except_e, the q=U_e and Y=(V,W) joint law has product priors times exp[beta q dot (V_e+W_e)]. Its row likelihood-ratio oscillation is at most exp(8 beta) in either conditional direction. The elementary TV likelihood-ratio estimate and reversible positive roundtrip argument of #276 give centered L² contraction at most tanh²(2 beta). Thus

    E Var(f|V,W,U_except_e) ≥ sech²(2 beta) E_pi Var(f|U_except_e).

Summing the product-ANOVA result over Nc colors gives the actual finite Wilson inequality for interaction-order D≥1:

    <psi f,(H−E0)psi f> ≥ sech²(2 beta)/(2 a Nc D) sum_e E_pi Var_e(f).

This is a many-link sum bound under the stated coordinate-support order hypothesis, not a bound on arbitrary f from summing individual estimates. The same conditional proof holds for a single-cut observable on a stationary finite periodic Wilson ring of >=3 slices (the conditional outside factors are absorbed in the priors and no psi appears); there E_D is the finite-period edge form, not automatically vacuum Hamiltonian energy.

## 3. Effective interaction order and a collective diagnostic

For all colors add V0=sum H_S, A1=sum |S|H_S, A2=sum |S|(|S|−1)H_S, over nonempty S. Cauchy gives A1²≤V0(A1+A2), and V0≤2 Nc E_D. This is valid after averaging pins. Consequently, if A2≤C A1 then A1≤2 Nc(1+C)E_D; the same conclusion as section 2 with effective degree 1+C follows. A2 is an ordered sum of squared mixed two-site innovations, not a sum of the ordinary derivative moments already proved for individual sites. Equivalently, a bound A1(>D)≤eta A1, eta<1, gives effective degree D/(1−eta). Approximation of f by a cut-only low-degree g in an unweighted L² norm generally incurs a number-of-links loss in A1(>D); an ANOVA projection that varies with pins need not define a cut-only g.

For any r<=K+1, the high-degree mass is at most binomial(K+1,r)^(-1) times the sum over r-tuples of squared mixed conditional innovations (unordered distinct indices), by the exact combinatorial multiplicity. Under conditional product law, jointly redrawing each active block with probability theta gives the variance loss sum [1−(1−theta)^|S|]H_S, bounded above by V0; no repetition penalty. In particular, any orthonormal family of pin-centered block witnesses satisfies sum |<f,g_i>|²≤E Var(f|F_I)≤2 E_D. This gives a noncircular *certificate*: a sufficiently large actual source overlap forces energy. No such lower bound for the late registered shear has been proved.

## 4. Why a full unrestricted sum is not established

Clarify the bounded edge-form example in #276: for product Haar and product temporal K, a product of centered nontrivial spin factors has one conditional variance equal to its total variance for each active link, while 1−T is bounded by 1. This refutes an unrestricted sum lower for that bounded edge form, NOT an unrestricted summed logarithmic energy bound: in the pure temporal product case the logarithm is additive in active electric spins. The actual local spatial M mixes interaction order. A formal fractional-power interpolation cannot change this without controlling the changing ground vector and without proving that the fractional Wilson convolution is Markov. For arbitrary highly nonlocal positive diagonal M even summed log bounds can fail; none of these examples refute the selected isotropic Wilson theory.

Thermal caps in #277 give order-one *retained* local comparisons, and the middle-slice vMF has an actual local field from the four spatial staples and two temporal neighbors. When these all lie in a thermal cap around the same alternate path, its density is bounded below by a constant times beta^(3/2) on a fixed smaller thermal ball. This follows by expanding the aligned unit vectors and the SU(2) Haar integral. But the corresponding retained contrast need not saturate the full conditional variance, and the propagated f may have high effective interaction order. Source-relative lower contrast and/or mixed innovation control plus physical scaling are still needed. No uniform q<1 for D(u+b)/D(u), no mass-gap proof. Main unchanged.

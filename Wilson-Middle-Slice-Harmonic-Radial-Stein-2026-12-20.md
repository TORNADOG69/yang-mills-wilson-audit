# All-rank angular and radial Stein detectors on the middle Wilson slice

20 December 2026. Exact conditional SU(2) Wilson calculation extending the first harmonic tensor criterion in #279. It resolves detector completeness at fixed cutoff and uniform normalization of fixed-degree detector families, not their actual late-source overlap or a continuum mass gap.

## 1. Arbitrary angular rank

Use the middle Wilson conditional product of #278–279. For one active link q on S³ write x=q dot s, h_i=q dot J_i s, kappa=beta|S|≤6 beta, with unit s in the staple direction and imaginary quaternion units J_i. Haar measure tilted by exp(kappa x) is the actual one-link conditional. X_i denotes the Haar derivative q↦exp(t J_i)q. Conditional directions depend only on pins. For a complex vector z with z dot z=0 (bilinear dot product), X_z=sum z_i X_i and h_z=sum z_i h_i. Quaternion algebra gives X_z x=−h_z and X_z h_z=(z dot z)x=0. Weighted Haar adjoint X_z^*=−X_z+kappa h_z here denotes the bilinear transpose for integration by parts, not the conjugate-linear Hilbert adjoint. It follows by induction that

    E[X_z^r f]=kappa^r E[f h_z^r].

Null powers z^tensor r span complex symmetric traceless tensors of rank r: a harmonic homogeneous polynomial annihilating them vanishes on the complex quadratic null cone and hence is divisible by z dot z, impossible for a nonzero harmonic by the homogeneous Fischer direct sum. Equivalently all lower terms in the fully symmetrized derivative formula contain a trace. Therefore for any real STF tensor A,

    E[ A : Sym(X^tensor r) f ] = kappa^r E[f (A:h^tensor r)].

There is no noncommuting derivative remainder. For r=2, the detector is a traceless quadratic in the tangent coordinates. Higher ranks detect higher angular harmonics. Distinct ranks are orthogonal, and the conditional angular n=h/sqrt(1−x²) is uniform on S² independently of x. For unit Frobenius STF A the exact squared norm of A:h^tensor r is

    c_r = r! E[(1−x²)^r]/(2r+1)!!.

The sphere moment formula follows by pairing indices; STF removes every pair internal to a tensor leaving r! cross-pairings. For kappa>0, Haar IBP on h_i^(2r−1) gives

    kappa E h_i^(2r) = (2r−1) E[x h_i^(2r−2)] <= (2r−1)E h_i^(2r−2).

Hence E(1−x²)^r=(2r+1) E h_i^(2r)≤(2r+1)!! kappa^(−r), and kappa^(2r)c_r≤r! kappa^r≤r!(6 beta)^r. The conditional Bessel contribution of an orthonormal STF basis is thus at least the squared norm of its signed fully symmetrized rank-r derivative means divided by r!(6 beta)^r. At kappa=0 those derivative means vanish by Haar IBP; the angular detector itself need not vanish. Independent active links multiply the detector basis and denominators. All these distinct angular ranks can be included jointly without a good-cap event or rank-overlap penalty. As in #279, a physically useful one-elementary-step normalized contribution has scale a, not 1.

## 2. Radial score with bounded normalization

Angular-only detectors annihilate any radial f=F(x), although its variance can be positive. Let Y=grad_{S³} x=s−xq. Then div Y=−3x, Yx=1−x². Weighted Haar divergence gives the exact centered radial score

    R_kappa=3x−kappa(1−x²),    E[f R_kappa]=E[Y f].

Its squared norm is E[Y R_kappa]=E[(3+2 kappa x)(1−x²)], nonnegative. For kappa≥1, E(1−x²)=3 E x/kappa, so this is at most 15; for kappa≤1 it is at most 5. This radial detector is orthogonal to every positive angular harmonic rank. It still works at kappa=0 choosing any fixed s. Thus a squared signed radial-derivative mean divided by 15 is a further conditional variance certificate, without dividing by kappa. Under the product law it can be combined with angular factors at other links. More generally multiplying Y by g(x) gives centered score R_g=3xg−(1−x²)g'−kappa(1−x²)g. The corresponding complete radial Stein identity for centered p(x) uses the radial density rho proportional to exp(kappa x)sqrt(1−x²):

    g_p(x)=−integral_{−1}^x p(u)rho(u)du / [(1−x²)rho(x)],    E[g_p Y f]=E[p f].

Zero endpoint flux follows from centering. For bounded polynomials and smooth test functions it is well-defined by endpoint limits. Do not assume a uniform small sup norm of g_p at the antipode; thermal moment/Gram estimates are the appropriate controls. The basic radial detector x−E x also gives the exact signed pressure derivative partial_kappa E f holding f and all other data fixed. This is not differentiation of a propagated f which itself depends on beta.

## 3. Complete angular-radial families with finite-rank normalization

For fixed angular r, choose a Frobenius STF basis and polynomials in x orthogonal for exp(kappa x)(1−x²)^(r+1/2)dx. Multiplying each angular A:h^tensor r by those radial polynomials gives an orthogonal family across radial degree and angular rank. Rank zero includes the constant and the radial polynomials. This spans restrictions of all coordinate polynomials by the usual harmonic decomposition in h, hence is dense in conditional L² on S³. Tensorizing across the finite active set is complete. This is fixed-cutoff completeness only; a fixed list of pilots needs a retained-mass estimate at late physical scales.

Uniform conditioning of any fixed finite-degree radial-angular family follows by rescaling x with u=(1+kappa)(1−x). After u=kappa(1−x) for kappa→infinity, the rank-r radial weight, normalized, is proportional to exp(−u)u^(r+1/2)(2−u/kappa)^(r+1/2) on 0<u<2kappa, which converges with every fixed moment to Gamma(r+3/2,1). The finite polynomial Gram is strictly positive in that limiting law. At finite kappa≥0 it is strictly positive and continuous under the (1+kappa) scaling; compactness plus the large-kappa limit gives uniform upper and lower eigenvalues for each fixed family. The angular factor has squared norm comparable to (1+kappa)^(−r) by the same integral; multiply it by (1+kappa)^(r/2). These statements have constants depending on finite chosen ranks/degrees, not a simultaneous uniform bound as ranks or the number of links diverge. Orthogonalization or Gram comparison gives exact estimators in a finite selected family.

## 4. What is still missing

A reflection-odd exchange of two pinned plaquette radial traces can be gauge invariant, nonconstant, and blind to all positive angular ranks. This is a counterexample to angular completeness alone, not to the actual registered shear. The enlarged radial-angular family removes that algebraic blind spot at fixed cutoff, but source visibility may move to higher ranks, degrees, or collective modes. The norm of the exact registered propagated source in this finite-rank family, at the correct ordered physical scale, is still unproved. A bound on its local absolute moments, or on finite-cutoff completeness, does not force any signed overlap. No uniform D(u+b)<=qD(u) for q<1 or mass-gap proof. Main unchanged.

### Exact full symmetric rank-two response

There is a sharper radial companion to the STF rank-two identity. With Delta=sum_i X_i², integration by parts gives E[Delta f]=−kappa E[f R_kappa]. Differentiating x(1−x²)^(3/2)exp(kappa x) in the radial integral yields kappa E[x(1−x²)]=4E x²−1. Consequently E R_kappa²=1+5E x²≤6 (the bound in section 2 may thus be sharpened). For a symmetric unit Frobenius tensor A, the score of the contracted symmetric second derivative is S_A=kappa² h^T A h−kappa x tr A. The trace score for A=I/sqrt(3) has variance kappa² E R_kappa²/3≤2kappa²; the STF scores have the same bound and are orthogonal to the trace by angular integration. Thus for kappa>0, Var(f)≥||E sym(X_i X_j)f||_F²/(2kappa²), also on complex f by the covariance-matrix Bessel bound. The full symmetric Hessian, not only its STF part, has this controlled detector. The actual source signed response is still missing.

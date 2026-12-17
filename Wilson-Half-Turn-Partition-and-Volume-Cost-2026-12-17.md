# One half-turn isolates the Wilson cubic triplets, but finite-temperature volume matters

17 December 2026. Exact interacting finite-lattice reduction of the first #200 certificate. The entropy example below is a local massive product control, not an assertion about the Wilson spectrum.

## Replace a full character sum by one twist

Write R_i for a 180-degree proper spatial rotation about axis i, acting unitarily on the gauge-invariant transfer space. They generate the normal Klein four subgroup of the proper cube group. In the S4 character table its nonidentity elements are the three double transpositions. The group average is identity on the proper-group types A1,A2,E and zero on T1,T2: for the first three types each half-turn acts trivially, and for the triplets its character is -1. Consequently the projection V in #200, with both inversion parities, has the exact form

    P_V = I - (I+R_1+R_2+R_3)/4.

The three rotations are conjugate by lattice rotations preserving T. Thus for Z_R(n)=Tr(R_1 T^n),

    Z_V(n) = (3/4)[Z(n)-Z_R(n)],
    (lambda_V/lambda0)^n <= [Z(n)-Z_R(n)] Z(m) / [4 Z(m+n)].

The twisted trace is the standard spatially rotated time gluing (compare [Della Morte and Giusti](https://arxiv.org/abs/1012.2562)); the reduction to one half-turn uses this particular union of the two triplets. It does not select T1 and T2 separately.

For even n write A=T^(n/2) with positive kernel K in boundary Haar coordinates. Let K_R be K with the first endpoint rotated. Then

    Z(n)-Z_R(n) = (1/2) integral (K-K_R)^2 dHaar².

In particular the normalized deficit can be written without subtracting two measured large partition functions:

    1 - Z_R(n)/Z(n)
      = E_mix [(K-K_R)^2 / (K^2+K_R^2)],
    d mix = (K^2+K_R^2) dHaar² / (2 Z(n)).

The observable is in [0,1]; by endpoint-rotation invariance it has the same expectation under K²/Z alone. The identity does not by itself give access to the two boundary kernels at acceptable cost, but identifies exactly what has to be small relative to the ordinary Wilson weight. It is a normalized Hellinger deficit, not a bound on each partition function separately.

## A massive control proves a time-length obstruction

Put independent vacuum-plus-vector triplets of excitation energy mu>0 at the sites of an even cubic torus of side M. A half-turn permutes sites and rotates the triplets. Set W=M³, F=4M (fixed sites), and q=exp(-mu t) for physical time t=n a. Each 2-cycle contributes the ordinary one-site trace at 2t because the internal rotation squares to identity. Each fixed site contributes 1-q because the vector half-turn has trace -1. Thus

    Z(t)=(1+3q)^W,
    Z_R(t)=(1-q)^F (1+3q²)^((W-F)/2).

With the two time lengths equal, the right side of the certificate is

    Q(t)=(1-Z_R(t)/Z(t)) (1+3q)^(2W) / [4(1+3q²)^W].

This model has an exact volume-independent mass gap mu. Nevertheless Q(t) diverges for every fixed physical t as W increases. At t=(log W+s)/mu, W q approaches c=exp(-s), F q tends to zero, and Q(t) tends to [exp(6c)-exp(3c)]/4, a positive constant. Even when the constant is below one this gives no nonzero limiting rate -log Q(t)/t. At t=c0 log W/mu for fixed c0>1, expansion in W q gives Q(t)~(3/4) W q and the rate tends to mu(1-1/c0).

This is not just a bad choice of the second length. In vacuum normalization, Z(m)/Z(m+n)>=1, hence the certificate's right side is at least Z_V(t)/3. More generally, if there are at least b W finite-volume states in V below energy E*, then the right side is at least (b W/3) exp(-t E*). Certifying a fixed rate g<E* by this test therefore requires t >= log(b W/3)/(E*-g). This last implication is conditional on the state count and is not an assumed Wilson property.

The strong-coupling finite boxes in #201 remain valid. For the weak-coupling continuation, do not require a fixed-time partition certificate to remain small at increasing physical volume without accounting for the number of excited states. Work at appropriate time lengths and try to estimate the normalized half-turn mismatch directly. The shear-inserted thermal input remains separate and open.

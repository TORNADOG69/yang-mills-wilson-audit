# A uniform low-energy bound for a centered temporal plaquette on the exact Wilson cylinder
2026-12-08 UTC. Follow-up to Wilson-Transfer-Positive-Control.md. This is an exactly soluble 1+1D control, not a statement for the isolated spatial-plaquette cylinder sector or for 4D Wilson dynamics.

Use a spatial circle with N>=1 links, open time, spacing a, beta>=4. Set lambda_n=I_(n+1)(beta)/I_1(beta), n>=0, from the prior temporal-gauge convolution calculation. The normalized slab transfer is T=K_beta^N, diagonal on spatial class characters, with energies E_n=-(N/a)log(lambda_n). Insert the centered deficit q(g)-<q>_vac at ONE temporal plaquette in the slab, with q(g)=1-Tr(g)/2 and <q>_vac its single-increment Wilson mean (the normalized vacuum character is constant).

## Exact operator and comparison with the energy

The local tilted kernel is central and normalized. Differentiating w_beta=exp(beta Tr(g)/2)/Z gives d_beta w_beta = -(q-<q>_vac)w_beta. Hence the operator inserting the centered plaquette has eigenvalues -lambda_n^N h_(n+1)(beta) where h_nu = d_beta log(I_nu/I_1). This includes vacuum subtraction at the level of the original normalized kernel. It holds for one local increment, without a sum over links or continuous-time replacement. Its vacuum eigenvalue is zero. The same eigenbasis describes any physical-time buffer, which only damps the eigenvalues.

Let D_nu=-log(I_nu/I_1), v=nu^2-1, y_j=I_j'/I_j. For integer 2<=nu<=beta and beta>=4,
   
    0 < h_nu(beta) <= 17 v / beta^2 <= 85 D_nu(beta)/beta.

Proof. The Bessel ODE for y_j gives

    h' + S h = v/x^2,   S=1/x+y_nu+y_1,
    h(x) = v/(x I_nu(x) I_1(x)) · integral_0^x I_nu(s) I_1(s) ds/s.

The constant at 0 vanishes by the positive-series asymptotic I_j(x)~(x/2)^j/j!. Hence h is positive. The Bessel integral for x^(-j) I_j shows 0<I_(j+1)/I_j<1 for j>=0, using a positive density proportional to exp(x t)(1-t^2)^(j-1/2) on [-1,1] whose mean is strictly between zero and one. For t>=beta and s in [t-1,t], S(s)=1/s+nu/s+I_(nu+1)/I_nu+1/s+I_2/I_1 < 2+(nu+2)/(t-1)<=4. Integrate the ODE on [t-1,t], dropping its positive initial value: h(t)>v(1-exp(-4))/(4t^2)>v/(5t^2). Since D_nu tends to zero as x tends to infinity at fixed nu, D_nu(beta)=integral_beta^infty h(t) dt >= v/(5 beta).

For the upper bound integrate instead on [beta/2,beta]. There S>=y_1=I_0/I_1-1/x>=1/2. Moreover h(beta/2)<=y_nu(beta/2)<3. Thus h(beta)<=3 exp(-beta/4)+8v/beta^2 <=17v/beta^2, using v>=3 and max_(beta>=4) beta^2 exp(-beta/4)=64/e^2<9.

## Extend to all representations and all buffers

For integer nu>=beta>=4, use the recurrence I_k=I_(k+2)+2(k+1) I_(k+1)/beta and monotonicity in k to get I_(k+2)/I_k <= [1+2(k+1)/beta]^(-1). Apply it backwards from nu, taking m=floor(nu/4) steps of two; each k+1>=nu/2>=beta/2. Also I_(nu-2m)<=I_1. Thus D_nu>=m log(2)>=nu log(2)/8. Since h_nu<=y_nu<nu/beta+1<=2nu/beta, here h_nu <= (16/log(2)) D_nu/beta. The comparisons for the two ranges now give h_nu<=85 D_nu/beta for **every** integer nu>=1 (nu=1 is zero). No restriction on energy, spatial size, or their joint scaling is needed.

If B is the signed centered one-slab insertion, it follows by spectral calculus that

    0 <= -B <= (85 a/(beta N)) T H
    ||T^r B T^s|| <= 85/[e beta N (1+r+s)]      (r,s nonnegative integers)
    ||Pi_E T^r B T^s Pi_E|| <= 85 a E/(beta N).

The second bound maximizes x exp[-N(1+r+s)x] over x=D_nu>=0. The third simply bounds physical energies by E. Under beta=b/a^2, the low-energy bound is O(a^3) uniformly over all N>=1, and O(a^4) if N a is bounded below. The all-energy buffered bound at fixed positive total physical buffer and circumference is O(a^4) as well. These signed-operator bounds do not claim that the expectation of the pointwise absolute value is O(beta^-2).

## Transfer obstruction in 4D

Keep a finite spatial lattice and vary the coupling of one temporal plaquette, leaving the spatial multiplier M fixed. Normalize each convolution factor in K by its trivial multiplier. Then its derivative is exactly K^(1/2) L_e K^(1/2) where L_e=h_(n_e+1)(beta) is diagonal in the one spatial link's representation n_e. It acts on gauge-invariant states (all such central convolutions commute with the gauge projection). Write S=K^(1/2) M=U T_0^(1/2) with T_0=M K M, its largest eigenvalue kappa, and U the unitary polar part: on the finite-volume gauge-invariant Hilbert space both S and S* have zero kernel, hence dense range. Quadratic form identities initially use the bounded products with K^(1/2); L_e itself can be unbounded. Differentiating only the local coupling gives

    d_e T = T^(1/2) [U* L_e U - <U Phi,L_e U Phi>] T^(1/2),
    T=T_0/kappa,

where Phi is the normalized vacuum and the scalar follows by differentiating the simple top eigenvalue. The negative of this expression inserts the physical-vacuum-centered plaquette deficit. One-link normalization differences only contribute a scalar and do not change that centered derivative.

This identifies the low-energy issue without differentiating eigenvectors. On the cylinder, the eigenbasis simultaneously makes -log(T)=N(-log K_beta), so the Bessel comparison gives the energy estimate. In 4D, L_e is controlled in the kinetic representation basis before the polar rotation U, not by the physical, vacuum-subtracted H. The unresolved test is to compare the centered bracket against the physical low-energy form uniformly in spatial volume and weak coupling; in particular the one-link scalar bounds alone say nothing about the angular mismatch arising from M. This is a reformulation for a one-plaquette signed observable, not a bound for the nonlinear two-slab staple errors or the continuum mass gap.

References: Driver for exact 2D reduction, as linked in Wilson-Transfer-Positive-Control.md; NIST DLMF https://dlmf.nist.gov/10.25, https://dlmf.nist.gov/10.29 and https://dlmf.nist.gov/10.32 for the ODE, recurrences and integral. The attached numerical script verifies the formulas and compares to quadrature, but is not the proof of the inequalities.

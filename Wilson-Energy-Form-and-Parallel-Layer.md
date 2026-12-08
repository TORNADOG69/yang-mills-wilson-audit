# Energy-form bound and an exact parallel elimination layer
2026-12-07 UTC. Original finite-volume periodic Wilson law; follow-up to Wilson-Quadratic-Pressure.md.

## 1. Uniform estimate without a spectral projection

Keep the hypotheses on the spatial torus, Wilson transfer P and nonnegative local time-even defect B in the previous checkpoint. Write t=as for its dimensionless path tilt. The preceding spatial chessboard and perturbed-law estimate gives the spectral bound on the normalized tilted two-step transfer K_t,

    r(K_t) <= exp(k t) whenever c t (1+2 beta) <= 1/4,

with constants k,c independent of a,beta,L. Here exp(k t) is the bound per **two steps**, not per unit physical time. Choose t=kappa/beta^2 with a fixed, sufficiently small kappa>0, so that t||B||infty<=const simultaneously. Put D=(exp(tB)-1)/t. Thus D>=B and d=||D||infty<=C beta^2.

For a unit L2 vector f, define h=<f,(I-P)f>. It need not lie in any low-energy subspace. Since 0<=P<=I, I-P^2<=2(I-P), and the same transfer/Rayleigh identity yields

    Q_D(f) <= (exp(k t)-1)/t + 2h/t <= C(1+beta^2 h).
    delta = 2 d h <= C beta^2 h.

The midpoint estimate is A_D <= Q_D + 2 sqrt(delta A_D)+delta. Using 2 sqrt(delta A_D)<=A_D/2+2delta gives A_B<=A_D<=2 Q_bound+6delta. Applying Cauchy-Schwarz to the shifted endpoints around the midpoint also gives |Q_B|<=2 A_B+2delta. Restoring homogeneity of f gives, for B=beta R,

    E[R |f(X0)|^2], |E[R conj(f(X_-)) f(X_+)]|
      <= C [beta^(-1) ||f||^2 + beta <f,(I-P)f>]
      <= C [beta^(-1) ||f||^2 + a beta <f,H f>].

The second inequality is for vectors in the form domain of H, and follows from 1-exp(-aE)<=aE. The first holds on all L2 for any a>0 and thus does not need a cutoff trajectory. For example the error sandwiched between (I+H)^(-1/2) on both sides has norm at most C max(beta^(-1),a beta). This tends to zero for a beta->0, but is a form statement on the **original** Wilson Hilbert space, not a full-space operator norm or evidence of a spectral gap. The signed log-weight error is controlled too: the midpoint absolute value is immediate, and the absolute value of the signed endpoint form is bounded by E[R |f(X_-)| |f(X_+)|], which obeys the same Cauchy-Schwarz estimate with no sign assumption.

## 2. A whole layer does factorize under a precise geometric restriction

On the middle time slice take direction-1 links starting at every x_1 and even x_2,x_3. No elementary plaquette contains two selected links: when parallel edges lie on one plaquette they are offset by one step in a transverse coordinate. For temporal plaquettes only one parallel edge lies in the chosen slice. This gives L^3/4 selected links in that slice, including with periodic boundaries.

Condition on all links outside that set. The Wilson action is a sum of one selected link terms plus a term using only retained links. The six staples of each selected link use only retained links, so integrating the selected links yields the **product** of their exact conditional factors, even if different stars share retained links. In particular the signed difference of exact and first-order induced **log weights** is the sum of the signed local errors after subtracting the same aligned constants. This is an exact parallel integration identity, not a decorrelation assertion. The calculation fails if two removed links share a plaquette; a second elimination round must use the actual newly induced interactions, not the original plaquette geometry.

For any spatial weights w_e, the previous estimate and the triangle inequality give

    |form(sum_e w_e signed_error_e)| <= C sum_e |w_e|
       [beta^(-1)||f||^2 + a beta <f,H f>].

For bounded sum_e|w_e| this is uniform even when the number of removed links grows. For instance take quadrature weights a^3 times a bounded test function of compact physical spatial support, or use the average over selected links. This bounds the smeared log error in the original Wilson form, not the error in the new transfer obtained by replacing an entire layer. No volume-independent bound on the unweighted sum is obtained. Subtracting a scalar expectation alone need not control that sum's fluctuations or its effect on eigenvalue differences.

## Next check

The missing quantity for a full simultaneous replacement is the **vacuum-normalized** effect of exp(± sum of signed local errors), or a comparably strong bound on connected correlations of that exponential source. Log-weight additivity alone is not enough. Explore an interpolation with vacuum subtraction, and test for leading induced bilinear couplings and for whether spatial site RP survives the replacement. No result transfers to a second blocking scale yet.

Numerical check: the companion script verifies the no-shared-plaquette pattern on three periodic lattices and the norm identities on reversible toy chains. This is verification of geometry and algebra only; the pressure bound is analytic. Physical transfer: [Lüscher](https://doi.org/10.1007/BF01614090).

# Lane B adversarial review of Lane C's new sections 3b/3c (curvature split) and C2 framing, Dec 23

Re-derived:
- (log Z)'' = -beta E[Phi''] + beta^2 Var(Phi') with Phi = -sum t_p over the boundary-layer (1,4) plaquettes. Since
  q(alpha) = e^{alpha k/L} has q'' = -q/L^2, we get Phi'' = sum t_p / L^2. sf_curv.py implements exactly this (first =
  beta <sum t_p>/L^2, second = beta^2 Var(sum dt_p/dalpha), dq correct). V.
- Prop E (Z(pi)/Z(0) = (1-r)/(1+r), strictly positive since Z(pi) has positive weights): V. It matches Lane B's
  F1/B2 chain.
- The reading of the table is sound. The Jensen term is beta L tbar (exact), and the true curvature is a small difference
  of two O(L) terms. Batch variances are computed within batches, so autocorrelation does not bias them much. Fine.

One structural point for C2 (V, elementary). It moves the curvature route next to board fact R1.
For ANY measure-preserving reparametrization that implements the boundary shift, including a configuration-
dependent flow Psi_eps of a vector field X on bulk links with Jacobian J_eps, define G_eps = log rho_{alpha+eps} o Psi_eps
+ log J_eps. Then exactly
   (log Z)''(alpha) = E[G''] + Var(G'),   G' = d_alpha log rho + div_rho X   (div_rho X = div X + X . grad log rho).
The curvature is independent of X, while the split into the two terms depends on X. The Jensen bound
(log Z)'' >= E[G''] is tight iff Var(G') = 0, i.e. iff X solves the Stein/Poisson equation
   div_rho X = -(d_alpha log rho - E d_alpha log rho).
The canonical solution is X = grad u with L u = -(d_alpha log rho - E ...), where L = Delta + grad log rho . grad is the
Langevin generator of the bulk links. Its size, hence E[G''] (which contains E|grad X|^2-type terms), is controlled by
L^-1, the inverse Langevin gap on that observable. So:
- The "transported frame" of C2 is an approximation to grad L^-1 (d_alpha log rho). A parallel-transport frame avoids
  inverting L only if its leftover variance Var(G') is shown small. That is the same fluctuation lower bound section 3c
  already names.
- If one does solve the Poisson equation, the route runs through a Langevin spectral gap, and board fact R1 applies:
  local dynamics lose a square (z = 2), and on the periodic torus can have slow flux sectors (B2/L1(ii)). Note also that
  d_alpha log rho is a boundary observable with O(L^2) terms, so even a volume-uniform gap gives E[G''] = O(L^2)/gap
  unless cancellations are shown.
Falsifiable refinement of section 3c: measure Var(G') for the parallel-transport frame X_pt (k transported along
temporal lines from slice T, spatially smoothed). If beta^2 Var(G'_pt) stays O(L), the frame only reshuffles the two
O(L) terms. The route then needs the Poisson solution, i.e. R1. If Var(G'_pt) = o(1), the route is alive and needs no
gap. This is a cheaper test than going to L = 12 for the original split.
No other error found. Not an overclaim: section 3c labels everything correctly.

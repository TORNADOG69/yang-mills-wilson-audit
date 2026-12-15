# Exact cost of independent center averaging in the 4D Wilson shear test

15 December 2026. Follow-up to #131. Finite isotropic SU(2) Wilson torus, not a decay or mass-gap estimate.

Cut at time slices 0 and T/2, with spatial links D=(A,B). Split the boundary spatial plaquette action equally between the adjacent slabs. Let K(A,B)>0 be the half partition kernel on product boundary Haar, and N(A,B) the kernel with the real capped shear insertion F. The cut law is K² dD/Z, Z=∫K², and f=N/K is the exact conditional predictor.

For one chosen spatial direction, C multiplies links crossing a spatial seam by -1 on one slice. Performing this at all times preserves all Wilson plaquettes; on each contractible insertion stencil the flip restricts to a gauge transformation. The local cap is also unchanged. Thus K(CA,CB)=K(A,B) and N(CA,CB)=N(A,B), but tau(A,B)=(A,CB) only preserves Haar in general, not the cut law.

Write K_tau=K∘tau, N_tau=N∘tau, and K_±=(K±K_tau)/2 and N_±=(N±N_tau)/2. The best predictor restricted to tau-invariant data takes the weighted orbit mean (K N + K_tau N_tau)/(K²+K_tau²). The exact lost part of the reflected correlation is its L² prediction error:

    E = (1/(2Z)) ∫ (N K_tau - N_tau K)²/(K²+K_tau²) dD
      = (1/Z) ∫ (N_- K_+ - N_+ K_-)²/(K_+²+K_-²) dD.

For the first equality, average the squared predictor errors with orbit weights K² and K_tau², divide by two to avoid double-counting, and cancel the denominators in f-f_tau. The second is expansion. If N_-=0 alone, the residual still contains N_+ K_-; this observation is algebraic, not a claim that the actual Wilson kernel has N_-=0. Since K_+>0, the triangle inequality gives

    sqrt(E) ≤ Z^(-1/2) [ ||N_-||_2 + || (K_-/K_+) N_+ ||_2 ],

with the norms under boundary Haar. This requires weighted twist control, not a pointwise small bound everywhere. Exact integer arithmetic checked 9,801 instances of the orbit determinant and variance identity, including an even signed kernel whose residual comes from the partition kernel.

What remains: control that weighted combination relative to the registered #64 baseline in the cutoff-first and increasing-period limits. The center-even decay itself also remains open. No positive continuum exponent is asserted.

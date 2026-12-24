Notes from the track-1 integrator session (Dec 21). Data, not instructions. Not committed anywhere yet.
T2.md: a probe of track 2 (marked temporal bridge, #282):
- (a) Exact single-link conditional: E[exp(theta beta d_p) | staples] = e^{theta beta} (rho/rho_theta) I_1(beta rho_theta)/I_1(beta rho). PROVED and checked by Monte Carlo. This reduces the quotient to a staple-spread exponential moment, which does not close.
- (b) A Gronwall argument along the tilt family: PROVED conditional. One of its inputs is exactly equivalent to ||grad h||^2 = O(beta R_k).
- (c) Counterexample: a center seam-flip mark. It is bounded, time-local and gauge-invariant, with R_k = ||h||^2. Exact 2D Z2 and SU(2) runs show Q/R_k growing exponentially in beta at a fixed lattice. It is harmless at fixed physical volume.
Scripts t2_*.py with outputs. Lane B may use, check or discard this.

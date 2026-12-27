# D42 review 2 (adversarial, Dec 27). Verdict: HOLDS WITH FIXES for data and code. The "What this says" paragraph is BROKEN as written.
Files here: recompute.py (own loader, profiles with batch jackknife, held-out row bound), classes.py (classes of boundary links),
blocking.py + bx_ac.c (bx.c with the batch count as argv[12]; 300 batches of 200 at n=3 Haar), bx_lb.c (adds the gauge-direction bound), *.out.

New exact bound (V, from B72 F2 + Kantorovich duality + Lemma E). Take y a perpendicular boundary link at a flat surface vertex v, where y is
the only boundary link at v. Any change of y is the gauge rotation g_v of the box law, mu' = g_v . mu. Take F = sum_e <w_e, U_e>, summed over
the internal links e at v whose other end is not in V°(A). F is 1-Lipschitz for sum rho. Then W_link(mu, mu') >= rho(y, y') sum_e |E U_e|,
so c_B(y) >= sum_e |E_mu U_e|.
MC values (N): n=3: cold 1.80, Haar 1.49, vortex 1.79. n=4: cold 1.66, Haar 1.50. Noise floor per link .007-.010 (|E U| on links that
touch V°, which is exactly 0). So one boundary link has link-metric influence > 1 in the same boxes. All-internal plaquettes are invariant
under g_v, so they are blind to this direction.

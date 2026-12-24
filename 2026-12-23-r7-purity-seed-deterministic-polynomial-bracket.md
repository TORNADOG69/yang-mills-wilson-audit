# Deterministic actual Wilson partition bracket for purity seed

23 December 2026. A finite exact arithmetic certification prescription and precision budget, not a computed seed.

For SU2 Wilson face t=Re tr(U_p)/2 in [−1,1], beta>0 rational, put x=beta(1+t)∈[0,2 beta]. Positive polynomial P_m(x)=Σ_{j=0}^m x^j/j!. Lagrange Taylor remainder divided by e^x gives
 (1−epsilon) e^x≤P_m(x)≤e^x, epsilon=(2 beta)^(m+1)/(m+1)!<1.
Thus for torus with N_p plaquettes, define exact rational I_m=∫∏_p P_m(beta(1+t_p)) dHaar. Then log I_m−beta N_p ≤ log Z_W ≤ log I_m−beta N_p−N_p log(1−epsilon). Every quaternion plaquette trace polynomial rational in its four link coordinates; product expanded, independent S³ moments exact rational (odd coordinate exponents vanish, even monomial 2k_i equals ∏(1/2)_(k_i)/(2)_(sum k_i)). A gauge tree can also be fixed exactly to reduce link variables. No signs of spin-foam amplitudes presumed; even if intermediates cancel, final I_m positive.

For z2=2logZ(2,4,4,4)−logZ(4,4,4,4) in 4D, N_small=768, N_big=1536. Face extensive constants cancel. Compute z_poly=2log I_m,small−log I_m,big; then |z_W−z_poly|≤1536*[−log(1−epsilon)] (not twice this, because one-sided errors subtract). For beta=1,m=13 epsilon=2^14/14! ≈1.879e−7 gives interval radius <.000289, m=14 <.000039. To certify z2<.022 it would suffice to prove rational ratio I_small²/I_big below exp(.022−radius), using rational Taylor lower of exp for comparison. All arithmetic may use exact rationals or certified intervals. Similarly Δ(3)=16logZ(3^4)−logZ(6^4) has N_big=7776, radii <.001462 at m13 and <.000196 at m14. The smaller elongated z2 seed is decisively easier in volume and precision.

Complexity warning: polynomial degree per raw link at most 6m (84 at m14), so exact PW band n≤84 or coordinate monomial moments up to that degree. The 4^4 torus still has 1024 raw links or 769 remaining after gauge-fixing a spanning tree; even local tensor contraction through a 4³ slice has huge state dimension. This does not give practical complete contraction or a verified positive threshold. The unweighted temporal projected K_G trace and weighted Gram cutoff in companion note isolate a smaller 3D static integration, but weighted spatial covariance remains unresolved. No Monte Carlo-based proof or claim of actual seed.


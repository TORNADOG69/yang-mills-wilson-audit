# Audit (Lane D): "angular circuit Q vs heatbath R" frontier item — exact obstruction and repaired statement

2026-12-22 ~20:05 UTC. Reconstruction of the handoff claim from the actual Wilson measure; the original source
document was not found in the project files. Labels PROVED / CHECKED / OPEN.

Reconstruction. Angular (action-preserving) single-link update: given staple sum S_e, keep the latitude
a = <U_e, S_e/|S_e|> (so the local action beta|S_e| a is unchanged) and redraw the direction uniformly on that
2-sphere. It preserves the Wilson measure. Heatbath R redraws U_e from its full vMF conditional. Q, R = products of
these over disjoint masks; claim: I - Q^n >= (1/2)(I - R^k) with n = O((1+beta) k).

1. PROVED (one line). Every angular update leaves the total Wilson action S_W fixed, so Q f = f for every f = F(S_W),
   while R does not. Hence I - Q^n >= (1/2)(I - R^k) is false on gauge-invariant L^2 for every n, k (witness F(S_W)).
   CHECKED: on 6^4 and 10^3x6 the plaquette average has variance exactly 0 under 20000 angular sweeps.
   Same at single-link level: H_ang >= c H_full fails on functions of the link's own local action.
2. Symmetry repair is not enough (CHECKED). The registered shear is odd under coordinate-1 and coordinate-2 reflections,
   so it is orthogonal to every F(S_W). But that sector contains hydrodynamic energy modes, e.g.
   E_k = sum_x sin(2 pi x1/L) sin(2 pi x2/L) e(x). Under Q energy is conserved, so E_k relaxes diffusively:
   autocorrelation half-life 5 sweeps (L=6) -> 13 sweeps (L=10), ratio 2.6 against (10/6)^2 = 2.8; under R it is
   1 sweep at both sizes (beta = 2.3). So n/k grows like (L/a)^2 for the torus-scale mode: no comparison with
   n = O((1+beta)k) can be uniform in the physical period P_phys, even inside the shear's symmetry class.
   At fixed physical wavelength lambda the needed ratio is ~ lambda_phys^2 / (D (1+beta)) (D = lattice energy
   diffusion constant), so within k = O(a^-2) the obstruction is a period effect, not a cutoff effect.
3. The actual local shear source is not hurt (CHECKED). Its normalized autocorrelation after 1 sweep is
   0.007 (Q) vs 0.006 (R) at beta = 1 and 0.170 (Q) vs 0.155 (R) at beta = 2.3 (6^4), 0.178 vs 0.167 on 10^3x6.
   So n/k ~ 1 for the source itself, far below the O(1+beta) allowance.

Repaired target (OPEN). Prove the loss for the actual h directly, not through an operator comparison: e.g.
I_Q(h) >= (1/2) I_R(h) - C * (weight of h on the diffusive energy modes of Q at wavelengths > ell), with that weight
bounded source-relatively (h is local and orthogonal to F(S_W); its overlap with E_k should be O(k^2) small).
Or replace the angular update by one that does not conserve S_W (e.g. a measure-preserving composition with a
heatbath on a sparse mask), which kills the conserved-mode obstruction.

Code: lanes-20261221/lane-d/angdyn.c (mode 0 heatbath, 1 angular), angan.py; raw ACF summary in
lanes-20261221/lane-d/angular-circuit-acf.txt. Run: gcc -O3 -o angdyn angdyn.c -lm && ./angdyn 6 6 2.3 300 20000 1 7 > a.txt && python3 -I angan.py a.txt

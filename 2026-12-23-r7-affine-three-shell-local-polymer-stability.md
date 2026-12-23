# Local positive class/polymer robustness of actual three-shell affine relative norm

This extends the actual Wilson three-shell theorem to positive locally perturbed laws, for SAME bounded adaptive source F defined from reference Wilson alpha. It does not claim the perturbed conditional mean algebra or factorization persists, nor renormalization map compatibility. The crossover beta range remains 0<beta≤2.5.

## Fiberwise reference loss
The three-shell reference proof supplies q1,q2,q3 pointwise on F1,F2,F3 pins respectively, with q1 q2 q3<.963. Since F3⊂F2⊂F1 nested, successive conditioning yields pointwise on each F3 exterior:
 |E_mu[F|F3]|² ≤ q3 E_mu[|E_mu[F|F2]|² |F3]
 ≤ q3 q2 E_mu[|E_mu[F|F1]|² |F3]
 ≤ q3 q2 q1 E_mu[F²|F3].
Thus Var_mu(F|F3)>.037 E_mu[F²|F3] whenever the denominator positive. No global exterior marginal comparison needed.

The removed set of raw links comprises all 6 private S, modified chosen outer transverse connectors (exclude inward/outward direction), and 5 outward opposite μ-links. Direct incidence checker over all 36 geometries yields 23 removed links and 121 affected plaquettes (12 cases), or 25 links and 131 affected plaquettes (24 cases). Count affected plaquette only once despite multiple removed links. Nondegenerate lattice geometry same as reference.

## Local perturbations
Let nu be a positive law whose local conditional Radon-Nikodym relative reference Wilson mu on F3 pin comes from single-plaquette positive weights with |log(w'_p/w_p)|≤ε, and real polymer log factors Φ_X with per-raw-link absolute incidence sum sup_{links ℓ} sum_{X containing ℓ} ||Φ_X||∞≤G. Finite or absolutely summable interaction family; only terms touching removed raw set can change conditional density. Exterior-only factors cancel. Therefore local log perturbation L with |L|≤A=131ε+25G (up to an irrelevant exterior constant), oscillation≤2A. This remains valid for polymers coupling different old groups: no factorization used in nu.

On each pin p=dnu/dmu=e^L/E_mu e^L, its essential min m and max M satisfy m/M≥e^-2A (normalizing denominator cancels). For fixed F:
 Var_nu F = inf_c E_nu(F−c)^2 ≥ m Var_mu F,
 E_nu F² ≤ M E_mu F².
Consequently Var_nu(F|F3) ≥ .037 e^(-2A) E_nu[F²|F3] pointwise. Integrate under nu exterior law itself:
 E_nu|E_nu[F|F3]|² ≤(1−.037 e^(-2A)) E_nu F².
For ε+G≤.001, A≤.131, e^(-.262)>.76 (positive rational exp bound), loss>.02812, so ratio<.972. This sharp min/max comparison avoids unnecessary factor e^-4A from separate normalized density bounds. It also holds with arbitrary larger A finite, weaker quantitative loss.

Observable retained exactly from Wilson reference; if one instead redefines alpha using perturbed class function and hence changes F, need a separate source norm comparison. For complex/signed polymer weights not defining positive law this proof does not apply. This is a local conditional stability interface, not global R7 or continuum proof.

Exact checker check_r7_coupled_fourth_haar_and_polymer_stability.js verifies 36 incidence counts and e^(-.262)>.76, loss>.028, PASS. Independently verified unperturbed three-shell theorem prerequisite; independent perturbation audit PASS.
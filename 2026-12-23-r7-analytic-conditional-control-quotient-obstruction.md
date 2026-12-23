# Actual Wilson analytic strip norm obstruction for conditional-control quotient

Status: exact complex-boundary lower for ANY polynomial representative of a high-character observed forecast, with uniform local-volume constants. Shows small/controlled L² forecast or exact local controls do not imply comparable analytic strip norm over unbounded degree. This is an observed-boundary polynomial example, NOT the actual fixed registered half-arc source, nor a proof its optimized strip norm blows. No repo writes.

## 1. Actual conditional analytic continuation

Finite nondegenerate SU(2) periodic Wilson torus, normalized fundamental trace action, real raw link product Haar and positive density. Observation O contains a whole spatial plaquette p in one raw cut slice, active complement I. Consider gauge-invariant observed polynomial h_n=χ_n(U_p), SU2 character rep n (dimension n+1). Conditional forecast is h_n itself. Let P any polynomial representative with E_β[P|O]=h_n under actual law (in particular P=h_n−C for any sum of weighted divergence controls on unobserved links). We use ordinary matrix-entry/conjugate polynomial continuation to complexified group SL(2,C): conjugate entries on SU2 are entries of transpose inverse, extend holomorphically on SL2; plaquette normalized real trace on SU2 equals tr/2, holomorphic continuation (tr inverse equals tr for determinant1).

Fix all observed links except one e of p to identity (permitted because conditional density positive continuous, identities extend from a.e. real observed values to all by continuity). Let observed U_e=diag(e^s,e^−s) for real s>0; can continue from exp(iθ σ3) along complex θ. All active link integrations remain over real SU2. The conditional numerator N_P(y)=∫P(x,y) exp(−β E(x,y)) dx and denominator Z(y)=∫exp(−β E(x,y)) dx holomorphic in complex θ (finite compact integration, entire along one-param torus). Real identity N_P=h_n Z extends along path by identity theorem. For explicit weighted divergence control same follows directly by Haar integration by parts at complex outer coefficients (derivative only real active link), so no analytic conditional-kernel assumption needed.

Only plaquettes containing complexified e have complex trace, at most six. For such plaquette by cyclic permutation its trace =tr(e^{±sσ3} V) with V∈SU2 (product other real links). Write V diagonal entries z,bar z, |z|≤1. Then (1/2)tr =cosh s Re z ± i sinh s Im z, imaginary magnitude≤sinh s. Thus imaginary action phase of full Wilson weight lies in [−6β sinh s,6β sinh s] uniformly all active configurations. Pick s>0 within chosen complex tube strip with 6β sinh s≤π/3 (at β=0 any s in strip). All other plaquette action real. Hence
 Re Z(y) ≥ (1/2) ∫|exp(−β E(x,y))|dx >0,
 ∫|weight|/|Z(y)|≤2.
No volume factor, no generic complex partition zero assumption. One could improve constant cos(6β sinh s)^−1. Holonomy U_p at this boundary is U_e or inverse, character same.

Therefore for ANY representative P as above,
 **sup_{active real x} |P(x,y_complex)| ≥ (1/2)|h_n(y_complex)| = sinh((n+1)s)/(2 sinh s).**
This is a lower bound on any strip sup norm including real active variables and one admissible complex observed link; applies even beyond explicit divergence controls to all polynomial representatives (indeed analytic reps with same numerator identity). So optimized quotient norm inf_{P:E[P|O]=h_n}||P||_strip grows exponentially in n at fixed β,s>0.

## 2. Actual L² forecast stays bounded in n (local density comparison)

h_n depends on four raw plaquette links. Conditional law of these four given complement has density relative product Haar with max/min≤exp(2β N_p), where N_p≤24 incident plaquettes (overcount six per link), hence density≤exp(48β) pointwise. Product Haar holonomy itself is Haar and character orthogonality gives ∫|χ_n(U_p)|²=1. Averaging conditional over complement yields
 e^(−48β) ≤ ||h_n||²_{L²(μ)} ≤ e^(48β),
uniform every n and lattice volume. (If subtract actual mean, variance lower similarly by Haar character centering for n≥1.) Thus real L² norm remains uniform in n at fixed β while analytic quotient norm lower grows ∼exp(ns). After normalizing h_n by its actual L² norm, same obstruction. As β varies, allowable s can be c/(1+β), yielding at least exp(c n/(1+β)) up to β-dependent local constants. At any fixed positive-width analytic strip, choose smaller s satisfying phase condition; no need full strip positive partition.

This rules out a degree-independent bound of optimal analytic/strip conditional-control representative norm by actual L² forecast norm in the full Wilson setting. High-degree polynomial heatbath/divergence approximation may have excellent L² accuracy but cannot automatically yield a uniformly small strip representative. It also illustrates why direct spectral calculus of a conditional norm (e.g. Chebyshev filter) cannot furnish M37's marked analytic source norm without extra regularity/degree/weighted PW information.

Scope crucial: target here is high-character observed boundary polynomial chosen with n increasing, NOT the actual fixed local registered source inside half arc. It does not show actual Chebyshev source optimal norm necessarily grows like this; that source has fixed-degree microscopic translates although controls may generate larger degrees. A source-specific upper in weighted analytic norms remains possible and must be proved separately. No continuum gap claim, no repo writes.

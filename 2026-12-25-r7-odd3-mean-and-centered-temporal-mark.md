# Odd 3³ actual plaquette mean and normalized marked external-charge estimates

**Proved finite, author exact arithmetic.** Independent verification requested. Uses the independently audited 2D external Gauss-charge census and neutral-operator cap. No full seed or continuum gap.

## 1. Mean .498 instead of .57

In the actual 2D side3×3 transfer representation, G_neutral=|u><u|+R0 with ||R0||≤η=.016061497274, ||u||=1. Other center sectors and nonconstant trace are independently bounded. Since φ is the positive Perron vector and λ0≥1, the standard 2×2 orthogonal block resolvent and PSD variance bound yield ||φ−u||≤η/[2(1−η)]<.008162. In detail, writing φ=c u+w, Q=1−|u><u|, then ||Q R0 u||²≤η m−m²≤η²/4, m=<u,R0u>. Thus ||w||/c≤η/[2(λ0−η)], and ||φ−u||²=2(1−c)≤(||w||/c)². Neutral excited eigenvalues interlace R0. Normalized h3≤η Tr R0²+2η_single Tr G_single²+η_double Tr G_double²<.000289 (λ0≥1).

The exact 2D reference plaquette trace mean c_ref is between 2r1 and .480395430926, and variance ≤.889 by independently checked two-dimensional character gluing. Let δ≥||φ−u||. Expanding φ=c u+w in the centered self-adjoint multiplication χP−c_ref, the absolute vacuum mean shift ≤2δ sqrt(.889)+(2+.480395430926)δ². The actual period-three thermal spatial insertion differs from the vacuum mean by at most 4h3, because the expectation is a positive diagonal mixture, and ||χP||∞≤2. Hence by exact outward arithmetic μχP<.497106<.498. Cubic symmetry gives the same mean for every actual 3D plaquette, including temporal marks when another axis is chosen as time. The previous independently proved positive normalized kinetic derivative gives μχP≥2r1. Thus α=μχP−2r1 lies in [0,.01762].

## 2. Equal external sites: uniform derivative bound

For the normalized temporal spatial-link kinetic kernel, a fundamental trace mark minus 2r1 has exact PW scalar derivative multiplier a_n=2(n+I_(n+2)(1)/I_(n+1)(1)−r1). This vanishes for n=0 and is nonnegative; a_n≤2n, since the ratio ≤1/[2(n+2)]<r1 for n≥1 (termwise Bessel comparison). It commutes with all local gauge projectors and center projections. Write D_e=√μ K^(der)_e √μ, PSD, in any external charge space. Centering at actual mean gives exactly D_e−αG.

At coincident pair of external fundamental sites, singlet+adjoint dimension is 4. Split by marked label at degree n≤4 versus n≥5. All nonzero low mark multipliers ≤8, and constant Haar scalar sector is killed exactly. Hence D_low≤8G_nonconstant in PSD order, where in the scalar neutral sector G_nonconstant=R0, all other scalar and adjoint sectors included. Tr G_nonconstant³≤.000288349064+.001216049830<(.115)^3, using the already reviewed spectrum and adjoint HS caps. Low Schatten-3 norm <.920.

For high mark n≥5 ignore gauge projection (orthogonal, commuting positive convolution). By symmetric-kernel AM-GM, its sandwiched Hilbert–Schmidt squared is bounded by ∫μ² times the unprojected kinetic-square constant diagonal including external dimension 4. Use r_n≤(.5)^n/(n+1)!, so Σ_n(n+1)²r_n²<1.267. Marked label tail Σ_(n≥5)(n+1)² a_n² r_n²≤2·4·25·(.25)^5/(5!)² (ratio ≤ .25/n²). Thus HS high <.147637 from exact rational calculation with D2≤7.190502954491 and 17 unmarked links. Schatten-3≤HS and triangle give ||D_e||_3<1.068 for every marked link at coincident site. No assumption of pointwise density bound or unproved equality of charge and scalar traces. Mark centered at mean has norm3≤1.068 + .01762 ||G||3, and spatial marks are multiplication of norm≤2.498.

The checker check_r7_odd3_mu_and_equal_charge_mark.py verifies all numerical comparisons as fractions and directed integer square roots. 

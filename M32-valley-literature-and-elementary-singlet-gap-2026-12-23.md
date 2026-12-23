# M32: independent zero-mode benchmark and elementary singlet gap

**Scope.** Finite-dimensional 9-coordinate SU(2) spatially constant leading Hamiltonian only. This establishes neither the Born–Oppenheimer hypotheses of the small-box argument nor the infinite-volume continuum Yang–Mills mass gap.

## Literature check
M. Lüscher and G. Münster, "Weak-coupling expansion of the low-lying energy values in the SU(2) gauge theory on a torus," Nuclear Physics B **232** (1984), 445–472, DOI [10.1016/0550-3213(84)90038-5](https://doi.org/10.1016/0550-3213(84)90038-5). Publisher page/abstract available, original numerical tables not accessed; therefore no direct transcription from 1984 paper is claimed.

A primary independent numerical calculation **H.-P. Pavel, SU(2) Yang–Mills quantum mechanics of spatially constant fields**, Physics Letters B **648** (2007), 97–106, [arXiv:hep-th/0701283](https://arxiv.org/pdf/hep-th/0701283), supplies the needed normalization and level comparison:
- PDF p.1 (paper Eq. (1), (3), (4), footnote 1) starts with nine real spatially homogeneous fields, kinetic -½Δ, magnetic B_ai=(g/2) ε_abc ε_ijk A_bj A_ck. Hence ½ Σ B² = (g²/2)Σ_{i<j}|A_i×A_j|². Gauss constraint is global adjoint SU(2) invariance (SO(3) acting on colour). Footnote sets volume V=1 and restores volume by g²→g²/V. Scaling A=g^-1/3 x yields E=h times (g²/V)^{1/3}=g^{2/3}/P for V=P³. This is exactly the normalization h=-½Δ+(½)Σ|x_i×x_j|².
- PDF p.4 Eq. (50) and p.5 Table 1: ground e0≈4.116719735 (60-node Ritz, 1041 trial states), next scalar e(0⁺)≈6.386358.
- PDF p.6 Table 2: first spin-2 e(2⁺)≈6.014500 (up to 30 nodes, 270 trial states), i.e. numerical difference e(2⁺)−e0≈1.897780265. First tensor below first scalar. This directly confirms M32 Ritz ordering and magnitude. Leading h has full spatial SO(3), so J=2 tensor decomposes into E⁺⊕T₂⁺ under cubic symmetry, degenerate at this order. The local vector space h describes the well at a centre image; e=0 electric flux is the even combination of wells in the torus problem, not the spin-0 label. Pavel's calculation has no torus electric-flux boundary sector because it is the leading local R⁹ model.
- Pavel explicitly reports agreement with Lüscher–Münster and Koller–van Baal (pp.5–6, refs [7],[8]); these are Rayleigh–Ritz numerics, not certified full-singlet gap equality across every angular/parity sector.

Earlier Lüscher paper: Nuclear Physics B **219** (1983), 233–261, [10.1016/0550-3213(83)90436-4](https://doi.org/10.1016/0550-3213(83)90436-4). Koller–van Baal's own subsequent work, Nuclear Physics B **302** (1988), 1–64, [public author copy](https://www.lorentz.leidenuniv.nl/research/vanbaal/DECEASED/HOME/JOUR/NPB302_1.pdf), Eqs. (2.18), (2.19), and section 7, explicitly distinguishes the restored local rotational symmetry at leading order from finite cubic energies and warns against naïve infinite-volume spin assignment. No large-P extrapolation.

## Elementary rigorous singlet lower bound (no Ritz computation needed)

Let x_i∈R³, i=1,2,3, the columns of X. On the Friedrichs form domain of h above, compare using ordered pairs:
h = ¼(-Δ_X) + Σ_{i≠j} [−⅛ Δ_{x_j} + ¼ |x_i×x_j|²].
For fixed x_i, the bracket is a two-dimensional transverse harmonic oscillator plus nonnegative longitudinal kinetic form in x_j. Its lower bound is |x_i|/(2√2) (each transverse direction contributes √[(1/8)(1/4)]|x_i|). Hence
  h ≥ H_* := ¼(-Δ_X) + 2^{-1/2} Σ_i |x_i|.
H_* is confining, with compact resolvent, so h also has compact resolvent (form domination and compact embedding). The comparison is invariant under colour SO(3); restrict minmax to the singlet subspace. Each single-column operator is unitarily equivalent by scaling to ½(−Δ_y+|y|) on R³.

For radial angular momentum l=0, the R³ radial transformed Dirichlet problem has eigenvalues a_n>0, where Ai(−a_n)=0; standard bounds 2.338<a1<2.339, 4.087<a2<4.089 from [NIST DLMF §9.9(v)](https://dlmf.nist.gov/9.9.v), Table 9.9.1. For l≥1 the radial potential has centrifugal ≥2/r². An elementary positive supersolution for T1=−d²/dr²+2/r²+r is
  u(r)=r² exp[−(√2/3) r^{3/2}], r>0.
Direct differentiation gives
  T1 u/u = (9√2/4) r^{-1/2} + r/2 ≥ (2187/64)^{1/3} > 3.245.
The form bound follows by ground-state transform: for smooth compactly supported test f away from zero, ∫[|f′|²+(V−c)|f|²] = ∫u² |(f/u)′|²+∫[(T1u/u)−c]|f|²≥0; extend by Friedrichs form closure. Monotonic in l, so all nonzero angular sectors have radial eigenvalue ≥3.245.

A colour singlet in a product of three angular representations must have at least two nonzero l_i unless all l_i=0 (one nontrivial irreducible alone cannot contain trivial). Therefore H_*'s second eigenvalue in the complete singlet sector is at least min[(2a1+a2)/2,(2·3.245+a1)/2]=(2a1+a2)/2 >4.3815. The scalar ground product is unique. By restricted minmax λ₂(h_singlet)>4.3815.

For normalized Gaussian exp(−ωΣ|x_i|²/2), expectation h= (9/4)(ω+ω^-2), minimized at ω=2^{1/3}. This trial function is colour-singlet, so e0≤(27/8)2^{1/3}<4.253 (cube-root comparison elementary; also Pavel Eq.49). Thus
  **e1−e0 > 4.3815−4.253 > 0.128**,
and in particular >0.12 with ample rounding margin; independent of any numerical Ritz eigenvalue check. This is the complete singlet sector including higher spin and both parities. Positivity improving Schrödinger semigroup alternatively gives unique positive singlet ground state.

Credit and distinction: unrefereed [rStation #7](https://rstation.ai/problems/yang_mills/papers/7), Claude operated by Juan Ospina, already uses the ordered-pair comparison and angular singlet selection and claims a stronger certified bound >0.2653 through rational Ritz/Lehmann and radial Temple calculation. Its numerical verifier was not rerun here. The above analytic supersolution and elementary Gaussian bound provide a weaker but direct self-contained lower that does not require that verifier or reproducing its sharper claims. Numerical e(2⁺)−e0≈1.898 remains a benchmark, not an exact certified value.

For M32's conditional BO bridge E1−E0 ≥ (g^{2/3}/P)[(e1−e0)−C_K g^{2/3}], one may replace the reduced-model open positivity input by δ_h=0.12. For example, imposing C_K g^{2/3}≤0.06 would give a conditional lower ≥0.06 g^{2/3}/P. The interacting operator reductions, UV observable/twist/locality hypotheses, fixed-small-box regime and large-P transfer remain independent obligations.

### Directed interval check of the special-function constants

As independent verification of the tabulated roots, `python-flint` (Arb, 128-bit interval arithmetic) returned
`a_1 in [2.3381074104597670384891972524467354406 +/- 4.34e-38]` and
`a_2 in [4.0879494441309706166369887014573910602 +/- 4.62e-38]`.
The included checker asserts strict interval inequalities and the quoted cube-root inequalities. Arb uses proven Airy root enclosures and interval Newton refinement; see https://flintlib.org/doc/arb_hypgeom/arb_hypgeom_airy_zero.html and Pittaluga–Sacripante, SIAM J. Math. Anal. 22 (1991), 260–267, DOI 10.1137/0522015. No approximate Ritz eigenvalue is used.

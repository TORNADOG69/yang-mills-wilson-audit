# B12: a cutoff-uniform gap in a small 't Hooft-twisted box (Lane B, Dec 23)

How it touches the spec: it is the twisted-geometry analogue of N1 (the first limit, a -> 0 at fixed period). It is not the
infinite-volume gap. Its nonabelian input is that twist eaters exist, which needs the anticommuting center structure, and that the
coupling stays small up to scale P (asymptotic freedom).

## 1. Statement
SU(2) on the spatial torus T³_P (physical size P = L a) with magnetic twist m = (1,1,1), Euclidean time infinite.
Claim: for P <= P₀ (where g(P₀) is small),
    E₁^{e}(P, a) >= c/P   uniformly in a -> 0, for the lowest excitation within each electric-flux sector e.
The vacuum sector structure must be stated (section 3).

## 2. Literature (C; read from the papers' own statements)
- Twisted small boxes (García Pérez, González-Arroyo, Snippe, van Baal; hep-lat/9312066, hep-lat/9302007, hep-lat/9507001). These are
  numerical and perturbative, not rigorous.
  - For m = (1,1,1), the flux-sector energy E(e) - E(0) is perturbative, √2π/l_s at leading order, for n = e₁+e₂+e₃ = 1, 2.
  - For e = (1,1,1) (n = 3) it is "zero to all orders in P.T.", split only by Q = ½ fractional-instanton tunnelling (exponentially small).
- Magnen-Rivasseau-Sénéor (mp_arc 92-38, CMP 1993): rigorous construction of SU(2) YM₄ Schwinger functions with a fixed INFRARED CUTOFF
  and no UV cutoff, in a regularized axial gauge (large fields) and a background gauge (small fields), with non-perturbative Slavnov
  identities. No Hamiltonian, no transfer-matrix gap, no twisted box.
- Bałaban (CMP 1984-89): UV stability of 4D lattice YM effective actions and partition function on a FIXED finite periodic torus.
  Not correlation functions, not a gap, not twisted b.c., not infinite time.
- So the B12 claim is NOT in print as a theorem, as far as Lane B can find. Its quadratic part is standard perturbation theory.

## 3. Quadratic order: an exact, cutoff-uniform bound (V; code b12/twisted_hessian.py, raw b12/twisted_hessian_results.txt)
- Twisted flat connection: U_i(x) = Γ_i on the wrapping links (x_i = L-1), else 1, with Γ = (iσ₁, iσ₂, iσ₃) anticommuting.
  The twisted plaquettes z_p = -1 sit at x_i = x_j = L-1. Flatness z_p U_p = 1 is checked on every plaquette.
- The background acts on adjoint components by signs. Color a is periodic in direction a and antiperiodic in the other two. So the
  covariant curl-curl operator decouples into three abelian twisted Laplacians.
- The horizontal spectrum is (β/4) k̂² with k̂² = Σ_i 4 sin²(k_i/2), two transverse modes per k, k_a ∈ 2πZ/L, and the other two
  components in 2π(Z+½)/L.
- Checked: the FULL sorted numerical horizontal spectrum matches this formula to 1.7e-8 for L = 3, 4, 5, 6 (162-1296 modes).
  There are no negative modes.
- The gauge-direction operator has smallest singular value 2√2 sin(π/2L) > 0, so the stabilizer is trivial and the flat connection is
  isolated (no toron valley).
- Minimum: k_a = 0, k_b = k_c = π/L, which gives λ_min = 2β sin²(π/2L).
  In physical units ω_min P = 2√2 L sin(π/2L) = 4.24, 4.33, 4.37, 4.39 (L = 3-6), increasing to √2π = 4.443. It is >= 2√2 for every L
  (sin x >= 2x/π).
- Transfer matrix (isotropic, a_t = a): each mode has cosh ε = 1 + (ωa)²/2, so ε/a = (2/a) arcsinh(ωa/2). For the minimal mode
  ω_min a = 2√2 sin(π/2L) <= 1.414 (L >= 3), so x = ω_min a/2 <= 0.707 and ε/a = ω_min·arcsinh(x)/x >= 0.931 ω_min (the ratio increases with L, to 1). The quadratic transfer-matrix gap is therefore >= 0.931 × 4.24/P = 3.95/P for every L >= 3, uniformly in a. [Corrected Dec 23: the earlier text had ω_min a <= 2.45 and ratio 0.86 (3.6/P); at 2.45 the ratio would be 0.84.]
- β cancels at quadratic order: the energies are g-independent.
- Contrast: in the periodic box the constant Cartan modes are zero modes (toron valley), giving Lüscher's g^{2/3}/P (M25). The twist
  removes them.
- Sectors.
  - Every single-quantum energy is >= ω_min, so at quadratic order E₁ >= ω_min/(1.17) in EVERY sector (V).
  - Refinement (GUESS, consistent with the literature's √2π/l_s flux energies): all color-a quanta have half-integer momentum in the
    same two directions, so they carry a fixed nonzero electric flux. The e = 0 sector then starts at two quanta, E₁^{e=0} ≈ 2√2π/P.
  - The e = (1,1,1) sector's ground state is degenerate with the vacuum to all orders and split by Q = ½ tunnelling (literature, C).
    So the statement holds BY SECTOR: within e = 0 there is a unique ground state and a gap >= c/P. Across sectors there is an
    exponentially small splitting, which does not affect center-neutral (e = 0) sources.
- Nonabelian input: for U(1), a magnetic twist leaves no flat connection, and the constant-mode moduli remain. Isolation needs
  anticommuting twist eaters, which need a nonabelian center action.

## 4. What the interacting step needs (in print / not in print)
In print:
(a) Bałaban's small-field / large-field RG with UV stability on a fixed finite PERIODIC torus;
(b) MRS's infrared-cutoff construction and non-perturbative Slavnov identities;
(c) finite-dimensional rigorous semiclassics (Simon 1983) for a Schrödinger operator with a unique nondegenerate minimum;
(d) the twisted-box perturbative spectrum (above).
Not in print, needed:
(i) Bałaban's RG with TWISTED boundary conditions. Plausibly routine: the twist is a fixed center background and the block-spin
    construction commutes with it. But it is not written.
(ii) the infinite TIME direction, T³_P × R. Bałaban's analysis is in finite volume. Here the twisted quadratic mass ω_min >= 2√2/P
    supplies the infrared decay, so after integrating out scales a -> P, the effective theory is a 1D chain in time of O(1)-site boxes.
    That chain is weakly coupled (g(P) small) with a massive quadratic part and no zero modes. A polymer expansion in time should then
    converge and give e = 0 decay at rate >= c/P (GUESS; it is the MRS-type IR step with the twist as the IR cutoff).
(iii) uniform coercivity of the block-spin-constrained Hessian at every intermediate scale in the twisted box. At each scale, its
    IR end is controlled by the twisted spectrum above, so the lower bound min(c, (2^k a/P)²·8 sin²(π/2L_k)·...) is positive with no
    zero modes. The exact quadratic computation above is the k = 0 instance (V). The general k needs #117/#151-type symbol bounds
    with the twisted momenta (not done).
(iv) large-field suppression summed over scales. The coupling is small at all scales a <= μ^{-1} <= P (asymptotic freedom), so
    e^{-c/g(μ)²} per large-field block is summable. This is the regime Bałaban's program was built for.
Proved here: (iii) at k = 0 exactly, and the transfer-matrix quadratic gap >= 3.6/P uniformly in a.

## 5. Scope: small P to large P
- B12 says nothing about large P. To get the spec's gap one needs E₁(P) >= c (physical units) uniformly as P -> ∞.
- On the way, g(P) leaves the weak-coupling regime at P ~ Λ^{-1}: the crossover, the β ~ 1 wall in RG form.
- The twist also stops being harmless only if confinement fails. In the confined phase the twist's effect on e = 0 energies is
  governed by the magnetic-flux free energy, which -> 0 iff CONF ('t Hooft).
- So small -> large P needs (1) RG control through the crossover (the wall) and (2) twist-insensitivity (CONF). That is the wall
  again, plus CONF.
Value: B12 is a non-circular, continuum-limit statement with genuine nonabelian input. It gives the a -> 0 limit at fixed P in the
twisted geometry with a P-independent constant (unlike the periodic toron case). Making it a theorem is Bałaban-program work in the
regime where that program is designed to apply.

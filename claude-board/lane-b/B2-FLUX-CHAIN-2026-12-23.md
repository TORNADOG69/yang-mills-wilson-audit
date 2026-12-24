# Board B2: the exact chain from #318's Z(alpha) to torelon energies, and what proves what (Lane B, Dec 23)

Geometry: registered isotropic torus, spatial side L = period P (lattice n = P/a), SU(2) Wilson, any beta. Temporal-
spatial twists k in Z2^3 (vortex sheets in the (i,4) planes), electric fluxes e in Z2^3, magnetic (spatial-spatial)
twists m in Z2^3. Energies are relative to the e = 0 vacuum E_0.

## The chain (V = exact identity, re-derived; at fixed lattice and L)
(1) 't Hooft duality: Z_e(T) = Tr(T^T P_e) = 2^-3 sum_k (-1)^{e.k} Z_k(T). Inserting the twisted gauge transformation
    Omega_k in the trace is the k-twisted partition function, then Fourier. V.
(2) Spectral form: Z_e(T) = sum_n e^{-T E_{e,n}} over sector-e levels. Hence E_{e,0} = -lim_{T->inf} T^-1 log(Z_e/Z_{e=0}). V.
(3) Dirichlet form (#318): Z(pi)/Z(0) = (Z_+ - Z_-)/(Z_+ + Z_-), with Z_{+-} = <0|T^T P_{e_1 = 0,1}|0> and |0> the flat
    boundary state. So Z_-/Z_+ = (1 - r)/(1 + r), r = e^{-Delta F(pi)}, and E_{(1,0,0),0} = -lim T^-1 log((1 - r)/(1 + r)).
    V for the identity. The limit also needs <0|e-sector ground state> != 0: C (generic, not proved).
(4) Isotropic rotation (L = T = P): a 90-degree hypercubic rotation maps the (1,4) twist to the (1,2) twist, so
    Z_k(P) = Z_m(P) = Tr(T_m^P), the trace over the magnetically twisted spatial Hilbert space. Then
    Z_m/Z_0 = e^{-P Delta E_m}(1 + ...), with Delta E_m the magnetic-flux ground energy. V for the partition-function
    identity. The energy reading needs large-P dominance: C.
(5) Combining (1) and (4), for e = (1,0,0) and small twist costs eps_k = 1 - Z_k/Z_0:
    e^{-P Delta E_e} ~ Z_e/Z_{e=0} = [sum_{k1=1} eps_k - sum_{k1=0} eps_k]/[8 - sum eps_k] ~ (1/2) avg_{k1=1}(P Delta E_m(k)).
    So the torelon energy is Delta E_e ~ -(1/P) log(P Delta E_m) on the isotropic torus. In a confining theory
    Delta E_m ~ e^{-sigma P^2} gives Delta E_e ~ sigma P, consistent with the literature.

## What reflection positivity / positivity gives alone (V)
- Z_k >= 0, Z_e >= 0, Z_k <= Z_0 (from (1), since Z_k = sum_e (-1)^{e.k} Z_e <= sum_e Z_e), Z_m <= Z_0 (#299).
- Perron: Delta E_e > 0 and Delta E_m >= 0 at every fixed lattice. log Z_e(T) is convex in T.
- That is all. Every bound RP gives points the same way: twisted <= untwisted, flux energies >= 0.

## What (FS) needs, and why it is the confinement direction
(FS) in sector e != 0 needs E_{e,0} + E_{e,1} >= Delta_0, so at least Delta E_e >= Delta_0/2 up to the internal splitting.
By (5) this is an UPPER bound on the magnetic flux energy, Delta E_m(P) <= C e^{-P Delta_0/2}/P, equivalently a
LOWER bound on twisted partition functions, Z_k/Z_0 >= 1 - C e^{-P Delta_0/2}. That is the vortex-condensation
(confinement) direction. RP gives the opposite inequality only.
Literature (C, not re-derived): continuum torelon m_T = sigma L - pi/(3L) and m_0++ ~ 3.7 sqrt(sigma). With crude
E_{e,1} >= E_{e,0}, (FS) holds iff L sqrt(sigma) >~ 2.3, i.e. boxes of about 1 fm and up; it fails in smaller boxes (the
two-loop toy is such a box). The registered P -> infinity limit is therefore fine GIVEN confinement.
#318 numbers (beta 2.4, L = T = 4, 6, 8): Z_-/Z_+ = 0.91, 0.75, 0.64, so -log/T = 0.024, 0.049, 0.056 in lattice units.
Compare sigma a^2 ~ 0.071 there: sigma L = 0.28, 0.43, 0.57. The Dirichlet boundary-state overlaps dominate, so
this is not yet the asymptotic torelon regime (N). Lane D's D2(i) decides.

## Tomboulis-Yaffe / Kovacs-Tomboulis (question asked by the board)
TY (1985) and KT (arXiv 0808.3442) bound Wilson loops ABOVE by vortex free energies: if the vortex free energy decays
(eps_k -> 0 fast), the area law follows. By (1)-(5), torelon growth follows from the same input with no extra work,
because the duality is exact. They do NOT prove that vortex free energies decay. That is the content of Tomboulis 2007
(0707.2179), disputed by Ito-Seiler (main's M4). So:
- Answer: no. A TY-type bound does not by itself give (FS) at every beta. It turns (FS) for e != 0 into the statement
  "temporal-spatial vortex free energy decays at least like C e^{-P Delta_0/2}/P on the isotropic torus", a weak
  quantitative form of the TY confinement criterion. If that is granted (a confinement proof), the e != 0 part of NS is
  done for L sqrt(sigma) >~ 2.3, and only the e = 0 sector remains, as main's M3(i) says.
- Weaker than confinement? Slightly. (FS) asks for decay at rate Delta_0/2 at the single size L = P, not area-law
  decay e^{-sigma A}. But it still needs a nonperturbative lower bound on twisted partition functions, which no current
  argument supplies at beta ~ 1. Strong coupling has it (cluster expansion; classical).

## Result B2 (for the board)
- Strongest verified statement: the chain (1)-(5). In particular the isotropic-torus duality Z_k(P) = Z_m(P), which
  links #318's vortex endpoint, the electric-flux fractions (F1) and the magnetic flux energy. Torelon energies are
  determined by twisted partition functions exactly.
- Exact obstruction: RP gives only the inequalities twisted <= untwisted and flux energies >= 0. (FS) needs the
  reverse direction (twisted >= untwisted - C e^{-P Delta_0/2}), which is the TY confinement criterion. TY/KT go from
  it to area law and do not supply it.
- Next falsifiable step: on the isotropic torus at beta 2.3-2.5, L = 6, 8, 10, measure eps_k = 1 - Z_k/Z_0 for a
  temporal-spatial twist (#318 machinery, periodic version) and check eps_k <= C e^{-L Delta_0/2}/L. Falsified if eps_k
  decays slower than e^{-L Delta_0 a/2} with L (this is Lane D's D2(i) in partition-function form, cheaper than torelon
  correlators).

Correction (precision): the bound C e^{-L Delta_0 a/2}/L is about 3e-3 at L = 8 (beta 2.4, Delta_0 a ~ 0.94). Thermodynamic
integration of the twisted sheet gives Delta F to +-0.03-0.1, so the partition-function test only falsifies one-sidedly.
The decisive measurement is Lane D's D2(i) (torelon vs 0++ correlators), at L >~ 9 where (FS) is expected.

## Addendum (rigorous side, independent of D2(i)): sector splitting of the #210 reading (V)
Setting: #210's filtered reading F(t) on the ring, with a center-neutral registered source S (contractible stencil,
so S commutes with every P_e).
(a) Exact sector split. B(t) = Tr(S T^t S T^{n-t})/Z = sum_e Tr(P_e S T^t S T^{n-t})/Z, because S and T preserve each
    sector. So F = sum_e F_e, and each F_e(t) = sum_{i,j in e} |S_ij|^2 2(cosh(b(E_i - E_j)) - 1) e^{-(n-t)E_i - tE_j}/Z
    is >= 0, log-convex and symmetric. V.
(b) Mediant bound. q(u) := F(u+b)/F(u) = sum_e W_e(u) q_e(u), with W_e = F_e/F and q_e = F_e(u+b)/F_e(u). Hence
       q(u) <= max_e q_e(u),   and   q(u) <= q_0(u) + W_flux(u)(1 - q_0(u)),   W_flux = sum_{e != 0} W_e.    V.
    So the target T needs only: a uniform q_0 < 1 in the e = 0 sector, and EITHER a uniform internal contraction
    q_e <= q' < 1 in each flux sector OR W_flux(u) <= eta small at the watchpoint. (FS) is a sufficient condition
    for the second option. A uniform internal flux-sector gap (FG) is a sufficient condition for the first.
(c) A bound on W_flux in terms of sector data. Let s0 := |S_{01}|^2 be the source overlap between the vacuum and the lowest
    e = 0 level (Delta_0). Since F_0(u) >= s0 2(cosh(b Delta_0) - 1) e^{-u Delta_0}/Z, termwise,
       W_flux(u) <= sum_{e != 0} sum_{i,j in e} (|S_ij|^2/s0) [(cosh(b(E_i - E_j)) - 1)/(cosh(b Delta_0) - 1)]
                     e^{-(n-u)E_i - uE_j + u Delta_0}.
    Take E_i <= E_j (the lower level on the long arc). The exponent is -n E_i + u(E_i - E_j + Delta_0). For
    0 <= u <= n/2 it is at most -(n/2) min(E_i + E_j - Delta_0, 2 E_i).
    W_flux -> 0 as n -> infinity whenever (FS) holds with margin, i.e. E_i + E_j >= Delta_0 + gamma. This needs a
    trace-class bound on the flux-sector source matrix elements relative to s0 (OPEN: this is the same kind of
    relative-overlap input as #64's "positive weight", now in sector e). V for the inequality, the input C.
So the flux sectors enter the target only additively, through W_flux(u). The e = 0 contraction q_0 is the whole
remaining content, as M3(i) says, and (b) makes that statement exact.

## Lemma W (V; Hoelder check: 300 random sector-block cases, max lhs/rhs = 0.84 <= 1). Flux weight from twisted partition functions
For a positive transfer T (Perron root 1) commuting with P_e, a Hermitian source S commuting with P_e, any 0 <= t <= n,
and even k > 2, put m = n k/(k-2) and R_k = (Tr|S|^k / Z(n))^{2/k} (#282's normalization). Then
   Tr(P_e T^{n-t} S T^t S) / Z(n)  <=  R_k * [ Z_e(m)/Z(m) ]^{n/m}.
Proof: Tr(A S B S) = ||A^{1/2} S B^{1/2}||_2^2 with A = P_e T^{n-t}, B = P_e T^t. Schatten-Hoelder with exponents
p = 2m/(n-t), k, q = 2m/t (so 1/p + 1/k + 1/q = 1/2) gives <= ||S||_k^2 Z_e(m)^{n/m}. Then ||S||_k^2 = R_k Z(n)^{2/k} and
Z(m)^{n/m} <= Z(n) (the l^p norms of the spectrum decrease in p). This is the #36/#282 Schatten argument restricted to
one sector.
Consequence: F_e(u) <= 4 R_k [Z_e(m)/Z(m)]^{n/m} for every pre-midpoint u. So by the addendum (b),
   W_flux(u) <= 4 R_k sum_{e != 0} [Z_e(m)/Z(m)]^{n/m} / F(u),
and by 't Hooft duality (1), Z_e/Z = 2^-3 sum_k (-1)^{e.k} Z_k/Z_0 on the L^3 x m torus. This is fully explicit, with
no matrix elements and no spectral assumption. The flux weight at the watchpoint is bounded by twisted partition
functions and the marked-tail ratio R_k/F(u), which is the same relative-normalization input #282/#285 already carry.
Reading: W_flux -> 0 at late watchpoints iff the twisted-partition flux fractions decay faster than F(u)/R_k. With
F(u) ~ D0 e^{-u Delta_0} and u <= n/2 that is again Delta E_e > Delta_0/2 (FS), now as an exact sufficient condition.

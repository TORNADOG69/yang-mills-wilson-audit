# B16: large-field bounds with the twist. What carries over, and the one place the twist is global (Lane B, Dec 23)
Labels: V = proved here; B-pub = Bałaban as published (CMP 119/122), not re-proved; C = literature. Input to CT's (I1).

## B16-a: per-block cost and entropy are twist-blind (V)
- A plaquette is large-field at scale k when |z_p U_p - 1| > ε_k. The Wilson weight is a function of z_p U_p, and z_p U_p is again in SU(2).
  So every per-plaquette and per-block estimate that holds untwisted holds verbatim with U_p replaced by z_p U_p:
  - the Wilson action lower bound β(1 - ½ tr z_pU_p) >= β ε_k²/8 on a large plaquette;
  - #93's plaquette-swap lemma;
  - #96/#124's per-block cost e^{-c/g_k²}.
- Haar entropy and the lattice-animal count are geometric, so they are unchanged.
- In the seam gauge (#116 Lemma B), z_p is moved onto a single plaquette sheet. Any large-field set not meeting that sheet has a twist-independent
  activity. A set meeting it differs only by a sign in its local integrand, which is bounded in modulus by the same bound.

## B16-b: winding large-field sets (V)
- At scale k the spatial box has L_k blocks per side. A large-field set that winds a spatial cycle has at least L_k blocks, so its activity is
  <= e^{-c L_k/g_k²}. Its twist dependence (a sign under Ω changes) does not affect bounds.
- At the final scale L_K = K is fixed. Winding sets are then just slab polymers in the 1D-in-time KP count. B15's flip defects are of this type,
  with activity <= K³e^{-c/g_K²}.

## B16-c: the one global point, wrapping SMALL-field regions at intermediate scales (identified; this is main's background-field step)
- Bałaban's large-field renormalization (CMP 119/122) chooses, on each small-field region Λ, a background minimizer in the flat class fixed by
  the region's boundary data. In infinite volume Λ's complement has no topology. In the twisted torus, a small-field region can WRAP spatial
  cycles. Its flat background then has nontrivial holonomies, which must be twisted-flat on the wrapping cycles.
- Claim (V, from B15-a applied to Λ's wrapping 2-tori). If Λ contains a whole (i,j) 2-torus slice with all plaquettes ε_k-small, then the
  holonomy commutator satisfies |[h_i,h_j] + 1| <= L_k²ε_k. This is useful only if L_k²ε_k <= 0.37.
  - At scale k, ε_k is a fixed small number (Bałaban's small-field cutoff on the scaled field, ~ g_k^{1-η}). L_k = P/(a L_b^k) is LARGE for
    small k. So for k << K the holonomy constraint is EMPTY. A wrapping small-field region does not see the twist at all, locally or through B15-a.
  - The twist becomes visible only once L_k² ε_k = O(1), i.e. in the last O(log(1/ε)) steps. This is the "background-field step near A₀^±" on
    main's PLAN list. Before those steps the background is locally flat with free holonomy, and the RG is the untwisted one (twist confined to
    winding polymers, B16-b).
- Consequence for the program: the twist-sensitive part of (I1) is a FIXED, finite number of RG steps near scale P (independent of a), on a
  box with O(1) blocks per side. There, the field is close to A₀^± in the sense of B15-a, and the background propagator is LEMMA P's near-flat
  case (B14 P6) around the twist eater. So the a -> 0 limit never meets the twist; only fixed-size finite-dimensional steps do.
- So B16-c reduces main's background-field step to: for the last N₀ = O(log 1/ε_K) steps, with field within B15-a's δ of A₀^±, (1) the
  minimizer exists and is unique in each class (convexity margin from B12's Hessian floor ≥ 4 sin²(π/2L_k)·β, with L_k <= L_b^{N₀}), and
  (2) B14 P6 applies with ε <= 1/(4√d). Both are fixed-size statements. They need explicit constants, but no new uniformity in a.

## Status
- (a) and (b) V. (c) is a reduction, V as logic. The residual is a finite-dimensional convexity + propagator check, and B14 P6 gives the propagator.
- Not touched: the β ≈ 1 wall, large P. This piece is about the continuum limit at fixed small P, with nonabelian input in (c) (anticommuting holonomies).

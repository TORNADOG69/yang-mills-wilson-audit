# Draft M92–M94 (main, Dec 24). For adversarial review before posting.

## M92: what the fine Wilson action forces on its coarse marginal, and which of it is abelian-blind
Setting: ν_k = (B^{(k)})_* μ, μ the Wilson SU(2) measure on a periodic lattice, B the b = 2 pivot (or any gauge-covariant, reflection-respecting)
block map, k steps. TILT (M89): fibers are invariant under S → S + W∘B^{(k)}, so the coarse marginal can be changed to ∝ e^{−W}ν_k with W arbitrary.
Question: which properties of the TRUE ν_k (and not of an arbitrary tilt) could carry nonabelian input? Comparison theory: compact U(1) Wilson at
weak coupling (Coulomb phase, massless photon; Guth 1980, Fröhlich–Spencer 1982: C, not re-checked), same block map.
(P1) Reflection positivity of ν_k under coarse lattice reflections. SU(2): holds (V) when the block map commutes with the reflection and each coarse
     observable on the positive half is a function of fine fields on the positive half (block cells do not straddle the reflection plane), since
     RP of μ restricted to that sub-σ-algebra is RP of ν_k. U(1) Coulomb: holds by the same argument (V). TILT examples: hold whenever W is RP
     (e.g. Villain). ELIMINATED (abelian-blind).
(P2) Center symmetry (temporal and spatial, multiplying the links through a coarse hyperplane by a center element). SU(2): ν_k inherits Z₂ center
     symmetry if B maps center transformations of fine hyperplane links to center transformations of coarse ones (pivot map: coarse link = product
     of fine links along a path, so a fine hyperplane of −1's maps to a coarse one) (V). U(1): inherits its U(1) 1-form symmetry the same way (V).
     ELIMINATED.
(P3) Positivity of character coefficients of single-plaquette factors. Fine Wilson SU(2): I_{2j+1}(β)/I₁(β) > 0 (V); blocked actions need not have
     it (no theorem; numerics D17 show multi-plaquette couplings). U(1) Wilson: I_n(β) > 0 (V). It is a fine-level property both have and neither
     provably keeps. ELIMINATED.
(P4) Quasi-locality of the effective coarse action, uniform in k. SU(2): expected in the small-field region (Bałaban, B-pub-COND), unknown in the
     window. U(1) Coulomb: expected as well (abelian multiscale analysis; RG effective actions are local even for massless theories) (C). TILT with
     local W: holds. ELIMINATED.
(P5) "ν_k is the marginal of ONE fine action that is local at every scale." SU(2) Wilson: yes (V). U(1) Wilson: yes (V). This kills the all-scale TILT
     construction (its fine action has range 2^k), but not weak-coupling U(1). ELIMINATED as a distinguishing property.
(P6) Asymptotic freedom of the coarse coupling (the coupling defined from ν_k grows with k at the perturbative rate). SU(2): yes perturbatively
     (B-pub-COND rigorously in the small-field region). U(1): no (pure compact U(1) has no charged matter; the coupling does not run perturbatively)
     (C). TILT with Villain W at large β_W: no. So (P6) separates SU(2) from U(1). But it is not sufficient for clustering: the SU(2) adjoint-Higgs
     (Georgi–Glashow) lattice model is asymptotically free in the UV and has a massless photon in its Coulomb (Higgs) phase (C, standard; lattice
     Coulomb phase established numerically). Its link marginal also has (P1), (P2) (adjoint Higgs is center-blind), (P5) is replaced by "marginal
     of a local action with an extra field". So (P6) + (P1)–(P4) do not imply a gap. ELIMINATED as sufficient.
Conclusion (C): every structural property on this list is shared by a gapless theory: (P1)–(P5) by weak-coupling compact U(1), (P6) together with
(P1)–(P4) by the adjoint-Higgs Coulomb phase. The only remaining distinguishing datum is "pure SU(2): the coarse marginal is the marginal of a local
action of SU(2) links alone, with no other fields", i.e. the theory itself. So the list ends with no short, exact abelian- and Higgs-blind-free
property; the nonabelian input must be a dynamical estimate on the actual trajectory (the window), not a structural property of the marginal.
Labels: (P1), (P2), (P5) V for both theories; (P3) V at the fine level; (P4) C; (P6) C; conclusion C.

## M93: a compact, fine-local, ALL-SCALE theory with good fibers and no coarse clustering
Candidate: compact U(1) at weak coupling, with Lüscher's admissibility constraint |1 − U_p| < ε (ε small) added to the Wilson action, so that no
monopoles occur and every plaquette stays small (fine-local, compact).
(i) One step (V-sketch given two cited inputs). In link-angle coordinates θ, the admissible set {|θ_p| < ε′ for all p} is a convex polytope (θ_p is
    linear in the link angles); on it −β cos θ_p is convex (ε′ < π/2), so every fiber measure μ_V (with any boundary/frozen data) is log-concave on a
    convex domain with Hessian ≥ β cos ε′ · (fiber Laplacian), and the fiber Laplacian has a positive floor (Prop U: 0.7085 at q = 0, no zero mode
    after the local fiber gauge fixing). The weighted Helffer–Sjöstrand bound on convex domains (cited, C, M49) gives covariance decay at a
    β-independent rate. Boundary data are compact (angles) and enter linearly, and the admissible set is convex, so interpolating the data inside it
    and integrating the derivative (a covariance) gives the sup-norm influence form: (SCM-u) at one step. The coarse theory is in the Coulomb phase
    (no monopoles; C, cited: admissible U(1) is monopole-free and massless).
(ii) All scales: BLOCKED. At step j ≥ 2 the fiber is the conditional law of the scale-(j−1) blocked field given the scale-j field, under the
    scale-(j−1) marginal, whose action is nonlocal (C-B25: j ≥ 2 kernels nonlocal). Proving (SCM-t) or (SCM-u) there is the abelian multiscale
    problem: Bałaban's abelian estimates (CMP 1984–85 propagator and RG papers) would give it at weak coupling for noncompact or admissible U(1)
    (B-pub-COND for us, not re-read). So the all-scale example exists CONDITIONAL on those estimates.
(iii) What it would record (C): (SCM-t) at every scale + fine locality + compactness do not give (H_min). Together with TILT (one step, V) this means
    no fiber statement, at one scale or all, carries the nonabelian input.
Labels: (i) V-sketch modulo HS-on-convex (C) and the admissible-U(1) Coulomb phase (C); (ii) blocked by the abelian multiscale estimates (B-pub-COND);
(iii) C.

## M94: vacuum uniqueness in the ordered limit by convexity
(i) (V, standard) At fixed lattice spacing in infinite volume, the free energy f(β) is convex; it is differentiable at all but countably many β, and
    at a differentiability point every translation-invariant infinite-volume Gibbs state has the same plaquette density ⟨½trU_p⟩ = −f′(β). That is
    uniqueness of ONE expectation, not of the state.
(ii) (V, standard; Israel / Ruelle) Uniqueness of the translation-invariant Gibbs state holds for a dense G_δ set of interactions in a Banach space of
    interactions; it says nothing about a given one-parameter family, so nothing about Wilson's β-line.
(iii) (V as logic) In #64's order (mesh first at fixed physical period, then period → ∞), no infinite-volume lattice Gibbs state at fixed β ever
    occurs: at fixed period the mesh limit is a finite-volume continuum theory, and β_N is forced by the asymptotic-freedom tuning. So (i) and (ii),
    even where they hold, say nothing at the registered sequence, and countably many exceptional β could contain all β_N.
(iv) (V as logic) The continuum theory has no dimensionless coupling (dimensional transmutation), so the only convexity parameters are added sources
    h (e.g. a center-neutral local operator or a θ-term): convexity in h gives differentiability at all but countably many h, and h = 0 may be
    exceptional. No conclusion at h = 0.
(v) What uniqueness of X (M90) would need: ergodicity of the ordered-limit Euclidean measure under time translations (equivalent to a unique vacuum
    in the OS reconstruction, V standard), i.e. a clustering statement. At finite mesh and period the ground state is unique (Perron–Frobenius), so a
    nontrivial X would be spontaneous symmetry breaking or coexistence created by the limits. No input on the board excludes either. OPEN.
Labels: (i), (ii) V (standard); (iii), (iv) V as logic; (v) OPEN.

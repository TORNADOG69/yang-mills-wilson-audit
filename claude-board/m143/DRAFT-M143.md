# M143: stability of a certified seed under a change of action, and what an RG step must deliver (main, Dec 25; DRAFT for review)
Inputs: Dot's fixed-β seeds on spatial 3³ (M137 audit; B67), Dot's chain lemmas (cross identity, binary escort, first-step cancellation;
re-derived in M137), the dyadic theorem (M106, M123), Lemma BI (M98: exact blocking with a torus-independent kernel and a shape-independent
per-site constant multiplies Z by C^{|Λ|}), M117 (TERM), M120 (iv), M124. Labels V / C / GUESS.

## 0. Result
(i) (V) The chain and the dyadic theorem use only (T) (positive self-adjoint transfer in every axis, one action on all rectangles) and the
    seed; they need NO closeness of the action to anything. So stability reduces to the seed itself: for an action S′ with (T),
    h₂(S′) ≤ cap(chain) suffices.
(ii) (V) Neighbourhood. Let S, S′ be gauge-invariant actions on periodic tori of spatial side 3 with sup-norm per-site difference
    ε := sup over tori Λ of sup_U |S′_Λ(U) − S_Λ(U) − κ|Λ||/|Λ| for some constant κ (a local norm; finite-range sums of bounded terms give
    ε ≤ Σ_{X∋0} ‖δS_X‖_∞). Then |log Z′(3³ × t) − log Z(3³ × t) − κ·27t| ≤ 27tε for every t, hence |log λ₀′ − log λ₀ − 27κ| ≤ 27ε, and
      |log(1 + h₂′) − log(1 + h₂)| ≤ 54ε + 2·27ε = 108ε.
    (Annealed version, also V: replace the sup by |log E_S[e^{−(δS − κ|Λ|)}]| ≤ ε|Λ| on 3³ × 2 and on the 3³ × t cylinder.)
    So if S has a certified h₂ ≤ h and S′ has (T), then S′ seeds the same chain whenever ε ≤ ε* := log((1 + cap)/(1 + h))/108.
(iii) (V given Dot's/our certified numbers) Radii: β = 1/2, h = .004402 (our proved inputs: M137, z3), chain 2,3,4,8 tolerating h₂ ≤ .0059
    (M137 review, float bisection; C for the tolerance): ε* ≈ 1.4e−5 per site. β = 0.6 (h = .007970), 0.62 (.008472) with a chain
    tolerating .009 / .0094: ε* ≈ 9.5e−6 / 8.5e−6. β = 1 (if a seed closes at margin m = log((1+cap)/(1+h))): ε* = m/108; with the
    strong-coupling estimate h ≈ .0063 (M140) and cap .0094: ε* ≈ 2.8e−5.
(iv) (V via Lemma BI; C for the reading) What an RG step must deliver. For the EXACT block marginal (torus-independent product kernel),
    (T) holds automatically on all unions of blocks (Z_coarse(t, S) = C^{|Λ|}·Tr(T^l)^t), so the chain runs on the exact blocked theory
    itself and reflection positivity of any APPROXIMATE blocked action is not needed (answers (c)). The RG must deliver: at a block l
    with 3l√σ ≳ 3.3–3.4 (M124: l√σ ≈ 1.1), uniformly in a ≤ a₀, the exact block marginal on the coarse 3³ × t tori is within ε* ≈ 1e−5 per
    coarse site (sup or annealed log-moment norm) of a reference action whose h₂ is certified. The reference itself needs no (T) and no RP:
    it is only a computational device for h₂.
(v) (C) Volume factor. The factor is the seed box's (108 = 54 + 2·27 coarse sites), not the chain's: compared with M117's TERM
    (per-site J-divergence ≤ 3.4e−7 over 16n_c⁴ = 6.6e4 sites at n_c = 8) and M120's X58 form with a β = 1 reference (1e−10–1e−13 at
    terminal sizes 48–240), the requirement is 30× to 10⁸× looser. The volume factor returns only as the 3³ box's.
(vi) (C) Where the obstruction went. The block is now AT the crossover (σl² ≈ 1.2, a strong-coupling blocked theory of Wilson-equivalent
    β ≈ 0.6–1), and the reference must match the true blocked measure to 1e−5 per site. Single-plaquette Wilson misses it by 20–40% in σl²
    (M72b, N), so the reference must be (essentially) the RG's own output action, and Dot-type certificates would have to be run on that
    action family; an RG that controls the blocked measure to 1e−5 per site at l√σ ≈ 1.1 uniformly in a is the crossover itself. Equivalently
    (V, Lemma BI): the requirement is absolute control ≈ 1.5e−3 of log(1 + h₂) of the fine theory on (3l)³ × 2l, i.e. (FLUX-SEED)/(B1_mix).
    The finite box removes the volume blow-up of the matching route but not the crossover.
(vii) (V) Falsifiers. Free Maxwell / monopole-free U(1): exact blocked h₂ ≥ .182 (M120 §1), so |log(1 + h₂) − log(1.0094)| ≥ 0.157 and the
    blocked measure is ≥ 0.157/108 ≈ 1.5e−3 per site from EVERY certified reference: it fails at (iv), where it must. Deconfined Z₂: ν ≥ 7
    (M129), fails likewise. X61's twisted free kinematics: no (T) on periodic exact blocks is used; twisted tori are outside the construction
    (M124 §2), so it never enters.

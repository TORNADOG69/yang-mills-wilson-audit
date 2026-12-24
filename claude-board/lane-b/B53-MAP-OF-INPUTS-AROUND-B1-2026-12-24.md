# B53: what is equivalent to (B1), what is weaker and still enough for Theorem B′, what is stronger, tested against the four traps (Lane B, Dec 24)

Coordinator's 21:49 queue, item 2. A synthesis of M97, M103, M107, M111–M115, D34, X50, B41 and B52, with no new lemma. Labels are
inherited from those sources; new reasoning is C.

Traps:
- (T1) free Maxwell: gapless, z → 1.943 (B41).
- (T2) Banks–Zaks: nonabelian, asymptotically free, a conformal IR fixed point (C).
- (T3) M114's free massless Wilson fermion: reflection positive in every direction, gapless, tiny z at aspect 1/2 (V).
- (T4) X50's level pair: a mesh-uniform gap, but level multiplicities that blow up, so ν is not controlled (V).

## Equivalent to (B1)
- (E1) (IRz′), given (UVz): z(L) < 0.022 on the continuum fixed box (M103, a relabelling).
- (E2) Up to a factor 2 in the threshold: ν_a(L) := Tr e^{−L·H_{2L}} − 1 ≤ ≈ 0.011 uniformly in a. That is a small vacuum-subtracted
  thermal trace at T = 1/L on the side-2L torus (M111: log(1 + ν) ≤ z ≤ 2log(1 + ν)).
- (E3) Purity of that thermal state ≥ e^{−0.022} ≈ 0.978 (M103).

## Weaker than (B1) and still enough for Theorem B′
| candidate | why it suffices | T1 | T2 | T3 | T4 | status |
|---|---|---|---|---|---|---|
| (B1_ev): seed for every late extracted P and a ≤ a₁(P) (B52) | B′ takes limsup_a at fixed P | fails (1.94) | fails (C) | fails (k = 2 does not fire, M114) | fails (ν uncontrolled) | weaker, well posed (B52 (a)) |
| (B1₄): z^(4) ≤ 0.1835, aspect 4 (M113) | doubling closes; gap 0.0743/n₀ | fails at every n (M113) | fails (C: an IR CFT's z^(4) is scale-free and O(1) unless its spectrum is sparse) | fails (g = 0 models 6–18× over, M113) | fails | weaker, V (M113, interval certificate) |
| (B1₄,ev): both relaxations at once | the same two arguments compose (C) | fails | fails | fails | fails | weakest seed form on the board |
| cofinal / same-row B1 (Dot; D34) | the same-row tolerance 192n⁴\|β − β′\| transfers the seed between nearby couplings | fails | fails | fails | fails | V given inputs (D34); equivalent to (B1_ev) up to that tolerance |
| (NU): Tr e^{−tH} − 1 ≤ Ce^{−mt} for t ≥ P/2 on side-P tori, a ≤ a₁(P) | this is exactly what §4(d) uses | fails | fails | fails | fails | the weakest input the proof uses, but it is a finite-volume gap plus a density-of-states bound, i.e. the gap restated |

## Not enough (each one is killed by a trap)
- A mesh-uniform spectral gap alone: (T4), X50's S1.
- UV stability (UVz⁻), sup_a z_a < ∞: (T1) passes it (M111).
- Per-scale shape bounds: they hold for (T1) at every scale (B41).
- Monotonicity in β or in the shape: refuted (M112).
- Small-aspect seeds at k = 1/2: (T3) caps the threshold at 3.06e−4 (M114).
- Twisted seeds: Step 1 fails (M113).

## Strictly stronger
- (UVz) + (IRz′) jointly, because the limit must exist.
- (B1) uniformly over all (N, p) (B52: whether this is even well posed is undecided).
- The infinite-volume OS mass gap with a density-of-states bound.
- Sup-norm effective-action transfers (M111: they need ε_B ≤ 10^{−7.4} … 10^{−41}).

## Verdict (C)
- The weakest input that fails all four traps and is not the gap restated is (B1₄,ev): an aspect-4 thermal purity seed z^(4) ≤ 0.1835,
  at one physical size, for every late extracted period and all sufficiently fine meshes.
- Nothing weaker survives. The reasons:
  - (i) every purely UV condition passes (T1);
  - (ii) every purely spectral condition without entropy control passes (T4);
  - (iii) small-aspect or twisted reshaping is either capped by (T3) or invalid;
  - (iv) (NU), the only weaker sufficient form, is the finite-volume gap plus density of states.
- Physically, (B1₄,ev) still sits at L√σ ≈ 1.9–2.1 (M113, B42), inside the crossover. Not huge.

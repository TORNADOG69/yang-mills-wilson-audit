# B66: independent replay of Dot's odd-3³ conditional chain, including the .00875 extension (Lane B, 04:45 UTC Dec 25)

Source (read-only): research/dot-ir-r7-20261223 @ 2720205, 2026-12-25-r7-odd-three-cube-conditional-seed-and-staple-moment.md, with
the lemmas it uses (2026-12-24 mixed-aspect bootstrap, binary-escort extremizer, first-cross cancellation; 2026-12-25 binary aspect
conversion and linear homogeneity). Lane B code (own, not Dot's checkers): b66/chain.py (mpmath interval arithmetic), b66/colors.py
(exact backtracking), b66/sat5.py (CaDiCaL SAT), b66/staple.py, b66/mc_plaq.py. **Verdict: V on every replayed number; one new fact
(chromatic number exactly 6). Not huge: it is a conditional finite criterion, and the h2 input is still open.**

## 1. The chain (V)
Recursion as stated in Dot's notes: first step u₁ = (k/n)log(1+h_n) (cancellation of z and a₀, same h_m), then for each axis
pick t with (m/n)log(1+tⁿ) − log(1+tᵐ) ≥ u_i under the guard u_i < (m/n − 1)log 2, a_i = (k/m)log(1+tᵐ) − log(1+tᵏ) (binary escort
envelope), u_{i+1} = (k/m)u_i + a_i, z(m,k) ≤ a₃. Every guard passes with interval arithmetic.
| chain | h2 | terminal | Lane B | Dot |
|---|---|---|---|---|
| 2,3,4,6,9,13,19,28,41,63,83,166 | .0087 | z(83,166) | .0126738998 | .012673900404 |
| 2,3,4,6,9,13,19,27,39,57,83,121,182,240,480 | .00875 | z(240,480) | .0182148883 | .018214894767 |
| 2,3,4,6,9,13,20,26,52 | .0085 | z(26,52) | .0195367410 | .019536741251 |
Mine sit just below Dot's at every step (Dot rounds t to a 1e−12 grid and a_i up to 1e−18), and all three are below .0232 (certified by
M123). Intermediate values for the .00875 chain: .005345, .012566, .012630, .009852, .010579, .008628, .009448, .009822, .008927,
.007940, .007820, .002229, .018215. The cancellation step needs the spatial 3³ seed to be the same in every direction, which holds
because the coupling is isotropic and the first shape is 2 × 3 × 3 × 3.

## 2. Colourings of the 81 links of 3³ (V, and one new fact)
- Each link lies in 4 plaquettes and the conflict graph is 12-regular. Dot's 4-colour impossibility (81 not divisible by 4) is correct.
- A 6-colouring exists (my own witness, class sizes 14, 14, 13, 15, 13, 12, every plaquette checked).
- **New: no 5-colouring exists**, by exhaustive DSATUR backtracking (28,112 nodes) and separately by a SAT solver (UNSAT with one
  plaquette's colours fixed). So the chromatic number is exactly 6, and Dot's six-colour classes are optimal; colour-class
  arguments on 3³ must use at least six classes, unlike four on even tori.

## 3. The staple moment (V)
- Each of the 6 staple pairs of a link closes a 6-link loop containing 7–8 mutually co-plaquette-free link pairs, so the ρ² bound per
  pair applies; ρ = r₁(4) = .6580473; E κ² ≤ 4 + 12ρ² = 9.19631.
- r₂ = I₃/I₁ ≤ κ²/24 termwise (max ratio .99999994 on (0,4]); sup_{[1,4]} r₂³/κ² = r₂(4)³/16 = .0024991 < .00252.
- E r₂³ ≤ .02317474, E χ² ≤ 1.0695242 for the 27 straight windings, diagonal sum 27 r₁⁶(1.0695)² = .0059318 < .005931753.
- L ≥ 1 + 324 r₁⁶ = 1.0622178 given the cited plaquette-mean lower bound ⟨Tr U_P⟩ ≥ 2r₁; E target .00875 L² = .0098727.
  Sanity (N only): heat-bath MC on 3³ at β = 1 gives ⟨Tr U_P⟩ = .4854 ± .0018 against 2r₁ = .4804, so the cited bound is true and nearly tight.

## 4. Fit to Theorem B/B′
Already settled by main's M120: a verified certificate gives an ordinary dyadic seed at one mesh, at n₀ = 240 for the .00875 chain
(or 83 for .0087). It does not give (B1_ev) or a uniform (B1). Nothing here changes that.

## 5. Open (unchanged)
The actual h2 ≤ .00875 on 3³ (full covariance E ≤ .0098727) is not proved. Dot's present through-D7 diagnostic is ~.0109, above target.

# B18: block floor of the 1-form operator with LINK averages at the twisted vacua (main's (u4) / M34 scope note) (Lane B, Dec 23)
Labels: V = proved here; B-pub = Bałaban as published; N = numerics (b18/oneform_floor.py, raw b18/oneform_results.txt).

## Statement
- Let F be the background-Feynman-gauge 1-form operator ‖D_U A‖² + ‖D_U* A‖² at a twisted flat vacuum A₀^±.
- Let Q be Bałaban-type coarse LINK averages: (QA)(b) = M^{-d} Σ_{x∈B} Σ_{s<M} A_μ(x + s e_μ), transported, for b = (B, B + M e_μ).
- Blocks are aligned with the wrap (M | L).
- Then floor(F | ker Q) >= floor of the UNTWISTED operator with link averages on a covering torus. The latter is L-uniform and >= c_d/M² (B-pub; N below).

## Proof (V): the twist is a Z₂ connection per color, and Z₂ twists are removed by a double cover
- At the twist eater, Ad(Γ_i) is diagonal ±1 in the color basis (B12). So F and Q (with transports) split into three colors.
  Color a is a real 1-form with sign s = -1 on the wrap edges of the two directions ≠ a.
- Lift to the double cover of the torus in those two directions (deck group Z₂ × Z₂). A twisted field becomes a field that is ODD under each twisted
  deck translation. Under the lift:
  - the form and the norm both multiply by 4;
  - aligned blocks lift to aligned blocks, and the transported link averages lift to plain link averages;
  - so ker Q lifts into the kernel of the cover's Q.
- Hence the twisted constrained Rayleigh quotient is a restriction of the untwisted constrained Rayleigh quotient on the cover. So floor_twisted(L) >= floor_untwisted(cover).
  ∎ The same argument covers ANY flat connection with Z₂ holonomies after a color rotation, i.e. both A₀^±.

## Numbers (N, d = 3; floor × M²)
| M | untwisted, L = 4M | twisted color (1 periodic, 2 antiperiodic), L = 4M |
|---|---|---|
| 2 | 8.000 | 9.218 |
| 3 | 9.000 | 10.227 |
| 4 | 9.373 | 10.602 |
- The floor is M-uniform (it increases toward a limit), and the twist RAISES it, consistent with the covering inequality.
- A naive 2^d-block Neumann-region cover FAILS. Region floors are 0, because interior-only divergence terms leave boundary-harmonic gauge modes.
  So the untwisted floor needs Bałaban's global argument (CMP 95/96, B-pub) or the numerics; it is not a local cover.

## What this closes
- (u4) at the twisted vacua is reduced to the untwisted link-averaged floor (B-pub, numerically confirmed). The twist costs nothing.
- Not covered: the untwisted box at non-Z₂ commuting holonomies e^{ic} (BO's chart). There the covering trick fails. Main's scalar numerics show c only raises the floor;
  the 1-form version is OPEN (a Kato-type inequality for constrained 1-forms would do).

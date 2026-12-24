# Computer-assisted block Dobrushin–Shlosman toward β ≈ 1: stages 1–2 (feasibility), SU(2) Wilson

21 Dec 2026 ~3:20 AM IST, Lane B. How it touches β ≈ 1: it asks whether a finite-block certificate can give a
fixed-spacing lattice gap at β ≈ 1, past the single-link ceiling (2/9 ungauged, 1/3 forest gauge; AUDIT file).

## Stage 1: the exact block condition (standard; Weitz 2005 / Dyer–Sinclair–Vigoda–Weitz path coupling)
Spins: links, chordal metric d on SU(2) ⊂ R⁴. Block B: links with both ends in a site cube of side S; ∂B: outside
links sharing a plaquette with B. For j ∈ ∂B and boundary conditions σ, σ' that differ only at j,

    c_(B,j) = sup_(σ,σ') W_(d_B)(μ_B^σ, μ_B^σ') / d(σ_j, σ'_j),     d_B(x,y) = Σ_(i∈B) d(x_i, y_i).

Random translate-of-B heat-bath updates contract in the summed metric iff, for every link j,
Σ_(B: j∈∂B) c_(B,j) < #{B : j ∈ B}. For translation-invariant cube blocks this is, orientation-averaged,

    α_B := (1/|B|) Σ_(j∈∂B) c_(B,j) < 1.

Then: unique infinite-volume Wilson state, exponential clustering of local Lipschitz observables (rate −log α_B per
block step), and via reflection positivity a fixed-spacing transfer gap. The sup over σ is over ALL boundary
configurations (a continuum of dimension 4|∂B|). Single-link case: c = β/4 per shared plaquette (checked), α = 4.5β (4D).

Scaling heuristic: if χ*(β) = sup_σ of the total block response to one boundary link stays bounded as S grows,
α_B ≈ χ*·|∂B|/|B| ≈ 2d χ*/S, so S ≳ 2d·χ*(β) suffices. At β ≈ 1 single-link sums are 4.5 (4D), so χ* is
plausibly ≫ 1, and S ≳ 8χ* puts the 4D block at thousands of links.

## Stage 2: prototype (block_dob.py, block_lower.py; 3D, S = 2, |B| = 12, |∂B| = 48, thermal boundaries)
Upper bounds (explicit coupling of heat-bath chains inside B, stationary mean summed chordal distance):

| β | synchronous rotation coupling | hybrid (common-proposal rejection for κ<3, rotation above) |
|---|---|---|
| 0.2 | α ≈ 1640 (chains decouple) | α ≈ 3.3 (mean c 0.84, max 2.6) |
| 0.5 | α ≈ 1480 | α ≈ 17 |
| 1.0 | α ≈ 950 | α ≈ 570 (decoupled) |

Even at β = 0.2, where the analytic single-link bound gives α = 0.6 < 1 in 3D, the best explicit coupling is about
5× too weak, and at β = 1 it decorrelates completely. This is structural: a coupling built from single-link
updates contracts only when that coupling satisfies its own Dobrushin-type sum, which fails for β ≳ 0.3.

Lower bounds (gauge-invariant tests F = Σ_p a_p t_p): α_B ≥ 0.14 (β=0.5), 0.23 (β=1.0), 0.49 (β=2.0), n = 800.
Below 1, so they do not exclude the condition (and carry a positive noise bias).

## Verdict (stage 2, honest)
- No affordable certificate: computer-assisted proofs need an explicit, checkable upper bound on c_(B,j). Couplings
  built from local updates blow up by β ≈ 1 even on a 12-link block. A certificate would need a joint block
  optimal-transport bound or a dual sup over d_B-Lipschitz test functions, certified with interval arithmetic,
  uniformly over a continuum of boundary conditions. For any 4D block of side ≥ 3 (≥ 216 links) that is far
  outside reach.
- Not shown: that the true α_B ≥ 1 at β ≈ 1 for every affordable S. The lower bounds are too weak to decide.
  So the verdict is "no certification method reaches β ≈ 1", not "the block condition is false".
- Stage 3 (rigorous plan) is not started, because stage 2 found no feasible size.

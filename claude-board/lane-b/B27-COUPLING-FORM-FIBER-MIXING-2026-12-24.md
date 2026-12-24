# B27: coupling-form fiber mixing. Synchronous heat-bath coupling of two fiber chains in raw links and in block-tree gauge (Lane B, Dec 24 ~05:40 UTC)

Context. X35 and M66 say the annealed pull-back needs (SCM-sf′) in COUPLING form: two fiber chains with different boundary data, coupled
so that their disagreement stays near the boundary. C-B25 item 6 says link-metric criteria fail because of gauge. This note measures the
simplest explicit coupling. Labels: N/C (numerics, 12⁴, b = 2 pivot fiber, Lemma PF heat baths).

## Method (`b25/coupling_su2.py`)
- Chain A uses the thermal slab and chain B a Haar-random slab. Links based at x₀ = 0 are frozen. Everything else is updated in the same
  order with the SAME random numbers:
  - for the Kennedy–Pendleton step, a shared batch of 40 candidates per site, taking the first one accepted;
  - shared direction vectors.
  This is a valid coupling: each chain has the correct marginal dynamics.
- Disagreement is gauge-invariant: mean |½tr P_A − ½tr P_B| per base time slice, in the stationary coupled state (second half of 400 sweeps).
- Variants:
  - raw link variables;
  - block-tree gauge (TREE=1): in every 2⁴ block the 15 links (2X+s, μ) with s_μ = 0 and s_ν = 0 for ν > μ are fixed to 1. This is a maximal
    tree rooted at the coarse site, Jacobian 1, and it fixes the 4 path1 links, so pivots = V.
- For scale, two independent chains disagree by ≈ 0.35 at β = 2 and ≈ 0.09 at β = 6.

## Results (stationary disagreement vs distance t from the slab)

| variant, V, β | t=1 | t=2 | t=3 | t=4 | t=5 | t=6 | reading |
|---|---|---|---|---|---|---|---|
| raw links, typical, 2.0 | 0.378 | 0.379 | 0.377 | 0.374 | 0.376 | 0.369 | fully decorrelated |
| raw links, typical, 6.0 | 0.106 | 0.093 | 0.093 | 0.090 | 0.092 | 0.092 | fully decorrelated (gauge drift) |
| tree, typical, 2.0 | 0.389 | 0.353 | 0.357 | 0.354 | 0.356 | 0.351 | no coalescence |
| tree, typical, 2.5 | 0.314 | 0.196 | 0.173 | 0.146 | 0.156 | 0.138 | partial; floor ≈ 0.14 |
| tree, frust, 2.5 | 0.323 | 0.329 | 0.292 | 0.325 | 0.292 | 0.326 | no coalescence |
| tree, typical, 3.0 | 0.265 | 0.124 | 0.079 | 0.042 | 0.029 | 0.016 | coalesces, ≈ 1.7×/spacing |
| tree, typical, 4.0 | 0.212 | 0.077 | 0.035 | 0.014 | 0.0064 | 0.0028 | coalesces, ≈ 2.3×/spacing |
| tree, typical, 6.0 | 0.165 | 0.046 | 0.016 | 0.0055 | 0.0020 | 0.0008 | coalesces, ≈ 2.9×/spacing |
| tree, frust, 6.0 | 0.165 | 0.157 | 0.103 | 0.112 | 0.073 | 0.080 | weak; floor ≈ 0.08 |

Reading (N/C):
1. In raw link variables the synchronous coupling never coalesces, even at β = 6. Shared random directions act in frames that drift apart by
   gauge. This is the numerical form of C-B25 item 6.
2. In block-tree gauge it coalesces at weak coupling. At large β the coupled difference evolves by Gauss–Seidel on the positive fiber form
   (Prop U's floor), which contracts. The rate grows with β: about 1.7, 2.3 and 2.9 per spacing at β = 3, 4, 6.
3. It STOPS coalescing between β = 3 and 2.5, i.e. at the top of the window. At β ≤ 2.5 the disagreement levels off at 0.14 to 0.35 on
   the whole lattice. Yet the measure itself mixes fast there (B25: the energy influence falls about tenfold per spacing). So the simplest
   coupling witness for (SCM-sf′) in coupling form fails exactly in the window. This is the coupling analogue of single-site Dobrushin
   failing (X11), and it fails for the same reason: the update is a non-contractive map of the neighbours at O(1) coupling.
4. Frustrated V is worse. At β = 6 the frustrated-V coupling keeps a floor ≈ 0.08, while typical V coalesces. A coupling-form proof that
   is uniform over large-field V will therefore also face B25's frustrated-V issue, even at weak coupling.

## What this means
- The coupling form of fiber mixing that X35/M66 need cannot be witnessed by the natural synchronous coupling in the window, in either
  raw or tree-gauge coordinates. A proof there would need a non-synchronous (maximal or path) coupling with block moves. That is Lane C's
  finite-box DS in another form (G).
- At weak coupling (β ≳ 3) the tree-gauge synchronous coupling does contract for typical V. That is consistent with B26 (the small-coupling
  side is fine) and with Prop U.
- Nonabelian content: none in the mechanism. The failure at β ≈ 2.5–3 is an O(1)-coupling non-contractivity, and the same coupling would
  behave the same way for compact U(1) (not run). It adds no new place for nonabelian input: (H) remains the only one (Lemma TILT, M89).
- Not huge.

## Addendum (05:59 UTC): per-update MAXIMAL (TV) coupling, block-tree gauge (MAXC=1; exact heat-bath densities from Lemma PF's Z = 2I₁(x)/x)

| V, β | mean |Δ½trP| at t = 1…6 | fraction of plaquettes disagreeing |
|---|---|---|
| typical, 2.0 | 0.41, 0.38, 0.38, 0.38, 0.38, 0.38 | 0.92–0.97 |
| typical, 2.5 | 0.34, 0.28, 0.27, 0.27, 0.27, 0.27 | 0.92–0.98 |
| typical, 3.0 | 0.29, 0.22, 0.22, 0.21, 0.22, 0.21 | 0.91–0.99 |

- The maximal coupling never coalesces, even at β = 3, where the synchronous tree-gauge coupling does (≈ 1.7× per spacing).
- Exact agreement at a link needs its staple fields to agree exactly. Small continuous disagreements in the neighbours make the per-update
  TV O(1), so exact coalescence cannot start.
- So neither natural single-update coupling witnesses coupling-form fiber mixing in the window. The synchronous coupling works only at
  β ≳ 3, and the maximal coupling not at all. A coupling witness would have to be built from block updates, or from a contraction (W₁) on
  a gauge-fixed block, which is Lane C's finite-box DS again. N.

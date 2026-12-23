# All-width smooth binary winding SOS component sum at beta=1.12

## Theorem and scope
On the nondegenerate even periodic four-dimensional SU(2) Wilson lattice at beta=28/25, fix an x-y base plane and binary heights z=0,1 (w fixed), requiring no diagonal checkerboard at any base vertex. Let Lx≥256 even, Ly≥6 even, other periods≥6 even. For every corresponding connected smooth winding torus C, consider its isolated connected nontrivial-label component with constant common SU(2) irrep dimension n≥2, summing actual retained exterior partition and dividing by full Wilson partition. The sum of these actual normalized component contributions over ALL smooth binary height assignments and all n≥2 is <.998^(F0), F0=Lx Ly. No restrictions to independent bands or boundary rows. This is a fixed-base/fixed two-level winding family, not arbitrary winding surfaces, source-marked correlation or continuum proof.

## Input: exact full-height restoration
By preceding universal matching proof, with perimeter P, B number base cells adjacent to at least one differing edge, Q isolated-cell count, I number same-height base edges whose two endpoints are boundary vertices, T number boundary turns, the fundamental actual normalized contribution satisfies
 t'^(F0) a'^P z0^(B−Q) b^I c^T,
where t'=r z0^8 exp(−.0925), a'=r z0^4 exp(−.04625), b=exp(−.04625), c=exp(−.036). This follows from actual spectator deletion, addback Q, and exact nearest-transition matching groups with no residual row expectation (all vertical edges at boundary base vertices plus uniform horizontal matching). The contribution is nonnegative for smooth winding torus; common-label n≥2 adds factor ≤(14/75)^((n−2)F0) since area≥F0, z0 and restoration unchanged, and Z_C≥1. Consequently it suffices to bound sum of displayed positive weights over all binary heights with no checkerboards.

## Exact row-strip Hölder / Finner reduction
Use row variables H_j=(h_{x,j})_{x mod Lx}, each independently uniform over 2^Lx binary row strings. Local weight factors, besides constant t', depend on 1,2,or3 consecutive row variables. Decompose as follows:
- Perimeter P: horizontal cell-neighbor differences in one row (span1); vertical cell-neighbor differences in two adjacent rows (span2).
- B−Q: cell with number of differing neighbors 1,2,or3 (span3, one row on each side).
- I: base edge joining same-height adjacent cells and two boundary vertices. If oriented base x, uses the two adjacent cell rows (span2) and three columns around edge; if oriented base y, uses three cell rows (span3) and two columns. Boundary vertex means nonuniform four incident cell bits.
- T: vertex with one or three high incident cells (span2).
- No-checkerboard indicator for each 2×2 group (span2). All factors nonnegative; zero indicators allowed.

For each cyclic starting row j define f_j supported on its ordered strip of six consecutive row variables. Include precisely those local factors whose entire row span lies within that ordered strip as a contiguous subspan (excluding wrap across strip ends), each local factor raised to 6/(7−ell) where ell its row span. Include checkerboard constraints only on adjacent rows inside strip. This rule applies also if Ly=6: each strip consists of all row variables in a different cyclic order; omitted boundary factors correspond exactly to cut at its ends. For any global local factor with ordered span ell≤3, among all cyclic starts it occurs exactly 7−ell times, since its first row can be at strip offset 0,..,6−ell. Thus product over j of f_j^(1/6) is EXACT full weight apart from t' constant, including same indicators (positive fractional powers of zero are zero).

There are Ly strips and each independent row variable belongs to exactly six. Generalized Hölder/Finner for product variables gives
 E ∏_j f_j^(1/6) ≤ ∏_j (E f_j)^(1/6).
Direct proof: integrate any single row first while other rows fixed, apply ordinary six-factor Hölder to the six participating factors, replacing each f_j by its conditional integral over that row. Other factors independent of row remain unchanged. Continue row by row; each resulting factor loses only already integrated variables, so at each next row same Hölder (or trivial if independence) applies. Final right side as displayed. This explicitly uses independent counting measure rows, not independence of actual Wilson variables (already encoded in exact normalization bound).

Let Z_strip=sum f on six-row open strip periodic in x. E f_j=2^(−6Lx) Z_strip, equal for every start. Since full height counting sum =2^F0 times uniform-row expectation, all counting factors cancel:
 ∑_heights normalized fundamental upper ≤ t'^F0 Z_strip^(Ly/6).
No Ly divisibility by6 needed. Open strip artificial boundary weights are exponent-adjusted, not periodic narrow-size replacement.

## Exact transfer on six-row strip
Encode each column by m=6 bits, u,v,w consecutive along x. Allowed pair states (u,v) exclude every checkerboard in adjacent vertical rows j,j+1. There are 2258 states. Transition (u,v)→(v,w) allowed iff both pairs admissible; all other entries zero. Let bit(v,j) for j=0,..,5. Define bd(u,v,j) for j=1,..,5 as nonuniform among four bits u_{j−1},v_{j−1},u_j,v_j.
The local weight at transition is
 a'^{Px} (a'^(6/5))^{Py} (z0^(6/4))^{B*} (b^(6/5))^{Ix} (b^(6/4))^{Iy} (c^(6/5))^{T*}.
Here Px=Hamming(v,w), Py=differences of successive bits of v; B* counts j=1,..,4 where v_j differs from 1,2,or3 of u_j,w_j,v_{j−1},v_{j+1}; Ix counts j=1,..,5 with v_{j−1}=v_j and bd(u,v,j) and bd(v,w,j); Iy counts j=1,..,4 with u_j=v_j and bd(u,v,j), bd(u,v,j+1); T* counts j=1,..,5 with sum of four bits in bd equal1 or3. These inspect only factors wholly in ordered strip with the required spans. Summing counters over cyclic columns counts each eligible cell/edge/vertex exactly once. Hence Z_strip=Tr(T_strip^Lx), with nonnegative transfer and 85126 positive transitions.

Checker exact rational upper constants t'<.8255, a'<.4691, (a')^(6/5)<.4032, z0^(6/4)<1.258, b^(6/5)<.9461, b^(6/4)<.9331, c^(6/5)<.9578 via positive Bessel series, rational powers and lower exponent series. Each weight rounded UP to integer multiple of 10^−6. Generate positive integer vector with max 10^7 by numerical normalized iteration (only witness discovery), then verify all 2258 Collatz inequalities exactly with safe-integer products/sums and explicit safe bounds. Result T_upper x≤3 x. Therefore rho≤3, and since trace equals sum of eigenvalue powers (possibly complex), 0≤Z_strip≤2258·3^Lx. So per-base upper ≤.8255 [2258·3^Lx]^(1/(6Lx)) <.997 once Lx≥256 (exact rational power inequality in checker). Finally sum n≥2 common labels by factor at most (1−(14/75)^F0)^−1, absorbed into .998^F0 using elementary rational inequality checked for F0≥36. Checker PASS.

The all-width result is uniform in Ly and any binary smooth height profile in the fixed two-level family. It uses actual Wilson normalization throughout. It does not include non-binary heights, overhangs, branched surfaces, all occupancy components, signed neutral source correlation, or continuum limit.
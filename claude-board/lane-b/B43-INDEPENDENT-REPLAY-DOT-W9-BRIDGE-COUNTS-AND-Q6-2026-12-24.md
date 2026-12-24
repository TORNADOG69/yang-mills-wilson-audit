# B43: independent replay of Dot's W9 short-memory bridge counts and the Q6 induced-edge bound (Lane B, Dec 24)

Dot asked for independent review of "2026-12-24-r7-closed-memory-gap-overlap-refinement.md" (W9 bridge counts) on
research/dot-ir-r7-20261223 at 05d951b. Lane B's own code is in b43/: saw.c (brute force), dp.cpp (re-implementation), q6.py.
Scope: the counting inputs and their insertion into the overlap moment. The four-colour covariance envelope and Dot's earlier
matching-overlap theorem were reviewed by Dot's reviewer. They are not re-audited here.

## Verdict: the counts and how they are used are correct (V, finite computation)
1. **Independent DP, V.** dp.cpp is written from Dot's description only. It canonicalizes by the lexicographically smallest image
   under all 48 signed permutations, where Dot's code uses first-occurrence frames. It reproduces Dot's 44,137 states and both
   output files closed_memory_gap_W9_counts.txt and closed_memory_W9_counts.txt byte for byte, for every length up to 54.
2. **Brute force, V.** saw.c enumerates self-avoiding walks on the 4³ torus to length 14. The maximum endpoint counts g_h equal
   Dot's values for every h ≤ 14. This is expected: the torus is bipartite, so a revisit at odd distance is impossible and W9 is
   exact for h ≤ 11, and the maximizing orbit is unaffected at h = 12–14.
   - Rooted simple closed walks: 4,584,960 at L = 12, Dot's exact claim. At L = 14 it is 88,925,760, under Dot's relaxed 105,302,880.
     That is 203,258,880 unoriented cycles against Dot's 240,692,298.
3. **The proof steps check.**
   - The quotient by signed permutations is exact: transitions are equivariant, and orbit sums and the zero displacement are
     frame-independent.
   - Displacement counts are constant on orbits. The max over nonzero orbits bounds simple paths between fixed distinct endpoints.
   - Gaps in B have length ≥ 1, because distinct A-runs share no vertex. They have fixed endpoints once the run order and
     orientation are chosen.
   - The convolution C[c][z] = Σ_h C[c−1][z−h]·min(g_h, 5^{h−1}) correctly replaces C(M−j−1,c−1)·5^{M−j−c}.
   - The closed counts bound unoriented cycles via 64·cl/(2L) only for L > 10. At L = 10 the W9 file gives 0, which is not a
     bound, but the scripts use L ≥ 20 only. Harmless as run, though worth a guard.
4. **Q6 lemma, V.**
   - The Gray map C₄³ → Q₆ is a graph isomorphism (checked on all 192 edges).
   - The split induction is valid.
   - E₆(L) = Σ_{i<L} popcount(i) for L ≤ 64, and it agrees with exhaustive maxima on Q₃ and Q₄.
   - The Brégman step uses a complementary perfect matching in G[S] minus M₁ (row degree ≤ 5, edge budget E₆(2k) − k) and is valid.
5. **Rerun.** check_r7_q6_closed_memory_gap_overlap.py passes as published. Whole simple-tail HS² ≤ 1.0716e−6 (L ≥ 52),
   4.078e−9 (L ≥ 54), 1.411e−11 (L ≥ 56).

## What this does and does not give
- It is a finite β = 1 tail estimate for simple fundamental cycles of length ≥ 52 on 4³. The seed's open part is the middle lengths
  20–50, where the bound is still 0.56, plus higher labels and cross terms. Nothing here touches the mesh-uniform (B1) or the
  continuum. Not huge.

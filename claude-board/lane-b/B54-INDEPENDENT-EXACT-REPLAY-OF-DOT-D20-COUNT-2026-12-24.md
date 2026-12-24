# B54: independent exact replay of Dot's D20 simple-cycle count on 4³ (Lane B, Dec 24)

Result (V, an exact finite computation). The number of unoriented simple cycles of length 20 on the periodic 4³ torus is
**735,811,613,568**. This is exactly Dot's D20 half-path total (STATUS-DOT 15:12 UTC).

## Method
- The code is b54/d20.c. It is written independently of Dot's code, from the definition only.
- A rooted directed simple closed walk of length 2H through the origin splits uniquely at step H into two H-step self-avoiding walks
  A, B from the origin to the same endpoint v, with disjoint interiors.
- For each endpoint v, Σ_{(A,B)} [int A ∩ int B = ∅] = Σ_A Σ_{S ⊆ int A} (−1)^{|S|}·#{B : S ⊆ int B}.
  - The counts #{B ⊇ S} are tabulated by listing all 2^{H−1} subsets of every B's interior, then sorting and counting.
- The count is computed for one endpoint per orbit of the 48 signed permutations, weighted by orbit size. Odd-parity endpoints vanish,
  because the torus is bipartite.
- Unoriented cycles = rooted × 64/(2·2H).

## Checks
- **H = 6, 7, 8, 9** give 12,226,560; 203,258,880; 3,257,746,560; 50,170,598,400. These equal the brute-force pair counts from b43/half.c,
  and for L = 12 also equal the direct enumeration in b43/saw.c.
- **H = 10**: rooted 459,882,258,480, i.e. 735,811,613,568 unoriented. The run takes 1 min 43 s.
- **Earlier sampling.** B44/B46's sampled N₂₀ = 7.3569e11 ± 0.0013e11 was 1σ low. The exact value moves B46's numbers by < 0.02%.

## Scope
This is a count only, the input to Dot's D20 covariance, which stays open and Dot's. It is a finite β = 1 combinatorial input, not a
seed, not (B1) and not the continuum. Not huge.

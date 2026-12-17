# Weak-coupling obstruction on slowly growing Wilson boxes

Tornado guy | 2026-12-17 | Research draft following #203

For the SU(2) four-dimensional Wilson transfer with spatial side M≥4, take
n,m≥2, allow these integers to depend on β, and put
`N=m+n`, `D=M+N+2` and `V=M³N`. The first trace certificate of #200 is
still vacuous whenever
```
             V log D = o(log β)       as β→∞.
```
More quantitatively, there exist fixed finite universal constants c,C>0
such that, for β≥D^16 times a fixed sufficiently large constant,
```
Z_R(M,n)/Z(M,n) ≤ C β^-1/2 exp[C V log D],
Z(M,n) Z(M,m)/Z(M,N) ≥ c β^(3/2) log β exp[-C V log D].
```
The half-turn is about a coordinate axis, and all the partition functions
here use the same Wilson β and ordinary normalized link Haar. For the
claimed slow-growth regime the first line goes to zero and the second
goes to infinity, so
`[Z(M,n)-Z_R(M,n)]Z(M,m)/[4Z(M,N)]`
diverges. This extends the fixed-size obstruction to some joint limits.
It is far short of a fixed-physical-volume continuum trajectory. It does
not say that a faster-growing choice of times fails, and proves no mass
gap or absence of one.

## Explicitly controlling the presentation comparison

For a time trace of length `k∈{m,n,N}`, gauge-fix all open time
links (between slices 0 and k−1, not across the seam) and in slice 0
the following spatial comb: the path from the origin to
`(x₁,x₂,x₃)`, with 0≤x_i<M, moves first forward along x₁, then x₂,
then x₃, without wraps. The union of the temporal chains and that comb
is a spanning tree. Each axis circle has a distinct closing link in
slice 0; the seam edge at the fixed origin is the vertical generator.
The tree gauge has exactly the product Haar factorization from #203.

Here is a bound on the number of factors in the normal-closure word
reductions, not a comparison of two links along a long gauge-fixed
path without using plaquettes.

1. In slice 0, an off-tree spatial edge has based word obtained from
   the two comb paths and that edge. Its length is at most 6M+1 and
   its winding is either zero or a single signed generator. Append
   the inverse indicated spatial generator loop (if needed). The
   resulting loop in the covering grid Z³ is closed and its length is
   at most 7M+1. Commute adjacent unit steps of different axes,
   then cancel neighboring inverses, to fill it with at most
   (7M+1)² elementary plaquettes. Each commutation is an exact
   plaquette relation up to conjugation of its based word. Thus the
   generator word w_e for that spatial edge can be chosen empty or
   a single h_i^{±1}, with a plaquette proof of area O(M²). The axis
   commutator relators likewise have plaquette proofs with O(M²) factors.
2. For any spatial link above slice 0, sweep it down the open temporal
   strip to its copy at slice 0 (at most k−1 plaquettes, since the
   vertical links in the strip belong to the tree). Use the previous
   replacement once; the area is O(k+M²), not O(k M²).
3. For a seam edge at x, march along the comb path from 0 to x (length
   O(M)) using the seam plaquettes. The result expresses this seam
   edge as the seam edge g at the root, multiplied on the two sides
   by spatial path words at the top and at the bottom. Move the top
   path into slice 0 using at most O(Mk) plaquettes, and reduce the two
   **whole** based paths to spatial generator words with O(M²)
   plaquettes as in step 1: on closing each path by the relevant comb
   path its length is O(M), both paths ending at a vertex related by
   the rotation. For a closed path of length O(M) the winding vector
   has L1 length O(1), so appending its generator loops is still of
   length O(M). The bottom path is already a comb path when oriented
   consistently; its edge transports are the identity. Hence seam
   w_e has length O(M) (in fact bounded length suffices), and the
   area is O(M²+Mk). To realize the three standard seam relators, use
   the same sweep around the three spatial generator cycles of
   length M, then close with their rotated counterparts; this has
   area O(M²+Mk). The argument also applies to the periodic identity
   seam. Choosing the inverse gluing convention changes only the
   direction of a strip or a word inverse.

Each v_e=U_e w_e^-1 and each standard relator in these coordinates
therefore has a presentation as a product of no more than C D²
conjugated plaquette words or their inverses. The constant C does not
depend on M,k; the explicit strip and adjacent-step constructions give
these counts on the lattice before gauge fixing, which does not change
the based-word identities.

In reverse, set v_e=1 in a gauged plaquette and substitute the w_e.
The resulting word has length O(M) in the four abstract generators.
It is trivial in the semidirect product since each w_e was chosen
in the correct based class of its edge. Move every g^{±1} past the
spatial letters using single standard relations (a signed permutation
and its inverse send a generator to one generator or its inverse).
Then commute the spatial letters. A word of length L takes O(L²)
such moves. The remaining powers are all zero in the normal form
for Z³⋊_A Z. Including the at most four substitutions of v_e gives
a reverse comparison with O(D²) factors per plaquette.

Write E for the sum of squared distances of the extra v_e and the
six four-generator relators. For a product of K conjugated words
with distances d_i, its distance squared is at most
K∑_{i=1}^K d_i², hence at most K² times the sum over the allowed
words (even if every occurrence repeats the same word). Both
comparisons have at most C D² occurrences per target word and at
most C D⁴ target words. For both ordinary and coordinate half-turn
seams this gives
```
 c D^-8 E ≤ S ≤ C D^8 E.
```
We used the universal comparison 1−cos d ≍ d² on [0,π].
The deliberately loose powers make no claim of sharp constants.

## Integrating the quantitative comparison

Let p=3M³k−3 be the number of extra Haar variables and let
d₀=3 (periodic) or d₀=7/2 (half-turn). For t≥2, the product integral
over the comparison action E is bounded above and below by
```
               c₁^(p+1) t^(-3p/2-d₀) log t
     and       C₁^(p+1) t^(-3p/2-d₀) log t,
```
with universal positive constants: each v_e has the same one-variable
Haar Gaussian bound; the remaining four-quaternion estimates depend
only on the six fixed standard relators, not on M,k. Insert
t=cβ/D⁸ or t=CβD⁸. The ratio of log t to log β stays bounded above
and below by positive universal constants for β≥const·D^16, and the
power of D from t and all per-variable constants cost at most
exp(C₂ V log D). Thus the errors in the **log** of either fixed
or growing size partition formula are bounded in absolute value by
C₂ V log D:
```
 log Z_A(M,k) = -(3p/2+d₀) log β + log log β + O(V log D).
```
Subtracting the half-turn and periodic formulas at k=n changes the
power by 1/2. Combining the three periodic formulas at n,m,N
cancels the terms proportional to their lattice four-volumes and
leaves 3/2 times log β plus log log β. This proves both claimed
estimates with constants enlarged as needed.

The estimates are deliberately one-sided for the growing regime
and do not commute the fixed-mesh and large physical time limits
in #64. In particular they do not control its insertion-weighted
energy-difference measure.

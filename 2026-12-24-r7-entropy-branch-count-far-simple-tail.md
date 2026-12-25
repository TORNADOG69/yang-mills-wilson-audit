# Entropy/Kraft branch-count improves far simple Wilson tail
Finite actual periodic 4³ beta1, simple fundamental loop covariance only. Author exact Fraction combination with independently audited Q6/W9 and overlap theorem. Peer requested, no seed closure.

Fix root v0. Grow a random self-avoiding prefix by selecting uniformly among available neighbors not previously visited; terminate if none. Every particular prefix v0,...,v_(L−1) of L−1 edges and L distinct vertices occurs with probability ∏_{i=0}^{L−2} b_i^(-1), b_i=6−d_i where d_i counts neighbors of current v_i among v0,...,v_(i−1). All b_i≥1 for prefixes that exist; b0=6, other b_i≤5. Such prefixes may be counted even if not closable, overbound. Sum probabilities over all rooted prefixes of given length ≤1 (Kraft inequality for random tree). Hence #closable rooted prefixes ≤ maximum product ∏ b_i along them. Unique closing final edge, and each unoriented simple cycle has exactly2L rooted directed prefixes. Translate root count ×64/(2L).

For the first L−1 visited vertices S={v0,...,v_(L−2)}, sum d_i is exactly number e(S) of induced edges (each counted when later endpoint appears). By path edges e(S)≥L−2. Also six-regular graph with192 edges, complement T gives e(S)=192−6|T|+e(T)≥6(L−1)−192. Thus for t=L−2 factors b_i after b0, Σ b_i≤B=min(5t,6t−max(t,6(L−1)−192)). The largest product of positive integers with fixed sum is balanced (if b_i−b_j≥2, transfer one unit increases product); with cap5 this gives q^(t−r)(q+1)^r where B=qt+r,0≤r<t. Therefore
N_L ≤ ceil(64·6·q^(t−r)(q+1)^r/(2L)).
This counts actual raw supports, no local independence/mixing assumed. Combined with previous independent matching/Q6, closed-memory W9 (length≥20 only), and NB cap, take min all counts. Preserve prior exact positive overlap moment and actual four-color covariance theorem unchanged. Full mixed-length charge-aggregated HS² exact Fraction strict guards:
L≥46 .000300807634438
L≥48 .000006279765142
L≥50 .00000006964225440
L≥52 .00000000060155522
L≥54 .000000000004948283
L≥56 .000000000000040365827
L≥58 .000000000000000327131.
L44 still .006213128..., L20+ .4694355 by this conservative envelope, so middle lengths open. This moves useful rigorous far cutoff from52 to48. Standalone check_r7_entropy_q6_w9_far_overlap.py, requires companion matching Python and two W9 count files retained from independently replayed raw C++.
Optional gap-completion entropy (unused because numerically no meaningful improvement): with j marked edges,c runs, previsit all j+c distinct marked vertices, fix run order/orientation and positive gap composition. Grow each gap uniformly among unvisited vertices, final edge fixed. n=M−j−c unknown interior vertices, n growth-choice departures, b≤5. At most c terminal unknown vertices do not depart in any choice step; all induced edges on marked+nonterminal unknowns except marked-marked counted when later unknown departs, so sum d_i≥max(n,6(M−c)−192−E_6(j+c)). Same balanced product with total b cap, then multiply gap composition count and take min prior W9 convolution. This adds negligible improvement only at62/64, not retained in checker. No full residual or continuum gap claim.

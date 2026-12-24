# Matching-polynomial far tail for fundamental simple cycles on the 4³ spatial torus
24 Dec 2026 14:50 UTC. **Proved conditional on cited established combinatorial theorems and earlier actual staple moments; exact rational author replay PASS, independent audit requested.** Strictly finite β=1 simple-fundamental high-degree sector. Not all kinetic labels or continuum.

A simple (unoriented) cycle of length 2k in the 64-vertex, six-regular bipartite cubic torus can be split alternately into two edge-disjoint ordered k-matchings on the same 2k endpoints, exactly two orders per cycle. For each first k-matching choose second within induced bipartite endpoint graph with those first edges removed, each residual row degree at most5. By Brégman's permanent bound, the number of perfect matchings on the endpoints is at most (5!)^(k/5) (zero if a row empty; (d!)^(1/d) increasing for 1≤d≤5). The count N_{2k} therefore obeys

N_{2k} ≤ M_k(G) (5!)^(k/5)/2,

where M_k(G) is the number of k-matchings in G. Use also the elementary 64·6·5^(2k−2)/(4k) nonbacktracking cycle upper bound. For perfect k=32 one may apply Brégman also to M_32.

Davies, Jenssen, Perkins and Roberts, *Independent sets, matchings, and occupancy fractions*, J. London Math. Soc. 96 (2017), 47–66, [arXiv:1508.04675](https://arxiv.org/abs/1508.04675), prove the normalized matching partition function of any d-regular graph is maximized by K_{d,d}. Thus for any positive t,

M_k(G)t^k ≤ Z_G(t) ≤ Z_{K_{6,6}}(t)^(64/12),
Z_{K_{6,6}}(t)=Σ_{j=0}^6 binom(6,j)^2 j! t^j.

This is the normalized partition-function inequality, **not** the large-divisible-n coefficientwise upper matching theorem. Choosing t on any rational grid gives a valid bound; because 64/12=16/3, outward integer cuberoot of Z^16/t^(3k) suffices. All counts are finite and deterministic. No matching independence assumed.

For a simple cycle, coplaquette conflict degree of each occupied link is at most6: at most2 other cycle links share its endpoints, and at most4 opposite edges (one per incident plaquette); no other coplaquette contacts. Hence a greedy independent private-link mask of size k0≥ceil(L/7) exists. Use exactly ceil(L/7)≤10 of them. Since χ1²=1+χ2, condition on complement, integrate those independent links, and use actual unconditional audited ||r2(κ)||_{L22}≤.275 with Hölder for k0≤10. Each simple-loop raw second moment (hence centered variance) is ≤1+3(.275)^k0. This is not a pointwise bound on exterior concentration. At β=1 each fundamental L-loop kinetic eigenweight≤(.2402)^L. Consequently trace of the positive sample Gram family on all simple loops of length ≥L0 (all winding charges) is bounded by Σ_{L≥L0,even} N_L (.2402)^L [1+3(.275)^ceil(L/7)]. For PSD H, ||H||HS²≤(Tr H)². Exact finite arithmetic gives outwards:

- L≥54: trace <.019643368, HS² <.000385862 (too large for current tight seed budget);
- L≥56: trace <.000704979, HS² <.000000496995;
- L≥58: trace <.0000173460, HS² <.000000000300883;
- L≥60: trace <.000000268928, HS² <.000000000000072322.

The much more difficult simple lengths20–54 and all remaining mixed/repeated/disconnected families are NOT bounded by a useful total here. This is a narrow rigorous far-tail cutoff. Current complete finite seed remains open and cannot be inferred from this small contribution. Run `python check_r7_matching_far_simple_tail.py` (Fraction, integer cuberoot/fifth-root, exact strict guards); displayed decimals rounded outward in this note.

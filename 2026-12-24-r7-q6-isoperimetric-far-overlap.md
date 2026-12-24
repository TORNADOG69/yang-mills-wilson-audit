# Q6 induced-edge budget sharpens matching overlap far simple-cycle upper
Finite periodic 4³ simple fundamental loops at actual beta1 only. Author exact Fraction replay PASS. No full finite seed or continuum claim.

The graph C4³ is the six-dimensional hypercube Q6: identify each cyclic coordinate 0,1,2,3 with Gray code 00,01,11,10, preserving nearest neighbors and bipartition parity. Thus for any L-vertex induced subgraph its internal edge count is at most E_6(L), defined **self-containedly** by E_0(0)=E_0(1)=0 and
E_d(n)=max_{a+b=n,0<=a,b<=2^{d-1}} [E_{d-1}(a)+E_{d-1}(b)+min(a,b)].
Proof split along one binary coordinate: cross-layer cube edges are a matching, at most min(a,b). Induct. Exact integer replay d<=6 verifies E_6(L)=sum_{i=0}^{L−1} popcount(i) for all0..64; no external edge-isoperimetric theorem needed.

For first k-matching endpoints of any L=2k simple cycle, the second complementary matching must use the induced bipartite graph after removing all k chosen first edges. Its degree per row from one color <=5, total row degree <=E_6(2k)−k. If any zero row no perfect matching. By Brégman, number of possible second perfect matchings <= product over nonzero row degrees d_i of (d_i!)^(1/d_i). Maximize this bound exactly subject to 1<=d_i<=5 and sum<=edge budget via dynamic integer DP, common exponent lcm(1..6)=60: row factor factorial(d_i)^(60/d_i), keep maximal product at each attainable degree sum, outward integer 60th root. No independence of endpoints. Multiply by global M_k upper from independently audited DJPR normalized matching theorem and divide2 (two orders per unoriented cycle). Also independently bound both matchings for each of binom(32,k)^2 possible equal-color endpoint sets (first row max6 and total E_6(2k), second max5 total E_6(2k)−k); multiply both degree-budget Brégman bounds, endpoint count, divide2. This second route did not further improve numerical min but is valid; take min with all previous counts.

Insert sharper N_L into independently audited positive shared-edge run-completion moments and four-color actual conditional covariance majorant, exactly unchanged proof. Pair count and overlap upper monotonic in both N_L, N_M via positive coefficients. Exact rational checker check_r7_q6_isoperimetric_far_overlap.py uses companion check_r7_matching_far_simple_tail.py; independently audited earlier companion theorem. Full mixed-length simple-tail HS² upper (all charges):
L,M>=48 .032619297054 (too weak)
>=50 .000195786350
>=52 .000001275005800
>=54 .00000000516760679
>=56 .0000000000197265474
>=58 .000000000000017727022.
All listed >=50 decimals strict Fraction guards passed. The earlier cutoff L54 bound .000000516175 shrinks 100×; L52 now small. Remaining middle lengths20–48 not controlled by this method, and all higher-label/disconnected residuals and cross terms still need treatment. No seed closure.

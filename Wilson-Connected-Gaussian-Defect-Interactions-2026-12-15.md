# Connected Gaussian defect interactions in the one-step Wilson argument

15 December 2026. Partial repair of the exact-locality issue in #126. The calculation applies to a finite-range positive Dirichlet precision as in #123; not to the interacting activities on its own.

Let K be symmetric on a finite interaction graph, with d coordinates per site and lambda I <= K <= Lambda I, lambda>0. Set R=I-K/Lambda and r=1-lambda/Lambda. For deleted S let G be the complement and pad the compression R_G with zeros on S. The nonlocal determinant correction is
    f(S)=log det K_G - d|G| log Lambda = -sum_{m>=1} Tr(R_G^m)/m.
Define Delta f=sum_J (-1)^|J| f(union S_j for j in J), over subsets of k nonempty disjoint deleted regions S_i. Let L be the least length of a closed walk visiting all S_i, permitting a stay as a step; if none exists, the difference is zero.

A closed walk contributes to a compressed trace precisely if it avoids its deleted set. Its alternating multiplicity is the sum of (-1)^|J| over subsets of its unvisited regions, hence zero unless it visits all regions. This cancels every m<L without any sign assumption. Pair each J without a fixed i with J union {i}. If A and B are the corresponding padded compressions, B=P A P, so A-B=(I-P)A+P A(I-P) has trace norm at most 2 r d|S_i|. Telescoping powers gives |Tr(A^m-B^m)|<=2 m d|S_i| r^m. Summing over pairs and lengths yields
    |Delta f| <= 2^k d min_i |S_i| r^L/(1-r).
For two sets L>=2 dist(S_1,S_2); for any k the region minimum spanning tree length with edge cost dist(S_i,S_j) is at most L by the first-visit order. The log Gaussian integral takes minus one half of the log determinant. Exact checks: 95 averaged closed-walk powers and five nonzero first admissible terms, plus 100 open-power checks on a nine-site integer test matrix.

## Fixed boundary data

Choose a common vector b imposing the prescribed values on each candidate frozen set. Shift the free integrals by b, so the frozen coordinates of the shifted field are zero. Each log integral acquires the S-independent constant -b^T K b/2 and the term q(S)=j_G^T K_G^-1 j_G/2 with a common j=-Kb. Neumann expansion and the same alternating cancellation leave only open walks connecting supp j to itself that visit every region. If L_open is their minimum length, direct norm summation gives |Delta q|<=2^(k-1)||j||² r^L_open/lambda. The full source norm can grow: this is a fixed-boundary statement, not a uniform estimate for the subsequent integral over the boundary fields. For b supported on the candidate defects, j is supported in their one-step enlargement. For disjoint regions the local Gaussian volume terms also cancel for k>=2.

The Gaussian determinant and the fixed-data term can therefore be treated by connected decay rather than exact locality. A size-weighted estimate compatible with integration over corridor data and a connected bound for the interacting and frozen activities are still needed. This does not repair the complete #126 resummation or prove a continuum mass gap.

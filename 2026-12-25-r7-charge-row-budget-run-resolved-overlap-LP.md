# Simultaneous run-resolved overlap certificate for the pure fundamental middle tail

Dec 25, 2026. **Proved finite bound scheme, exact author dual checks on all finite grids; independent review requested.** No full finite seed, B1 or continuum result.

Consider actual centered simple fundamental loop features in the 4³ slice at β=1, with the already audited actual staple moment bounds. For a pair of simple cycles of lengths L,M, let i be the size of their edge intersection. Unless they coincide, their intersection edge graph consists of c disjoint paths (some may share no vertices with other paths because each endpoint of an intersection path has intersection degree one); c≥1 and c≤min(i,L−i,M−i). For i=0 take c=0. Coincident cycles have i=L=M, and a separate full-cycle case. Center symmetry under the three plane flips gives covariance zero between distinct Z₂³ charges; each nonzero sector mean is zero. Therefore sum same-charge squared covariances with multiplicity 1,3,3,1, without cross-sector estimates.

Let x_{i,c} be the actual integer number of ordered pairs in a fixed length/charge block. Existing completion bounds give upper moments M_j for all choices of j marked common edges, so Σ binom(i,j)x_{i,c} ≤ M_j. Treat these jointly rather than separately applying a Markov inequality for each overlap threshold, which can reuse the same budget.

Two additional moment families constrain the geometry:
* Let M_{j,1} count marked j-edge subsets that form one contiguous run. The actual contribution of a given pair with c runs of lengths ℓ_r is Σ_r max(0,ℓ_r−j+1), ≥max(0,i−c(j−1)).
* Let M_{j,j} count marked j-edge subsets all isolated on the cyclic support, i.e. j runs of one edge. For a path of ℓ overlap edges, its independence polynomial coefficient at j is binom(ℓ−j+1,j) (the zero coefficient is 1). For any c-run composition of i, its polynomial is the product of such path polynomials. A certified coefficient-wise lower bound I(i,c,j) is obtained inductively: I(i,1,j)=binom(i−j+1,j), I(0,0,0)=1 and other impossible base entries zero; for c≥2 take min over 1≤ℓ≤i−c+1 of Σ_{a=0}^j binom(ℓ−a+1,a) I(i−ℓ,c−1,j−a), with a=0 coefficient 1. Minimizing earlier coefficients independently can only lower the true convolution coefficient; induction proves validity. All integers in this DP fit exact IEEE-754 integer range: j≤10, i≤64, coefficient ≤binom(64,10)<2^53, and the sub-sums count choices of j edges. The coincidence case gives i contiguous proper subsets and i/j·binom(i−j−1,j−1) isolated j-edge cyclic subsets, zero if j>i/2.

For j<min(L,M), k runs, the actual number of j-marked sets on A is exactly (L/k)·binom(j−1,k−1)·binom(L−j−1,k−1). Extend via the existing exact charged W9 row-budget completion or ordinary completion upper (take minimum), also min with orientation-specific edge incidence. Multiply by cycle count upper. Min across reversing L,M. This separately bounds M_{j,1}, M_{j,j}, not merely their sum across k. Full coincident cases are included in the aggregate moments but not counted as proper full-run completions.

For each pair use the already valid overlap covariance² envelope f_i (outward integer units U=10^30). Find nonnegative dual coefficients c_r for constraints a_{r,i,c} (binomial, contiguous, or isolated) such that Σ_r c_r a_{r,i,c}≥f_i. Then Σ f_i x_{i,c}≤Σ c_r M_r. Numeric simplex only proposes coefficients. The implementation converts proposals to nonnegative integers at precision 10^40, checks every possible (i,c), and adds the exact largest shortfall to c_0 (mass coefficient, a_0=1). It checks every inequality a second time with BigInt; integer ceiling is used for the objective. If a grid point has min_r floor(M_r/a_r)=0 for a positive coefficient, its actual integer x is zero and it may be omitted. Solver convergence is unnecessary for correctness. Same argument gives the simpler simultaneous binomial LP; take the minimum of both and previous valid row/vertex/Markov envelopes. The improved run LP is applied only for L+M≤86; other pairs use the previous plus one-dimensional dual guard. The original actual moment premises and W9/row-budget count premises remain needed, with caps verified separately; no numerical covariance assumption.

## Exact output of embedded count/dual checker
At latest charge-resolved W9, entropy, halfpath and row-budget input table as embedded in the checker, the complete pure simple fundamental tail HS² upper (sum of same-charge blocks with multiplicity 1,3,3,1) is:
- L≥20 .034887779794 (neutral .003189630522, each single .004732661603, each double .004714992519, triple .003355186906).
- L≥22 .031071779601
- L≥28 .023259667497
- L≥32 .014189581224
- L≥36 .007569007048
- L≥40 .003123140196
- L≥44 .000682028434
- L≥46 .000143485775
- L≥48 .000004700832
This is still too large for a full seed, and high mixed-label tails remain. Distinct charges do not interact in HS², but within-charge cross-family terms remain.

Replay: node check_r7_charge_row_budget_run_resolved_LP.js. It embeds the actual count-specific moment inputs and charge-resolved count tables supplied by the corresponding separate proofs; output r7_charge_row_budget_run_resolved_LP_results.json. Source contains both one-dimensional and run-resolved integer dual guards. No continuum claim.
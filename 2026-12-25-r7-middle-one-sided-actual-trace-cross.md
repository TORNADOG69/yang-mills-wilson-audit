# High-only actual projection for low-to-middle trace and middle self

**Finite β=1 Wilson slice 4³ only; author exact, independent audit requested.** Prior actual marginal own-pair/singleton moment and universal parity mask lemma are in 2026-12-24-r7-universal-private-cycle-staple22-ownpair.md and subsequent count-specific staple refinements. No full seed or continuum claim.

Fix low observable F supported on raw links T and high simple loop B of length M≥20, with i common raw links and n=M−i private high edges. On B's private edges use orientation parity removing all opposite parallel conflicts, and disjoint singleton/own contiguous two-edge blocks as in the universal private cycle lemma. Need no simultaneous low mask: F is measurable outside every chosen high-only mask. For any chosen parity the number of selected blocks is ≤ min(n, M−ceil(ceil(M/3)/2)): each of at least ceil(M/3) bends is covered by an omitted edge or an own pair; each operation accounts for at most two. Let Bmax be this upper and p=min(11,Bmax). Using actual own-pair L22=.490 and pointwise .567, define q=(.567^(Bmax−p)*.490^p)^(1/Bmax) (n=0 handled as 1), rounded outward by exact integer Bmax-th power. Singleton/own-pair effective log weights satisfy 0<b−a<a/2 with b=log(1/q); universal parity averaging gives total high damping at least b*n/4 in amplitude. Thus the high conditional mean variance ≤4 q^(n/2). Conditioning outside the chosen high mask and unweighted actual Cauchy gives

|Cov(F, χ_B)|² ≤ Var(F) min(Var χ_B, 4 q^((M−i)/2)).

The only unconditional moments used are those previously verified for the 4³ normalized Wilson law. This does not require F fundamental, a pointwise low variance, or an assumption of independence between exterior variables. Take min with previous symmetric edge/vertex mask envelope for low SIMPLE loop pairs when both valid.

## Direct low SIMPLE to whole middle

Exact row-gap charged count and positive factorial overlap tails from the same wave are replayed in check_middle_low_one_sided_cross.js. Neutral per-charge C(L,H) for L4,6,8,10,12,14,16,18 (all high lengths≥20) upper
[.000668149200,.000374949444,.000184198000,.000164245339,.000157920921,.000153181250,.000146468077,.000157759661].
Single charge [.000074280094,.000129652819,.000147276988,.000161790582,.000195811272,.000226248176,.000241577528,.000250141359].
Double charge L8..18 [.000017994087,.000086082920,.000153592200,.000203999639,.000229411561,.000265336042].
Triple L12..18 [.000060291378,.000127557390,.000176226539,.000216550712].
Earlier neutral L4 coarse cap .002158049788. This applies actual SIMPLE10 only, not full N10 or scalar S10. Per-high-length and aggregate guards in low_one_sided_cross_results.json.

For pairs both high, min of both one-sided projection orientations with symmetric edge bound reduces E≥20 to .034593047882 (neutral .003147113310, each single .004698497848, each double .004684345707, triple .003297403907). Source check_middle_high_one_sided_self.js and JSON. Pair sums remain gross upper; not sufficient finite seed.

## Uniform arbitrary low invariant-support trace cross

If F is a gauge-invariant PW mode with d<20 distinct nontrivial raw links, its support graph has no leaf (a lone nontrivial incident irrep has no invariant at that vertex). For any subset of j support edges contained in larger simple B, j<d: the subset is disjoint union of c proper nonempty paths, because a cycle subset forces B equal to that cycle and a larger vertex degree cannot occur in B. Each marked path endpoint needs at least one omitted raw support edge incident on it since the low support has no leaf. An omitted edge supplies at most two endpoints; c≤d−j in addition to c≤j and c≤M−j. The full support cannot be contained in a larger simple cycle because no-leaf finite graph would itself include a cycle. Thus the overlap factorial moment per fixed low support is ≤binom(d,j) times the minimum of maximal oriented single-edge incidence and the maximal charged-gap completion bound over c≤min(j,d−j,M−j). No low support geometry enumeration needed. Use positive factorial overlap tails and the high-only projection bound above, keeping Var(F) as exterior multiplicative factor. Summing all high kinetic weights yields a uniform R_{d,charge}. For any disjoint low family of such modes the entire direct cross is therefore C(K_d,H)≤R_d Tr(K_d), with trace the actual weighted variance sum, NOT HS².

Neutral R4=.000648103783,R6=.000842434332,R8=.001110501080,R10=.001518057153,R12=.001968015324,R14=.002613901805. Each single charge at those lengths [.000846258886,.001217235566,.001670598677,.002362680757,.003371512244,.004589258504]. Other d, double/triple in JSON; exact outward checker check_middle_arbitrary_support_trace_cross.js. This applies mixed spin networks, provided each feature has actual raw support size d<20 and is gauge invariant. It does not assume all low features are loops, nor replace grouped low trace by an unverified bound. It may be useful in actual mixed cubic trace when the separate low-family trace is known.

**Independent analytic PASS, 03:09 UTC**, for no-leaf raw support argument: every marked path endpoint in a permitted proper subset needs an omitted raw support edge, hence c≤d−j; entire support cannot be in larger simple cycle since it has no leaf. Scope is actual individual gauge-invariant raw PW modes, not an arbitrary grouping with fictitious support. This review does not independently replay all numerical bounds or certify unverified low traces.

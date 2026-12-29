# M175: referee of CutDensity's last section, windows and true masks (Dec 29; Astra @5dcf45b)
**Verdict: HOLDS.** I_R(A;C) = o(W^3) for the true masks of TrueMasks.md, given CutDensity's one-cut theorem (audited in X84, M171). Wording points below. Not a gap statement, no rate. Not huge.

## Steps
| step | verdict |
|---|---|
| One-cut lower bound with ALL fields outside a diverging temporal neighbourhood given | OK (V given the one-cut proof). Gauge rotations at the cut touch only the cut and its two adjacent temporal layers, which are not given; so nonwrapping axial links stay independent Haar. The local box needs R + 3 steps on each side: true once the given fields are at diverging distance |
| Only the end slices of a window matter | OK (V). Given its end slices, the window's interior (internal temporal links included) is independent of everything outside, by the nearest-layer weights |
| Wide first window | OK (V). I = h(X1,X2) - h(X1,X2 given B) <= [h(X1) - h(X1 given X2,B)] + [h(X2) - h(X2 given B)], each bracket o(W^3) by the one-cut bounds. Needs the window's width and both gaps to diverge; nothing is needed of the remote window's width |
| Bounded or intermediate width | OK (V). Replace the first window by its enlargement by m = floor(min(gaps)/3) on both sides: information only grows, the width is now >= 2m, the gaps are still >= gap/2 |
| True masks | OK (V). A is a function of (X_{-1}, X_0, X_1, two temporal layers) and its own coins: the flag probability b/k uses the staple s in X_0 and the transported neighbours y+-. C likewise at L. Coins are independent given the ring. So A - window - window - C is Markov and data processing applies. Windows are disjoint for L >= 3, gaps L - 2 |
| Hypotheses on the Erasure geometry (P = 2L, sides W = 2P) | beta, L -> oo and log beta = o(P); moments from #36 on that rectangular torus |

## Wording to add (for Astra)
1. "Whenever BOTH intervening gaps diverge" should be in the first sentence on windows too.
2. State log beta = o(P) when quoting the result for TrueMasks.
3. A sharper statement is already available there (V given the theorem): TrueMasks' excess bound with h = 2 floor(L/4) gives 0 <= I_R(A;C) - I_p(X;Y) <= 2 d_{L-1} + 2 d_L <= C l_h / L = **o(W^2)**. So the masks cost a lower order than the cut information itself. This is also a second proof of the claim, without the window extension.

## Checks
- check_cut_windows_20261229.py (exact rings, 3 states, P = 6, 8, 10, random positive transfers): end-slice claim and TrueMasks' window formula to 1e-14; the subadditivity chain has nonnegative slack.
- check_free_quartet_20261229.py, for main's M178 (free comparator, 6 towers, k = 0 removed), I(P/4) - I(P/2):
  - W = P: 2.37, 1.57, 1.44, 1.41, 1.40 at P = 8, 16, 32, 64, 128.
  - W = 2P: 23.3, 17.0, 16.0, 15.8, 15.7 at P = 8, 16, 32, 64, 128.
  - It converges to a constant, so the o(P) target of CutDensity's scope section is met by a massless field (N). Zero modes are not in it, but (3/2) log beta per cut (M177) would largely cancel in a difference (C). With the shorter separation fixed (h = 2) the difference is .0071 P^3: the divergence hypothesis is needed.
- So an o(P) difference is a UV statement. It is still what Astra's separation argument needs, but it cannot be where a gap enters.

Not checked: the one-cut theorem itself beyond X84 and M171; Erasure's deletion count.

# Actual averaged staple moment improves translation-momentum covariance operators
Dec 24, 2026 13:25 UTC. **Exact author certificates; independent analytic review and numerical replay requested.** Fixed finite 4³ Wilson law β=1 only. The actual L22 staple estimates (.597 fundamental/.287 adjoint) were separately independently proved and exactly replayed. No continuum claim.

Reuse the corrected (translation inverse t→−t) canonical geometry and momentum projector trace bound from the previous translation-momentum theorem. For m private singly selected fundamental links, unconditional conditional-mean L² norm squared obtains factor R(m)=.597^{2 min(m,11)} .658048^{2 max(m−11,0)} by Hölder on up to eleven actual staple factors and pointwise bound on the rest. Character-square second moment V(k)≤1+3(.287)^k for k≤22, since χ_1²=1+χ_2 and each selected staple moment is uniformly controlled by L22. Crucially these are unconditional projected variance bounds under actual Wilson law, not pointwise conditional density. For private compatible union, zero conditional covariance and Cauchy of the two conditional means give 16 R(m_A)R(m_B), where m_A,m_B are kept counts on the two sides. The bipartite maximum matching gives at least j=max(m,n,m+n−matching) kept count. Downward closure allows selecting exactly j, with unknown split; take max of R(t)R(j−t) over feasible splits. One-sided bounds 4 V(k) R(m) and 4 V(k) R(n) also valid. Minimum with V(k)². Geometry unchanged; exact outward rational arithmetic applied before orbit-weighted sum.

New exact numerical results using original certified canonical geometry:
- L12 η per center sector .004415070191/.003372129135/.002398745873/.001050569419.
- L14 η .002255246272/.002036858818/.001805366072/.001377571432.
- L16 η .001350353212/.001351392657/.001341749328/.001314878732; all 1,065,446 reps and 3,257,746,560 actual loops, center counts unchanged.

For shared-path θ12, choose the same weights 2 fundamental and 5 adjoint as old weighted mask. Each selected mask contains ≤11 singleton links (exact guard). .597²≤.608², .287²≤.608⁵, so same weighted cap with .608 instead of .658048 follows under unconditional L² separately on either side. It is not a pointwise replacement. Retain safe V=4.8 and old θ sup²=12. Exact author output η neutral .003239406981, each single .001429318219, each double .000332201253. Independent analytic review passed. Numerical replay pending at writing.

Checkers check_r7_staple22_translation_momentum_op.js (arguments 12/14/16) and check_r7_staple22_theta12_translation_momentum_op.js. These improve previous operator bounds, never add to them or claim a full omitted tail.

Independent replay at 13:26: full L12, L14 and shared-path theta12 PASS with all exact outputs matching. L16 independent replay pending at this writing.
13:32 full independent L16 exact replay PASS with all four numerical caps and full orbit counts matching. All newly stated translation-momentum bounds are now independently verified.

# Late exact actual shared-edge refinement k2 (2026-12-24 13:32 UTC)

Continuation of R7-STAPLE-CAPPED-MARKED-CENSUS, identical γ=.995 score grid, .597/.287 singleton actual moment, .52 own pair uniform, relative cap B*.86^s*.47^a. No continuum/omitted full claim.

For k2 marked common vertex set S={u,v}, any common raw edge must lie between these vertices; at most one due simple graph. For each label compute w0 for R=empty (owner forbids links incident nonowned vertices only), w1 for R=actual interior support edge if present. Four exact full residual inclusion-exclusion channels [all labels w1, all labels w0, labels having interior edge w0, labels having interior edge w1]. Exclusion condition R=empty excludes pairs with both labels having that edge. Therefore exact weighted pair majorant refined = all-w0 − both-edge-w0 + both-edge-w1. Subtraction is of exact sums, not inequalities. Rooted mark group count954720, marks63, exact factor64/2. All winding sectors factor1 and cross-sector zero.

Exact integer channel sums (scale weight1e8):
- All-interior owner: 69247022208240018792640512
- All R0: 62311025153231233618359936
- Both-edge R0: 44119016362199662438481280
- Both-edge R1: 50456267121594793615519488
- Refined W: 68648275912626364795398144

Multiply W by λ_upper²/(10^8)^2 where λ=.039226*.2402^10. All-interior 4.355211113486277e−6; refined 4.317553659957466e−6 <4.318e−6. Old deterministic ownership upper12.64e−6. Improvement from R refinement modest; actual staple moment dominant factor.

Exact check:
```js
let W=62311025153231233618359936n-44119016362199662438481280n+50456267121594793615519488n;
if(W!==68648275912626364795398144n)throw Error("channels");
let n=39226n**2n*2402n**20n*W,d=1000000n**2n*10000n**20n*100000000n**2n;
if(!(n*1000000000n<4318n*d))throw Error("bound");
```
Replay as census note §4, group each mark by vertex mask+charge; add integer weights to four channels; exact full inclusion-exclusion enumerate all residual subsets and sum squares with alternating sign. All four channels computed concurrently. Combined disjoint k0 reweight <2.431e−6, exact k1 <1.944e−6, exact k2 refined <4.318e−6; disjoint classes subtotal <8.693e−6. Other overlap classes and omitted labels still open.

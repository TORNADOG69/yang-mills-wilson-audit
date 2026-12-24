# Full row10 marked-score reweight via actual-neighbor radial attenuation (2026-12-24)

**Partial finite beta1 4³ Wilson, all row10 self blocks covered by bound, still too large for full omitted-tail target.** Old exact ownership weights: k1–3 from R7-STAPLE-CAPPED-MARKED-CENSUS and R-refined-late, k4–7 exact high marks .499 pair from late note. Old masks per-assignment min(D actual singleton .597/.287 and own pair .52 low k or .499 high k, B relative .86^s*.47^a). Geometric mean over odd q and all 2^k owner choices, all-interior exclusion. New same optimization and score grid γ=.995 with actual-neighbor certified conservative constants .578/.281, .499 own pair mean, relative B*.86^(s+p)*.47^a (new pair relative cap). Both types all q/owner per-assignment min. New score <=old, so integer weight w_new<=w_old, exact scale1e8.

## Exact ratio marked correction

For each rooted mark S size k and each label containing S, compute qbin=ceil(200*w_new(S)/w_old(S)), integer0..200; check qbin*w_old>=200*w_new using exact integer products. Thus w_new≤(qbin/200) w_old. Group by mark S, winding sector χ, ratio bin; aggregate old weights integer. For every pair with exact vertex intersection S, product ratio ≤cut²/200² +(q_i q_j−cut²)_+/200². First term uses exact old weighted pair W_old for this k (all-interior k2 rather than slightly better R-refined, so same scoring scheme). Excess upper by all same-χ pairs having this mark S, even if their true vertex intersection is larger; positive, no subtraction of bounds. Compute exact histogram pair product matrix for each rooted S and χ (bin pairs symmetric, offdiagonal double). Combine marks with64/k factor, assert divisibility. Then minimize cut on integer0..200, exact. This avoids residual vertex subset incidence entirely. All mask legality and score grid as prior. No cap pair η ambiguity: new relative per-assignment .86 also applies own fundamental pairs by conditioning x|y.

Results (all exact author replay):
k | rooted marks | (mark,χ,bin) entries | cut | W_new upper scaled by extra200² | HS² upper
1 |1|127|165|850502307635323354069352677632|1.337283894721149e−6
2 |63|6200|168|1977135996493548983610353645568|3.1087418600138102e−6
3 |1908|115263|172|2934938341703694843732608455680|4.614738538772824e−6
4 |25320|1324079|184|5561204351767930554688706916864|8.744137374006047e−6
5 |159155|4265580|187|6226210740344117932048190131200|9.789757503835163e−6
6 |521466|7482870|190|6032221170627164334464335823616|9.484738781372625e−6
7 |946715|7478569|194|3135784128896340645889223373312|4.9305376073045475e−6

Multiply W by lambda_upper²/(100000000*200)^2, lambda=.039226*.2402^10. Include prior disjoint bound<2.431e−6 and k>=8 PSD<4.053e−6. Total all row10 ordered pairs <4.85e−5. This improves previous complete bound5.573e−5 but still exceeds full omitted-tail target. No inference on actual lower bound.

Exact rational guards:
```js
for(let[W,T]of [[850502307635323354069352677632n,1338n],[1977135996493548983610353645568n,3109n],[2934938341703694843732608455680n,4615n],[5561204351767930554688706916864n,8745n],[6226210740344117932048190131200n,9790n],[6032221170627164334464335823616n,9485n],[3135784128896340645889223373312n,4931n]]){
 let n=39226n**2n*2402n**20n*W,d=1000000n**2n*10000n**20n*(100000000n*200n)**2n;
 if(!(n*1000000000n<T*d))throw Error("bound");
}
```

Replay modification to capped census:
- two rates tables old as above depending k<=3, and new score min(D*.578^(2s)*.281^(2a)*.499^(2p), B*.86^(s+p)*.47^a). Exact gamma-grid decrement and best mask subset DP separately. Each canonical mark S get old/new weight via same geometric average and exact ceil. qbin=Math.ceil(200*wnew/wold); assert qbin*wold>=200*wnew.
- Aggregate mark maps with keys (χ*201+qbin), old weight sums as safe integer Number (<9e13), convert BigInt products.
- For each mark map split by χ, form unordered bin pairs i<=j, product weights times 2 if unequal indices; add into matrix[min(qi,qj),max(qi,qj)].
- After all rooted marks, exact factor64/k on every matrix entry. For each cut c=0..200 compute correction sum matrix[i,j]*max(i*j-c*c,0), W=Wold*c²+cor. Min. For k4 old exact W landed after matrix replay, so applied later to saved sparse matrix.
No pairwise support enumeration needed. 

Next: actual all-mid-overlap direct computation with latest stronger polynomial radial constants .5755/.274 (author exact), or R refinement for k3+, but observed local reweight reduction still modest in k4–7 because correction counts all overlapping supersets. Genuine linked spatial correlation/conditional staple product improvement may be required beyond this. 

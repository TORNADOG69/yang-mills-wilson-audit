# Count-specific actual-neighbor singleton marked reweight (2026-12-24)

**Finite actual 4³ beta1 row10 only.** Partial overlap classes, no full omitted-tail or continuum claim. New count-specific fundamental/adjoint singleton norms from polynomial radial dual p1..11; own pair mean .499 L22 (conservative vs newer .490 table), relative pair η=.86. For selected mask with a adjoint singleton, s fundamental singles, p own fundamental pair, b=a+s+p selected blocks <=11. Use singleton effective constants indexed b:
fund=[.539,.539,.545,.550,.555,.560,.564,.567,.571,.574,.576];
adj=[.216,.228,.239,.246,.252,.257,.262,.266,.269,.272,.274].
For b=11 fundamental conservative independently certified .576, adj .274 author exact polynomial. Score min(D*r_f(b)^(2s)*r_a(b)^(2a)*.499^(2p), B*.86^(s+p)*.47^a). Conditional-mean L², joint Hölder across blocks. Rate grid γ=.995 exact as previous. Old score tables unchanged (.597/.287, .52 pair k<=3, .499 k>=4, relative cap ηpair=1). For each mark, ratio rounded up to qbin/200, positive excess correction all pairs sharing same mark; exact old full residual marked W per k. Same R7-STAPLE-CAPPED-RADIAL-REWEIGHT method, no full new incidence.

Exact current classes:
k | rooted marks | entries | cut | W scaled extra200² | cross HS² upper
1 |1|276|121|472674556481147392832391121152|7.432079444724223e−7
2 |63|12899|127|1170539333880621100453170220032|1.8404928302762005e−6
3 |1908|259098|135|1866097368101599426206996765696|2.934150717688362e−6
7 |946715|11197438|179|2738676845785326232260978465024|4.306147562253039e−6
All-interior ownership (not R-refined k2), exact selection/cap check. Same winding sector only. Exact guards multiply lambda_upper²/(100000000*200)^2:
```js
for(let[W,T]of [[472674556481147392832391121152n,744n],[1170539333880621100453170220032n,1841n],[1866097368101599426206996765696n,2935n],[2738676845785326232260978465024n,4307n]]){
 let n=39226n**2n*2402n**20n*W,d=1000000n**2n*10000n**20n*(100000000n*200n)**2n;
 if(!(n*1000000000n<T*d))throw Error("bound");
}
```
k0 prior disjoint 2.431e−6 + current k1–3 subtotal <7.951e−6. k4–6 pending. New own pair count-specific .482–.490 not yet included; future exact direct marked recompute may improve further.

Replay same capped radial reweight note algorithm, replace new rates formula by count-specific table and cap above. No changes to geometry/ratio correction. 

Late exact k6 ratio correction completed: rooted marks521466, entries12886458, sparse matrix2242, cut166, W=4760993390107947095076118051584 (ratio scale200), HS² upper 7.485928875568842e−6 <7.486e−6. Exact guard:
```js
let W=4760993390107947095076118051584n,n=39226n**2n*2402n**20n*W,d=1000000n**2n*10000n**20n*(100000000n*200n)**2n;
if(!(n*1000000000n<7486n*d))throw Error("k6");
```
k5/4 still running at this checkpoint.

Late exact k5 ratio correction completed: rooted marks159155, entries7809560, sparse matrix2286, cut157, W=4528613307826544802374764161024 (ratio scale200), HS² upper 7.1205469845391695e−6 <7.121e−6. Exact guard:
```js
let W=4528613307826544802374764161024n,n=39226n**2n*2402n**20n*W,d=1000000n**2n*10000n**20n*(100000000n*200n)**2n;
if(!(n*1000000000n<7121n*d))throw Error("k5");
```
k4 final pending.

## Complete final k4 and all row10 upper

k4 ratio correction completed: rooted marks25320, entries2296314, sparse matrix2494, cut149, W=3772917800910801825913892002560, HS² upper 5.932332182957617e−6 <5.933e−6. Exact guard as other rows. This completes count-specific singleton reweight k1–7.

All row10 ordered pairs partitioned by exact common vertex count:
```
k0: <2.431e−6 (prior actual-staple disjoint reweight, conservative)
k1: <.744e−6
k2: <1.841e−6
k3: <2.935e−6
k4: <5.933e−6
k5: <7.121e−6
k6: <7.486e−6
k7: <4.307e−6
k>=8: <4.053e−6 (exact PSD fallback)
```
Total **<3.6851e−5** (author numerical sum of rational uppers 3.6846553735e−5). This improves previous complete row10 upper4.85e−5 and earlier5.573e−5, but still exceeds full omitted-tail budget before other labels/cross families. All are upper bounds, not actual lower obstruction; no mass-gap claim.

New own pair count-specific .482–.490, latest stronger mixed moment .719, exact R-refined higher k, and direct fully new capped incidence (rather than positive all-pair ratio correction) have not been integrated. Actual linked covariance/control beyond local masks remains likely necessary to close unrestricted omitted tail.

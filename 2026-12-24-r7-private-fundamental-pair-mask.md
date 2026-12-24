# Actual Wilson independent block masks: adjacent private fundamental pair (2026-12-24)

**Proved finite 3D beta=1, actual normalized conditional law.** Scope: two distinct raw links that share exactly one plaquette, both carrying fundamental-band factors in a scalar network product. Other raw links conditioned; each has three other plaquettes. On 4³ periodic graph any distinct pair shares at most one plaquette. No physical-scale assertion.

## 1. Exact two-link quaternion moment

After absorbing orientations and frozen neighboring links, the conditional density on x,y in S³ relative to Haar is

rho(x,y) ∝ exp(h·x + g·y + x^T R y), |h|,|g|<=3, R orthogonal.

Indeed every plaquette trace is linear in a raw quaternion coordinate and the common plaquette is bilinear with orthogonal coefficient (SU2 multiplication, inversion, real inner product); other three staples sum to h or g. Rotate x so R=I without changing norm. Conditional Euler mean given y:
E[x|y] = A(k)(h+y), k=|h+y|<=4, A(k)=I2(k)/(k I1(k)), continuous A(0)=1/4. Define Z_d(k) normalized spherical partition function on S^{d-1}. Identity A(k)Z_4(k)=Z_6(k)/4 follows Bessel series. Let ν be positive y-law obtained by weighting its marginal by A(k) and normalizing. Then ν density ∝ e^{g·y} Z_6(|h+y|). The Z_6 factor equals integral over S⁵ with h+y embedded in first four coordinates. Thus ν is a positive mixture of vMF y-laws on S³ of field g+z_{1:4}, each norm<=4; weights include the actual normalized partitions. Consequently m=Eν y, Q=Eν yy^T, |m|<=r1(4)<.659 and

Q >= q I + α m m^T, q=.164, α=.66.

Indeed each vMF second moment is ((1-r2(k))/4)I+r2(k) vv^T. r2(4)<.342 by Bessel series, r2 monotone. Moreover r2(k)>=(2/3)r1(k)^2: write I_j(k)=(k/2)^j F_j(k)/j!, F_j=sum_{l>=0}(k²/4)^l/(l!(j+1)...(j+l)); each positive summand log-convex in j, therefore F1 F3>=F2². Thus I1 I3/I2²>=2/3. Average the vMF rank-one matrices and use Jensen.

Original conditional E[x y^T] = E[A(k)] (h m^T + Q). Since ν weighted by A(k), E[A]=1/Eν[1/A]. From recurrence 1/A(k)=4+k I3(k)/I2(k) >=4+c k², c=.129; I3/(k I2) decreases using (1-I4/I2)/6 and adjacent Bessel-ratio monotonicity; at k=4 value .12991191879>.129 by exact series. Hence
E[A] <= [4+c(H²+1+2H x0)]^-1,
H=|h|, M=|m|, x0=h·m/H (choose any |x0|<=M at H=0).

## 2. Uniform nuclear norm <.52

Write Q=qI+αmm^T+Q', Q' PSD trace 1−4q−αM². Triangle inequality gives
||hm^T+Q||_* <= 1−4q−αM² + ||qI+(h+αm)m^T||_*.
On the two-dimensional span of h,m, the latter is rank-one perturbation of qI. Two untouched singular values q; remaining pair sum squared equals M²|h+αm|²+max(0,4q²+4q(h·m+αM²)). This formula follows trace(BB^T)+2|det B| for the 2×2 upper triangular block (and continuity for collinear case). Thus the ratio is bounded by

[1−2q−α M² + sqrt(M²(H²+2αH x0+α² M²)+max(0,4q²+4q(H x0+α M²)))]
/ [4+c(H²+1+2H x0)].

Exact rational interval grid with widths .02 in H,M,x0 proves <.52 throughout H∈[0,3], M∈[0,.659], |x0|<=M. Grid included the slightly larger boxes |x0|<=M_upper, so no holes. Maximum interval upper approximately .519001713. This is a bound on nuclear (sum singular values), not just operator norm.

## 3. Network substitution meaning

For a multilinear scalar function f(x,y) in fundamental-band variables x,y, conditional averaging is contraction of coefficient matrix against E xy^T. A real SVD of this moment writes it as signed/positive linear combinations of unit-quaternion substitutions (u_i,v_i) with sum absolute coefficients <=.52. Therefore conditional mean of arbitrary such f is <=.52 sup|f|. Other raw links frozen; no restriction on their geometry/fields. Singleton fundamental mean similarly <=r1(4)<.659 times substitution, adjoint singleton <=r2(4)<.342 via exact vMF PW mean. If a set of private raw links has conflict graph (edge adjacency means share a plaquette) whose components are singleton or two-edge fundamental pair, their conditional laws given complement factor. Integrate via substitution per component, yielding product of these factors. This includes private pairs from one label or from different supports. For covariance, means product is bounded same way: when a selected pair is split between supports, separate singleton integrations give r1(4)^2<.52; other mask blocks inherited as before. Thus centered covariance <=2 times product attenuation times pointwise evaluation bound. Exact center statement: if means vanish due nonzero winding charge, factor1; different winding sectors covariance zero.

This improves independent singleton masks, but no conclusion on entire D12 cross-support sum yet.

## 4. Exact arithmetic replay (JavaScript, all integers)

Bessel ratios: use I_j(t) first 21 positive terms, tail bounded twice next for 0<=t<=4 by geometric ratio. To check constants compare r1(4)<659/1000, r2(4)<342/1000, I3(4)/(4I2(4))>129/1000 by lower/upper rational interval division. The exact grid below uses all quantities scaled by 1000, no floating point in pass assertion.

```js
let q=164n,R=659n,c=129n,a=660n,d=1000n,f=520n,count=0;
for(let H0=0n;H0<3000n;H0+=20n){
 let H1=H0+20n;
 for(let M0=0n;M0<R;M0+=20n){
  let M1=M0+20n;if(M1>R)M1=R;
  for(let x0=-M1;x0<M1;x0+=20n){
   let x1=x0+20n;if(x1>M1)x1=M1;
   let hxmax=(x1>=0n?H1:H0)*x1,hxmin=(x0>=0n?H0:H1)*x0;
   let D=4n*d**3n+c*(H0*H0+d*d+2n*hxmin); // denom scale 1e9
   let inner=H1*H1*d*d+2n*a*hxmax*d+a*a*M1*M1;
   if(inner<0n)inner=0n;
   let extra=4n*q*q*d**4n+4n*q*hxmax*d**3n+4n*q*a*M1*M1*d**2n;
   if(extra<0n)extra=0n;
   let S=M1*M1*inner+extra; // square-root argument scale 1e18
   let base=(d-2n*q)*d*d-a*M0*M0; // scale 1e9
   let B=f*D-base*d; // scale 1e12
   if(D<=0n||B<=0n||B*B<=S*d*d)throw Error("interval failed");
   count++;
  }
 }
}
console.log("PASS",count); // 168300
```

## 5. Exact D12 row10 compatible-mask and same odd-support aggregate

Scope: degree12 connected labels with exactly one adjoint edge, ten fundamental edges, ten vertices (row10 in highlabel PW forest tail note). There are 278100 rooted labels =1,779,840 global labels. Each is theta (197100 rooted) or dumbbell (81000 rooted). Their unique mode has squared evaluation bound D=12 for theta, 16/3 for dumbbell; actual second moment <=3.187 in both cases. Kinetic λ<=.039226*.2402^10 (exact rational Bessel upper).

For each rooted label choose a mask of its eleven links with induced face-conflict graph matching+isolated vertices; adjoint may only be singleton. A fundamental singleton gives squared attenuation .659²; adjoint singleton .342²; fundamental pair .52². The selection below optimized with conservative pair .56² just to choose feasible masks, but we use stronger .52² to certify totals. Optimization is not needed for correctness: merely verify every chosen mask has legal components. Table fields thetaFlag:adjointSingletonFlag:numberFundSingletons:numberFundPairs, and rooted counts:
```
{"1:1:5:0":12960,"1:1:6:0":4980,"1:1:4:1":4080,"1:1:3:2":7560,"1:1:5:1":7080,"1:1:3:1":18600,"1:1:1:3":1200,"1:1:2:2":5160,"1:1:4:2":360,"1:1:7:0":1200,"0:1:0:3":14640,"0:1:1:2":21840,"0:1:2:2":12840,"0:1:3:1":16560,"0:1:4:1":720,"0:0:7:0":480,"0:1:4:0":1920,"0:0:8:0":4080,"0:1:5:0":960,"1:1:0:2":23160,"1:1:4:0":14640,"1:1:1:2":13200,"1:0:0:4":6120,"1:0:6:0":2880,"1:1:2:1":33600,"1:0:5:1":3840,"1:0:4:2":1320,"1:0:2:3":6600,"0:1:2:1":6240,"0:1:0:2":720,"1:1:1:1":1680,"1:0:1:3":3120,"1:1:3:0":8160,"1:1:0:3":2880,"1:0:3:2":7200,"1:0:4:1":2880,"1:0:5:0":1680,"1:1:2:0":960}
```
Singleton-only table thetaFlag:adjointSingletonFlag:numberFundSingletons:
```
{"1:1:5":24600,"1:1:6":12420,"1:1:4":40680,"1:1:7":1200,"0:1:3":42720,"0:1:4":31320,"0:1:5":1680,"0:0:7":480,"0:0:8":4080,"1:1:2":35040,"1:1:3":67320,"1:0:6":6960,"0:1:2":720,"1:0:5":8880}
```

For global pairs of labels whose chosen masks consist solely of private links and have no face-conflict between masks (so all mask blocks jointly factor), actual centered covariance² <=4 D_n D_m a_n a_m, where a_n is per-mask squared attenuation. The mask may be chosen from a translated rooted label. Each global label can have several rooted-derived masks, but at least one is as good as the average attenuation over its ten roots. Choose such a mask for each global label, using minimum attenuation. Then ∑_n λ D_n a_n is bounded by rooted count factor64/10 (independent of stabilizers). Consequently **sum of all compatible distinct-support ordered Gram HS² blocks <=4(∑_n λ D_n a_n)² <1.675e−5**, exact rational; this sums a larger factorized set, including even incompatible pairs in the numerical upper sum but the inequality itself is asserted only for compatible pairs. Singleton-only masks yield weaker analogous bound <6.4e−5. Note: compatibility is defined relative to chosen masks; no claim every pair admits the same bound. Actual incompatible pairs still open and may dominate.

Another exact subset: same odd raw-edge support (ten fundamental links), different adjoint edge. Rooted odd support multiplicity histogram m:number:
```
{"1":45000,"2":42300,"3":30300,"4":9900,"5":3600}
```
Each odd support includes all ten vertices, so ordered distinct label pairs is ∑m(m−1)*64/10*count=2,926,080 globally. PSD covariance block factorization gives each |G_nm|²<= (λ*3.187)². Therefore this whole same-odd-support distinct-support family contributes <1.87e−8. It may overlap compatible mask family; do not sum as disjoint without taking union bound.

### Replay of row10 masks and odd support

This script is self-contained. Integer label enumeration via NB circuits proof in highlabel PW note §4. Float score merely chooses masks; every candidate verified legal by exact bit operations, final arithmetic rational. Run with Node, no packages.

```js
let N=64,E=192,out=Array.from({length:N},()=>[]),edge=[],eid=Array.from({length:N},()=>new Int16Array(3));
let next=(u,j)=>{let sh=2*j;return(u&~(3<<sh))|((((u>>sh)&3)+1)%4<<sh)};
for(let u=0;u<N;u++)for(let j=0;j<3;j++){let v=next(u,j),e=edge.length;edge.push([u,v]);eid[u][j]=e;out[u].push([v,e]);out[v].push([u,e])}
let conflict=Array.from({length:E},()=>new Uint8Array(E));
for(let u=0;u<N;u++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
 let p=[eid[u][i],eid[u][j],eid[next(u,i)][j],eid[next(u,j)][i]];
 for(let a of p)for(let b of p)if(a!=b)conflict[a][b]=1;
}
let dist=u=>[0,2,4].reduce((s,j)=>s+Math.min((u>>j)&3,4-((u>>j)&3)),0);
let weights=Array.from({length:E},(_,e)=>1n<<BigInt(4*e)),occ=new Uint8Array(E),keys=new Set();
function dfs(u,depth,first,last,key,reps,hi){
 if(dist(u)>12-depth||reps>1||hi>2)return;
 if(depth==12){if(u==0&&first!=last&&reps==1)keys.add(key);return}
 for(let[v,e]of out[u])if(e!=last){let old=occ[e]++;dfs(v,depth+1,depth?first:e,e,key+weights[e],reps+(old>0),Math.max(hi,old+1));occ[e]--}
}
dfs(0,0,-1,-1,0n,0,0);
let pop=new Uint8Array(2048);for(let i=1;i<2048;i++)pop[i]=pop[i>>1]+(i&1);
let r=.659**2,a=.342**2,p=.56**2,hist={},histI={},group=new Map(),nrows=0,modeType={};
for(let key of keys){
 let f=[],adj=-1,vertices=new Set(),odd=0n;
 for(let e=0;e<E;e++,key>>=4n){let n=Number(key&15n);if(n){for(let u of edge[e])vertices.add(u);if(n==2)adj=e;else{f.push(e);odd|=1n<<BigInt(e)}}}
 if(vertices.size!=10)continue;nrows++;if(adj<0||f.length!=10)throw Error("label");
 let v0=edge[adj][0],v1=edge[adj][1],reached=new Set([v0]),change=true;
 while(change){change=false;for(let e of f){let [u,v]=edge[e];if(reached.has(u)&&!reached.has(v)){reached.add(v);change=true}else if(reached.has(v)&&!reached.has(u)){reached.add(u);change=true}}}
 let theta=reached.has(v1)?1:0;modeType[theta]=(modeType[theta]||0)+1;
 let es=[adj,...f],masks=es.map(x=>es.reduce((mask,e,i)=>mask|(conflict[x][e]?(1<<i):0),0));
 let best=1,bestI=1,desc="",descI="";
 for(let mask=1;mask<2048;mask++){
  let a0=mask&1;if(a0&&(masks[0]&mask))continue;
  let n=pop[mask]-a0,pairs=0,valid=true;
  for(let i=1;i<11;i++)if((mask>>i)&1){let d=pop[masks[i]&mask];if(d>1){valid=false;break}pairs+=d}
  if(!valid)continue;pairs/=2;let single=n-2*pairs,val=(a0?a:1)*r**single*p**pairs;
  if(val<best){best=val;desc=[theta,a0,single,pairs].join(":")}if(!pairs&&val<bestI){bestI=val;descI=[theta,a0,single].join(":")}
 }
 hist[desc]=(hist[desc]||0)+1;histI[descI]=(histI[descI]||0)+1;let g=group.get(odd)||0;group.set(odd,g+1);
}
let oddHist={};for(let x of group.values())oddHist[x]=(oddHist[x]||0)+1;
console.log({keys:keys.size,nrows,modeType,hist,histI,oddHist});
```

Final rational sum replay:
```js
let gcd=(a,b)=>b?gcd(b,a%b):a,Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);let g=gcd(a<0n?-a:a,b);return[a/g,b/g]};
let A=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),M=(x,y)=>Q(x[0]*y[0],x[1]*y[1]),P=(x,n)=>{let z=Q(1);while(n--)z=M(z,x);return z},L=(x,y)=>x[0]*y[1]<y[0]*x[1];
let lam=M(Q(39226,1e6),P(Q(2402,1e4),10)),tot=Q(0),totI=Q(0);
for(let[k,n]of Object.entries(hist)){let[th,a,s,p]=k.split(":").map(Number);let z=M(M(Q(64*n,10),lam),th?Q(12):Q(16,3));z=M(z,M(P(Q(342,1000),2*a),M(P(Q(659,1000),2*s),P(Q(52,100),2*p))));tot=A(tot,z)}
for(let[k,n]of Object.entries(histI)){let[th,a,s]=k.split(":").map(Number);let z=M(M(Q(64*n,10),lam),th?Q(12):Q(16,3));z=M(z,M(P(Q(342,1000),2*a),P(Q(659,1000),2*s)));totI=A(totI,z)}
let bound=M(Q(4),P(tot,2)),boundI=M(Q(4),P(totI,2));
let pairs=Object.entries(oddHist).reduce((s,[k,n])=>s+Number(k)*(Number(k)-1)*n*64/10,0),bo=M(Q(pairs),P(M(lam,Q(3187,1000)),2));
if(!L(bound,Q(1675,100000000))||!L(boundI,Q(64,1e6))||!L(bo,Q(187,10000000000n)))throw Error("bounds");
console.log("PASS");
```

## 6. Complete close odd-XOR class, no mask compatibility assumption

For row10, odd support C (ten n=1 links) is an even-degree mod2 graph; its vertices are exactly all ten support vertices. Different labels with same C differ only in chosen adjoint link, already counted §5. For two distinct odd supports, C xor C' has even vertex degrees. If xor degree 4 or 6 then it is necessarily a single simple cycle: decompose into edge-disjoint simple cycles, torus girth4 and bipartite, total <8. On 4³, enumerate all such cycles (including winding, which may make sector mismatch and zero covariance; retaining them only overestimates). To keep C' degree10, the toggled cycle must share exactly half its edges with C.

Rooted odd-support map has 131100 entries and 278100 labels. For each C containing root, toggle each candidate cycle; if C' exists in same rooted map, count m(C)m(C') ordered label pairs. A global pair is counted from each common vertex upon translating to root, so exact total factor64/Vintersect (translation stabilizers cancel). Counts:
- xor4: 240 simple cycles, 768600 rooted C/cycle tests with half overlap. Rooted weighted counts by common vertices: 9→2310120; 10→676800. Global ordered pairs 20759040.
- xor6: 2560 simple cycles, 3679800 rooted tests. Common vertices: 8→7286400; 9→5663520; 10→466200. Global ordered pairs 101548800.

Together with same odd support different labels (2926080 ordered pairs), total close class 125233920. Each block |G_nm|²<=(λ*3.187)² irrespective of mask geometry. Exact rational comparison gives all **distinct-support row10 pairs with |C xor C'|<=6 total <8.001e−7** (upper approx 8.0000778115e−7). This is unconditional actual Wilson, albeit not full distinct support. It may overlap §5 compatible subset.

Replay: use row10 enumeration script §5, add odd support dictionary storing m, vertex bitset vb, list f of fundamental links. For each odd root support, toggle cycles as follows. (Code stand-alone when inserted after §5's edge construction and replacing group accumulation with indicated record.)

```js
// During row10 enumeration, replace group update by:
// let g=group.get(odd);if(!g){g={m:0,vb:[...vertices].reduce((m,v)=>m|(1n<<BigInt(v)),0n),f};group.set(odd,g)}g.m++;
let bits=Array.from({length:E},(_,e)=>1n<<BigInt(e)),vBits=Array.from({length:N},(_,v)=>1n<<BigInt(v));
function popBig(x){let n=0;while(x){x&=x-1n;n++}return n}
let counts=[];
for(let len of [4,6]){
 let cycles=new Map();
 for(let root=0;root<N;root++){
  function walk(u,depth,vb,key,es){
   if(depth==len){if(u==root&&!cycles.has(key))cycles.set(key,es.slice());return}
   for(let [v,e]of out[u])if(v==root){
    if(depth==len-1&&!(key&bits[e])){es.push(e);walk(v,depth+1,vb,key|bits[e],es);es.pop()}
   }else if(v>root&&!(vb&vBits[v])){es.push(e);walk(v,depth+1,vb|vBits[v],key|bits[e],es);es.pop()}
  }
  walk(root,0,vBits[root],0n,[])
 }
 let inv=Array.from({length:E},()=>[]);for(let [key,es]of cycles)for(let e of es)inv[e].push(key);
 let hist={},tested=0;
 for(let [C,rec]of group){
  let seen=new Set();
  for(let e of rec.f)for(let cyc of inv[e]){
   if(seen.has(cyc))continue;seen.add(cyc);if(popBig(C&cyc)!=len/2)continue;tested++;
   let other=group.get(C^cyc);if(!other)continue;
   let v=popBig(rec.vb&other.vb);hist[v]=(hist[v]||0)+rec.m*other.m;
  }
 }
 let total=Object.entries(hist).reduce((s,[v,n])=>s+n*64/Number(v),0);counts.push(total);console.log({len,cycles:cycles.size,tested,hist,total});
}
if(counts[0]!==20759040||counts[1]!==101548800)throw Error("counts");
// Using §5 rational functions and lambda bound:
let close=M(Q(counts[0]+counts[1]+2926080),P(M(lam,Q(3187,1000)),2));
if(!L(close,Q(8001,10000000000n)))throw Error("close bound");
```

## 7. Whole vertex-disjoint row10 class by global parity and weighted Bonferroni

**PROVED unconditional bound for every pair of row10 labels whose raw vertex supports are disjoint: total ordered cross Gram HS² <1.637e−5**. Does not require pair compatibility of §5's independent choices. Still does not cover overlapping vertices/far odd-XOR.

For any q∈{001,010,100,111}, restrict eligible edges in direction i to those whose sum of transverse coordinates modulo2 equals q_i. Opposite parallel edges of any plaquette have opposite parity, so cannot both be eligible for fixed q. If two supports have disjoint vertex sets, perpendicular face-neighbor edges cannot occur between them (perpendicular sides share vertex). Hence masks chosen separately from each support within same q are always jointly compatible and private. Use induced singleton/pair masks as before. Let a_n(q) be chosen squared attenuation. For fixed q covariance² ≤4 D_n D_m a_n(q)a_m(q); if nonzero winding charge, means vanish so factor1, and unequal winding charges have exactly zero covariance by one-form center symmetry. Min over four q upper bounds via geometric mean:
a_n=(product_{q odd} a_n(q))^(1/4), and pair attenuation <=a_n a_m.

The set of odd q choices is invariant under translating the 4³ torus, because translation changes q by the vector of transverse coordinate parities, with even total parity. Thus choosing best feasible mask attenuation numerically over candidates for each q produces translation-invariant geometric mean (verify all 72 possible score exponent triplets have distinct exact rational values and numerical sorting agrees; actual replay checked). In case of tied masks with identical exponents scores same. Round each resulting a_n UP to integer t_n/10^8, exact fourth-power rational inequality checked for all 45 encountered exponent triples. Weighted integer w_n=t_n times (3D_n), where 3D_n=36 theta and 16 dumbbell. Kinetic λ same for all row10 labels, weighted sum later scales by λ²/(3*10^8)^2.

For fixed winding sector χ define S_k=∑_{|T|=k} (∑_{n:T⊂V_n, charge χ} w_n)^2. S_0=(∑_n w_n)^2. Pair disjoint indicator <= ∑_{k=0}^6 (-1)^k binom(|V_n∩V_m|,k) by binomial alternating partial sum (even stopping gives nonnegative when overlap>0). Thus sum ordered weighted disjoint pairs <=∑_{k=0}^6 (-1)^k S_k. Translation invariance gives S_k for k>=1 by rooted sets T containing origin and factor64/k (not 64/10 here). For a fixed rooted T, all labels containing T belong to rooted enumeration and must not multiply separately by 64/10. For S_0 only use 64/10 factor. Winding charge unchanged under translation. Exact integer replay checked divisibility of all factors.

Rooted labels count 278100; grouped by vertex bitmask+charge into 106080 groups. Winding sectors 0,1,2,4,3,5,6,7; last absent. Cubic symmetry gives equal single-bit sectors and equal two-bit sectors. Rooted sums of w_n for χ=0,1,3 are respectively 5688111012000, 2924944276480, 588097640800. Exact S_k columns sector0, representative single bit1, representative double bit3:

```
0 1325244698002868803338240000 350425047880217013501558784 14166377886290977777254400
1 2070694840629482505216000000 547539137312839083596185600 22134965447329652776960000
2 2221773255187795662301741056 655942245419500736934371328 29433864663161330421202944
3 1649584364234698445557186560 537128847613056946024628224 26270613544684955563040768
4 899645284083857663615901696 313401022313509103932407808 16491958311832988597530624
5 359619839717525379731349504 130485378900305027332947968 7467982185269656495030272
6 105902840525238672392429568 39098649921783093061664768 2469769345137101286510592
```
Final sector-weighted bound numerator W=4∑(-1)^k S_k(0)+3∑(-1)^k S_k(1)+3∑(-1)^k S_k(3) =2341874165086058955746230272. Multiply exact λ_upper²/(300000000)^2. Exact integer guard:
```js
let W=2341874165086058955746230272n;
let num=39226n**2n*2402n**20n*W,den=1000000n**2n*10000n**20n*300000000n**2n;
if(!(num*100000000n<1637n*den))throw Error("bound");
```
Numerical upper 1.636549536703485e−5; sixth-order Bonferroni correction significantly sharper than zero-order factorized sum or fourth order (2.54782734e−5). This class may overlap §5's compatible class, cannot assume disjointness; §6 close-XOR class cannot have disjoint vertices because 8+ shared fundamental edges.

### Reproduction modification to §5 mask checker

Use edge=[u,v,j] (j axis), vertex collection only first two fields. Define parity[e]=sum_{i≠j}(u_i mod2) mod2, charge[e]=1<<j if u_j=3 else0. Winding χ xor over fundamental edges f. For each rooted label replace mask loop with four odd q loops, restrict mask subset of eligible bits; use score .52² for pair now. Capture counts da,ds,dp of chosen adjoint singleton, fundamental singletons, fundamental pairs. Sum into A,S,P over four q. Let exact rational num=342^(2A)*659^(2S)*52^(2P), den=1000^(2(A+S))*100^(2P). Approximate integer root t=ceil(1e8*((.342²)^A*(.659²)^S*(.52²)^P)^.25)+1, certify t^4*den >= num*10^32. Then w=3D*t integer. Aggregate groups by (vertex bitmask,charge); code core:

```js
let keyv=(vb<<3n)|BigInt(chi), w=t*BigInt(theta?36:16);
let g=vgroup.get(keyv);
if(!g){g={vb,chi,w:0n,vs:[...vertices].filter(v=>v!==0).sort((a,b)=>a-b)};vgroup.set(keyv,g)}
g.w+=w;tot[chi]+=w;
// After all 278100 rooted labels:
let sums=[tot.map(x=>(x*64n/10n)**2n)];
if(!tot.every(x=>x*64n%10n===0n))throw Error("translation invariant");
for(let k=1;k<=6;k++){
 let table=new Map();
 for(let g of vgroup.values()){
  let vs=g.vs;
  function rec(start,left,key){
   if(!left){let z=(key<<3n)|BigInt(g.chi);table.set(z,(table.get(z)||0n)+g.w);return}
   for(let i=start;i<=vs.length-left;i++)rec(i+1,left-1,key|(1n<<BigInt(vs[i])));
  }
  rec(0,k-1,1n);
 }
 let s=Array(8).fill(0n);for(let [key,v] of table)s[Number(key&7n)]+=v*v;
 let global=s.map(x=>{if(x*64n%BigInt(k))throw Error("pair translation");return x*64n/BigInt(k)});
 sums.push(global);
}
let partial=Array.from({length:8},(_,chi)=>sums.reduce((z,row,k)=>z+(k%2?-row[chi]:row[chi]),0n));
let W=partial.reduce((z,x,chi)=>z+x*BigInt(chi?1:4),0n);
if(W!==2341874165086058955746230272n)throw Error("replay");
```

### Next concrete task

Exactly one common vertex v: for each parity q, remove every selected block incident to v from either n or m (make v owned by the other); because all remaining adjacent perpendicular cross conflicts require v, this ensures compatibility, and no shared edge exists if only one shared vertex. Choose min of two ownership costs, bound by geometric mean, then geometric across odd parity q. This yields marked-vertex weight D_n sqrt(a_n a_n^forbid-v). Translation-invariant root at v, sum pairs with no other common vertices by same Bonferroni incidence argument on remaining 9 vertices. General k common vertices: assign each shared vertex to one support and forbid incident blocks on other (a shared raw edge may be discarded in both if endpoints assigned opposite, or one remains nonprivate if both assigned same; separately forbid any shared edges). Exact general k assignment and arithmetic remain open. Other prospects: close XOR size8/10, or use conditional pairs across supports instead of dropping conflicts. No full D12/omitted-tail result.

The finite score-order check used for §7 translation invariance (72 feasible exponent triples, all strict):
```js
let arr=[];
for(let a=0;a<=1;a++)for(let p=0;p<=5;p++)for(let s=0;s+2*p<=10;s++){
 let f=(.342**2)**a*(.659**2)**s*(.52**2)**p;
 let num=342n**BigInt(2*a)*659n**BigInt(2*s)*52n**BigInt(2*p),den=1000n**BigInt(2*(a+s))*100n**BigInt(2*p);
 arr.push({a,s,p,f,num,den});
}
arr.sort((a,b)=>a.f-b.f);
for(let i=1;i<arr.length;i++)if(arr[i].f===arr[i-1].f||arr[i-1].num*arr[i].den>=arr[i].num*arr[i-1].den)throw Error("ordering");
if(arr.length!==72)throw Error("count");
```
This guarantees geometry-independent exponent selection even if several candidate masks attain the same score: their exponents must be identical. All exact numerical constants in §1 were separately checked by 21-term rational Bessel bounds (r1(4)<.659, r2(4)<.342, I3(4)/(4I2(4))>.129), and §2 interval checker independently replayed PASS.

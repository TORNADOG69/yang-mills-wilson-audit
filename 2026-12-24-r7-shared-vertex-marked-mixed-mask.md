# Actual D12 shared-vertex marked masks, mixed-pair covariance (2026-12-24)

**Finite 4³ beta=1 Wilson only.** Continues actual row10 theta/dumbbell degree12. No continuum claim. Earlier file private-fundamental-pair-mask proves within-label adjacent pair mean nuclear<.52, singletons .659 fundamental, .342 adjoint. New proof below targets overlaps and repairs conservative covariance factor.

## 1. Factor-one covariance for mutually private independent masks

If selected raw-link blocks each belong entirely to one support and no selected link occurs in other support, and no plaquette meets selected links from two distinct blocks, then selected block conditional law given complement factors. Consequently F_n,F_m conditionally independent even if their unselected raw supports overlap. Total covariance equals covariance of their conditional means. Cauchy–Schwarz bounds it by square root of their conditional-mean second moment products, no factor2. Uniform substitution bounds applied to each mean yield covariance amplitude <=sqrt(D_nD_m) product of all selected block attenuations. This repairs prior conservative neutral factor4 in squared aggregate. No change if center-charged.

Previous exact compatible-mask aggregate divided by4 gives <4.187e-6. Previous whole vertex-disjoint geometric-parity Bonferroni with all sectors factor1 replaces W with 923873065431895542314901504; exact λ_upper²/(300000000)^2 times W <6.457e-6 (approx 6.4562138297e-6). Close odd-XOR bound unchanged.

## 2. Actual two-link mixed conditional covariance attenuation

Two private fundamental links x,y sharing one plaquette, x occurs only in n and y only in m. Given complement, after quaternion rotations conditional density ∝exp(h·x+g·y+x^T R y) |h|,|g|<=3, R orthogonal. Use R=I WLOG. Let F(y)=E[x|y]=∇log Z4(h+y). Its Jacobian is vMF covariance: perpendicular eigen A(k)=r1(k)/k<=1/4, radial eigen r1'(k)=A+kA'<=A because A=(1−r2(k))/4 decreases. Also nonnegative via covariance. Therefore F globally 1/4-Lipschitz on R⁴. Define means uvec=Ex,vvec=Ey, lengths u,v<=r1(4)<.659 (each is mixture of conditional vMF), C=Cov(x,y)=E[(F(y)−Ex)(y−Ey)^T]. Nuclear norm bound from rank-one integration + Cauchy:
||C||_*<=sqrt(Var(F(y)) Var(y)) <= (1/4)Var(y)= (1/4)(1−v²).
Second inequality uses IID pair variance identity + Lipschitz. Symmetric x argument gives c:=||C||_* <=(1/4)(1−max(u²,v²)).

For multiple independent selected mixed-pair blocks (each a fundamental pair, all block-to-block face conflicts absent), plus same-label private blocks, condition complement. Uniform same-label block factors s_n,s_m and evaluation sqrt(D_nD_m) can be pulled outside. Each pair joint moment is rank-one mean product U_i=uvec_i vvec_i^T plus C_i. The conditional covariance of network functions is expansion of tensor product ∏(U_i+C_i)−∏U_i, over all nonempty subsets J of mixed pairs. SVD substitution gives bound by ∑_{J != empty} ∏_{i∈J} c_i ∏_{i∉J}u_i v_i, pointwise in complement.

External covariance of conditional means bounded by Cauchy and then arithmetic mean:
|Cov(E[F_n|ext],E[F_m|ext])| <= sqrt(D_nD_m) s_n s_m (E (∏u_i)^2+E (∏v_i)^2)/2.

For each nonempty J product over complement of u_i v_i <= [∏_{i∉J}u_i²+∏_{i∉J}v_i²]/2 by scalar AMGM. Add empty term external bound. Entire actual covariance amplitude therefore <= sqrt(D_nD_m) s_n s_m E[ (∏(u_i²+c_i)+∏(v_i²+c_i))/2 ] <= sqrt(D_nD_m) s_n s_m (1/4+(3/4)*.659²)^{#mixed pairs}. This constant is .57571075<.576. This handles all winding sectors, no factor2 and no assumed independence of exterior. Same-label pair cost .52, singleton .659/.342. Important: mixed covariance attenuation .576 is not raw mean bound and not asserted same-label pair.

## 3. Marked common-vertex strategy (pair-factorized, no owner split)

Let exact common vertex set S=V_n∩V_m. Use common odd directional parity q∈{001,010,100,111}: allowed link i iff transverse coordinate sum mod2=q_i. Then no selected opposite parallel plaquette sides globally. For each support separately choose private candidate mask with induced face-conflict graph isolated vertices and disjoint two-edge fundamental pairs. Further impose:
- no selected link with BOTH endpoints in S (ensures private, since shared raw link endpoints both in S);
- no selected adjoint touching S, and no selected same-label pair touching S (entire paired block endpoints avoid S);
- each vertex of S has at most one selected incident fundamental singleton.

Then any cross-support face conflict is perpendicular at a common vertex, at most one link from each support, both fundamental singleton; each such selected link touches at most one S, so graph cross components are disjoint mixed pairs. No cross conflict with same-label pair or adjoint. Apply §2. Inflate each marked singleton (fundamental touching exactly one S vertex) to amplitude .759, because .759²=.576081>.576; two matched marked singleton factors cover mixed covariance, unpaired marked singleton .759≥.659. Other singleton fundamental .659, adjoint .342, own pair .52. Thus for any pair with exact overlap S, for each q separately amplitude bound factorizes into marked per-support score. Geometric mean over four q yields translation-invariant marked weights. Exact aggregation via incidence / Bonferroni below.

Alternative ownership strategy: for each T⊂S assign T to n and S\T to m; forbid all selected links inside S in both, plus links incident S\T in n and links incident T in m. Then masks fully cross-independent, own pair costs only. Geometric mean over q and all owner choices likewise yields factorized per-support weight. Both strategies independently valid; cannot choose separate per-label min of strategies unless compatible pair-wide choice (or geometric mixture). Can choose better aggregate for a whole overlap class.

## 4. Exact marked-set weighted aggregation

For fixed k=|S|≥1, mark S containing origin. For each rooted label containing S, let integer w_n(S) upper its D_n times squared attenuation geometric mean times common scale (3*10^8 used: 3D=36 theta,16 dumbbell). Translation invariance of score follows odd q set preserved by transverse shift and geometric averaging of owner assignments if used. Winding charge invariant under translation. Compute for j≥0:
T_j(χ)=∑_{S∋0,|S|=k} ∑_{U⊂V\S,|U|=j} (∑_{n: V_n⊃S∪U, charge χ} w_n(S))².
Here labels rooted at origin suffice since all S contain origin. Desired global exact intersection class ordered weighted pairs ≤(64/k)∑_{χ}∑_{j≤2r}(-1)^j T_j(χ), even Bonferroni:
for fixed S subset of pair intersection, ∑_{j=0}^{2r}(-1)^j C(|V_n∩V_m\S|,j) >=1_{V_n∩V_m=S}. Only exact intersection pairs use that S once; extra pairs counted nonnegatively by upper sum, so no false equality. Factor64/k because each global mark S has k roots under translation. Then λ²/(3*10^8)^2 gives total cross HS². All sectors factor1; different χ exactly zero.

This method includes labels with identical supports when k=10, but they are irrelevant upper contributions if goal distinct supports. Counts for k1,k2 and further overlap ranges pending exact scripts.

## 5. Actual ownership k=1 and k=2 exact bounds

Enumerate row10 rooted labels as previous 278100. For mark S containing root, k=1 or2, define for each support the forbidden interior link bitmask I(S) (raw support link with both ends S), and incident bitmasks L(v). Owner assignments give allowed selected edges within parity q after removing I(S) plus incident links of nonowned vertices. For k1, forbids [0,L(0)]; for k2 S={0,v}, forbids [I, L(0)|L(v), L(0)|I, L(v)|I], with I=L(0)&L(v). These are all 2^k assignments. For each q odd (4 choices), optimize same-label legal matching masks over eligible allowed edges; integer subset-DP. Candidate score exponent triples rank strictly exact as previous note. Average squared attenuation via geometric mean all 4×2^k choices; round up to t/10^8 verified by exact (4×2^k)-th power. Weight w=t*3D. All translation invariant. Aggregate marked groups and even Bonferroni j≤6.

k1: 106080 rooted (S,V,χ) groups. k2: 954720 groups over rooted marks. Exact scaled T_j (already multiplied by 64/k), columns representative center winding sectors χ0,χ1,χ3 (remaining equal to single/double by cubic symmetry, χ7 absent).

k1 table:
```
0 4044725623136608136325513216 1078341785324510190601568256 47326274620042681111281664
1 8840601370783662157674061824 2646364984771427849097510912 129576591380558682327400448
2 9900393911705245491305988096 3275176808698753639365033984 175402681198679197269377024
3 7193061401511863784483864576 2544445040528968788114104320 147108257313362362778058752
4 3582827760829004872350056448 1317906153452965625705316352 83222116406402921870295040
5 1261134992340477752585502720 471132383184035294304747520 32973179296380473314181120
6 311858021050166351944605696 115915048554977405740711936 9010027925635919194890240
```
k2 table:
```
0 8883107882581287847114801152 2701292189323788187168514048 143993231886354188170903552
1 20019719419517608633054617600 6733471325328141661520355328 393292545807210635026685952
2 21793714340885532570027061248 7830638013930281830682775552 494955999303691437960830976
3 14424396243571000325198856192 5379535739088063847000522752 372710495606395633956093952
4 6321187422545377883597254656 2389483072613031070829424640 184190513886740269679534080
5 1867707019035732607669223424 701414226753657035000561664 60149279883939960262270976
6 369965305956404408350519296 134392435722723508918341632 12688137463012831660662784
```
Summed even Bonferroni partials across all sectors (factor1): W1=937108931206723549950148608, W2=1809332214830904800080429056. Multiply exact λ_upper²/(300000000)^2. Exact rational comparisons give:
- all row10 ordered pairs with exactly one shared vertex: HS² <6.55e−6 (6.5487087652752e−6).
- exactly two shared vertices: HS² <1.265e−5 (1.2643983361998424e−5).
These are disjoint overlap classes and separately disjoint from vertex-disjoint class. Combined k=0,1,2 upper <2.566e−5. Still k≥3 and other omitted labels/cross families; no full target.

Replay modification to prior raw enumeration: for each label es=[adj,...fundamental edges], conflict masks as before, let inc[v] be bitset of indices for support edges incident v. Compute odd q eligible masks, then memoized best score for any allowed mask as minimum over legal full mask or best after deleting any one bit:
```js
let vals=[],r=.659**2,a=.342**2,p=.52**2;
for(let ai=0;ai<=1;ai++)for(let pi=0;pi<=5;pi++)for(let si=0;si+2*pi<=10;si++)
 vals.push({a:ai,s:si,p:pi,v:a**ai*r**si*p**pi});
vals.sort((x,y)=>x.v-y.v);
let rank=new Int16Array(2*11*6).fill(-1);
for(let i=0;i<vals.length;i++){let x=vals[i];rank[(x.a*11+x.s)*6+x.p]=i}
let emptyRank=rank[0],memo=new Int16Array(2048).fill(-1);memo[0]=emptyRank;
function best(mask){
 if(memo[mask]>=0)return memo[mask];
 let a0=mask&1,valid=!(a0&&(masks[0]&mask)),np=0,pairs=0;
 if(valid){np=pop[mask]-a0;for(let i=1;i<11;i++)if((mask>>i)&1){let d=pop[masks[i]&mask];if(d>1){valid=false;break}pairs+=d}}
 let br=valid?rank[(a0*11+np-pairs)*6+pairs/2]:emptyRank;
 for(let x=mask;x;x&=x-1){let b=x&-x,rb=best(mask^b);if(rb<br)br=rb}
 memo[mask]=br;return br;
}
function score(forbids){
 let A=0,S=0,P=0;for(let q of allowed)for(let forb of forbids){
  let v=vals[best(q&~forb)];A+=v.a;S+=v.s;P+=v.p;
 }
 let k=4*forbids.length,t=BigInt(Math.ceil(1e8*(a**(A/k)*r**(S/k)*p**(P/k)))+1);
 let num=342n**BigInt(2*A)*659n**BigInt(2*S)*52n**BigInt(2*P),den=1000n**BigInt(2*(A+S))*100n**BigInt(2*P);
 if(t**BigInt(k)*den<num*100000000n**BigInt(k))throw Error("root");
 return t*BigInt(theta?36:16);
}
let w1=score([0,inc[0]]);
// for k2 mark v other than origin:
let inside=inc[0]&inc[v],w2=score([inside,inc[0]|inc[v],inc[0]|inside,inc[v]|inside]);
```
For each mark S aggregate weight by (vertex bitmask,χ), retain remaining vertices V\S. For each j=0..6, map subsets U of these remaining vertices to sum of group weights in that mark, keyed by χ; sum square across U and across marks. Multiply by 64/k. Exact guard:
```js
for(let [W,T] of [[937108931206723549950148608n,655n],[1809332214830904800080429056n,1265n]]){
 let num=39226n**2n*2402n**20n*W,den=1000000n**2n*10000n**20n*300000000n**2n;
 if(!(num*100000000n<T*den))throw Error("bound");
}
```

## 6. Sharper mixed cost <.546 (not used in ongoing .759-marker replay)

Exact interval Bessel series verifies r1(k)<=.485+.011 k² for 0<=k<=4. Use grid width .002, monotonic r1 gives upper at right endpoint, affine lower at left; all 2000 intervals pass with positive slack (minimum approx .00073665). In two-link conditional problem, u=|Ex|<=E r1(|h+y|)<=.485+.011(H²+1+2H v)<=.595+.066v; symmetric v<=.595+.066u. Thus max(u,v)<=.595/.934<.638.

For G=|g|, Hessian of conditional mean y given x has op norm <=A((G−1)_+) on straight segment within unit ball (field g+x has min norm G−1 when G>=1). IID variance proof sharpens c<=A((G−1)_+)(1−u²); denote L this Lipschitz constant. Also v<=min(.638,r1(G+1)), because each conditional y mean field <=G+1, so u<=.595+.066 min(.638,r1(G+1)). Then u²+c<=L+(1−L)(.595+.066 min(.638,r1(G+1)))². Symmetric for v²+c. All G∈[0,3], exact rational grid width .002: L upper at left endpoint, r1 upper at right. All 1500 intervals give strict <.546. Therefore §2 multiple mixed-pair covariance cost improves to .546; marked singleton amplitude may be .739 since .739²=.546121>.546. Existing .759 marker bounds conservative and remain valid.

Exact rational checker (positive Bessel first21 terms, upper add twice next term; ratios at t=0 handled continuously):
```js
let gcd=(a,b)=>b?gcd(b,a%b):a,Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);let g=gcd(a<0n?-a:a,b);return[a/g,b/g]};
let A=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),M=(x,y)=>Q(x[0]*y[0],x[1]*y[1]),D=(x,y)=>Q(x[0]*y[1],x[1]*y[0]),L=(x,y)=>x[0]*y[1]<y[0]*x[1],sub=(x,y)=>A(x,Q(-y[0],y[1]));
function I(n,t){let q=Q(1);for(let i=1;i<=n;i++)q=M(q,D(t,Q(2*i)));let s=q;for(let j=1;j<=20;j++){q=M(q,D(M(t,t),Q(4*j*(j+n))));s=A(s,q)}q=M(q,D(M(t,t),Q(4*21*(21+n))));return[s,A(s,M(Q(2),q))]}
function r(t){return D(I(2,t)[1],I(1,t)[0])}
for(let i=0;i<2000;i++){let k0=Q(i,500),k1=Q(i+1,500),line=A(Q(485,1000),M(Q(11,1000),M(k0,k0)));if(!L(r(k1),line))throw Error("affine")}
for(let i=0;i<1500;i++){let g0=Q(i,500),g1=Q(i+1,500),v=r(A(g1,Q(1)));if(L(Q(638,1000),v))v=Q(638,1000);let u=A(Q(595,1000),M(Q(66,1000),v)),La=i<=500?Q(1,4):D(r(sub(g0,Q(1))),sub(g0,Q(1)));let z=A(La,M(sub(Q(1),La),M(u,u)));if(!L(z,Q(546,1000)))throw Error("mixed")}
console.log("PASS");
```

## 7. Exact same-sector PSD overlap census (fallback for highly overlapping supports)

Use θ second moment bound B<=3.187, dumbbell B<=1.658 from earlier exact quaternion formulas (no masks). Every ordered row10 pair within same winding sector satisfies |G_nm|²<=λ² B_n B_m by PSD block factorization. Different sectors exactly zero. Give each label integer weight b=3187 or1658, aggregate rooted vertex sets and sectors. For j>=1, M_j(χ)=64/j times rooted subset incidence ∑_{T∋0, |T|=j}(∑_{n:V_n⊃T,chargeχ}b_n)². For j=0, global total weights squared, factor64/10 at level sum. This is exact weighted binomial moment ∑_{n,m same χ} b_n b_m C(|V_n∩V_m|,j). Invert upper triangular relation C_k=M_k−∑_{l>k} binom(l,k) C_l to get exact ordered weighted pair sums by intersection k, including diagonals. Replay integer factors checked divisibility.

Exact C_k columns representative sectors 0,1,3 (three single-bit equal, three double-bit equal, χ7 absent):
```
0 922947132861217152 288633408542889984 20971864177160192
1 539034926582953728 127113015613225984 7036686494286336
2 554580100946497152 133072547762721280 7046182612928000
3 315780828910683648 80722639687817216 5040690574107648
4 205531005452814336 61458244766338816 4428354315249152
5 89249510088591360 31578185214081024 2311424108191232
6 38186300101162752 13870594869525760 1067895496191232
7 9708044434987008 3917575481019392 385553126391296
8 2544795491552640 952413652079872 108294768598016
9 274246396025088 106585607960576 14814019944960
10 36771791779200 12062801290496 1870706464512
```
Multiply (C_k(0)+3 C_k(1)+3 C_k(3))*λ²/1000². Approx upper:
```
0 0.0011646448217770059
1 0.0005921354583232826
2 0.0006131748685756647
3 0.00036042624262617225
4 0.00025358217707663295
5 0.00012007587346742266
6 0.00005220300091386829
7 0.000014224970327030163
8 0.0000036018803576951963
9 4.015427507225022e-7
10 4.941714586136089e-8
```
Exact rational fallback for k>=8 <4.053e−6; k>=7 <1.828e−5; k>=6 <7.049e−5. These count all row10 same-sector pairs including same support, safely overestimating distinct support. High-overlap tail can be partitioned from marked bounds by exact k. Lower k=3–6 require real attenuation; PSD not sufficient. Rooted count 278100 / vertex+charge groups106080. Use previous incidence code with weights b constant per type and j=0..10, then descending inversion. Exact integer guard for k>=8:
```js
let C8=[2544795491552640n,952413652079872n,108294768598016n],C9=[274246396025088n,106585607960576n,14814019944960n],C10=[36771791779200n,12062801290496n,1870706464512n];
let W=[C8,C9,C10].reduce((s,a)=>s+a[0]+3n*a[1]+3n*a[2],0n);
let num=39226n**2n*2402n**20n*W,den=1000000n**2n*10000n**20n*1000n**2n;
if(!(num*1000000000n<4053n*den))throw Error("fallback");
```

## 8. Conservative mixed-marker census k=1,2,3 (weaker than ownership for k1/2)

Exact enumeration optimized by canonical abstract theta/dumbbell topology: choose adjoint endpoints; theta follow two fundamental paths, sort by length then raw edge id; dumbbell follow each loop from endpoint, serialize shorter loop first. Vertex order [endpoints, internal vertices of both path/loops]; edge order [adjoint, both path/loop edges]. Cache table key = ordered edge endpoint masks + ordered face-conflict adjacency masks + sorted four odd-parity eligible masks. 1722 types over all 278100 rooted labels; 964 exponent-root weights. Geometry independent of canonical orientation due exact score optimum. For each q, iterate eligible submasks. Candidate mask must be induced matching+isolated, adj singleton. For each selected pair block mark both edge endpoint sets as forbidden vertices; likewise adj singleton. For selected fundamental singletons, mark any vertex incident >=2 selected singleton edges forbidden; remaining singleton endpoints form good set, and each singleton's two endpoints retained as a forbidden joint mark. Candidate good for mark S iff S misses forbidden vertices and does not contain both endpoints of any selected fundamental singleton. Marked singleton count = popcount(S & good); score squared .342^(2A)*.659^(2(SingleCount−MarkedCount))*.52^(2Pairs)*.759^(2MarkedCount). Exact ordering check of 322 possible exponent quadruples (distinct rational, numeric ordering agrees). Best ranks over q, geometric mean, exact rounded fourth-power guard as previous. Aggregate marked groups and Bonferroni j≤6.

Rooted mark count k=1:1, k=2:63, k=3:1908; groups106080,954720,3818880. For k=3, some rooted marks impossible for connected 10-vertex support (C(63,2)=1953 total possible pairs), absent zero. Final W1=1053330287989367725646880768, W2=2269381042456974234365177856, W3=3153079327440326177182765056 (sum sectors, 64/k already applied).
```
k=1 // T_j sectors 0,1,3
0 4933294806698892036409982976 1324279627401368258488631296 61875610926849508129177600
1 11050370289871294931607109632 3325001797081561846586564608 173842959657932078698004480
2 12483251841672470614689226752 4151303013346335790737965056 239081470764542167084163072
3 9072129379951247026195980288 3227979718728075225699500032 202578823249585092721336320
4 4505575756395103605902499840 1666966510559155699100901376 115427550944673003034034176
5 1580250695715585676363554816 593118231041043293588709376 45927763630033802747895808
6 389290821659189563141103616 145175348332795976528691200 12562636813124116828684288
k=2
0 12407910229226864554852331520 3765623826241164235138564096 216754052108377495162945536
1 28514071378560104049898389504 9601434171292796821963776000 611126848871764499791036416
2 31189639024359320488727470080 11261943417943078824872591360 788172630082302903441203200
3 20627739243419701311777472512 7750638073170777884711739392 605318962688409300475314176
4 9013051396407392845593735168 3433500405064169028811112448 303174824927612961852780544
5 2653305265827316588325240832 1003138707255155938973966336 99770868884172789893267456
6 523462743093205939851657216 191334581431583249792417792 21068406757225988517847040
k=3
0 20465184193540237851828400128 6907525240469059855658369024 466856179946317381409898496
1 44897907160348453286560419840 16304226270597631972538015744 1218514904324203393223106560
2 44573850760851625217564700672 16881224900442545389048602624 1417648186193284613715877888
3 25939595368803256683954450432 9972908656677437561451175936 953476882481970554487922688
4 9526381894649026866487382016 3637227162537877921718566912 393867701530758454438215680
5 2248706909818635906553835520 830349910042953878458228736 99853525049086082328707072
6 317781890998039044889128960 112095182163703473080246272 14915604680317377911332864
```
Multiplying λ²/(3*10^8)^2 gives conservative upper 7.3608874e−6, 15.8588986e−6, 22.0343629e−6 respectively. Exact comparisons <7.361e−6,<15.859e−6,<22.035e−6. (For k=3 integer global factor 64/3 is exact by translation invariance of score and marks; if implementing independently, assert divisibility.) k1/2 weaker than ownership; k3 sufficient as bounded partial but combined with previous classes exceeds desired omitted budget already. This is a limitation of these local estimates, not lower bound on actual Wilson covariance. Sharper .739 marker from §6 not yet replayed, could improve but not expected to close whole tail.

Exact bound guard:
```js
for(let [W,T] of [[1053330287989367725646880768n,7361n],[2269381042456974234365177856n,15859n],[3153079327440326177182765056n,22035n]]){
 let num=39226n**2n*2402n**20n*W,den=1000000n**2n*10000n**20n*300000000n**2n;
 if(!(num*1000000000n<T*den))throw Error("bound");
}
```

## 9. Per-side mixed covariance factor and shared mismatched edge (new actual local proof)

General refinement to §2: for independent mixed blocks with marginal evaluation factors u_i, v_i and projective covariance coefficient norm c_i, conditional covariance expansion over J nonempty has terms ∏_{i∈J} c_i ∏_{i∉J}u_i v_i. Write each term as A_J B_J with A_J=(∏_J sqrt(c_i)) ∏_{not J}u_i, B_J analog v. Cauchy across J and exterior bounds sum by sqrt[(E∑ A_J²)(E∑ B_J²)]. External covariance of means bounded by sqrt[E A_empty² E B_empty²]. Add and use two-term Cauchy. Entire covariance bound (apart from sqrt(D_nD_m) and own private mask factors) is

sqrt{ E[∏_i (u_i²+c_i)] E[∏_i (v_i²+c_i)] }.

Thus can use separate per-side uniform caps sqrt(sup(u²+c)), sqrt(sup(v²+c)), instead of common max. Valid for blocks where marginal and covariance tensors decompose into evaluations inside each observable, even if the same raw coordinate appears in both.

Consider a **single shared raw link with differing representation labels 2 and 1**, conditioned on complement. vMF x∈S³ with field κ<=4, direction v. Conditional dependence of adjoint-band scalar is f(x)=x^T A x, A symmetric traceless (SU2 harmonic degree2); fundamental g(x)=b·x. Other variables frozen. Degree3 moment:
E[f(x)g(x)] = r3 f(v)g(v) + (r1−r3)/3 b^T A v.
This follows harmonic decomposition of x⊗x⊗x: traceless cubic part mean r3 plus linear part, coefficient 1/(d+2)=1/6 and two nonzero trace contractions (tr A=0). Means E f=r2 f(v), E g=r1 g(v).

Take orthonormal basis v,u1,u2,u3. Express b^T A v=f(v)g(v)+∑_j g(u_j)[f((v+u_j)/sqrt2)−f((v−u_j)/sqrt2)]/2. Thus exact covariance tensor is signed sum of products of point evaluations, with total coefficient absolute norm
c <= |(r1+2r3)/3 − r1 r2| + (r1−r3).
Exact rational Bessel intervals width .005 over κ∈[0,4] give c<.61, r2²+c<.73, r1²+c<1.05. At κ=0 both means zero and odd cubic expectation zero, consistent. Monotonic r_j bounds each interval. Therefore per-side covariance caps .855 on adjoint side (.855²>.73) and 1.025 on fundamental side (1.025²>1.05), combined amplitude .876375<1. This is genuine attenuation on shared mismatched raw link rather than mandatory removal. For row10 pairs at most two such links; no aggregate claim. Shared same-band links harder (projective covariance bound may not improve).

Exact checker uses rational Bessel I first21 terms plus twice next term as upper, same Q,A,M,D,L,sub as §6:
```js
let abs=x=>Q(x[0]<0n?-x[0]:x[0],x[1]);
function rr(n,t){if(!t[0])return[Q(0),Q(0)];let x=I(n+1,t),y=I(1,t);return[D(x[0],y[1]),D(x[1],y[0])]}
for(let i=0;i<800;i++){
 let lo=Q(i,200),hi=Q(i+1,200),rl=[1,2,3].map(n=>rr(n,lo)[0]),rh=[1,2,3].map(n=>rr(n,hi)[1]);
 let dl=sub(D(A(rl[0],M(Q(2),rl[2])),Q(3)),M(rh[0],rh[1]));
 let dh=sub(D(A(rh[0],M(Q(2),rh[2])),Q(3)),M(rl[0],rl[1]));
 let dc=L(abs(dl),abs(dh))?abs(dh):abs(dl),c=A(dc,sub(rh[0],rl[2]));
 if(!L(c,Q(61,100))||!L(A(c,M(rh[1],rh[1])),Q(73,100))||!L(A(c,M(rh[0],rh[0])),Q(105,100)))throw Error("shared mismatch");
}
console.log("PASS");
```

## 10. Next overlap task

Refine shared mark from S=V_n∩V_m to (S,R=E_n∩E_m), rather than forbidding every interior link of S. Given S, R necessarily lies within induced raw edges of S. For each label containing S, enumerate R subset of its interior edges. Compute marked ownership/mixed mask excluding exactly R, or include mismatched shared edge via §9. Aggregate exact common edge set R by inclusion-exclusion over extra interior edge subsets, jointly with disjoint-residual vertex inclusion-exclusion. For overlap k3, induced E(S) at most two edges (no triangles on bipartite torus), low extra cardinality. No replay yet. This addresses overconservative all-interior forbids, but actual Wilson linked correlations remain central; local upper bounds already too large for full omitted budget.

## 11. Exact full inclusion-exclusion owner k3 (better than mixed-mark)

For k3, compare all 2^3 owner choices vs global owner swaps (all shared vertices assigned to one side or other). Same parity q and all-interior link exclusion. Canonical cache 1722 graph+parity types, 6812 weight roots (includes other k prepared). Exact full disjoint residual inclusion-exclusion, j=0..7 (not truncated):
for fixed mark S, group (vertex mask,χ) with integer weights; let rem=V\S. Enumerate every subset U of rem by bit trick U=(U−1)&rem, including 0. Sum weights in table keyed (U,χ), then sum squared weights with sign (-1)^popcount(U). This gives exact weighted sum of pairs with intersection exactly S. Sum over rooted S, then multiply64/3; integer divisibility checked. Process marks in 63 batches by smallest nonroot marked vertex to limit memory; no approximation.

Number rooted mark groups (S,V,χ):3,818,880; marks1908. Exact full intersection weighted W:
- independent all 8 ownership choices: 2249381255432752913599954944
- global owner swap (2 assignments): 2274480633830890007234813952
with all sectors factor1, scaled λ²/(300000000)^2 as earlier. Upper 1.571913600794472e−5 and 1.5894535594743216e−5; choose independent. Exact rational guard <1.572e−5:
```js
let W=2249381255432752913599954944n;
let num=39226n**2n*2402n**20n*W,den=1000000n**2n*10000n**20n*300000000n**2n;
if(!(num*100000000n<1572n*den))throw Error("owner k3");
```
Reproduce cache table for each mark S with incident-union bitmask iv[S] and interior-link mask is[S]. For each odd parity eligible q, global owner choices forbids [is[S],iv[S]]; independent owner choices forbids [is[S]|iv[T] for every T subset S]. Use best-mask subset-DP §5. Geometric mean over 4×2^k (independent) or8 (global) scores, exact rounded power. For exact residual counting, for each mark group mp:
```js
let table=new Map();
for(let g of mp.values()){
 for(let U=g.rem;;U=(U-1n)&g.rem){
  let ky=(U<<3n)|BigInt(g.chi),v=table.get(ky);if(!v){v=[0n,0n];table.set(ky,v)}
  v[0]+=g.w0;v[1]+=g.w1;if(!U)break;
 }
}
for(let[ky,v]of table){
 let u=ky>>3n,par=0;while(u){u&=u-1n;par^=1}
 for(let i=0;i<2;i++)sum[i]+=(par?-1n:1n)*v[i]*v[i];
}
// Sum over all rooted marks, assert sum[i]*64n%3n===0n, then multiply64/3.
```

Combining disjoint intersection classes k0–3 gives subtotal upper <4.138e−5 (conservative; not a lower bound). This already exceeds requested omitted-tail budget before k>=4 or other labels. Hence local-mask approach in its present form does not close the target. Exact owner k4 run was started but not completed at checkpoint; no claim.

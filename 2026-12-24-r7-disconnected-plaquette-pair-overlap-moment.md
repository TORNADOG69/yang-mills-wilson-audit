# Disconnected elementary plaquette pairs: actual fourth-overlap bound

Status: new conditional finite block bound. Exact Bessel interval, integer closed-label low moment, ground partition max, and NB tail replay executed PASS. Requires independent audit of tensor-transfer and combination. Uses same accepted/conditional 3D archived inputs (r<.03,h2<.000842,h3<.0000245,h4<.000000710, ψ/u overlap, δ≤.0075, λ0<1.0129) as preceding finite seed work. No full seed; no continuum claim.

## 1. Actual normalized temporal score insertion
On 3D 4³ spatial Gibbs law μ, choose one axis as time; other two span 2D 4×4 plane. Let R=M^{1/2}K_G M^{1/2}/λ0 normalized transfer, positive, ψ ground, u=√M/√z_s. Let c0=2r₁(1), g_p=χ₁(P_p)−c0. A temporal score at link e is a central kinetic insertion. For ordered tuple t of m scores on same time bond (repetitions allowed), denote B_t its normalized insertion. In kinetic label block n, B_t=M^{1/2} K_t M^{1/2}/λ0 and K_t diagonal eigenvalue λ_n·t(n), λ_n=∏ r_{n_e}(1), t(n)=∏_e a_{n_e}^{(m_e)}/r_{n_e}, where a_n^(j)=∫κ g^j χ_n/d_n. This follows directly by gauge-averaging product link kinetic factors with local class function scores; B_t self-adjoint. For m=1, a_n^(1)=2r_n'≥0, hence B_e PSD, b_e=⟨ψ,B_eψ⟩≤(1+h4)δ and δ<.0075.

For two independent replicas define R2=R⊗R, Ψ=ψ⊗ψ, and on time bond S_t=Σ_{32 temporal links} g_e(X)g_e(Y) (X,Y here full independent replica configurations). Insertion C_m=Σ_{ordered m tuples} B_t⊗B_t. Exact transfer traces of products give moments of S_t. C1 PSD; β_m=⟨Ψ,C_mΨ⟩=Σ_t⟨ψ,B_tψ⟩² is ground bridge moment of S_t^m (nonnegative even for odd m because replicas). In particular β1≤32(.0075(1+h4))²<.001801; use .00181 in final estimates if needed (the earlier .0018 ignored the tiny factor).
 
## 2. Exact score arithmetic, weighted forest diagonal sums
Set q_n=I_{n+1}(1)/I_1(1)=r_n. Character identity gives recurrence
 a_n^(0)=r_n,
 a_n^(m+1)=[(n+2)a_{n+1}^(m)+n a_{n−1}^(m)]/(n+1) − c0 a_n^(m),
 omit lower term n=0. a_0^(1)=0 exactly. Positive Bessel series k=0..24 with floor/ceil rational intervals scaled 10^36 and remainder <2 term25 certifies absolute ratio bounds |a_n^(m)|/r_n, m1..4:
 n0: 0,.886904,.408885,1.859829
 n1:1.846225,.035749,3.462633,2.413262
 n2:3.766552,6.668789,.413534,19.823741
 n3:5.717970,21.085407,35.758962,4.742514
 n4:7.685298,43.391280,156.555961,254.0313
 n5:9.661838,73.633033,410.39003,1447.8000
 n6:11.644183,111.834381,845.05095,4648.0104.
Also (|a_n^(m)|/r₁^n)^2≤[7,60,600,6000]_m for all n: verified n≤9 against .24^n lower denominator; n≥10 use adjacent Bessel recurrence to bound absolute weighted row sum of multiplication by g ≤2n+1, so |a_n^(m)|/r_n≤(2n+2m−1)^m; r_n≤(.5)^n/(n+1)!, verify n10 and monotone decreasing factorial-geometric bound thereafter. Whole tuple vector squared norm T_m(n)=Σ_t t(n)^2 is m! coefficient of x^m in ∏_{32 e}[1+Σ_{j=1..m} (a_{n_e}^(j)/r_{n_e})² x^j/j!]. Use absolute ratio upper table.

For any fixed admissible closed labeling, weighted max forest gauge fixing gives pointwise sum of Haar orthonormal invariant evaluations² ≤ chord penalty P(n)=∏chord(n_e+1)², as open forest note (scalar residual invariant). Closed labelings are nonbacktracking cable cycle multisets, count by closed rooted cycle generating function. Combined λ² P(n)≤w^D, w=4^(17/32)(.2402)^2<.121, D total degree. For D≤12 explicitly enumerate distinct closed NB walk label codes and their multiset sums, exactly as nonplanar note (32 nibbles), including all admissible labelings. Deterministic counts degrees4,6,8,10,12: 24,128,996,5408,33784. Exact interval sums Σ_{4≤D≤12} λ² P(n) T_m(n) for m=0..4 respectively <[.001084,.01491,.17926,2.15331,29.157]. Replay computed .00108324859,.01490970867,.17925536796,2.15330818734,29.15666290756.
For high D≥14, count unrooted oriented NB cycles by ceil(trace NB^l/4) because rotational orbit has period≥4 (square graph, no immediate reverse), then ordered sequence of cycles overcounts labelings. Integer recurrence through40 at z=.121 with z'=.2 geometric scaling gives Σ_D≥14 λ² P(n)<.000001857. More precisely this bound uses λ²≤r₁^(2D); multiply by score ratio correction below. Uniform tuple-weight bound from all-n maxima above: Σ_t ∏[r_{n_e}²/r₁^(2n_e)] t(n)^2≤m! coeff (1+7x+60x²/2!+600x³/3!+6000x⁴/4!)^32, m0..4 equal 1,224,50528,11476800,2624696640. Thus high score diagonal added tails <.000001857 times these. 

## 3. Hilbert-Schmidt insertion norms (not global Gibbs sup)
For real diagonal kinetic K_t, 
 ||B_t||HS²=λ0^-2 ∫ M(X)M(Y)|K_t(X,Y)|² ≤λ0^-2||M||₂² sup_X (K_t²)(X,X),
 by M(X)M(Y)≤(M(X)²+M(Y)²)/2 and symmetry. Exact 2D formula ||M||₂<5.775, λ0≥z_s≥1. Split constant Haar band: rank-one insertion norm ≤|t(0)| (z_s/λ0≤1). Tuple vector T_m(0)^.5 < [0,5.018,2.314,44.183] for m1..4. Minkowski on tuple-indexed HS norms yields sum_t ||B_t||HS² ≤ [sqrt T_m(0)+5.775 sqrt(low_m+high_m)]². Since ||C_m||HS≤Σ||B_t||HS², rational bounds m1..4:
 ||C1||HS<.52, ||C2||HS<65, ||C3||HS<920, ||C4||HS<202000.
No positivity for m≥2 required.

## 4. Ground moments via actual q distribution
Let q=√M ψ. Closed K_G² diagonal nonconstant bound <.001084+.000001857<.001086. Ground equation q=M K_G q/λ0 and pointwise Cauchy Schwarz of nonconstant band:
 ||q||₂≤||M||₂[√z_s+√.001086 ||q||₂]/λ0.
Since z_s near1 (<1.000002 from exact formula), λ0≥1, gives ||q||₂<7.14, squared<52. Define π_n=λ_n||P_n q||²/λ0, probability. π_0=z_s|⟨u,ψ⟩|²/λ0 >.99937/1.0129, hence π_nonzero<.01336, and π_D≤52(.2402)^D. Every occupied edge label n_e≤D/3 by triangle condition at each endpoint (other incident edge sets disjoint), D even by bipartite parity. D4,D6 exactly fundamental simple cycles; for other D≤18 maximize tuple norm sqrt T_m over integer partitions of ≤D with max part floor(D/3), pad 32 slots with zeros. Exact scaled recurrence verified upper table m1..4:
D0 [0,5.018,2.314,44.183]; D4 [4,13,44,160]; D6 [5,20,78,313]; D8 [8,52,309,1637]; D10 [11,92,750,5411]; D12 [14,164,1824,18408]; D14 [14,178,2117,23118]; D16 [17,266,3901,53110]; D18 [21,385,6903,116198].
For D≥20 use sqrt T_m≤32^(m/2)(2D/3+2m−1)^m by crude ratio bound. Weighted tail sum ≤52 times max_{D≥20} (.2402)^D times that polynomial (max at20). Minkowski on tuple moment vector: sqrt β_m≤Σ_D π_D sup sqrt T_m, using those bounds, yields β2<30, β3<16, β4<2600. β1 sharpened directly by δ as above, <.00181.

## 5. Four-step temporal overlap tensor moment
R2 has exc spectral norm r<.03; h'_j=Tr R2^j−1=2h_j+h_j², so h'_2<.001685,h'_3<.00004901. ||C1 Ψ||≤sqrt(.52·.00181)<.0307 by PSD. ||C2 Ψ||≤sqrt β4<51 by conditional Jensen on positive ground bridge (R2Ψ=Ψ); ||C3 Ψ||≤920. Expand fourth moment of temporal overlap S_tem=Σ four time bonds S_t, trace normalized by Tr R2^4≥1. Use cyclic decomposition P=|Ψ><Ψ|,Q=I−P.
Multiplicity [4]: four terms, absolute each ≤β4+||C4||h'_3<2610.
[3,1]: 32 adjacent ordered contributions (choice t3,t1 adjacent ×4 permutations): vacuum ≤920·.0307, thermal ≤920·.52 h'_2, <29.1. 16 opposite contributions: P-P ≤16*.00181, mixed ≤2r·920·.0307, Q-Q ≤r²·920·.52 by HS, <2.2.
[2,2]: 24 adjacent contributions (4 pairs×6 permutations): ≤β4+65² h'_2<2608. 12 opposite: ≤30²+2r·2600+r²·65²<1060.
[2,1,1]: 144 contributions; one blank R2, vacuum ≤max(51·.52·.0307,.0307²·65), Q term ≤r·65·.52² by HS trace product, total <1.35.
[1,1,1,1]:24 contributions, ≤.52^4 via HS ideal.
Total <4·2610+32·29.1+16·2.2+24·2608+12·1060+144·1.35+24·.52^4<87000.
All 192 plaquette replica overlap S=Σ_p g_p(X)g_p(Y) equals one half sum of three choices of temporal-axis overlap (each plaquette temporal in exactly two axes). Minkowski L4 gives E S^4≤(3/2)^4·87000<440438.

## 6. Disconnected pair family and aggregate
Take strict vertex-disjoint elementary plaquette pairs (unordered), 15,264, each plaquette has159 eligible partners (exact torus geometry enumeration; edge-disjoint larger set not claimed). Products χ_iχ_j are Haar orthonormal gauge invariant, since distinct disjoint unions have private edge, and each product L² norm1. Kinetic weight λ8=r₁^8. Let Q family weighted centered g_i g_j. Covariance Gram PSD≤uncentered second moment matrix. Each unordered pair counted twice in full ordered tensor, thus
 E_Q <(.2402)^16 E S^4/4 <.0000136.
This is actual normalized restricted fourth-moment estimate, not sampling. Linear decomposition χ_iχ_j centered = c0[(g_i−μg_i)+(g_j−μg_j)] +(g_i g_j−μg_i g_j). Weighted linear map from leading plaquette features to pair features A= c0 r₁² times unsigned incidence (sqrt λ8/λ4=r₁²). Graph degree159, ||A||²≤318(.4804)^2(.2402)^4<.24431.
Known K=all degree4/6 and high-spin simple loops, E_K<.00710 from direct cross audit. Neutral known E_K0<(.sqrt(.004901)+sqrt(.000003))²<.005147; Q center-even. One-way known/leading L row block E_KL≤.002533+.000076+.000449+sqrt(.002533*.000003)<.003146. Therefore actual cross known/pair HS² ≤[√(.24431·.003146)+(.005147·.0000136)^(1/4)]² <.001936. Self pair block HS² ≤[.24431√.002533+2√.24431(.002533·.0000136)^(1/4)+√.0000136]² <.000868. Using exact displayed numeric expressions (not individually rounded-up totals) enlarged full known HS² <.01184. Repaired normalization margin .01470 leaves sufficient remaining tail HS² <.000154 by generic PSD block bound. This includes all cross with the new family via conservative PSD. Remaining other degree8+, branching, connected/disconnected larger supports not bounded.

## 7. Exact replay details
The Bessel interval recurrence used scale 10^36, floors/ceilings for signed arithmetic, exact a_0^(1)=0. For each low closed label vector use r_n upper interval squared per edge, multiply with outward rounding scale10^36 and integer forest chord penalty. Tuple norm polynomial computed by recurrence p'_k=Σ_{j=0}^k binomial(k,j)p_{k−j} b_j with b_j=(ratio upper)^2, p0=1, 32 slots; cache by sorted multiset. Summed exact upper endpoints were .0010832485925,.0149097086772,.1792553679629,2.1533081873453,29.1566629075667. Ground partition maxima checked by all integer partitions of ≤D with cap floor(D/3), using same p recurrence; D4/6 all ones. High NB tail use C_l=ceil(trace B^l/4), F_0=1,F_l=Σ C_k F_{l−k}, exact integer matrix powers to40. At .2 partial C<.115158 and crude geometric tail<1.284e−7, hence F(.2)<1.2; scale remainder beyond40 at .121 gives <1.353e−9. Rational finite sum D14..40 plus remainder <.000001857 (executed exact integer check). Uniform tail score maxima verify n≤9 against (.24)^n lower denominator, n≥10 factorial bound as in §2. All calculations deterministic, no external writes.

## 8. Direct third-moment cross with leading plaquettes (supersedes §6 generic L/Q cross)
Let full third tensor M3=Σ_{i,j,k}(Eμ g_i g_j g_k)^2 = E_{μ×μ} S³ (nonnegative by replica identity). Terms with at most two plaquette orientations are covered by the three choices of temporal axis, since each plaquette is temporal in two axes. On one temporal axis, 4-step temporal overlap third moment via C_m:
 [3 same]:4(16+920 h'_3)<64.2.
 [2,1] adjacent 24 contributions: each ≤51(.0307)+65(.52)h'_2<1.623. Opposite12: ≤30(.00181)+2r·51(.0307)+r²·65(.52)<.179.
 [1,1,1] 24: trace bound ≤.52³ (two HS, one op, blank transfer op≤1).
Sum <109 per temporal axis, so at most327 for all triples with ≤2 orientations.

For all three orientations, choose one spatial orientation (xy fixed) and z as time, other two temporal classes A,B (16 scores each bond). Spatial overlap multiplication on one slice D=Σ_{16 spatial plaquettes} g_F(X)g_F(Y), norm≤100. Vacuum ψ law difference from finite slice TV≤h4, |g|<2.5, finite mean δ<.0075; hence |μ_v g|<.00751. Thus ground D mean <.000903, ground vector norm ||DΨ||²=Σ_{F,F'}(μ_v g_F g_F')²; use leading same-plane vacuum centered Gram HS²<16.692 plus mean-matrix HS≤.000903, giving ||DΨ||<4.09.
C_A,C_B single temporal overlap insertions are PSD subsets of C1, each HS norm≤.52 (triangle sum subset), ground b_A,b_B≤16(.0075(1+h4))², hence ground vector norms <.0217. There are 48 configurations where A,B are on distinct bonds (4×3 choices) and D on any of four slices. Two blank transfers remain. Put P=|Ψ><Ψ|, Q=I−P. Any trace term with a P and 3 operators is bounded by max(4.09·.52·.0217,100·.0217²)<.048, times r^k for any Q-blank of length k. If one blank of length2: vacuum <.048 and Q trace ≤r²·100·.52²<.02434. If two length1 blanks: P-P <.048, two mixed terms <2r·.048, Q-Q same <.02434. Hence each <.08 (D anywhere, temporal order retained).

Same A,B bond: since classes use distinct spatial links, B_{ef} normalized mixed derivative PSD; thus C_AB=Σ_{e∈A,f∈B}B_ef⊗B_ef PSD and HS≤65 as subset triangle bound of C2. Its ground moment b_AB≤Σ_{e≠f}(E_v g_e g_f)^2. In latent label π, offdiagonal first-score tensor norm ≤(sum a_n²), i.e. square of first-score tensor norm. It vanishes at degree0. Use §4 ground max table first column (D4:4,D6:5,D8:8,D10:11,D12:14,D14:14,D16:17,D18:21), π_D≤min(.01336,52 r₁^D); high D≥20 term ≤52(.2402)^20·32(2·20/3+3)^2. Sum <.505, squared <.26. Therefore ||C_AB Ψ||≤sqrt(65·.26)<4.12. D at endpoint (2 per bond): vacuum ≤4.09·4.12, thermal remainder ≤100·65 h'_3, total <17.2. D distant (2 per bond, blanks1/2): P-P <.000903·.26, mixed ≤(r+r²)4.09·4.12, Q-Q ≤100·65 h'_3 by Schatten Hölder, total <.85. Four bonds, so sum for fixed A,B,D orientations ≤48(.08)+4[2(17.2)+2(.85)]<148.4. All ordered triples multiply by6 orientations assignments, ≤890.4. Hence M3<327+890.4<1218 (using safer 1218 instead of preliminary1216).

The covariance tensor Cov(g_i,g_jg_k) differs from raw third moment by mean tensor δ E(g_jg_k). Its HS correction ≤δ√192 [√(E_L/r₁^8)+192δ²]<1.58 using r₁>.24019 and E_L<.002533. Unordered selected pairs are duplicated in ordered tensor, so one-way weighted leading L / quadratic pair Q cross
 E_LQ ≤(.2402)^12/2 (√1218+1.58)^2 <.000025.
This is direct normalized third-moment control, not PSD estimate.

Refine aggregate: known neutral other O consists of planar/nonplanar degree6 + all high-spin simple loops (bound their neutral subset by full). E_O< (√(.00016+.00108+2·.000039)+√.000003)^2 <.001447. E_OL<.000076+.000449+sqrt(.002533*.000003)<.000613. New pair feature family remains center-even (zero cross charged). With a²=||A||²<.24431, cross with L ≤[√(a² E_L)+√E_LQ]^2; cross other O ≤[√(a² E_OL)+(E_O E_Q)^(1/4)]². Pair self ≤[a²√E_L+2√a²√E_LQ+√E_Q]^2. Thus combined known+pair HS² <.00710+2(above crosses)+(above self) <.01049 (rational substitution yields ≈.0104833). With repaired threshold .01470, remaining sufficient tail-only HS² <.000354 by PSD (exact cap about .0003546). This substantially improves prior .01184 but still leaves other degree8+ support families open.

## Standalone exact-integer low-moment checker (executed PASS)
```js
const S=10n**36n,A=(b,m)=>{if(!b)throw Error(m)},fl=(a,b)=>a/b-(a<0n&&a%b!==0n?1n:0n),ce=(a,b)=>-fl(-a,b);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]],mul=(a,b)=>{let z=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return[fl(z.reduce((x,y)=>x<y?x:y),S),ce(z.reduce((x,y)=>x>y?x:y),S)]};
const rat=(a,p,q)=>[fl(a[0]*BigInt(p),BigInt(q)),ce(a[1]*BigInt(p),BigInt(q))],ab=a=>[a[0]<0n?-a[0]:a[0],a[1]<0n?-a[1]:a[1]].reduce((x,y)=>x>y?x:y);
const fact=n=>{let a=1n;for(let i=2n;i<=BigInt(n);i++)a*=i;return a};
const parse=x=>{let p=String(x).split(".");return BigInt(p[0])*S+BigInt((p[1]||"").padEnd(36,"0"))},mp=(a,b)=>ce(a*b,S);
function I(n){let lo=0n;for(let k=0;k<=24;k++)lo+=S/(2n**BigInt(n+2*k)*fact(k)*fact(n+k));return[lo,lo+25n+ce(2n*S,2n**BigInt(n+50)*fact(25)*fact(n+25))]}
let I1=I(1),r=[];for(let n=0;n<=20;n++){let x=I(n+1);r[n]=[fl(x[0]*S,I1[1]),ce(x[1]*S,I1[0])]}r[0]=[S,S];
let c=rat(r[1],2,1),am=[r];for(let m=1;m<=4;m++){let a=[];for(let n=0;n<=20-m;n++){let x=rat(am[m-1][n+1],n+2,n+1);if(n)x=add(x,rat(am[m-1][n-1],n,n+1));a[n]=sub(x,mul(c,am[m-1][n]))}if(m===1)a[0]=[0n,0n];am.push(a)}
const Rs=[["0",".886904",".408885","1.859829"],["1.846225",".035749","3.462633","2.413262"],["3.766552","6.668789",".413534","19.823741"],["5.717970","21.085407","35.758962","4.742514"],["7.685298","43.391280","156.555961","254.0313"],["9.661838","73.633033","410.39003","1447.8000"],["11.644183","111.834381","845.05095","4648.0104"]];
for(let n=0;n<=6;n++)for(let m=1;m<=4;m++)A(ab(am[m][n])*S<=parse(Rs[n][m-1])*r[n][0],`ratio ${n},${m}`);
let J=[7,60,600,6000];for(let n=0;n<=9;n++)for(let m=1;m<=4;m++){let z=ab(am[m][n]);A(z*z*25n**BigInt(2*n)<=BigInt(J[m-1])*S*S*6n**BigInt(2*n),`uniform ${n},${m}`)}
for(let m=1;m<=4;m++){let n=10;A(25n**BigInt(2*n)*BigInt(2*n+2*m-1)**BigInt(2*m)<=BigInt(J[m-1])*12n**BigInt(2*n)*fact(n+1)**2n,'high ratio')}
const V=16,id=(x,y)=>(x+4)%4+4*((y+4)%4),und=[],adj=Array.from({length:16},()=>[]);
for(let v=0;v<V;v++)for(let[dx,dy]of[[1,0],[0,1]]){let w=id(v%4+dx,(v>>2)+dy),i=und.length;und.push([v,w]);let c=1n<<BigInt(4*i);adj[v].push([w,c]);adj[w].push([v,c])}
const N=12,C=Array.from({length:N+1},()=>new Set());for(let s=0;s<V;s++)for(let[f,c]of adj[s]){function cl(v,p,d,z){if(v===s&&p!==f&&d>=4)C[d].add(z);if(d===N)return;for(let[w,o]of adj[v])if(w!==p)cl(w,v,d+1,z+o)}cl(f,s,1,c)}
let CS=Array.from({length:N+1},()=>new Set());CS[0].add(0n);for(let l=4;l<=N;l+=2){for(let z of C[l])CS[l].add(z);for(let k=4;k<=l-4;k+=2)for(let z of C[k])for(let q of CS[l-k])CS[l].add(z+q)}
const bin=[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]];let R=Rs.map(row=>[S,...row.map(x=>mp(parse(x),parse(x)))]),memo=new Map;
function norm2(ns){ns.sort((a,b)=>b-a);let key=ns.join(',');if(memo.has(key))return memo.get(key);let p=[S,0n,0n,0n,0n];for(let n of ns.concat(Array(32-ns.length).fill(0))){let q=[0n,0n,0n,0n,0n];for(let k=0;k<=4;k++)for(let j=0;j<=k;j++)q[k]+=BigInt(bin[k][j])*mp(p[k-j],R[n][j]);p=q}memo.set(key,p);return p}
function val(z){let ar=[],ns=[],w=S;for(let i=0;i<32;i++){let n=Number((z>>BigInt(4*i))&15n);if(n){ar.push([n,i]);w=mp(w,mp(r[n][1],r[n][1]));ns.push(n)}}ar.sort((x,y)=>y[0]-x[0]);let p=Array.from({length:16},(_,i)=>i);function rt(v){while(p[v]!==v){p[v]=p[p[v]];v=p[v]}return v}for(let[n,i]of ar){let[u,v]=und[i],U=rt(u),V=rt(v);if(U===V)w*=BigInt((n+1)**2);else p[U]=V}return norm2(ns).map(x=>mp(w,x))}
let totals=Array(5).fill(0n);for(let d=4;d<=N;d+=2){for(let z of CS[d]){let a=val(z);for(let k=0;k<5;k++)totals[k]+=a[k]}}
let bounds=[".001084",".01491",".17926","2.15331","29.157"];for(let k=0;k<5;k++)A(totals[k]<parse(bounds[k]),"closed low moment "+k);
let G={0:[0,5.018,2.314,44.183],4:[4,13,44,160],6:[5,20,78,313],8:[8,52,309,1637],10:[11,92,750,5411],12:[14,164,1824,18408],14:[14,178,2117,23118],16:[17,266,3901,53110],18:[21,385,6903,116198]};
for(let d=0;d<=18;d+=2){if(d===2)continue;let mx=[0n,0n,0n,0n];function chk(ns){let v=norm2(ns);for(let k=0;k<4;k++)if(v[k+1]>mx[k])mx[k]=v[k+1]}function rec(rem,hi,ns){chk(ns);for(let n=Math.min(rem,hi);n>=1;n--)rec(rem-n,n,ns.concat(n))}if(d===4||d===6)chk(Array(d).fill(1));else rec(d,Math.floor(d/3),[]);for(let k=0;k<4;k++)A(mx[k]<=mp(parse(String(G[d][k])),parse(String(G[d][k]))),"groundmax "+d+","+k)}
console.log("Bessel intervals, exact low moments, ground maxima PASS");
```

## 9. Uniform incidence eigenmode improvement (supersedes aggregate of §8)
Let U1=Σ_{32 temporal e} B_e on single-replica transfer, U2=Σ_{e,f}B_ef. From bounds used for C_m: by Cauchy Schwarz on number of tuples, ||U1||HS≤sqrt(32·.52)<4.08, ||U2||HS≤32 sqrt65<258. U1 PSD; ground mean ≤32(.0075)(1+h4)<.241, hence ||U1ψ||²≤4.08·.241<.984.
Ground U2 expectation in latent label distribution is ≤Σπ_n Σ_{ordered e,f}|t_{ef}(n)|. At zero labels baseline32(.886904). At D4 or6 all fundamental cycle, bound (32−D)(.886904)+D(.035749)+D(D−1)(1.846225)^2. At D8..18, bound 32(.886904)+D·max_{1≤n≤floor(D/3)} |b_n|/n+4D², where b_n=second score ratio upper table, because first ratio≤2n (adjacent Bessel ratios decreasing). Weight each degree by min(.01336,52(.2402)^D), high D≥20 bound as before 52(.2402)^20·32²(40/3+3)^2. Rational substitution total <30.713<31.
Single replica temporal score sum over four bonds has second moment: same bond4[31+258 h3], adjacent different8[.984+4.08² h2], opposite4[.241²+2r(.984)+r²4.08²], total <132.6 (trace denominator ≥1). Centering can only reduce. All plaquette sum equals half sum of three temporal-axis sums, Minkowski L² yields variance ≤2.25·132.6. For weighted 192 leading plaquette features, uniform normalized vector v=(1,…,1)/√192 thus has variance c=v*C_LL v<(.2402)^4·2.25·132.6/192<.00518.

Strict vertex-disjoint pair graph degree159, complement offdiagonal conflict adjacency B is 32-regular; linear incidence A satisfies A*A=s(159 I+J−I−B), s=c0²r₁⁴<.000768242. On uniform vector eigenvalue318s, on orthogonal complement ≤190s (||B||≤32). Hence A*A≤s(190I+128P_v). For any known feature block H, frame Cauchy Schwarz yields ||P_v C_LH||HS²≤c||C_HH||op≤c√E_H. Thus linear cross squared with L bounded a_L=s(190 E_L+128 c√E_L)<.00039537; with other neutral O bounded a_O=s(190 E_OL+128 c√E_O)<.00010886 (use §8 E_OL<.000613,E_O<.001447).
Linear self squared tr(C_LL A*A C_LL A*A) monotone in PSD factor and ≤s²[190² E_L+2·190·128 c√E_L+128² c²]<.00006172. 
Full pair cross with L ≤[√a_L+√.000025]², with O ≤[√a_O+(.001447·.0000136)^(1/4)]². Pair self ≤[√.00006172+2√.24431√.000025+√.0000136]². Adding known .00710 and double cross gives <.00961 (numeric upper ≈.009603). Repaired .01470 threshold leaves sufficient remaining arbitrary-sector tail HS² <.000539 by PSD (exact cap about .000539). This reduces earlier linear-copy penalty but connected degree8+, other disconnected families and their cross remain unproved. All constants use the same archive-conditional spectral assumptions as preceding.

Numerical rounding correction: with rounded combined bound .00961 and threshold .01470, exact residual cap (√.01470−√.00961)^2 = .0005388410042757908; use strict sufficient E_R<.000538 (not literal .000539).


**Independent review:** Independent §§1–9 audit PASS. Exact low-moment checker independently replayed. Enlarged known total <.00961 and sufficient residual <.000538 conditional on input assumptions. Later connected and high loops not included.


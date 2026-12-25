# Actual odd-three neutral degree8 no-edge scalar two-plaquette products: centered multi-mark moments

Dec 25, 2026. **Author exact derivative census, Bessel guards, geometry and integer multi-mark assembly PASS; independent analytic/numerical review requested.** Inputs conditional on audited 2D projected transfer precursor, actual sharper neutral ground δ=.008162 and h3=.000289, plaquette mean μ∈[2r1,.498]. Fixed β=1 3³ only. Covers 2754 neutral Haar-normalized scalar products on distinct plaquettes with no shared edge (1944 vertex-disjoint,810 shared-vertex scalar); other angular modes not included. No finite seed claim.

## A. Exact centered expansion and reference transfer constants

For P elementary trace χP, X_P=χP−μ. For distinct no-edge pair, PQ−E PQ equals centered Y with Y=X_P X_Q+μ(X_P+X_Q); constant μ² drops. Thus raw Gram of Y PSD dominates centered Gram in PSD order, so HS² and op of original centered family ≤ those of raw Y. For pair (P,Q),(R,S), bound raw moment |E Y_PQ Y_RS| by absolute centered 4-mark moment + μ times four 3-mark moments + μ² times four 2-mark moments. For D4 cross, actual covariance with X_R equals E X_R X_P X_Q+μ(E X_R X_P+E X_R X_Q) exactly. No independence or surrogate measure used.

Choose any cubic axis as transfer time. Three slices, intervals. Spatial plaquette marks multiply centered χ on slice, temporal plaquette marks modify one spatial-link kinetic convolution. For ≤4 marked plaquettes there exists choice with ≤2 temporal marks (pick most frequent orientation normal); code takes min over all such time axes. Let normalized physical transfer T=G/λ0 (vacuum eigenvalue1), P_ψ projector, R=T−P_ψ. Then actual period3 expectation is trace of alternating spatial multiplications and marked temporal kernels divided by Z'=1+h3. Use denominator≥1. Neutral excited norm η=.016061497274; all center sectors excited HS² caps H2=[.001490844824,.004812773381,.004812773381,.000061894880], norms Eta=[.016061497274,.027418381829,.027418381829,.007867329879]. h3≤.000289. All plaquette marks center even so trace paths containing P_ψ only enter neutral sector. All-Q trace paths may include all sectors.

## B. Exact one/two temporal derivative HS census

Raw kinetic Fourier single trace multiplier ℓ_n=2(n+q_n), q_n=I_(n+2)(1)/I_(n+1)(1). m0=2r1, a_n=ℓ_n−m0≥0 (zero at n0) and ≤2n. Let D_e positive marked transfer with relative multiplier a_n on edge e. Actual centered single mark B_e=(D_e−αG)/λ0, α=μ−m0∈[0,.01762]. Distinct pair temporal marks in same interval on different edges e,f exactly B_ef=(D_ef−α(D_e+D_f)+α²G)/λ0 where D_ef PSD a_n a_m factor. Same edge repeated centered trace-square uses relative coefficient b_n=(a_n−α)²+4(−n+q_n'(1)). Since adjacent Bessel ratio q_n(t) increasing and q_n(t)/t decreasing (positive series coefficient ratio), 0≤q'_n(1)≤1/[2(n+2)]. Therefore −4n≤b_n≤a_n²+α²+1; for n≥2, a_n≥2n−.4804 gives a_n²≥4n; n1 exact a1>1.8 so a1²+1≥4; n0 trivial. Hence |b_n|≤a_n²+1.001. Signed marked operator B_ee is bounded in PSD sandwich by ±(D_e^(2)+1.001G)/λ0 where D_e^(2) multiplier a_n². Schatten p bounds follow from B=A^1/2 C A^1/2, ||C||≤1; offdiag block bounds by √(A00||QAQ||). No false positivity assumption on products.

Neutral physical projected kinetic-square diagonal enumerates all nonempty 18-link supports containing e0 horizontal (origin to x+1), parity boundary zero and center-cut charge. No vertex degree1. Collapse degree-two paths, retaining common irrep labels, bound junction characters by L²/L³/L⁴ Haar Hölder (see prior audited transfer). For one marked edge use path label summand a_n² r_n^(2l). For two marks on different paths multiply both derivative-weight path sums; on same path use a_n^4. Every support weight product z is rounded upward, so replacing a path factor by derivative-weight upper via z*markedFactor/unmarkedFactor rounded upward is safe. Repeat for f=0..17 with e0 fixed. Tail n≥13 uses factorial r_n bound and twice next weighted term (a_n≤2n, ratio<1/2 including fourth power). Multiply by exact D2=∫μ2² via symmetric AM-GM, root per sector. Cube sums aggregate HS→Schatten3. Census 19642 support geometries containing e0, 538714 compatible support-parity pairs. Exact per-sector HS D_e=(.047218915826,.138619703501,.016061368461,.009802643150); D_ef table from checker below (18×4).
For any temporal pair, use spatial translation and coordinate swap sending first edge to e0. Neutral sector fixed, nonneutral sectors may permute harmlessly for aggregate cube sums. Time interval choice exact and no pointwise inference from average derivative count.

## C. Vacuum/excited 2×2 block moment bounds

For each operator A or B, store bound on |PAP| scalar, ||PAQ||/||QAP||, ||QAQ|| in neutral sector for vacuum-containing words. For temporal B also total ||Q B Q||3 across all sectors. Unmarked T has block diag(1,η), offdiagonal zero, Q Schatten3≤h3^(1/3). Let d0=HS(D_e neutral), Dagg=(sum sector HS³)^(1/3), etc. Single marked B:
exact Tr(T² B)=0 because actual centered mark mean0. Thus |B00|≤Σ sector H2_i(d_i+α Eta_i)=.000820528466 outward; B01≤√(d0(α+B00))=.029508334 (PSD D_e implies squared norm≤op times vacuum expectation), B11 neutral≤d0+αη=.047501920. Q Schatten3≤Dagg+α h3^(1/3).
Distinct double B_ef: B00≤D_ef0+2α(α+B00single)+α²; B01≤D_ef0+2α B01single; neutral B11≤D_ef0+2αd0+α²η; aggregate Q Schatten3≤D_efagg+2αDagg+α²h3^(1/3).
Repeated B_ee: A=D_e^(2)/λ+1.001T domination. A00≤D2_ee0+1.001, Qneutral op≤D2_ee0+1.001η, offdiag≤sqrt(product). B00 via actual Var χP≤.934 and thermal remainder bounded by sum H2_i(D2_ee,i+1.001 Eta_i), so ≤.934(1+h3)+remainder. Q Schatten3≤D2_ee,agg+1.001 h3^(1/3).

For sequence A0 B0 A1 B1 A2 B2, expand each identity at the six interfaces as P+Q. Every binary block word except all-Q has rank1 at some interface, hence trace absolute ≤product of scalar/column/op bounds along word (cyclic trace, Cauchy); marks preserve center so all intermediate Q here neutral. All-Q word bounded by product three temporal Q Schatten3 norms times three spatial sup norms. Exact integer sum all 63 rank-containing words plus all-Q. Not a vacuum-only approximation. Denominator Z'≥1. This permits arbitrary placements including coincident marks and both temporal marks in same interval.

## D. Spatial slice products and rectangle mark

For each slice A=∏ X_P over its marked spatial faces (multiplicity 1/2, at most4 marks). Sup M^n, M=2.498. For distinct selected face set S (≤4) with connected complementary dual graph in 3×3 torus, every selected face has a distinct private edge into complement because each vertex has four distinct dual neighbors and ≤3 other selected faces. Dual spanning tree integration of complement yields reference independent central face holonomies under open selected ν, density (1+Δ)/(1+EνΔ) with |Δ|≤epsilon_m=Σ_{n≥1}(n+1)^2 r_n^(9−m), m=|S|. TV≤epsilon/(1−epsilon), computed conservatively r_n≤(.25)^n with positive series. This is previous audited rectangle/gluing argument, no disk-complement assumption. For disconnected complement (only m=4, all marks distinct) use one-face Hölder/sup bound, not small TV. Joint open central moments: |m1|=|2r1−μ|≤α, m2≤.89, m4≤2 (exact Bessel interval guards from χ1 powers). Reference mean bound product of m1/m2 +2TV M^n, reference norm² product of m2/m4 +2TV M^(2n); for nonnegative squares 2TV is conservative. Vacuum ψ−u norm≤δ gives |A00|≤refMean+2δ√refSq+δ²||A||, column norm≤√refSq+δ||A||. For n=1 tighten A00≤4h3 since actual centered mean. Q op≤sup. For identity no mark, diag(1,1), zero offdiag. Actual Varχ≤.934 guard follows reference m2 and TV1, vacuum norm perturb, thermal mixture; used to cap 2-mark identical case.

For planar D6 rectangle G adjacent two faces in spatial plane, choose its normal as transfer time. Reference center ν0=2r1²; actual mean shift≤4TV2+4δ+4h3<.035, hence |χG−ν_actual|≤2.152. With selected rectangle face holonomies A,B based common endpoint and orientations, χG=χ(AB) (up to inverse). Under connected complement, each selected face has private exterior edge; group-valued central independence gives E[χ(AB) | classes χA,χB]=χAχB/2. If n=1/2 distinct marked spatial X in same slice as G, reference product mean around ν0 is exactly zero if no rectangle face overlap, r1 Varχ × outside m1 product if one face overlaps, and bounded .5[(Varχ)^2+2(2r1)Varχ α] if both overlap. Actual ν shift contributes ≤.035 α^n; TV signed error ≤2TV_m sup. Reference norm² bound from G sup times X moments, and n0 rectangle variance≤1 by SU2 convolution plus shift²<1.01. Vacuum and columns as above. Disconnected complement use sup. n0 vacuum centered mean≤4h3. This validates arbitrary rectangle+1/2 plaquette marks; G spatial normal chosen, remaining temporal marks use same B blocks.

## E. Geometry and exact results

81 elementary plaquettes. All unordered no-edge pairs exactly2754, including 1944 disjoint-vertex and810 shared-vertex scalar. Exact cubic isometry group 1296 maps plaquette/support indices, nine pair orbits. For representative a, sum all b and multiply orbit size; actual moment invariant and b family bijective, irrespective bound's orientation tie. Same for D4 cross all81 and D6 planar rectangle cross all162. Full scalar original centered covariance HS² ≤ raw Y HS² by PSD compression; same op. Weight r1^16 self, r1^12 D4 cross, r1^14 D6 planar cross, r1<.2402. Exact scaled10^30 outputs:
E_full 4054465375871392526571716 <.000004054466
E_residual XC product only 332684499180384084913549 <.000000332685
eta_full 1001950805298824205739206787 <.001001951
C_D4_full 45747148644594844894771759 <.000045747149
C_D4_residual 126634617073262075303256 <.000000126635
C_D6_planar_full 3702453466309673582641387 <.000003702454
C_D6_planar_residual 824601732041306419933313 <.000000824603.
No shared-edge theta or shared-vertex imaginary extra mode, no other D6 families in planar cross, no full finite seed. A linear-incidence D4-based residual bound can safely handle remaining D6 direct cross if not separately audited.

## F. Standalone exact derivative census checker
```js

const Q=10n**60n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q),min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
function pow(a,n){let z=Q;for(let i=0;i<n;i++)z=mul(z,a);return z}
const fact=[1n];for(let i=1;i<=160;i++)fact.push(fact[i-1]*BigInt(i));
function I(beta,n){let lo=0n,hi=0n;for(let k=0;k<=40;k++){let p=2*k+n,d=2n**BigInt(p)*fact[k]*fact[k+n],a=Q*BigInt(beta)**BigInt(p);lo+=a/d;hi+=ce(a,d)}let k=41,p=2*k+n,d=2n**BigInt(p)*fact[k]*fact[k+n],a=Q*BigInt(beta)**BigInt(p);hi+=ce(2n*a,d);return [lo,hi]}
function rr(beta,n){if(n===0)return Q;let [l,h]=I(beta,n+1),[a,b]=I(beta,1);return ce(h*Q,a)}
function rootCe(x,k){if(x<2n)return x;let h=1n;while(h**BigInt(k)<x)h*=2n;let l=h/2n;while(h-l>1n){let m=(h+l)/2n;if(m**BigInt(k)>=x)h=m;else l=m;}return h}
const rr1=Array.from({length:13},(_,n)=>rr(1,n)),r24=rr(4,2),r22=rr(2,2),r1hi=rr1[1];
function tailWeight(l){let n=13,r=ce(Q,2n**BigInt(n)*fact[n+1]);return 2n*BigInt((n+1)**2)*pow(r,2*l)}
let W=new Map();function w(l,t,p,cyc,k,skip1=false){let key=[l,t,p,cyc?1:0,k??0,skip1?1:0].join(",");if(W.has(key))return W.get(key);let a=tailWeight(l);for(let n=p?(skip1?3:1):2;n<=12;n+=2){let d=BigInt(n+1),f;if(cyc&&n===1)f=Q+3n*pow(r24,k);else if(t===2)f=d*d*Q;else {let er=t===3?6:4;f=d*rootCe(d*Q**BigInt(er),er)}a+=mul(f,pow(rr1[n],2*l))}W.set(key,a);return a}

const E=[],V=9;let v=(x,y)=>(x+3)%3+3*((y+3)%3);for(let y=0;y<3;y++)for(let x=0;x<3;x++){E.push([v(x,y),v(x+1,y),(x===2?1:0)]);E.push([v(x,y),v(x,y+1),(y===2?2:0)])}
let [a,b]=I(1,1),[c,d]=I(2,1),ratio=ce(d*Q*Q,4n*a*a);
let s2=Q;for(let n=1;n<=12;n++)s2+=pow(rr(2,n),9);
s2+=2n*pow(ce(Q,fact[14]),9);let D2=mul(pow(ratio,9),s2);
function wt(l,t,p,cyc=false,fix=0){let key=[l,t,p,cyc?1:0,fix].join(',');if(wtMap.has(key))return wtMap.get(key);let a=fix?0n:tailWeight(l);for(let n=fix|| (p?1:2);n<=(fix||12);n+=2){let d=BigInt(n+1),f;if(cyc||t===0)f=d*d*Q;else if(t===2)f=d*Q;else if(t===3)f=d*rootCe(d*Q**6n,6);else if(t===4)f=d*rootCe(d*Q**4n,4);else if(t===5)f=d*rootCe(d*d*Q**5n,5);else throw Error('p');a+=mul(f,pow(rr1[n],2*l))}wtMap.set(key,a);return a}
const wtMap=new Map();const p12=a=>String(ce(a*10n**12n,Q));
const extFactor=Array.from({length:5},(_,n)=>[Q,Q,Q,rootCe(BigInt(n+1)*Q**6n,6),rootCe(BigInt(n+1)*Q**4n,4),rootCe(BigInt((n+1)**2)*Q**5n,5)]);

// Neutral physical external charge none, exact per-edge double derivative census.
const mapD=new Map();function wd(l,t,p,cyc,fix,pure,k){let key=[l,t,p,cyc?1:0,fix,pure?1:0,k].join(",");if(mapD.has(key))return mapD.get(key);let a=0n;
if(!fix){let n=13,r=ce(Q,2n**BigInt(n)*fact[n+1]);a=2n*BigInt((n+1)**2)*BigInt((2*n)**(2*k))*pow(r,2*l)}
for(let n=fix||(p?1:2);n<=(fix||12);n+=2){let d=BigInt(n+1),f;if(pure)f=Q;else if(cyc||t===0)f=d*d*Q;else if(t===2)f=d*Q;else if(t===3)f=d*rootCe(d*Q**6n,6);else if(t===4)f=d*rootCe(d*Q**4n,4);else if(t===5)f=d*rootCe(d*d*Q**5n,5);else throw Error('p');
let qn=ce(I(1,n+2)[1]*Q,I(1,n+1)[0]),q0=I(1,2)[0]*Q/I(1,1)[1],an=2n*(BigInt(n)*Q+qn-q0);a+=mul(mul(f,pow(rr1[n],2*l)),pow(an,2*k));}
mapD.set(key,a);return a;}
let ext=new Uint8Array(9),par=[];for(let P=0;P<1<<18;P++){let z=0,ch=0;for(let i=0;i<18;i++)if(P>>i&1){z^=(1<<E[i][0])^(1<<E[i][1]);ch^=E[i][2]}if(z===0)par.push([P,ch])}
let data=new Array(1<<18),valid=0;
function geom(S){let ds=new Uint8Array(9),inc=Array.from({length:9},()=>[]);for(let i=0;i<18;i++)if(S>>i&1){let[a,b]=E[i];ds[a]++;ds[b]++;inc[a].push(i);inc[b].push(i)}for(let i=0;i<9;i++)if(ds[i]===1)return null;
let seen=0,paths=[];for(let a=0;a<9;a++)if(ds[a]>2)for(let e of inc[a])if(!(seen>>e&1)){let m=0,l=0,z=a,w=e;for(;;){seen|=1<<w;m|=1<<w;l++;let[u,t]=E[w];z=u===z?t:u;if(ds[z]>2)break;w=inc[z][0]===w?inc[z][1]:inc[z][0]}paths.push([m,l,z===a?0:Math.max(ds[a],ds[z]),false]);}
for(let e=0;e<18;e++)if((S>>e&1)&&!(seen>>e&1)){let m=0,l=0,a=E[e][0],z=a,w=e;for(;;){seen|=1<<w;m|=1<<w;l++;let[u,t]=E[w];z=u===z?t:u;if(z===a)break;w=inc[z][0]===w?inc[z][1]:inc[z][0]}paths.push([m,l,0,true]);}if(seen!==S)throw Error('support');return paths;}
for(let s=1;s<1<<18;s+=2){let g=geom(s);if(g){data[s]=g;valid++}}
let single=[0n,0n,0n,0n],doub=Array.from({length:18},()=>[0n,0n,0n,0n]),cnt=0;
for(let[P,ch]of par){let rest=((1<<18)-1)^P;for(let S=rest;;S=(S-1)&rest){let paths=data[P|S];if(paths){let z=Q,ls=[],own=-1;for(let i=0;i<paths.length;i++){let[m,l,t,cyc]=paths[i];if((P&m)!==0&&(P&m)!==m)throw Error('parity');let pp=+(!!(P&m)),f=wt(l,t,pp,cyc);z=mul(z,f);ls.push([m,l,t,cyc,pp,f]);if(m&1)own=i}if(own<0)throw Error('missing mark');
let [m,l,t,cyc,pp,f]=ls[own],a=wd(l,t,pp,cyc,0,false,1),b=wd(l,t,pp,cyc,0,false,2),za=ce(z*a,f),zb=ce(z*b,f);single[ch]+=za;
for(let i=0;i<ls.length;i++){let[m,l,t,cyc,pp,f]=ls[i],zz=i===own?zb:ce(za*wd(l,t,pp,cyc,0,false,1),f);for(let e=0;e<18;e++)if(m>>e&1)doub[e][ch]+=zz}cnt++}if(!S)break}}
let hs=x=>p12(rootCe(mul(x,D2)*Q,2));console.log(JSON.stringify({valid,cnt,single:single.map(hs),double:doub.map(r=>r.map(hs)),EDGES:E}));
```

## G. Standalone exact multi-mark assembly, Bessel guards and planar rectangle cross
```js
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))},mul=(a,b)=>ce(a*b,Q),p=(a,n)=>{let v=Q;while(n--)v=mul(v,a);return v},div=(a,b)=>ce(a*Q,b),root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let m=(l+h)/2n;if(m*m>=a*Q)h=m;else l=m}return h},root3=a=>{let l=0n,h=Q,z=a*Q*Q;while(h**3n<z)h*=2n;while(h-l>1n){let m=(l+h)/2n;if(m**3n>=z)h=m;else l=m}return h},A=(x,m)=>{if(!x)throw Error(m)},min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b,prod=a=>a.reduce(mul,Q);
const r=P(".2402"),mu=P(".498"),alpha=P(".01762"),M=P("2.498"),delta=P(".008162"),eta=P(".016061497274"),h3=P(".000289"),tg=root3(h3),H2=[".001490844824",".004812773381",".004812773381",".000061894880"].map(P),Eta=[eta,P(".027418381829"),P(".027418381829"),P(".007867329879")];
const Ds=[".047218915826",".138619703501",".016061368461",".009802643150"].map(P),DU=[[87439438055,256002212309,29684189229,18235382105],[61103781839,21068804918,21068804918,10719054148],[13361676298,254235086803,2425386709,14229867750],[61103781839,21068804918,21068804918,10719054148],[13361676298,254235086803,2425386709,14229867750],[5348069792,20827640280,3288334111,10074578093],[61592242095,4665636547,20964173219,1698366247],[5348069792,3288334111,20827640280,10074578093],[8127758238,20978727836,2096445789,7985468166],[5348069792,3288334111,20827640280,10074578093],[8127758238,20978727836,2096445789,7985468166],[1624595799,3473560718,3473560718,11176215668],[61592242095,4665636547,20964173219,1698366247],[61103781839,21068804918,21068804918,10719054148],[8127758238,20978727836,2096445789,7985468166],[61103781839,21068804918,21068804918,10719054148],[8127758238,20978727836,2096445789,7985468166],[5348069792,20827640280,3288334111,10074578093]].map(row=>row.map(v=>BigInt(v)*10n**18n));
let sum=a=>a.reduce((x,y)=>x+y,0n),dagg=root3(sum(Ds.map(x=>p(x,3))));
let b00=sum(Ds.map((d,i)=>mul(d+mul(alpha,Eta[i]),H2[i]))),b01=root(mul(Ds[0],alpha+b00)),b11=Ds[0]+mul(alpha,eta);
let B=[{m:[Q,0n,0n,eta],hs:tg},{m:[b00,b01,b01,b11],hs:dagg+mul(alpha,tg)}];let pairs=DU.map((d,i)=>{
 let d3=root3(sum(d.map(x=>p(x,3))));
 if(i===0){let A0=d[0]+P("1.001"),Aq=d[0]+mul(P("1.001"),eta),off=root(mul(A0,Aq)),vac=mul(P(".934"),Q+h3)+sum(d.map((x,k)=>mul(x+mul(P("1.001"),Eta[k]),H2[k])));return {m:[vac,off,off,Aq],hs:d3+mul(P("1.001"),tg)}}
 let bb=d[0]+2n*mul(alpha,alpha+b00)+p(alpha,2),off=d[0]+2n*mul(alpha,b01),op=d[0]+2n*mul(alpha,Ds[0])+mul(p(alpha,2),eta);
 return {m:[bb,off,off,op],hs:d3+2n*mul(alpha,dagg)+mul(p(alpha,2),tg)}
});
let TV=[0n];for(let m=1;m<=4;m++){let t=p(P(".25"),9-m),eps=0n;for(let n=1;n<=20;n++)eps+=BigInt((n+1)**2)*p(t,n);eps+=2n*22n**2n*p(t,21);TV.push(div(eps,Q-eps))}
function connected(faces){let rem=Array.from({length:9},(_,i)=>i).filter(x=>!faces.includes(x));let seen=new Set([rem[0]]),queue=[rem[0]];while(queue.length){let v=queue.pop(),x=v%3,y=Math.floor(v/3);for(let w of [(x+1)%3+3*y,(x+2)%3+3*y,x+3*((y+1)%3),x+3*((y+2)%3)])if(rem.includes(w)&&!seen.has(w)){seen.add(w);queue.push(w)}}return seen.size===rem.length}
let Acache=new Map(),ID={m:[Q,0n,0n,Q],op:Q,key:""};
function Amark(faces){if(!faces.length)return ID;let cnt={};for(let x of faces)cnt[x]=(cnt[x]||0)+1;let v=Object.values(cnt).sort((a,b)=>a-b),m=v.length,n=faces.length,conn=connected(Object.keys(cnt).map(Number)),key=v.join("")+(conn?"c":"n");if(Acache.has(key))return Acache.get(key);let op=p(M,n),refMean,refSq;
if(conn){refMean=prod(v.map(k=>k===1?alpha:P(".89")))+2n*mul(TV[m],op);refSq=prod(v.map(k=>k===1?P(".89"):P("2")))+2n*mul(TV[m],p(op,2));}
else{A(n===4&&m===4,'disconnected complement only 4');let m4=P("2")+2n*mul(TV[1],p(M,4));refMean=m4;refSq=mul(p(M,4),m4)}
let b=root(refSq)+mul(delta,op),a=refMean+2n*mul(delta,root(refSq))+mul(p(delta,2),op);if(n===1)a=min(a,4n*h3);let res={m:[min(a,op),min(b,op),min(b,op),op],op,key};Acache.set(key,res);return res}
let momentCache=new Map(),blockCache=new Map();
function capBlocks(AA,BB,keys){let key=AA.map(x=>x.key).join(";")+"|"+keys.join(",");if(blockCache.has(key))return blockCache.get(key);let X=[AA[0].m,BB[0].m,AA[1].m,BB[1].m,AA[2].m,BB[2].m],z=0n;
for(let bits=0;bits<63;bits++){let y=Q;for(let k=0;k<6;k++){let a=bits>>k&1,b=bits>>((k+1)%6)&1;y=mul(y,X[k][2*a+b]);if(!y)break;}z+=y}z+=prod(AA.map(a=>a.op))*0n;z+=prod([...AA.map(a=>a.op),...BB.map(b=>b.hs)]);blockCache.set(key,z);return z;}
const N=27,id=x=>((x[0]+3)%3)+3*((x[1]+3)%3)+9*((x[2]+3)%3),xyz=v=>[v%3,Math.floor(v/3)%3,Math.floor(v/9)],edge=(a,b)=>Math.min(a,b)*27+Math.max(a,b),step=(v,a,s=1)=>{let x=xyz(v);x[a]+=s;return id(x)};
let pla=[];for(let v=0;v<N;v++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){let u=step(v,a),w=step(v,b),z=step(u,b);pla.push({v,ax:[a,b],normal:3-a-b,xyz:xyz(v),es:[edge(v,u),edge(u,z),edge(z,w),edge(w,v)].sort((x,y)=>x-y),vs:[v,u,w,z]})}A(pla.length===81,'pla');
function pattern(Ps,t){let dims=[0,1,2].filter(x=>x!==t),s=[[],[],[]],te=[[],[],[]];for(let j of Ps){let f=pla[j],time=f.xyz[t],x=f.xyz[dims[0]],y=f.xyz[dims[1]];if(f.normal===t)s[time].push(x+3*y);else{let dir=f.ax.find(k=>k!==t),ax=+(dir===dims[1]);te[time].push({x,y,ax})}}
if(te.some(x=>x.length>2))return null;let A0=s.map(Amark),keys=[],B0=te.map(es=>{if(es.length<2){keys.push(es.length);return B[es.length]}let[a,b]=es,dx=(b.x-a.x+3)%3,dy=(b.y-a.y+3)%3;if(a.ax){[dx,dy]=[dy,dx]}let ax=b.ax^a.ax,k=2*(dx+3*dy)+ax;keys.push(2+k);return pairs[k]});return capBlocks(A0,B0,keys)}
function moment(Ps){let k=Ps.slice().sort((a,b)=>a-b).join(",");if(momentCache.has(k))return momentCache.get(k);let z=p(M,Ps.length);for(let t=0;t<3;t++){let c=pattern(Ps,t);if(c!==null)z=min(z,c)}if(Ps.length===2&&Ps[0]===Ps[1])z=min(z,P(".934"));momentCache.set(k,z);return z}
let pair=[];for(let i=0;i<81;i++)for(let j=0;j<i;j++)if(!pla[i].es.some(e=>pla[j].es.includes(e)))pair.push([j,i]);A(pair.length===2754,'noedge pair count');
let bypair=new Map(pair.map((x,i)=>[x.join(","),i])),byp=new Map(pla.map((x,i)=>[x.es.join(","),i])),Ts=[];
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];for(let per of perms)for(let sx of [-1,1])for(let sy of [-1,1])for(let sz of [-1,1])for(let d=0;d<27;d++){let a=xyz(d),T=Array.from({length:27},(_,v)=>{let x=xyz(v);return id([sx*x[per[0]]+a[0]+3,sy*x[per[1]]+a[1]+3,sz*x[per[2]]+a[2]+3])});Ts.push(pla.map(f=>{let es=[edge(T[f.vs[0]],T[f.vs[1]]),edge(T[f.vs[1]],T[f.vs[3]]),edge(T[f.vs[3]],T[f.vs[2]]),edge(T[f.vs[2]],T[f.vs[0]])].sort((a,b)=>a-b),i=byp.get(es.join(","));A(i!==undefined,'isometry');return i}))}
let used=new Set(),orbits=[];for(let i=0;i<pair.length;i++)if(!used.has(i)){let[x,y]=pair[i],orb=new Set(Ts.map(t=>bypair.get([t[x],t[y]].sort((a,b)=>a-b).join(","))));A(!orb.has(undefined),'orbit');for(let j of orb)used.add(j);orbits.push([pair[i],orb.size])}A(used.size===2754,'orbit cover');
let Eprod=0n,ER=0n,C4=0n,C4R=0n,rows=[],rowMax=0n;
for(let [a,n]of orbits){let ep=0n,er=0n,c4=0n,c4r=0n,row=0n;
for(let b of pair){let m4=moment([...a,...b]),m3=0n,m2=0n;for(let x of a)m3+=moment([x,...b]);for(let x of b)m3+=moment([x,...a]);for(let x of a)for(let y of b)m2+=moment([x,y]);let cap=m4+mul(mu,m3)+mul(p(mu,2),m2);ep+=p(cap,2);er+=p(m4,2);row+=cap}
for(let q=0;q<81;q++){let c=moment([q,...a]),z=c+mul(mu,moment([q,a[0]])+moment([q,a[1]]));c4+=p(z,2);c4r+=p(c,2)}
Eprod+=BigInt(n)*ep;ER+=BigInt(n)*er;C4+=BigInt(n)*c4;C4R+=BigInt(n)*c4r;if(row>rowMax)rowMax=row;rows.push([a,n,String(ep),String(c4)])}
console.log(JSON.stringify({scale:String(Q),b00:String(b00),b01:String(b01),b11:String(b11),dAgg:String(dagg),TV:TV.map(String),orbits:orbits.length,rows,blockCache:blockCache.size,momentCache:momentCache.size,Eprod:String(mul(p(r,16),Eprod)),ER:String(mul(p(r,16),ER)),C4:String(mul(p(r,12),C4)),C4R:String(mul(p(r,12),C4R)),eta:String(mul(p(r,8),rowMax))}));
let Rect=[];for(let i=0;i<81;i++)for(let j=0;j<i;j++){let a=pla[i],b=pla[j];if(a.normal===b.normal&&a.xyz[a.normal]===b.xyz[b.normal]&&a.es.filter(e=>b.es.includes(e)).length===1){Rect.push({faces:[i,j],t:a.normal,time:a.xyz[a.normal]})}}A(Rect.length===162,'162 planar rectangles');
const MG=P("2.152"),nuShift=P(".035"),rmean=2n*r;
let Gcache=new Map();function AGmark(G,faces){let all=[...new Set([...G,...faces])],m=all.length,n=faces.length,ov=faces.filter(x=>G.includes(x)).length,conn=connected(all),key="G"+n+":"+ov+":"+m+":"+conn;if(Gcache.has(key))return Gcache.get(key);
let op=mul(MG,p(M,n)),refMean=0n,refSq=0n;if(conn){if(ov===1)refMean=mul(mul(r,P(".89")),p(alpha,n-1));else if(ov===2)refMean=ce(p(P(".89"),2)+2n*mul(rmean,mul(P(".89"),alpha)),2n);
refMean+=mul(nuShift,p(alpha,n))+2n*mul(TV[m],op);
if(n===0)refSq=P("1.01")+2n*mul(TV[2],p(MG,2));else refSq=mul(p(MG,2),p(P(".89"),n))+2n*mul(TV[m],p(op,2));}
else{refMean=op;refSq=p(op,2)}
let b=root(refSq)+mul(delta,op),a=refMean+2n*mul(delta,root(refSq))+mul(p(delta,2),op);if(n===0)a=min(a,4n*h3);let z={m:[min(a,op),min(b,op),min(b,op),op],op,key};Gcache.set(key,z);return z}
function momG(G,Ps){let t=G.t,dims=[0,1,2].filter(i=>i!==t),s=[[],[],[]],te=[[],[],[]];for(let j of Ps){let f=pla[j],time=f.xyz[t],x=f.xyz[dims[0]],y=f.xyz[dims[1]];if(f.normal===t)s[time].push(x+3*y);else{let dir=f.ax.find(k=>k!==t);te[time].push({x,y,ax:+(dir===dims[1])})}}
let faces=G.faces.map(j=>pla[j].xyz[dims[0]]+3*pla[j].xyz[dims[1]]),AA=s.map((x,k)=>k===G.time?AGmark(faces,x):Amark(x)),keys=[],BB=te.map(es=>{if(es.length<2){keys.push(es.length);return B[es.length]}let[a,b]=es,dx=(b.x-a.x+3)%3,dy=(b.y-a.y+3)%3;if(a.ax)[dx,dy]=[dy,dx];let k=2*(dx+3*dy)+(a.ax^b.ax);keys.push(2+k);return pairs[k]});return capBlocks(AA,BB,keys)}
let Crect=0n,CrectR=0n;for(let [a,n]of orbits){let s=0n,sR=0n;for(let g of Rect){let z=momG(g,a),u=z+mul(mu,momG(g,[a[0]])+momG(g,[a[1]]));s+=p(u,2);sR+=p(z,2)}Crect+=BigInt(n)*s;CrectR+=BigInt(n)*sR}
console.log(JSON.stringify({Crect:String(mul(p(r,14),Crect)),CrectR:String(mul(p(r,14),CrectR)),Gcache:Gcache.size}));
function Ibound(n){let fact=[1n];for(let k=1;k<100;k++)fact.push(fact[k-1]*BigInt(k));let lo=0n,hi=0n;for(let k=0;k<=25;k++){let z=2n**BigInt(2*k+n)*fact[k]*fact[k+n];lo+=Q/z;hi+=ce(Q,z)}let k=26,z=2n**BigInt(2*k+n)*fact[k]*fact[k+n];hi+=ce(2n*Q,z);return[lo,hi];}
let den=Ibound(1),rr=Array.from({length:5},(_,n)=>{let a=Ibound(n+1);return [a[0]*Q/den[1],ce(a[1]*Q,den[0])]});
const fl=(a,b)=>a*b/Q,fp=(a,n)=>{let v=Q;while(n--)v=fl(v,a);return v};
let m2=Q+3n*rr[2][1]-4n*fp(rr[1][0],2)+p(alpha,2);A(m2<P(".89"),"central marked m2");
let lo=2n*rr[1][0],hi=mu,m4=2n*Q+9n*rr[2][1]+5n*rr[4][1]-4n*fl(lo,4n*(rr[1][0]+rr[3][0]))+6n*mul(p(hi,2),Q+3n*rr[2][1])-8n*fl(fp(lo,3),rr[1][0])+p(hi,4);A(m4<P("2"),"centered m4");
let vActual=p(root(P(".89")+2n*mul(TV[1],p(M,2)))+mul(delta,M),2)+mul(h3,p(M,2));A(vActual<P(".934"),"actual plaquette variance");
A(2n*(Q+rr[2][0]*Q/rr[1][1]-rr[1][1])>P("1.8"),"a1 guard");A(3n*p(rr[2][1],2)<4n*fp(rr[1][0],4),"rectangle reference variance");
A(4n*TV[2]+4n*delta+4n*h3<nuShift,"rectangle mean shift");
console.log(JSON.stringify({m2:String(m2),m4:String(m4),vActual:String(vActual)}));
```

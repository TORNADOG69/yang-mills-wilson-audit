# Actual odd-three D8 same-winding 3+5 neutral covariance via four-external profiles

Dec 25, 2026. **Author exact support/label census and integer assembly PASS, independent audit pending.** Conditional on previously reviewed root/q48 two-site external transfer, neutral trace and adjoint bounds. Entire no-edge same-winding 3+5 family, not mixed winding, not full D8 or finite seed.

## 1. External transfer profile

Choose winding direction x as periodic time (3 slices). The D5 winding detour has 3 positive x links and two transverse steps between adjacent sites in 3×3 slice. Its temporal profile is ordered triple a,a,b with arbitrary repeated site a, adjacent b, position of b, exactly 9*4*3=108. A disjoint straight W is at w outside {a,b}, seven choices. In same orientation disjoint implies no shared vertex; each product F=WχD5 is a distinct normalized gauge invariant rank-one PW mode (all eight links fundamental, weight r1^8). Thus 756 per orientation, 2268 total. All products neutral.

For any ordered pair F,F', external tensor holonomy trace represents their actual raw expectation divided by actual normalized Z. In each temporal interval there are four fundamental external sites (perhaps same site multiplicity 2; no site multiplicity >2 because each product has two different sites). Gauss-charge transfer G_profile=√μ K_profile√μ acts on corresponding external Hilbert space. Spatial detour maps are multiplication by SU2 transporter on one external factor, unitary/isometric and gauge covariant, and commute with scalar μ sandwich. Tensor products of these insertions have norm1. Trace of three transfer factors and bounded interposed maps is bounded by product of their Schatten-3 norms, by Hölder also when external Hilbert spaces differ. No positivity of product beyond this bound assumed.

At equal external site, two fundamental labels decompose exactly n0⊕n2 (spin0⊕spin1), multiplicity one. For general occupancy m≤4 the SU2 fusion multiplicities are m=0 [0], m=1 [1], m=2 [0,2], m=3 [1 twice,3], m=4 [0 twice,2 thrice,4]. Our profiles use only m≤2; other listed multiplicities used for canonical orbit bookkeeping. Since transfer on each external irrep block is direct sum, ||G_profile||3³ is sum of multiplicity times ||G_irrep||3³. The four-profile comparison needs 13 canonical multiset types, under translations, sign/reflection and coordinate swap on 3×3 torus, enumerated exactly. Corresponding new external irrep patterns (other than known no charge, single adjoint and two fundamentals) are 13 listed below. Transfer sector charge permutations induced by symmetry are immaterial because all caps aggregate Schatten-3 over sectors.

## 2. Generalized 2D charge projected diagonal bound

Adapt root's audited 18-link external Gauss-charge enumeration, with ext[v]=SU2 label n≥0 at each vertex (for this family n≤2). Projected kinetic squared diagonal has factor ∫∏ edge characters ∏ ext χ_n(g_v), with edge labels weighted r_n² and d_n. It vanishes if an unlabeled exterior site is degree1, or external n>0 site degree0, or parity edge boundary differs from odd external charges. Collapse maximal degree-two paths away from external sites using Haar character convolution, preserving same labels along path. Endpoints at external degree1 fix edge label to the external irrep by Schur orthogonality. Pure path (both distinct endpoints degree1 external with matching fixed labels) is unique normalized intertwiner path matrix D_n(U_path)/√d_n, whose pointwise squared Frobenius norm exactly1; thus diagonal factor r_n^{2l}. A support consisting only of disjoint such paths is unique tensor product of these rank-one normalized path features, pointwise norm1. Its sandwiched transfer weight λ=∏r_n^l has exact trace λ. This justifies splitting any subset of such pure forests as low rank, without subtracting two upper totals. Path components which are not pure use same absolute Hölder character norms as prior root calculation: at junction degree h including external leg, let p=max(h at endpoints). Integrating each Haar junction, reciprocal budget≤1. Character L² norm1, L³≤d^{1/6}, L⁴=d^{1/4}, L⁵≤d^{2/5} (interpolation L⁴/sup, or L4^4/L∞ combination), selfloop sup d. External characters at that vertex included with degree-specific norm (h=2→1,h=3→d^{1/6},h=4→d^{1/4},h=5→d^{2/5}). When integrating first endpoint of nonloop edge, remaining endpoint fixed; all arguments Haar translates/conjugates. Fixed labels on nonpure paths retained. Dropping other representation admissibility only enlarges upper. Tail n≥13 uses factorial envelope r_n≤(1/2)^n/(n+1)!, geometric ratio<1/2; positive sums and roots outward.

As before, normalized spatial density μ in 2D torus has D2=∫μ²≤7.190503 from exact character partition. Symmetric projected kinetic AM-GM allows HS² sandwiched high ≤D2 times upper diagonal. For a pure disjoint-path low family, ||G_low||3≤Tr G_low≤sum λ. For each relative center sector choose exact best among thresholds on pure forest total degree to sum low weights + HS high. Nonpure high support sums never subtracted. Then aggregate across sectors cube sum. All arithmetic Q=10^60 (Bessel positive series 40 terms + twice next tail, outward n labels, exact roots). Caches only memoize identical character Hölder roots, no numerical shortcut. Exact support/parity loops enumerate all 2^18 edge supports and 1024 compatible parity subgraphs for each pattern.

New aggregate Schatten-3 caps in units 10^-12:
```
000000022 113687436998
000000112 387797534565
000001012 386849297181
000001021 126312284700
000001120 134586998871
000002020 29188969594
000002110 54792576442
001010200 48286109027
000001111 184989986559
000011011 183737231994
000011101 132258357893
001010101 81387885909
001001110 95748766741
```
These are author-exact numerical caps, not neutral continuum data. Known ext two fundamental distances d=1,2 g=.300378360200,.114794280310. Neutral ||G||3³ bound from previously audited lower-rank+thermal decomposition: (1+.016061497274)^3 + .001490844824*.016061497274 +2*.004812773381*.027418381829 +.000061894880*.007867329879. Single adjoint aggregate cube A=Σ four HS³ with HS caps [.039795101399,.083212993477,.083212993477,.008562760364]. Equal-site two fundamentals cube sum neutral+A. Denominator Z≥L2³, L2≥1+36(.24019)^6. All inherited exact guards retained.

## 3. Actual raw Gram and exact low-channel splittings

For F,F' no identical loop use four-profile product norm bound. If straight W=W', globally fuse its two copies into spin0 and adjoint (same line all intervals, transports preserve each irrep; spin0 disappears). Singlet contribution equals ordinary D5-pair raw correlation, bounded by pair profile cap (equal site local fusion as above); adjoint contribution uses one spin1 external at W plus two fundamental sites (if same detour anchor, fundamental pair can locally fuse). Sum their three-factor trace bounds and intersect generic four-profile bound. Analogously if D5=D5' globally, fuse its identical path copy across transport and use straight pair correlation in singlet. For F=F', both identical loops globally fuse, exact scalar channel is 1, two single-adjoint terms each ≤A/Z, and paired adjoint term ≤product g22 profile/Z (d1/d2 lengths). Thus diagonal cap 1+2A/Z+prod g22/Z, avoiding neutral normalization overestimation.

Exact enumeration of ordered profile pairs within one orientation 756² entries, with cap² sum rawSq. Because actual centered raw Gram is M−mmᵀ PSD and ≤M, its HS² and op independently ≤raw positive Gram HS² and op. Maximum row sum of absolute cap gives Schur op bound; no assumption of pointwise covariance ≤raw. Three orientations all neutral; combine via PSD Hilbert-Schmidt triangle E≤9 E_one, op≤3 op_one. Means for Rayleigh: E F cap=prod g_d/Z, with ordered distance sequence histogram 111:108;222:216; others six:72 per orientation as separately replayed D4 cross.

## 4. D6 neutral winding-pair cross

Other family G consists distinct parallel straight winding pairs, 36 per orientation, total108, normalized weight r1^6. Within same orientation compare F to G using identical four-profile bounds; if W shared with either G loop fuse globally and intersect, as above. Centering for two different families uses |Cov|≤|raw|+|E F||E G| (do not use false cross HS monotonicity). E G bound g_d³/Z. For other winding orientation G both winding loops are spatial multiplication marks norm≤2 each in x-time, so raw cross ≤4 product g_d(F)/Z by Schatten. Subtract means via triangle with max E G≤g1³/Z. Count 72 other orientation marks per F; all three F orientations covered.

## 5. Exact results

At r1<.2402, Q=10^36 outward assembly:
- E_one=167810266814714125922000002982 / Q; E_all≤9E_one=1510292401332427133298000026838/Q <.000001510293.
- η_all≤436824278699424412598605662122076/Q <.000436824279.
- Rayleigh mean contribution all ≤3393260927233519275594769224960/Q <.000003393262.
- One-way actual centered D6 winding-pair × D8 neutral 3+5 C≤1288487533912598749114652886375/Q <.000001288489.
- Earlier separate D4 cross <.000004447985.
No within mixed-orientation self direct estimate other than group PSD bound; mixed winding-charge 3+5 families not included. No full seed or gap.

## 6. Exact standalone census checker (Node, may take several minutes)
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
function charge(key){let ext=Uint8Array.from(key,Number);let B=0;for(let i=0;i<9;i++)if(ext[i]%2)B^=1<<i;let par=[];
 for(let P=0;P<1<<18;P++){let z=0,ch=0;for(let i=0;i<18;i++)if(P>>i&1){z^=(1<<E[i][0])^(1<<E[i][1]);ch^=E[i][2]}if(z===B)par.push([P,ch])}
 let data=new Array(1<<18),valid=0;
 function geom(S){
  let ds=new Uint8Array(9),inc=Array.from({length:9},()=>[]);for(let i=0;i<18;i++)if(S>>i&1){let [a,b]=E[i];ds[a]++;ds[b]++;inc[a].push(i);inc[b].push(i)}
  for(let i=0;i<9;i++)if((!ext[i]&&ds[i]===1)||(ext[i]&&ds[i]===0))return null;
  let seen=0,paths=[],extf=Q;
  for(let i=0;i<9;i++)if(ext[i]){
    let degree=ds[i]+1,dim=BigInt(ext[i]+1);
    if(degree>=3)extf=mul(extf,extFactor[ext[i]][degree]);
  }
  const junction=i=>ext[i]||ds[i]>2;
  for(let a=0;a<9;a++)if(junction(a))for(let e of inc[a])if(!(seen>>e&1)){
   let m=0,l=0,z=a,w=e;for(;;){seen|=1<<w;m|=1<<w;l++;let [u,t]=E[w];z=u===z?t:u;if(junction(z))break;w=inc[z][0]===w?inc[z][1]:inc[z][0]}
   let fixed=0;if(ext[a]&&ds[a]===1)fixed=ext[a];if(ext[z]&&ds[z]===1){if(fixed&&fixed!==ext[z])return null;fixed=ext[z]}
   let pure=(a!==z&&ext[a]&&ext[z]&&ext[a]===ext[z]&&ds[a]===1&&ds[z]===1);
   paths.push([m,l,z===a?0:Math.max(ds[a]+(ext[a]?1:0),ds[z]+(ext[z]?1:0)),false,fixed,pure]);
  }
  for(let e=0;e<18;e++)if((S>>e&1)&&!(seen>>e&1)){let m=0,l=0,a=E[e][0],z=a,w=e;for(;;){seen|=1<<w;m|=1<<w;l++;let [u,t]=E[w];z=u===z?t:u;if(z===a)break;w=inc[z][0]===w?inc[z][1]:inc[z][0];}paths.push([m,l,0,true,0,false])}
  if(seen!==S)throw Error("support coverage");return {paths,extf}
 }
 for(let s=0;s<1<<18;s++){let g=geom(s);if(g){data[s]=g;valid++}}
 let tot=[0n,0n,0n,0n],pure2=Array.from({length:4},()=>Array(19).fill(0n)),pure1=Array.from({length:4},()=>Array(19).fill(0n)),nonpure=[0n,0n,0n,0n],cnt=0;
 for(let [P,ch] of par){let rest=((1<<18)-1)^P;for(let S=rest;;S=(S-1)&rest){let sup=P|S,g=data[sup];if(g){
  let {paths,extf}=g,z=extf,good=true;
  for(let [m,l,t,cyc,fixed,pu] of paths){
   if((P&m)!==0&&(P&m)!==m)throw Error('parity path');
   let pp=!!(P&m);if(fixed&&fixed%2!==+pp){good=false;break}
   z=mul(z,pu?pow(rr1[fixed],2*l):wt(l,t,+pp,cyc,fixed))
  }
  if(good){tot[ch]+=z;cnt++;if(paths.length&&paths.every(p=>p[5])){let degree=paths.reduce((s,p)=>s+p[1]*p[4],0),lambda=paths.reduce((s,p)=>mul(s,pow(rr1[p[4]],p[1])),Q);degree=Math.min(18,degree);pure2[ch][degree]+=z;pure1[ch][degree]+=lambda;}else nonpure[ch]+=z;}
 }if(!S)break}}
 let best=[],threshold=[],high=[];for(let ch=0;ch<4;ch++){let cap=rootCe(mul(tot[ch],D2)*Q,2),th=0;for(let k=1;k<=18;k++){let lower=0n,other=nonpure[ch];for(let j=0;j<=18;j++){if(j<=k)lower+=pure1[ch][j];else other+=pure2[ch][j]}let val=lower+rootCe(mul(other,D2)*Q,2);if(val<cap){cap=val;th=k}}best.push(cap);threshold.push(th);high.push(rootCe(mul(nonpure[ch],D2)*Q,2))}
 let aggregate=rootCe(best.reduce((s,x)=>s+pow(x,3),0n)*Q**2n,3);console.log(JSON.stringify({key,valid,par:par.length,cnt,best:best.map(p12),threshold,high:high.map(p12),aggregate:p12(aggregate)}));
}
for(let key of ["000000022","000000112","000001012","000001021","000001120","000002020","000002110","001010200","000001111","000011011","000011101","001010101","001001110"])charge(key);

```

## 7. Exact standalone profile assembly, fused cross and means checker
```js
const transforms=[]; for(let dx=0;dx<3;dx++)for(let dy=0;dy<3;dy++)for(let sw=0;sw<2;sw++)for(let sx of [-1,1])for(let sy of [-1,1]){transforms.push(Array.from({length:9},(_,i)=>{let x=i%3,y=Math.floor(i/3);if(sw)[x,y]=[y,x];return (3+sx*x+dx)%3+3*((3+sy*y+dy)%3)}))}
function canon(ext){return transforms.map(T=>{let a=Array(9).fill(0);for(let i=0;i<9;i++)a[T[i]]=ext[i];return a.join("")}).sort()[0]}
let reps=new Map(),mol=new Map();const fuse=[[[0,1]],[[1,1]],[[0,1],[2,1]],[[1,2],[3,1]],[[0,2],[2,3],[4,1]]];
for(let a=0;a<9;a++)for(let b=a;b<9;b++)for(let c=b;c<9;c++)for(let d=c;d<9;d++){let M=Array(9).fill(0);[a,b,c,d].forEach(i=>M[i]++);let key=canon(M);if(mol.has(key))continue;let ext=Array(9).fill(0),R=[];function rec(i,m){if(i===9){let s=canon(ext);reps.set(s,ext.slice());R.push([s,m]);return;}for(let [n,k]of fuse[M[i]]){ext[i]=n;rec(i+1,m*k)}}rec(0,1);mol.set(key,R)}

let D=[];for(let a=0;a<9;a++)for(let b=0;b<9;b++)if(a!==b&&((a%3===b%3)||(Math.floor(a/3)===Math.floor(b/3))))for(let k=0;k<3;k++){let p=[a,a,a];p[k]=b;D.push(p)}if(D.length!==108)throw Error('D5 census');
let F=[];for(let P of D)for(let w=0;w<9;w++)if(!P.includes(w))F.push({w,P});if(F.length!==756)throw Error('product census');
const Q=10n**36n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(36)).slice(0,36))},mul=(a,b)=>ce(a*b,Q),flmul=(a,b)=>a*b/Q,p=(a,n,f=mul)=>{let v=Q;while(n--)v=f(v,a);return v},div=(a,b)=>ce(a*Q,b),A=(x,m)=>{if(!x)throw Error(m)},min=(a,b)=>a<b?a:b;
function root3(x){let a=0n,b=Q,q=x*Q*Q;while(b*b*b<q)b*=2n;while(b-a>1n){let m=(a+b)/2n;if(m*m*m>=q)b=m;else a=m;}return b;}
const L=Q+36n*p(P(".24019"),6,flmul),Z=p(L,3,flmul),r=P(".2402"),adjHS=[".039795101399",".083212993477",".083212993477",".008562760364"].map(P);
const Aadj=adjHS.reduce((s,x)=>s+p(x,3),0n),neutral3=p(Q+P(".016061497274"),3)+mul(P(".001490844824"),P(".016061497274"))+2n*mul(P(".004812773381"),P(".027418381829"))+mul(P(".000061894880"),P(".007867329879"));
let caps={"000000022":113687436998,"000000112":387797534565,"000001012":386849297181,"000001021":126312284700,"000001120":134586998871,"000002020":29188969594,"000002110":54792576442,"001010200":48286109027,"000001111":184989986559,"000011011":183737231994,"000011101":132258357893,"001010101":81387885909,"001001110":95748766741};
caps=Object.fromEntries(Object.entries(caps).map(([k,v])=>[k,BigInt(v)*10n**24n]));
caps["000000000"]=root3(neutral3);caps["000000002"]=root3(Aadj);caps["000000011"]=P(".300378360200");caps["000001010"]=P(".114794280310");
let pairD0=root3(neutral3+Aadj),pairG=[pairD0,caps["000000011"],caps["000001010"]],distance=(a,b)=>+(a%3!==b%3)+ +(Math.floor(a/3)!==Math.floor(b/3));
const four=new Map();for(let [k,v]of mol)if(v.every(([key])=>caps[key]!==undefined)){let sum=v.reduce((s,[key,m])=>s+BigInt(m)*p(caps[key],3),0n);four.set(k,root3(sum));}
const cached=new Map(),f3=new Map(),c4=(a,b,c,d)=>{let key=[a,b,c,d].sort((x,y)=>x-y).join("");if(cached.has(key))return cached.get(key);let ext=Array(9).fill(0);[a,b,c,d].forEach(i=>ext[i]++);let k=canon(ext),z=four.get(k);A(z!==undefined,'missing profile '+k);cached.set(key,z);return z};
function triple(w,a,b){let u=Math.min(a,b),v=Math.max(a,b),key=[w,u,v].join("");if(f3.has(key))return f3.get(key);A(w!==a&&w!==b,'fused site disjoint others');let ext=Array(9).fill(0);ext[w]=2;
let z;if(a===b){ext[a]=2;let k=canon(ext);z=root3(Aadj+p(caps[k],3))}else{ext[a]=ext[b]=1;z=caps[canon(ext)]}A(z!==undefined,'triple profile');f3.set(key,z);return z}
let pro=a=>a.reduce(mul,Q);let means=F.map(a=>div(pro(a.P.map(x=>pairG[distance(a.w,x)])),Z));
function rawPair(a,b){
 let sameW=a.w===b.w,sameD=a.P.every((x,i)=>x===b.P[i]);
 if(sameW&&sameD){let z=a.P.map(x=>{let ext=Array(9).fill(0);ext[a.w]=ext[x]=2;return caps[canon(ext)]});return Q+div(2n*Aadj+pro(z),Z)}
 let generic=div(pro(a.P.map((x,i)=>c4(a.w,x,b.w,b.P[i]))),Z);
 if(sameW){let sing=pro(a.P.map((x,i)=>pairG[distance(x,b.P[i])])),tri=pro(a.P.map((x,i)=>triple(a.w,x,b.P[i])));generic=min(generic,div(sing+tri,Z))}
 if(sameD){let sing=p(pairG[distance(a.w,b.w)],3),tri=pro(a.P.map(x=>triple(x,a.w,b.w)));generic=min(generic,div(sing+tri,Z))}
 return generic
}
let rawSq=0n,maxRow=0n,partition={diag:0n,shareW:0n,shareD:0n,other:0n};for(let a of F){let row=0n;for(let b of F){let cap=rawPair(a,b);row+=cap;let sq=p(cap,2);rawSq+=sq;let sw=a.w===b.w,sd=a.P.every((x,i)=>x===b.P[i]);partition[sw&&sd?'diag':sw?'shareW':sd?'shareD':'other']+=sq;}if(row>maxRow)maxRow=row;}
let E1=mul(p(r,16),rawSq),Eall=9n*E1,eta=3n*mul(p(r,8),maxRow),mean=3n*mul(p(r,8),means.reduce((s,x)=>s+p(x,2),0n));
let Wpairs=[];for(let a=0;a<9;a++)for(let b=0;b<a;b++)Wpairs.push([a,b]);A(Wpairs.length===36,'D6 pair count');
let sameCross=0n;for(let ai=0;ai<F.length;ai++){let a=F[ai];for(let [b,c]of Wpairs){let cap=div(pro(a.P.map(x=>c4(a.w,x,b,c))),Z);
 if(a.w===b||a.w===c){let other=a.w===b?c:b,sing=pro(a.P.map(x=>pairG[distance(x,other)])),tri=pro(a.P.map(x=>triple(a.w,x,other)));cap=min(cap,div(sing+tri,Z))}
 let mG=div(p(pairG[distance(b,c)],3),Z);let cov=cap+mul(means[ai],mG);sameCross+=p(cov,2);}}
let otherCross=72n*mul(means.reduce((s,x)=>s+p(x,2),0n),p(4n*Q+div(p(pairG[1],3),Z),2)),C6=3n*mul(p(r,14),sameCross+otherCross);
console.log(JSON.stringify({scale:String(Q),rawSq:String(rawSq),maxRow:String(maxRow),E1:String(E1),Eall:String(Eall),eta:String(eta),mean:String(mean),sameCross:String(sameCross),otherCross:String(otherCross),C6:String(C6),partition:Object.fromEntries(Object.entries(partition).map(([k,v])=>[k,String(v)])),four:Object.fromEntries([...four].map(([k,v])=>[k,String(v)]))}));
```

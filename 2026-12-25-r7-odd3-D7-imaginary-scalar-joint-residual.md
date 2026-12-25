# Odd-three cube imaginary and scalar combined conditional residual

Dec 25, 2026. Author exact BigInt replay PASS, independent audit pending. Extends scalar private-W residual note. Conditional means B not bounded, no full D7 claim.

The 108 figure-eight W×P supports per single charge have W and P sharing exactly one vertex, no edge. Scalar WχP as before; imaginary intertwiner I=(4/√3) Im W·Im P with quaternion holonomies based at shared vertex. Exact geometry shows all these P perpendicular to W; hence every plaquette edge is private and none lies on any D3 line of the same charge. Define R^I=average_e (I−T_e I). Since W is fixed outside e and Im P is linear in the quaternion e, conditional trace-coordinate variance gives ||R_e^I||²≤(4/3)E|Im W|². Integrating k winding private links as in scalar proof, the effective product has scale ≤r1(4)^k. E χ(W_eff/unit scale)²≥1−3r2(4)^(3−k) by same adjoint Schur bound; hence E |Im|²≤min(1,3(1+r2(4)^(3−k))/4). Thus imaginary column norm cap D^I_k=(2/√3)r1(4)^k sqrt(min(...)). Outward values in units 10^-6 [1019805,695469,500017,329035], verified exact at r1(4)<.658048,r2(4)<.342. 

Outside e, if target raw feature lacks e and f is private target edge, conditional mean imaginary mark as function e has Lipschitz ≤|Im W|/√3, half the conditional residual norm cap coefficient (2/√3)|Im W|, since one staple is orthogonal and tilted mean map derivative≤1/4. Thus scalar/scalar sparse geometry and half-covariance rule apply with distinct D caps, including after integrating private missing W links. For simple target, conditional variance ≤1 as previously.

Per charge 729 scalar (including theta WχP part), 108 imaginary. Exact integer geometry replays: denominator (144×10^6)^2 for squared residual Gram sums: SS 166457350363707633456, SI and IS each 20749376157952337352, II 5681277758970147240. Combined rowmax numerator 8155915972. Across full combined frame 260334 ordered pairs are identically zero. E_II<.000000583101; one-way C_SI<.000002129621, combined scalar+imag residual E<.000021926753, combined η<.002612890876 (all per charge). For I×simple, exact sum numerators D3 0, D5 6765926489535168, D7 240789378019175424, denominator (12×10^6)^2. Across three charges one-way D3 exactly zero, D5<.000005199508, D7<.000010676237. These bounds include only residual projections, not actual full products.

Conditional mean I has no constant term from its own plaquette staple: T_e Im P=k(|h|) Σ_{Q≠P} Im(P Q†) in compatible based orientation, because Im identity=0. This reduces mean terms to six-edge adjacent merged plaquette loops times W; k=r1(t)/t∈[.1645,.25]. The higher-degree/overlap bound for these terms is still open.

Standalone exact JS:
```js
const n=3,N=27,d=3,id=p=>p.reduce((v,x,i)=>v+((x+n)%n)*n**i,0),xyz=v=>Array.from({length:d},(_,i)=>Math.floor(v/n**i)%n),adj=Array.from({length:N},()=>[]),E=[];
const A=(x,m)=>{if(!x)throw Error(m)},mask=es=>es.reduce((m,e)=>m|(1n<<BigInt(e)),0n),key=(a,b)=>Math.min(a,b)*N+Math.max(a,b);
for(let v=0;v<N;v++)for(let a=0;a<d;a++){let p=xyz(v);p[a]++;let w=id(p),e=E.length;E.push([v,w,a]);adj[v].push([w,e,a,1]);adj[w].push([v,e,a,-1]);}
let idx=new Map(E.map(([v,w],e)=>[key(v,w),e]));A(idx.size===81,'edges');
function cycles(L){let out=[];for(let v=0;v<N;v++){function go(w,path,es,disp){if(path.length===L){for(let[u,e,a,s]of adj[w])if(u===v&&path[1]<w){let D=disp.slice();D[a]+=s;A(D.every(x=>x%3===0),'disp');let q=D.reduce((q,x,i)=>q^((Math.abs(x/3)%2)<<i),0),els=es.concat(e);out.push({es:els,m:mask(els),q})}return}for(let[u,e,a,s]of adj[w])if(u>v&&!path.includes(u)){let D=disp.slice();D[a]+=s;go(u,path.concat(u),es.concat(e),D)}}go(v,[v],[],[0,0,0])}A(new Set(out.map(x=>String(x.m))).size===out.length,'distinct cycles');return out}
let C3=cycles(3),C4=cycles(4),C5=cycles(5),C7=cycles(7);
let S=E.map((_,e)=>C4.filter(P=>P.es.includes(e)).reduce((a,P)=>a|P.m,0n));
let R=C3.filter(W=>W.q===1).flatMap(W=>C4.map(P=>{let es=P.es.filter(e=>!W.es.includes(e));return {W,P,es,q:W.q,k:12/es.length}}));
A(R.length===729&&R.filter(x=>x.k===4).length===108,'basis');
const I=R.filter(({W,P,k})=>k===3&&new Set(W.es.flatMap(e=>E[e].slice(0,2)).filter(v=>P.es.some(e=>E[e].slice(0,2).includes(v)))).size===1).map(a=>({...a,im:true}));A(I.length===108,'imag census');let S0=R;R=[...R,...I];const bit=E.map((_,e)=>1n<<BigInt(e)),has=(M,e)=>(M&bit[e])!==0n;
let mult=E.map((_,e)=>E.map((_,f)=>C4.filter(P=>P.es.includes(e)&&P.es.includes(f)).length));A(mult.every((row,e)=>row.every((x,f)=>e===f?x===4:x<=1)),'unique shared plaquette');let Ds=[1058303,764836,616361,569906],Di=[1019805,695469,500017,329035],DK=a=>a.im?Di:Ds;let stats={};let square=0n,rowmax=0n,diag=0n,zero=0,rows=[];
for(let a of R){let row=0n;for(let b of R){let x=0;for(let e of a.es)for(let f of b.es)if(has(S[f]|b.W.m,e)&&has(S[e]|a.W.m,f)){let ka=a.W.es.filter(w=>!has(S[e]|S[f]|b.W.m,w)).length,kb=b.W.es.filter(w=>!has(S[e]|S[f]|a.W.m,w)).length;
let ceil=(a,b)=>Number((BigInt(a)+BigInt(b)-1n)/BigInt(b));let D=DK(a),J=DK(b);let A=ceil(D[ka]*J[0],1000000),B=ceil(J[kb]*D[0],1000000);let cap=Math.min(A,B);
if(!has(b.W.m|b.P.m,e)) cap=Math.min(cap,Math.ceil(A/2));
if(!has(a.W.m|a.P.m,f)) cap=Math.min(cap,Math.ceil(B/2));
x+=a.k*b.k*cap;}
let X=BigInt(x);square+=X*X;row+=X;let k=(a.im?'I':'S')+(b.im?'I':'S');stats[k]=(stats[k]||0n)+X*X;if(!x)zero++;if(a===b)diag+=X;}
if(row>rowmax)rowmax=row;rows.push(Number(row))}
let cross={};for(let [L,C] of [[3,C3],[5,C5],[7,C7]]){let sum=0n,rowsq=0n,max=0n;for(let a of I){let row=0n;for(let B of C.filter(x=>x.q===1)){let c=BigInt(a.k*a.es.filter(e=>has(B.m,e)).reduce((s,e)=>s+DK(a)[a.W.es.filter(w=>!has(S[e]|B.m,w)).length],0));sum+=c*c;row+=c;}rowsq+=row*row;if(row>max)max=row;}cross[L]={sum:sum.toString(),rowsq:rowsq.toString(),max:max.toString(),count:C.filter(x=>x.q===1).length};}
console.log(JSON.stringify({square:square.toString(),rowmax:rowmax.toString(),diag:diag.toString(),zero,cross,stats:Object.fromEntries(Object.entries(stats).map(([k,v])=>[k,String(v)])),rows:[...new Set(rows)].sort((a,b)=>a-b)}));

const Q=10n**36n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q),p=(a,n)=>{let v=Q;while(n--)v=mul(v,a);return v},r=2402n*10n**32n,a=658048n*10n**30n,b=342n*10n**33n;
for(let k=0;k<4;k++){let s=BigInt(Ds[k])*10n**30n,i=BigInt(Di[k])*10n**30n;A(s*s>=Q*mul(p(a,2*k),Q+3n*p(b,3-k)),'scalar norm');A(i*i>=Q*(k<2?mul(p(a,2*k),Q+p(b,3-k)):ce(4n*p(a,2*k),3n)),'imag norm')}
let Ecap=ce(p(r,14)*square,144000000n**2n),etacap=ce(p(r,7)*rowmax,144000000n),Ccap=Object.entries(cross).map(([L,v])=>ce(3n*p(r,7+Number(L))*BigInt(v.sum),12000000n**2n)),groups=Object.fromEntries(Object.entries(stats).map(([k,v])=>[k,ce(p(r,14)*v,144000000n**2n)]));
A(Ecap<21926753n*10n**24n,'E total');A(etacap<2612890876n*10n**24n,'eta total');A(groups.II<583101n*10n**24n,'imag E');A(groups.SI<2129621n*10n**24n,'cross E');A(Ccap[0]===0n&&Ccap[1]<5199508n*10n**24n&&Ccap[2]<10676237n*10n**24n,'simple cross');
console.log(JSON.stringify({scale:String(Q),Ecap:String(Ecap),etacap:String(etacap),groups:Object.fromEntries(Object.entries(groups).map(([k,v])=>[k,String(v)])),Ccap:Ccap.map(String)}))
```

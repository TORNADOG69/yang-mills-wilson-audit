# Stronger conditional residual frame: private winding links

Dec 25, 2026. Author exact replay PASS, independent audit pending. Extends 2026-12-25-r7-odd3-D7-scalar-conditional-residual.md. Full scalar B+R remains open.

If compatible private P edges e,f nevertheless have e absent from raw target W'∪P', R_e is orthogonal to F_b=W'χP'. Thus covariance with R_f equals −⟨R_e,T_f F_b⟩. The conditional mean as function of x_e is 2W' v·m(h_f), with m(h)=∇log∫exp(h·x)dx, ||Dm||≤1/4 by previous conditional variance proof. W' and the plaquette direction v are fixed outside e,f, since e absent raw F_b. Exact geometry confirms every distinct pair of edges shares at most one plaquette, so h_f depends on e through one orthogonal linear map at most. Consequently T_fF_b has Euclidean Lipschitz constant ≤|W'|/2 as function x_e. Conditional variance at e ≤|W'|²/4, using independent copies and E||X−X'||²≤2 for unit vectors. Cauchy gives |cov|≤v/2. Symmetric refinement when f absent raw first target.

Further choose missing winding edges w∈W outside S_e and outside target support. All winding edges are collinear and pairwise plaquette-independent, and these missing links share no plaquette with e. Consequently conditional averaging over k such links leaves the factor χP−T_eχP untouched and independent of the averaged links. The effective winding trace W_eff has the same product with k single-link mean matrices inserted. Each mean matrix is nonnegative scalar r1(|h|)≤r1(4)<.658048 times a unit SU2 matrix. Conditional on all exterior of W, all three W links have independent tilted Haar laws; the mean matrix factors depend solely on exterior. Schur integration and χ1²=1+χ2 give ||W_eff||²≤r1(4)^(2k)(1+3r2(4)^(3−k)); in the zero-remaining case RHS 4*r1(4)^6 is simply sup. Use r2(4)<.342. Exact outward guards on D_k (sqrt of this RHS) in units 10^-6 are D=[1058303,764836,616361,569906]. Since W_eff is measurable outside e, ||W_eff(χP−T_eχP)||≤D_k via conditional Var ≤1. 

For residual pair, select k_a W edges outside S_e∪S_f∪W' (similarly k_b). Integrating them does not change the other residual or T_fF_b. Thus cap min(D_{ka}D0,D_{kb}D0). If e absent raw b, the improved Lipschitz cap is D_{ka}D0/2; similarly reverse. For cross pure simple G, select W edges outside S_e∪G. If e∈G then conditional linear trace covariance≤1 gives |⟨R_e,G⟩|≤D_k, else exactly zero. These estimates need no vacuum approximation.

All integer caps below rounded upward. Within a single charge, each scalar residual product weighted by fundamental r1^7; theta prefactor safely absorbed as in prior proof. Exact rows now ΣX²=166457350363707633456, max row ΣX=7227869860, denominator 144×10^6. 198558 zero pairs. Cross sums ΣY² degree3 3027054293773092, degree5 118153057273787448, degree7 2252275491940913880, denominator 12×10^6. Exact author outward arithmetic PASS at r1<.2402. Per charge residual-only E<.000017084413, op<.002315575010. Total one-way residual×simple across three charges L3<.000040318932, L5<.000090798729, L7<.000099862475. Neither conditional mean B nor imaginary mode/actual full D7 frame is controlled.

Exact standalone JS (node, no external deps):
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
const bit=E.map((_,e)=>1n<<BigInt(e)),has=(M,e)=>(M&bit[e])!==0n;
let mult=E.map((_,e)=>E.map((_,f)=>C4.filter(P=>P.es.includes(e)&&P.es.includes(f)).length));A(mult.every((row,e)=>row.every((x,f)=>e===f?x===4:x<=1)),'unique shared plaquette');let D=[1058303,764836,616361,569906],v=1120006;let square=0n,rowmax=0n,diag=0n,zero=0,rows=[];
for(let a of R){let row=0n;for(let b of R){let x=0;for(let e of a.es)for(let f of b.es)if(has(S[f]|b.W.m,e)&&has(S[e]|a.W.m,f)){let ka=a.W.es.filter(w=>!has(S[e]|S[f]|b.W.m,w)).length,kb=b.W.es.filter(w=>!has(S[e]|S[f]|a.W.m,w)).length;
let ceil=(a,b)=>Number((BigInt(a)+BigInt(b)-1n)/BigInt(b));let A=ceil(D[ka]*D[0],1000000),B=ceil(D[kb]*D[0],1000000);let cap=Math.min(A,B,v);
if(!has(b.W.m|b.P.m,e)) cap=Math.min(cap,Math.ceil(A/2));
if(!has(a.W.m|a.P.m,f)) cap=Math.min(cap,Math.ceil(B/2));
x+=a.k*b.k*cap;}
let X=BigInt(x);square+=X*X;row+=X;if(!x)zero++;if(a===b)diag+=X;}
if(row>rowmax)rowmax=row;rows.push(Number(row))}
let cross={};for(let [L,C] of [[3,C3],[5,C5],[7,C7]]){let sum=0n,rowsq=0n,max=0n;for(let a of R){let row=0n;for(let B of C.filter(x=>x.q===1)){let c=BigInt(a.k*a.es.filter(e=>has(B.m,e)).reduce((s,e)=>s+D[a.W.es.filter(w=>!has(S[e]|B.m,w)).length],0));sum+=c*c;row+=c;}rowsq+=row*row;if(row>max)max=row;}cross[L]={sum:sum.toString(),rowsq:rowsq.toString(),max:max.toString(),count:C.filter(x=>x.q===1).length};}
console.log(JSON.stringify({square:square.toString(),rowmax:rowmax.toString(),diag:diag.toString(),zero,cross,rows:[...new Set(rows)].sort((a,b)=>a-b)}));
const Q=10n**36n,ce=(a,b)=>(a+b-1n)/b, mul=(a,b)=>ce(a*b,Q),p=(a,n)=>{let v=Q;while(n--)v=mul(v,a);return v}, r=2402n*10n**32n, a=658048n*10n**30n, b=342n*10n**33n;
for(let k=0;k<=3;k++){let dk=BigInt(D[k])*10n**30n;A(dk*dk>=Q*mul(p(a,2*k),Q+3n*p(b,3-k)),'D_k guard')}
let Ecap=ce(p(r,14)*square,144000000n**2n),etacap=ce(p(r,7)*rowmax,144000000n),Ccap=Object.entries(cross).map(([L,v])=>ce(3n*p(r,7+Number(L))*BigInt(v.sum),12000000n**2n));
A(Ecap<17084413n*10n**24n,'E cap');A(etacap<2315575010n*10n**24n,'eta cap');
for(let i=0;i<3;i++)A(Ccap[i]<[40318932n,90798729n,99862475n][i]*10n**24n,'cross cap');
console.log(JSON.stringify({scale:String(Q),Ecap:String(Ecap),etacap:String(etacap),Ccap:Ccap.map(String)}));
```

# Odd3 simple degree-eight partial actual-frame bounds
Author conditional exact arithmetic, corrected outward r1(2)<.433128 replay 03:48 UTC; independent audit requested. Covers nonplanar neutral 5022 and charged 4212 per double charge, not planar or reducible D8. Prior verified 2D transfer precursor assumed. No full seed.

Thin endpoint: extract spatial simple paths α,β from any axis with two temporal slices and exactly two crossings. Enumerate all nonbacktracking simple low paths p of length≤3 between projected endpoints, retaining exactly same open seam charge parity vector as input α. Low paths exhaust covariant D1-D3 (adjacent) and D2-D3 (diagonal) by earlier forest proof; parity determines tail (adjacent odd≥5 diag .00008316, even≥4 .00048499; diagonal odd≥5 .000069513, even≥4 .000201209). Let masks A,B,p projected on common spatial plane. If A=p then inner coefficient1; else |E χ(α^-1 p)/2|≤.433128^{k(AΔp)} by independent 2D private links, each used once in closed concatenation. Output projected trace bound if B=p then2δ (constant), else sqrt(1+3*.133746^{k(BΔp)})+2*.433128^{k}δ for neutral (reference-centered feature and perturb); charged output no mean, use sqrt only. Sum low r1^len times coeff×output plus 2M sqrt(tail diag)+2η_open δ. Endpoint caps computed per loop, orientation (lo output vs hi output). Same thin all-Q thermal HS caps .716/.400 from prior proof. 
N8 self: 25 cubic symmetry orbits all simple8 (8 neutral thin N8 orbits), exact weighted row sums from min over same charge local mask covariance and eligible temporal axis distinct bond. Neutral centered mark trace one blank uses previous N/N argument. E_N8=.00016587093067666934. Charged Ch8 self: all have one thin axis normal to winding plane, means zero; mixed vacuum reverse placement factor rq_double=.007868; all-Q rmax=.038612 times HS product; no mean correction. Sum all three charge blocks E_Ch8=.0003097622629249986. 
Charged Ch8 × actual simple charged D6: D6 same wave reference three-plane simple frame op≤13.715163961, so vacuum op≤sqrt(13.715163961)+2sqrt42 δ<3.964 and single vac norm≤sqrt(1+3*.133746)+2δ<1.225. Each D8 thin axis normal to D6 spatial plane, use same group formula with sharper QHS thermal, no means. Total across all three charge C=.00002480454398120132 one-way, excludes D6 ring pair features.

Neutral N8×D4: D4 spatial plane normal to one of N8 two thin axes yields grouped width0/1 comparison with sharper QHS, exact one-way C=.00002810488995991753. Plane normal to N8 long axis (4 temporal links) originally mostly fallback local, C=.000336592236004617; new two-step long-time decomposition below reduces to .00005252523256871512.
Long time geometry: 4860 of5022 N8 have two temporal bonds each two crossings and occupy all3 slices, remaining162 all four crossings same bond fallback. For two-bond case, mark operator B=2 V_top* R_{uv,top} M_middle R_{uv,bottom} V_bottom, with path-unitary isometries V at endpoints and middle M (two spatial transporters connecting open endpoint pairs, possible index swap). Derive by temporal gauge integration: open matrix Hilbert spaces each have normalized HS product, contraction of one closed loop gives trace factor2 once, path transports preserve pointwise normalized HS; R open is actual spatial-density weighted transfer in respective two-charge sector. Norm ≤2 η1η2 and HS ≤2 min(HS1 η2, HS2 η1), using full open bands all charges. For period3 trace one blank R, if spatial F' vacuum-centered, thermal remainder ≤Fnorm sqrt(h2) B_HS (allQ via HS) + Fnorm h3 (<ψ,Bψ> + sqrt(h2)B_HS) ≤Fnorm [sqrt(h2)B_HS+h3(Bop+sqrt(h2)B_HS)].
Low expansion for endpoint side i: R_i V_i ψ=L_i+err, L_i=sum low weights r1^d coeff(α,p) φ_p, norm upper alpha_i=sum weights abs coeff; err≤tail_i+η_iδ. Define lo_i=sum low weights, zout_i=sum low weights times projected outputNorm(α,p). For endpoint bottom vacuum Qψ B*ψ, leading low-low bounded zout_bottom alpha_top (middle inner product normalized trace≤1); top replacement ≤2 lo_bottom err_top, bottom R tail ≤2 tail_bottom η_top. Symmetric top bound. Multiply projected endpoint by actual D4 vac frame op +3 thermal and square.
Middle plane vacuum vector: low-low expectation of F' times χ(closed projected middle path) under reference. D4 B_ref op ≤sqrt(.888379+8*.005862)<.968, closed trace sup2, vacuum-vs-reference D4 center shift ≤2δ sqrt(.889)+δ²*(2+.481)<.039. Thus group vector ≤2.17 alpha1 alpha2. Low expansion errors group ≤3·2 Fnorm min(err1 η2+alpha1 err2, err2 η1+alpha2 err1). Add 3 thermal, square. Take per plane min prior ordinary thin/local group and new long bound. Numeric C long=.00005252523256871512, total N8×D4 C=.00008063012252863265 one-way. 
These are partial bounds only. D8 remaining planar, mixed neutral D6, and higher support still open. Current through-D7 bound remains problematic; these caps illustrate required further covariance cancellations. Exact sources below (each standalone except geometry source separate note). Earlier diagnostic printed before refined caps may not be used. 

## Thin self exact
```js
const id=(x,y,z)=>((x+3)%3)+3*((y+3)%3)+9*((z+3)%3),xyz=v=>[v%3,Math.floor(v/3)%3,Math.floor(v/9)],adj=Array.from({length:27},()=>[]),E=[];
for(let v=0;v<27;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i,a,1]);adj[w].push([v,i,a,-1])}
let all={};
for(let L=3;L<=8;L++){let out=[];for(let v=0;v<27;v++){function rec(w,path,es,disp){if(path.length===L){for(let [u,e,a,d]of adj[w])if(u===v&&path[1]<w){let D=disp.slice();D[a]+=d;let q=D.reduce((q,x,i)=>q^((Math.abs(x/3)%2)<<i),0);out.push({path,es:es.concat(e),q})}return}for(let[u,e,a,d]of adj[w])if(u>v&&!path.includes(u)){let D=disp.slice();D[a]+=d;rec(u,path.concat(u),es.concat(e),D)}}rec(v,[v],[],[0,0,0]);}all[L]=out}
const count=(a,f)=>a.reduce((s,x)=>(s[f(x)]=(s[f(x)]||0)+1,s),{});for(let L in all)console.log("degree",L,count(all[L],x=>x.q),all[L].length);
let p=[];for(let i=0;i<all[3].length;i++)for(let j=0;j<i;j++){let a=all[3][i],b=all[3][j];if(a.es.some(e=>b.es.includes(e)))throw Error("3 lines shared edge");p.push({q:a.q^b.q,common:a.path.some(v=>b.path.includes(v))})}
console.log("D6 two line pairs",count(p,x=>x.q+";"+(x.common?"shared":"disjoint")));
const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(24)).slice(0,24))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},num=x=>Number(x)/Number(Q),root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let k=(h+l)/2n;if(k*k>=a*Q)h=k;else l=k}return h},min=(...x)=>x.reduce((a,b)=>a<b?a:b),sq=x=>mul(x,x);
let key=(a,b)=>Math.min(a,b)*27+Math.max(a,b),idx=new Map(E.map(([a,b],i)=>[key(a,b),i])),bm=e=>1n<<BigInt(e),mask=es=>es.reduce((m,e)=>m|bm(e),0n),cf=E.map((_,i)=>bm(i));
for(let v=0;v<27;v++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){let x=xyz(v),y=x.slice(),z=x.slice(),w=x.slice();y[a]++;z[b]++;w[a]++;w[b]++;let u=id(...y),t=id(...z),q=id(...w),es=[[v,u],[u,q],[q,t],[t,v]].map(([r,s])=>idx.get(key(r,s))),m=mask(es);for(let e of es)cf[e]|=m}
let memo=new Map;function mis(m){if(!m)return 0;let z=memo.get(m);if(z!==undefined)return z;let e=m&-m,i=e.toString(2).length-1;z=Math.max(mis(m^e),1+mis(m&~cf[i]));memo.set(m,z);return z}
for(let l of [3,4,5,6,8])for(let a of all[l]){a.mask=mask(a.es);a.k=mis(a.mask);a.V=Q+3n*pow(P(".341953"),a.k);if(!a.q&&l===4)a.V-=4n*(P(".24019")**2n/Q);}
let att=Array.from({length:13},(_,k)=>pow(P(".658048"),k));
function cov(a,b){if(a.q!==b.q)return 0n;let x=a.mask&~b.mask,y=b.mask&~a.mask,z=x|y;return min(mul(a.V,b.V),sq(4n*att[mis(z)]),4n*mul(sq(att[mis(x)]),b.V),4n*mul(sq(att[mis(y)]),a.V))}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],ts=[];for(let p of perms)for(let g=0;g<8;g++)for(let t=0;t<27;t++){let sh=xyz(t),f=v=>id(...p.map((a,j)=>sh[j]+((g>>j)&1?-1:1)*xyz(v)[a])),z=E.map(([u,v])=>idx.get(key(f(u),f(v))));ts.push(z)}
let seen=new Set,rep=[],lookup=new Map(all[6].map(x=>[x.mask,x]));for(let a of all[6]){if(seen.has(a.mask))continue;let m=new Set(ts.map(z=>mask(a.es.map(e=>z[e]))));for(let k of m){if(!lookup.has(k))throw Error("orbit");seen.add(k)}rep.push({a,n:m.size})}
let self=[0n,0n,0n,0n],cross=[0n,0n,0n,0n];const pop=x=>{let n=0;while(x){x&=x-1;n++}return n}
for(let {a,n}of rep){let c=pop(a.q);self[c]+=BigInt(n)*all[6].reduce((s,b)=>s+cov(a,b),0n);cross[c]+=BigInt(n)*all[4].reduce((s,b)=>s+cov(a,b),0n)}
self=self.map((x,k)=>num(mul(pow(P(".2402"),12),x))/([1,3,3,1][k]));cross=cross.map((x,k)=>num(mul(pow(P(".2402"),10),x))/([1,3,3,1][k]));console.log(JSON.stringify({reps:rep.length,self,cross}));

const thin8=(a,i)=>{let cs=new Set(a.path.map(v=>xyz(v)[i]));if(cs.size!==2)return null;let lo=[...cs].find(x=>!cs.has((x+2)%3)),hi=(lo+1)%3,te=a.es.filter(e=>E[e][2]===i);if(te.length!==2)return null;
let U=xyz(E[te[0]].slice(0,2).find(v=>xyz(v)[i]===lo)),V=xyz(E[te[1]].slice(0,2).find(v=>xyz(v)[i]===lo)),proj=v=>{let p=xyz(v);p[i]=0;return id(...p)},u=proj(id(...U)),v=proj(id(...V)),x=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===lo).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1])))),y=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===hi).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1]))));
let charge=m=>{let q=0;for(let e=0;e<E.length;e++)if(m&bm(e)){let [v,w,j]=E[e];if(Math.abs(xyz(v)[j]-xyz(w)[j])===2)q^=1<<j}return q};
let X=mask(x),Y=mask(y),d=U.reduce((s,z,j)=>s+(j===i?0:Number(z!==V[j])),0),r=P(".2402"),delta=P(".0201"),M=P("2.682"),lp=[];
function pathrec(w,vs,es){if(w===v){lp.push({m:mask(es),l:es.length});return}if(es.length===3)return;for(let[z,e,j]of adj[w])if(j!==i&&!vs.includes(z))pathrec(z,vs.concat(z),es.concat(e))}pathrec(u,[u],[]);
let r2d=P(".433128"),radj2d=P(".133746");
function output(A,B,charged){let z=A^B;if(!z)return mul(2n*Q,delta);let k=mis(z);if(!k)throw Error("nonempty k");let v=root(Q+3n*pow(radj2d,k));if(!charged)v+=mul(mul(2n*pow(r2d,k),delta),Q);return v}
function coeff(A,B){return A===B?Q:pow(r2d,mis(A^B))}
function cap(A,B){let t=A,k=0;while(t){t&=t-1n;k++}let par=k%2,diag=d===1?(par?P(".00008316"):P(".00048499")):(par?P(".000069513"):P(".000201209")),op=d===1?(par?P(".293"):P(".117")):(par?P(".065"):P(".111")),val=2n*mul(M,root(diag))+2n*mul(op,delta);
for(let z of lp)if(charge(z.m)===charge(A))val+=mul(mul(pow(r,z.l),coeff(A,z.m)),output(B,z.m,a.q!==0));return val}
return {lo,caps:[cap(Y,X),cap(X,Y)],hs:P(d===1?".716":".400"),norm:P(d===1?"1.172":".444"),d, X,Y}}
let N8=all[8].filter(a=>!a.q&&new Set(a.es.map(e=>E[e][2])).size===3),P8=all[8].filter(a=>!a.q&&new Set(a.es.map(e=>E[e][2])).size===2);
let Ch8=all[8].filter(a=>a.q===3&&new Set(a.es.map(e=>E[e][2])).size===3),PC8=all[8].filter(a=>a.q===3&&new Set(a.es.map(e=>E[e][2])).size===2);
for(let a of all[8])a.thin=[0,1,2].map(i=>thin8(a,i));console.log("N8 endpoint cap census",N8.length,Ch8.length);
let reps8=[],seen8=new Set,look8=new Map(all[8].map(a=>[a.mask,a]));for(let a of all[8]){if(seen8.has(a.mask))continue;let m=new Set(ts.map(z=>mask(a.es.map(e=>z[e]))));for(let k of m){if(!look8.has(k))throw Error("orbit8");seen8.add(k)}reps8.push({a,n:m.size})}
console.log("orbit8",reps8.length);for(let {a,n}of reps8)console.log(a.q,n,a.path,a.thin.map(x=>x&&[x.d,...x.caps.map(num)]));

let r=P(".038612"),h2=P(".011179"),h3=P(".000726"),B4=P("1.118"),V4=P(".995"),F4=P("2.562");
function nrm(a){let S=new Set(a.es.map(e=>E[e][2]));return [0,1,2].find(i=>!S.has(i))}
let CN4=0n;for(let {a,n}of reps8)if(N8.includes(a)){let row=0n;for(let i=0;i<3;i++){let x=a.thin[i];if(!x)continue;for(let p=0;p<3;p++){let group=all[4].filter(b=>nrm(b)===i&&xyz(b.path[0])[i]===p),z=(p-x.lo+3)%3,t=mul(mul(F4,x.norm),mul(h2,Q+h3)),bound=z===2?9n*sq(mul(mul(r,V4),x.caps[0]+x.caps[1])+t):sq(mul(B4,x.caps[z])+3n*t);row+=min(bound,group.reduce((s,b)=>s+cov(a,b),0n))}}
let long=[0,1,2].find(i=>!a.thin[i]);for(let b of all[4].filter(b=>nrm(b)===long)){let best=cov(a,b);for(let i=0;i<3;i++)if(a.thin[i]){let x=a.thin[i],y=thin8(b,i);if(!y)continue;let d=(y.lo-x.lo+3)%3;if(!d)continue;
let z=d===1?mul(x.caps[1],P(".077"))+mul(r,mul(x.caps[0],P(".077"))):mul(x.caps[0],P(".077"))+mul(r,mul(x.caps[1],P(".077")));z+=mul(r,mul(x.hs,y.hs))+mul(mul(x.norm,y.norm),sq(h2));best=min(best,sq(z))}
row+=best}CN4+=BigInt(n)*row;console.log("N8/D4 row",n,num(row))}
console.log("N8/D4 C",num(mul(pow(P(".2402"),12),CN4)));
let EN8=0n;for(let {a,n}of reps8)if(N8.includes(a)){let row=0n;for(let b of N8){let best=cov(a,b);for(let i=0;i<3;i++){let x=a.thin[i],y=b.thin[i];if(!x||!y)continue;let d=(y.lo-x.lo+3)%3;if(!d)continue;let z=d===1?mul(x.caps[1],y.caps[0])+mul(r,mul(x.caps[0],y.caps[1])):mul(x.caps[0],y.caps[1])+mul(r,mul(x.caps[1],y.caps[0]));z+=mul(r,mul(x.hs,y.hs))+mul(mul(x.norm,y.norm),sq(h2));best=min(best,sq(z))}row+=best}EN8+=BigInt(n)*row;console.log("N8 self row",n,num(row))}
console.log("N8 E",num(mul(pow(P(".2402"),16),EN8)));

```
## Sharper D4 thin-normal cross
```js
const id=(x,y,z)=>((x+3)%3)+3*((y+3)%3)+9*((z+3)%3),xyz=v=>[v%3,Math.floor(v/3)%3,Math.floor(v/9)],adj=Array.from({length:27},()=>[]),E=[];
for(let v=0;v<27;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i,a,1]);adj[w].push([v,i,a,-1])}
let all={};
for(let L=3;L<=8;L++){let out=[];for(let v=0;v<27;v++){function rec(w,path,es,disp){if(path.length===L){for(let [u,e,a,d]of adj[w])if(u===v&&path[1]<w){let D=disp.slice();D[a]+=d;let q=D.reduce((q,x,i)=>q^((Math.abs(x/3)%2)<<i),0);out.push({path,es:es.concat(e),q})}return}for(let[u,e,a,d]of adj[w])if(u>v&&!path.includes(u)){let D=disp.slice();D[a]+=d;rec(u,path.concat(u),es.concat(e),D)}}rec(v,[v],[],[0,0,0]);}all[L]=out}
const count=(a,f)=>a.reduce((s,x)=>(s[f(x)]=(s[f(x)]||0)+1,s),{});for(let L in all)console.log("degree",L,count(all[L],x=>x.q),all[L].length);
let p=[];for(let i=0;i<all[3].length;i++)for(let j=0;j<i;j++){let a=all[3][i],b=all[3][j];if(a.es.some(e=>b.es.includes(e)))throw Error("3 lines shared edge");p.push({q:a.q^b.q,common:a.path.some(v=>b.path.includes(v))})}
console.log("D6 two line pairs",count(p,x=>x.q+";"+(x.common?"shared":"disjoint")));
const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(24)).slice(0,24))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},num=x=>Number(x)/Number(Q),root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let k=(h+l)/2n;if(k*k>=a*Q)h=k;else l=k}return h},min=(...x)=>x.reduce((a,b)=>a<b?a:b),sq=x=>mul(x,x);
let key=(a,b)=>Math.min(a,b)*27+Math.max(a,b),idx=new Map(E.map(([a,b],i)=>[key(a,b),i])),bm=e=>1n<<BigInt(e),mask=es=>es.reduce((m,e)=>m|bm(e),0n),cf=E.map((_,i)=>bm(i));
for(let v=0;v<27;v++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){let x=xyz(v),y=x.slice(),z=x.slice(),w=x.slice();y[a]++;z[b]++;w[a]++;w[b]++;let u=id(...y),t=id(...z),q=id(...w),es=[[v,u],[u,q],[q,t],[t,v]].map(([r,s])=>idx.get(key(r,s))),m=mask(es);for(let e of es)cf[e]|=m}
let memo=new Map;function mis(m){if(!m)return 0;let z=memo.get(m);if(z!==undefined)return z;let e=m&-m,i=e.toString(2).length-1;z=Math.max(mis(m^e),1+mis(m&~cf[i]));memo.set(m,z);return z}
for(let l of [3,4,5,6,8])for(let a of all[l]){a.mask=mask(a.es);a.k=mis(a.mask);a.V=Q+3n*pow(P(".341953"),a.k);if(!a.q&&l===4)a.V-=4n*(P(".24019")**2n/Q);}
let att=Array.from({length:13},(_,k)=>pow(P(".658048"),k));
function cov(a,b){if(a.q!==b.q)return 0n;let x=a.mask&~b.mask,y=b.mask&~a.mask,z=x|y;return min(mul(a.V,b.V),sq(4n*att[mis(z)]),4n*mul(sq(att[mis(x)]),b.V),4n*mul(sq(att[mis(y)]),a.V))}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],ts=[];for(let p of perms)for(let g=0;g<8;g++)for(let t=0;t<27;t++){let sh=xyz(t),f=v=>id(...p.map((a,j)=>sh[j]+((g>>j)&1?-1:1)*xyz(v)[a])),z=E.map(([u,v])=>idx.get(key(f(u),f(v))));ts.push(z)}
let seen=new Set,rep=[],lookup=new Map(all[6].map(x=>[x.mask,x]));for(let a of all[6]){if(seen.has(a.mask))continue;let m=new Set(ts.map(z=>mask(a.es.map(e=>z[e]))));for(let k of m){if(!lookup.has(k))throw Error("orbit");seen.add(k)}rep.push({a,n:m.size})}
let self=[0n,0n,0n,0n],cross=[0n,0n,0n,0n];const pop=x=>{let n=0;while(x){x&=x-1;n++}return n}
for(let {a,n}of rep){let c=pop(a.q);self[c]+=BigInt(n)*all[6].reduce((s,b)=>s+cov(a,b),0n);cross[c]+=BigInt(n)*all[4].reduce((s,b)=>s+cov(a,b),0n)}
self=self.map((x,k)=>num(mul(pow(P(".2402"),12),x))/([1,3,3,1][k]));cross=cross.map((x,k)=>num(mul(pow(P(".2402"),10),x))/([1,3,3,1][k]));console.log(JSON.stringify({reps:rep.length,self,cross}));

const thin8=(a,i)=>{let cs=new Set(a.path.map(v=>xyz(v)[i]));if(cs.size!==2)return null;let lo=[...cs].find(x=>!cs.has((x+2)%3)),hi=(lo+1)%3,te=a.es.filter(e=>E[e][2]===i);if(te.length!==2)return null;
let U=xyz(E[te[0]].slice(0,2).find(v=>xyz(v)[i]===lo)),V=xyz(E[te[1]].slice(0,2).find(v=>xyz(v)[i]===lo)),proj=v=>{let p=xyz(v);p[i]=0;return id(...p)},u=proj(id(...U)),v=proj(id(...V)),x=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===lo).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1])))),y=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===hi).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1]))));
let charge=m=>{let q=0;for(let e=0;e<E.length;e++)if(m&bm(e)){let [v,w,j]=E[e];if(Math.abs(xyz(v)[j]-xyz(w)[j])===2)q^=1<<j}return q};
let X=mask(x),Y=mask(y),d=U.reduce((s,z,j)=>s+(j===i?0:Number(z!==V[j])),0),r=P(".2402"),delta=P(".0201"),M=P("2.682"),lp=[];
function pathrec(w,vs,es){if(w===v){lp.push({m:mask(es),l:es.length});return}if(es.length===3)return;for(let[z,e,j]of adj[w])if(j!==i&&!vs.includes(z))pathrec(z,vs.concat(z),es.concat(e))}pathrec(u,[u],[]);
let r2d=P(".433128"),radj2d=P(".133746");
function output(A,B,charged){let z=A^B;if(!z)return mul(2n*Q,delta);let k=mis(z);if(!k)throw Error("nonempty k");let v=root(Q+3n*pow(radj2d,k));if(!charged)v+=mul(mul(2n*pow(r2d,k),delta),Q);return v}
function coeff(A,B){return A===B?Q:pow(r2d,mis(A^B))}
function cap(A,B){let t=A,k=0;while(t){t&=t-1n;k++}let par=k%2,diag=d===1?(par?P(".00008316"):P(".00048499")):(par?P(".000069513"):P(".000201209")),op=d===1?(par?P(".293"):P(".117")):(par?P(".065"):P(".111")),val=2n*mul(M,root(diag))+2n*mul(op,delta);
for(let z of lp)if(charge(z.m)===charge(A))val+=mul(mul(pow(r,z.l),coeff(A,z.m)),output(B,z.m,a.q!==0));return val}
return {lo,caps:[cap(Y,X),cap(X,Y)],hs:P(d===1?".716":".400"),norm:P(d===1?"1.172":".444"),d, X,Y}}
let N8=all[8].filter(a=>!a.q&&new Set(a.es.map(e=>E[e][2])).size===3),P8=all[8].filter(a=>!a.q&&new Set(a.es.map(e=>E[e][2])).size===2);
let Ch8=all[8].filter(a=>a.q===3&&new Set(a.es.map(e=>E[e][2])).size===3),PC8=all[8].filter(a=>a.q===3&&new Set(a.es.map(e=>E[e][2])).size===2);
for(let a of all[8])a.thin=[0,1,2].map(i=>thin8(a,i));console.log("N8 endpoint cap census",N8.length,Ch8.length);
let reps8=[],seen8=new Set,look8=new Map(all[8].map(a=>[a.mask,a]));for(let a of all[8]){if(seen8.has(a.mask))continue;let m=new Set(ts.map(z=>mask(a.es.map(e=>z[e]))));for(let k of m){if(!look8.has(k))throw Error("orbit8");seen8.add(k)}reps8.push({a,n:m.size})}
console.log("orbit8",reps8.length);for(let {a,n}of reps8)console.log(a.q,n,a.path,a.thin.map(x=>x&&[x.d,...x.caps.map(num)]));

let r=P(".038612"),h2=P(".011179"),h3=P(".000726"),B4=P("1.118"),V4=P(".995"),F4=P("2.562");
function nrm(a){let S=new Set(a.es.map(e=>E[e][2]));return [0,1,2].find(i=>!S.has(i))}
let CN4=0n,sp4=0n;for(let {a,n}of reps8)if(N8.includes(a)){let row=0n;for(let i=0;i<3;i++){let x=a.thin[i];if(!x)continue;for(let p=0;p<3;p++){let group=all[4].filter(b=>nrm(b)===i&&xyz(b.path[0])[i]===p),z=(p-x.lo+3)%3,t=mul(mul(F4,x.hs),mul(r,root(h2)))+mul(mul(F4,x.norm),mul(h2,h3))+(z===2?0n:mul(sq(r),mul(V4,x.caps[1-z]))),bound=z===2?9n*sq(mul(mul(r,V4),x.caps[0]+x.caps[1])+t):sq(mul(B4,x.caps[z])+3n*t);row+=min(bound,group.reduce((s,b)=>s+cov(a,b),0n))}}
sp4+=BigInt(n)*row;let long=[0,1,2].find(i=>!a.thin[i]);for(let b of all[4].filter(b=>nrm(b)===long)){let best=cov(a,b);for(let i=0;i<3;i++)if(a.thin[i]){let x=a.thin[i],y=thin8(b,i);if(!y)continue;let d=(y.lo-x.lo+3)%3;if(!d)continue;
let z=d===1?mul(x.caps[1],P(".077"))+mul(r,mul(x.caps[0],P(".077"))):mul(x.caps[0],P(".077"))+mul(r,mul(x.caps[1],P(".077")));z+=mul(r,mul(x.hs,y.hs))+mul(mul(x.norm,y.norm),sq(h2));best=min(best,sq(z))}
row+=best}CN4+=BigInt(n)*row;console.log("N8/D4 row",n,num(row))}
console.log("N8/D4 C",num(mul(pow(P(".2402"),12),CN4)),num(mul(pow(P(".2402"),12),sp4)));

```
## Two-step long cross
```js
const id=(x,y,z)=>((x+3)%3)+3*((y+3)%3)+9*((z+3)%3),xyz=v=>[v%3,Math.floor(v/3)%3,Math.floor(v/9)],adj=Array.from({length:27},()=>[]),E=[];
for(let v=0;v<27;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i,a,1]);adj[w].push([v,i,a,-1])}
let all={};
for(let L=3;L<=8;L++){let out=[];for(let v=0;v<27;v++){function rec(w,path,es,disp){if(path.length===L){for(let [u,e,a,d]of adj[w])if(u===v&&path[1]<w){let D=disp.slice();D[a]+=d;let q=D.reduce((q,x,i)=>q^((Math.abs(x/3)%2)<<i),0);out.push({path,es:es.concat(e),q})}return}for(let[u,e,a,d]of adj[w])if(u>v&&!path.includes(u)){let D=disp.slice();D[a]+=d;rec(u,path.concat(u),es.concat(e),D)}}rec(v,[v],[],[0,0,0]);}all[L]=out}
const count=(a,f)=>a.reduce((s,x)=>(s[f(x)]=(s[f(x)]||0)+1,s),{});for(let L in all)console.log("degree",L,count(all[L],x=>x.q),all[L].length);
let p=[];for(let i=0;i<all[3].length;i++)for(let j=0;j<i;j++){let a=all[3][i],b=all[3][j];if(a.es.some(e=>b.es.includes(e)))throw Error("3 lines shared edge");p.push({q:a.q^b.q,common:a.path.some(v=>b.path.includes(v))})}
console.log("D6 two line pairs",count(p,x=>x.q+";"+(x.common?"shared":"disjoint")));
const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(24)).slice(0,24))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},num=x=>Number(x)/Number(Q),root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let k=(h+l)/2n;if(k*k>=a*Q)h=k;else l=k}return h},min=(...x)=>x.reduce((a,b)=>a<b?a:b),sq=x=>mul(x,x);
let key=(a,b)=>Math.min(a,b)*27+Math.max(a,b),idx=new Map(E.map(([a,b],i)=>[key(a,b),i])),bm=e=>1n<<BigInt(e),mask=es=>es.reduce((m,e)=>m|bm(e),0n),cf=E.map((_,i)=>bm(i));
for(let v=0;v<27;v++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){let x=xyz(v),y=x.slice(),z=x.slice(),w=x.slice();y[a]++;z[b]++;w[a]++;w[b]++;let u=id(...y),t=id(...z),q=id(...w),es=[[v,u],[u,q],[q,t],[t,v]].map(([r,s])=>idx.get(key(r,s))),m=mask(es);for(let e of es)cf[e]|=m}
let memo=new Map;function mis(m){if(!m)return 0;let z=memo.get(m);if(z!==undefined)return z;let e=m&-m,i=e.toString(2).length-1;z=Math.max(mis(m^e),1+mis(m&~cf[i]));memo.set(m,z);return z}
for(let l of [3,4,5,6,8])for(let a of all[l]){a.mask=mask(a.es);a.k=mis(a.mask);a.V=Q+3n*pow(P(".341953"),a.k);if(!a.q&&l===4)a.V-=4n*(P(".24019")**2n/Q);}
let att=Array.from({length:13},(_,k)=>pow(P(".658048"),k));
function cov(a,b){if(a.q!==b.q)return 0n;let x=a.mask&~b.mask,y=b.mask&~a.mask,z=x|y;return min(mul(a.V,b.V),sq(4n*att[mis(z)]),4n*mul(sq(att[mis(x)]),b.V),4n*mul(sq(att[mis(y)]),a.V))}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],ts=[];for(let p of perms)for(let g=0;g<8;g++)for(let t=0;t<27;t++){let sh=xyz(t),f=v=>id(...p.map((a,j)=>sh[j]+((g>>j)&1?-1:1)*xyz(v)[a])),z=E.map(([u,v])=>idx.get(key(f(u),f(v))));ts.push(z)}
let seen=new Set,rep=[],lookup=new Map(all[6].map(x=>[x.mask,x]));for(let a of all[6]){if(seen.has(a.mask))continue;let m=new Set(ts.map(z=>mask(a.es.map(e=>z[e]))));for(let k of m){if(!lookup.has(k))throw Error("orbit");seen.add(k)}rep.push({a,n:m.size})}
let self=[0n,0n,0n,0n],cross=[0n,0n,0n,0n];const pop=x=>{let n=0;while(x){x&=x-1;n++}return n}
for(let {a,n}of rep){let c=pop(a.q);self[c]+=BigInt(n)*all[6].reduce((s,b)=>s+cov(a,b),0n);cross[c]+=BigInt(n)*all[4].reduce((s,b)=>s+cov(a,b),0n)}
self=self.map((x,k)=>num(mul(pow(P(".2402"),12),x))/([1,3,3,1][k]));cross=cross.map((x,k)=>num(mul(pow(P(".2402"),10),x))/([1,3,3,1][k]));console.log(JSON.stringify({reps:rep.length,self,cross}));

const thin8=(a,i)=>{let cs=new Set(a.path.map(v=>xyz(v)[i]));if(cs.size!==2)return null;let lo=[...cs].find(x=>!cs.has((x+2)%3)),hi=(lo+1)%3,te=a.es.filter(e=>E[e][2]===i);if(te.length!==2)return null;
let U=xyz(E[te[0]].slice(0,2).find(v=>xyz(v)[i]===lo)),V=xyz(E[te[1]].slice(0,2).find(v=>xyz(v)[i]===lo)),proj=v=>{let p=xyz(v);p[i]=0;return id(...p)},u=proj(id(...U)),v=proj(id(...V)),x=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===lo).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1])))),y=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===hi).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1]))));
let charge=m=>{let q=0;for(let e=0;e<E.length;e++)if(m&bm(e)){let [v,w,j]=E[e];if(Math.abs(xyz(v)[j]-xyz(w)[j])===2)q^=1<<j}return q};
let X=mask(x),Y=mask(y),d=U.reduce((s,z,j)=>s+(j===i?0:Number(z!==V[j])),0),r=P(".2402"),delta=P(".0201"),M=P("2.682"),lp=[];
function pathrec(w,vs,es){if(w===v){lp.push({m:mask(es),l:es.length});return}if(es.length===3)return;for(let[z,e,j]of adj[w])if(j!==i&&!vs.includes(z))pathrec(z,vs.concat(z),es.concat(e))}pathrec(u,[u],[]);
let r2d=P(".433128"),radj2d=P(".133746");
function output(A,B,charged){let z=A^B;if(!z)return mul(2n*Q,delta);let k=mis(z);if(!k)throw Error("nonempty k");let v=root(Q+3n*pow(radj2d,k));if(!charged)v+=mul(mul(2n*pow(r2d,k),delta),Q);return v}
function coeff(A,B){return A===B?Q:pow(r2d,mis(A^B))}
function cap(A,B){let t=A,k=0;while(t){t&=t-1n;k++}let par=k%2,diag=d===1?(par?P(".00008316"):P(".00048499")):(par?P(".000069513"):P(".000201209")),op=d===1?(par?P(".293"):P(".117")):(par?P(".065"):P(".111")),val=2n*mul(M,root(diag))+2n*mul(op,delta);
for(let z of lp)if(charge(z.m)===charge(A))val+=mul(mul(pow(r,z.l),coeff(A,z.m)),output(B,z.m,a.q!==0));return val}
return {lo,caps:[cap(Y,X),cap(X,Y)],hs:P(d===1?".716":".400"),norm:P(d===1?"1.172":".444"),d, X,Y}}
let N8=all[8].filter(a=>!a.q&&new Set(a.es.map(e=>E[e][2])).size===3),P8=all[8].filter(a=>!a.q&&new Set(a.es.map(e=>E[e][2])).size===2);
let Ch8=all[8].filter(a=>a.q===3&&new Set(a.es.map(e=>E[e][2])).size===3),PC8=all[8].filter(a=>a.q===3&&new Set(a.es.map(e=>E[e][2])).size===2);
for(let a of all[8])a.thin=[0,1,2].map(i=>thin8(a,i));console.log("N8 endpoint cap census",N8.length,Ch8.length);
let reps8=[],seen8=new Set,look8=new Map(all[8].map(a=>[a.mask,a]));for(let a of all[8]){if(seen8.has(a.mask))continue;let m=new Set(ts.map(z=>mask(a.es.map(e=>z[e]))));for(let k of m){if(!look8.has(k))throw Error("orbit8");seen8.add(k)}reps8.push({a,n:m.size})}
console.log("orbit8",reps8.length);for(let {a,n}of reps8)console.log(a.q,n,a.path,a.thin.map(x=>x&&[x.d,...x.caps.map(num)]));

let rr=P(".2402"),delta=P(".0201"),M=P("2.682"),h2=P(".011179"),h3=P(".000726"),F4=P("2.562"),B4=P("1.118"),r=P(".038612"),bo=P(".967"),c=P(".481"),r2d=P(".433128"),radj2d=P(".133746");
function longData(a,i){let bonds=[0,1,2].filter(p=>a.es.filter(e=>E[e][2]===i&&xyz(E[e][0])[i]===p).length===2);if(bonds.length!==2)return null;let blank=[0,1,2].find(p=>!bonds.includes(p)),bot=(blank+1)%3,top=blank;let proj=v=>{let p=xyz(v);p[i]=0;return id(...p)},charge=m=>{let q=0;for(let e=0;e<E.length;e++)if(m&bm(e)){let[v,w,j]=E[e];if(Math.abs(xyz(v)[j]-xyz(w)[j])===2)q^=1<<j}return q};
function end(p,bond){let uv=a.es.filter(e=>E[e][2]===i&&xyz(E[e][0])[i]===bond).map(e=>proj(E[e][0])),[u,v]=uv,A=mask(a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===p).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1]))))),d=xyz(u).reduce((s,z,j)=>s+(j!==i&&z!==xyz(v)[j]?1:0),0),k=0,t=A;while(t){t&=t-1n;k++}let par=k%2,diag=d===1?(par?P(".00008316"):P(".00048499")):(par?P(".000069513"):P(".000201209")),op=d===1?(par?P(".293"):P(".117")):(par?P(".065"):P(".111")),opAll=d===1?P(".293"):P(".111"),hsAll=d===1?P(".327"):P(".188"),tail=mul(M,root(diag)),lo=0n,alpha=0n,zout=0n;
function rec(w,vs,es){if(w===v){let m=mask(es);if(charge(m)!==charge(A))return;let z=A^m,weight=pow(rr,es.length),k=mis(z),coef=z?pow(r2d,k):Q,out=z?root(Q+3n*pow(radj2d,k))+mul(2n*coef,delta):2n*delta;lo+=weight;alpha+=mul(weight,coef);zout+=mul(weight,out);return}if(es.length===3)return;for(let[z,e,j]of adj[w])if(j!==i&&!vs.includes(z))rec(z,vs.concat(z),es.concat(e))}rec(u,[u],[]);
return {op,opAll,hsAll,tail,lo,alpha,zout,err:tail+mul(op,delta)}}
let x=end(bot,bot),y=end(top,(top+2)%3);return{x,y,bot,top,mid:(bot+1)%3}}
function longBounds(a,i){let z=longData(a,i);if(!z)return null;let {x,y,bot,top,mid}=z,bHS=2n*min(mul(x.hsAll,y.opAll),mul(y.hsAll,x.opAll)),bop=2n*mul(x.opAll,y.opAll),mean=bop+mul(root(h2),bHS),thermal=mul(F4,mul(root(h2),bHS)+mul(h3,mean));
let nX=mul(x.zout,y.alpha)+2n*mul(x.tail,y.op)+2n*mul(x.lo,y.err),nY=mul(y.zout,x.alpha)+2n*mul(y.tail,x.op)+2n*mul(y.lo,x.err);
let eMid=2n*mul(F4,min(mul(x.err,y.op)+mul(x.alpha,y.err),mul(y.err,x.op)+mul(y.alpha,x.err)));let middle=mul(P("2.17"),mul(x.alpha,y.alpha))+3n*eMid;
let caps={};caps[bot]=sq(mul(B4,nX)+3n*thermal);caps[top]=sq(mul(B4,nY)+3n*thermal);caps[mid]=sq(middle+3n*thermal);return caps}
function nrm(a){let S=new Set(a.es.map(e=>E[e][2]));return [0,1,2].find(i=>!S.has(i))}
let CL=0n,base=0n;for(let {a,n}of reps8)if(N8.includes(a)){let i=[0,1,2].find(i=>!a.thin[i]),caps=longBounds(a,i),row=0n;for(let p=0;p<3;p++){let g=all[4].filter(b=>nrm(b)===i&&xyz(b.path[0])[i]===p),tot=0n;for(let b of g){let best=cov(a,b);for(let j=0;j<3;j++)if(a.thin[j]){let x=a.thin[j],y=thin8(b,j);if(!y)continue;let d=(y.lo-x.lo+3)%3;if(!d)continue;let z=d===1?mul(x.caps[1],P(".077"))+mul(r,mul(x.caps[0],P(".077"))):mul(x.caps[0],P(".077"))+mul(r,mul(x.caps[1],P(".077")));z+=mul(r,mul(x.hs,y.hs))+mul(mul(x.norm,y.norm),sq(h2));best=min(best,sq(z))}tot+=best}base+=BigInt(n)*tot;row+=caps?min(tot,caps[p]):tot}CL+=BigInt(n)*row;console.log("N8 long cross row",n,num(row),caps&&Object.values(caps).map(num))}
console.log("N8 long cross",num(mul(pow(rr,12),CL)),"prior",num(mul(pow(rr,12),base)));

```
## Charged self and C6
```js
const id=(x,y,z)=>((x+3)%3)+3*((y+3)%3)+9*((z+3)%3),xyz=v=>[v%3,Math.floor(v/3)%3,Math.floor(v/9)],adj=Array.from({length:27},()=>[]),E=[];
for(let v=0;v<27;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i,a,1]);adj[w].push([v,i,a,-1])}
let all={};
for(let L=3;L<=8;L++){let out=[];for(let v=0;v<27;v++){function rec(w,path,es,disp){if(path.length===L){for(let [u,e,a,d]of adj[w])if(u===v&&path[1]<w){let D=disp.slice();D[a]+=d;let q=D.reduce((q,x,i)=>q^((Math.abs(x/3)%2)<<i),0);out.push({path,es:es.concat(e),q})}return}for(let[u,e,a,d]of adj[w])if(u>v&&!path.includes(u)){let D=disp.slice();D[a]+=d;rec(u,path.concat(u),es.concat(e),D)}}rec(v,[v],[],[0,0,0]);}all[L]=out}
const count=(a,f)=>a.reduce((s,x)=>(s[f(x)]=(s[f(x)]||0)+1,s),{});for(let L in all)console.log("degree",L,count(all[L],x=>x.q),all[L].length);
let p=[];for(let i=0;i<all[3].length;i++)for(let j=0;j<i;j++){let a=all[3][i],b=all[3][j];if(a.es.some(e=>b.es.includes(e)))throw Error("3 lines shared edge");p.push({q:a.q^b.q,common:a.path.some(v=>b.path.includes(v))})}
console.log("D6 two line pairs",count(p,x=>x.q+";"+(x.common?"shared":"disjoint")));
const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(24)).slice(0,24))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},num=x=>Number(x)/Number(Q),root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let k=(h+l)/2n;if(k*k>=a*Q)h=k;else l=k}return h},min=(...x)=>x.reduce((a,b)=>a<b?a:b),sq=x=>mul(x,x);
let key=(a,b)=>Math.min(a,b)*27+Math.max(a,b),idx=new Map(E.map(([a,b],i)=>[key(a,b),i])),bm=e=>1n<<BigInt(e),mask=es=>es.reduce((m,e)=>m|bm(e),0n),cf=E.map((_,i)=>bm(i));
for(let v=0;v<27;v++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){let x=xyz(v),y=x.slice(),z=x.slice(),w=x.slice();y[a]++;z[b]++;w[a]++;w[b]++;let u=id(...y),t=id(...z),q=id(...w),es=[[v,u],[u,q],[q,t],[t,v]].map(([r,s])=>idx.get(key(r,s))),m=mask(es);for(let e of es)cf[e]|=m}
let memo=new Map;function mis(m){if(!m)return 0;let z=memo.get(m);if(z!==undefined)return z;let e=m&-m,i=e.toString(2).length-1;z=Math.max(mis(m^e),1+mis(m&~cf[i]));memo.set(m,z);return z}
for(let l of [3,4,5,6,8])for(let a of all[l]){a.mask=mask(a.es);a.k=mis(a.mask);a.V=Q+3n*pow(P(".341953"),a.k);if(!a.q&&l===4)a.V-=4n*(P(".24019")**2n/Q);}
let att=Array.from({length:13},(_,k)=>pow(P(".658048"),k));
function cov(a,b){if(a.q!==b.q)return 0n;let x=a.mask&~b.mask,y=b.mask&~a.mask,z=x|y;return min(mul(a.V,b.V),sq(4n*att[mis(z)]),4n*mul(sq(att[mis(x)]),b.V),4n*mul(sq(att[mis(y)]),a.V))}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],ts=[];for(let p of perms)for(let g=0;g<8;g++)for(let t=0;t<27;t++){let sh=xyz(t),f=v=>id(...p.map((a,j)=>sh[j]+((g>>j)&1?-1:1)*xyz(v)[a])),z=E.map(([u,v])=>idx.get(key(f(u),f(v))));ts.push(z)}
let seen=new Set,rep=[],lookup=new Map(all[6].map(x=>[x.mask,x]));for(let a of all[6]){if(seen.has(a.mask))continue;let m=new Set(ts.map(z=>mask(a.es.map(e=>z[e]))));for(let k of m){if(!lookup.has(k))throw Error("orbit");seen.add(k)}rep.push({a,n:m.size})}
let self=[0n,0n,0n,0n],cross=[0n,0n,0n,0n];const pop=x=>{let n=0;while(x){x&=x-1;n++}return n}
for(let {a,n}of rep){let c=pop(a.q);self[c]+=BigInt(n)*all[6].reduce((s,b)=>s+cov(a,b),0n);cross[c]+=BigInt(n)*all[4].reduce((s,b)=>s+cov(a,b),0n)}
self=self.map((x,k)=>num(mul(pow(P(".2402"),12),x))/([1,3,3,1][k]));cross=cross.map((x,k)=>num(mul(pow(P(".2402"),10),x))/([1,3,3,1][k]));console.log(JSON.stringify({reps:rep.length,self,cross}));

const thin8=(a,i)=>{let cs=new Set(a.path.map(v=>xyz(v)[i]));if(cs.size!==2)return null;let lo=[...cs].find(x=>!cs.has((x+2)%3)),hi=(lo+1)%3,te=a.es.filter(e=>E[e][2]===i);if(te.length!==2)return null;
let U=xyz(E[te[0]].slice(0,2).find(v=>xyz(v)[i]===lo)),V=xyz(E[te[1]].slice(0,2).find(v=>xyz(v)[i]===lo)),proj=v=>{let p=xyz(v);p[i]=0;return id(...p)},u=proj(id(...U)),v=proj(id(...V)),x=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===lo).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1])))),y=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===hi).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1]))));
let charge=m=>{let q=0;for(let e=0;e<E.length;e++)if(m&bm(e)){let [v,w,j]=E[e];if(Math.abs(xyz(v)[j]-xyz(w)[j])===2)q^=1<<j}return q};
let X=mask(x),Y=mask(y),d=U.reduce((s,z,j)=>s+(j===i?0:Number(z!==V[j])),0),r=P(".2402"),delta=P(".0201"),M=P("2.682"),lp=[];
function pathrec(w,vs,es){if(w===v){lp.push({m:mask(es),l:es.length});return}if(es.length===3)return;for(let[z,e,j]of adj[w])if(j!==i&&!vs.includes(z))pathrec(z,vs.concat(z),es.concat(e))}pathrec(u,[u],[]);
let r2d=P(".433128"),radj2d=P(".133746");
function output(A,B,charged){let z=A^B;if(!z)return mul(2n*Q,delta);let k=mis(z);if(!k)throw Error("nonempty k");let v=root(Q+3n*pow(radj2d,k));if(!charged)v+=mul(mul(2n*pow(r2d,k),delta),Q);return v}
function coeff(A,B){return A===B?Q:pow(r2d,mis(A^B))}
function cap(A,B){let t=A,k=0;while(t){t&=t-1n;k++}let par=k%2,diag=d===1?(par?P(".00008316"):P(".00048499")):(par?P(".000069513"):P(".000201209")),op=d===1?(par?P(".293"):P(".117")):(par?P(".065"):P(".111")),val=2n*mul(M,root(diag))+2n*mul(op,delta);
for(let z of lp)if(charge(z.m)===charge(A))val+=mul(mul(pow(r,z.l),coeff(A,z.m)),output(B,z.m,a.q!==0));return val}
return {lo,caps:[cap(Y,X),cap(X,Y)],hs:P(d===1?".716":".400"),norm:P(d===1?"1.172":".444"),d, X,Y}}
let N8=all[8].filter(a=>!a.q&&new Set(a.es.map(e=>E[e][2])).size===3),P8=all[8].filter(a=>!a.q&&new Set(a.es.map(e=>E[e][2])).size===2);
let Ch8=all[8].filter(a=>a.q===3&&new Set(a.es.map(e=>E[e][2])).size===3),PC8=all[8].filter(a=>a.q===3&&new Set(a.es.map(e=>E[e][2])).size===2);
for(let a of all[8])a.thin=[0,1,2].map(i=>thin8(a,i));console.log("N8 endpoint cap census",N8.length,Ch8.length);
let reps8=[],seen8=new Set,look8=new Map(all[8].map(a=>[a.mask,a]));for(let a of all[8]){if(seen8.has(a.mask))continue;let m=new Set(ts.map(z=>mask(a.es.map(e=>z[e]))));for(let k of m){if(!look8.has(k))throw Error("orbit8");seen8.add(k)}reps8.push({a,n:m.size})}
console.log("orbit8",reps8.length);for(let {a,n}of reps8)console.log(a.q,n,a.path,a.thin.map(x=>x&&[x.d,...x.caps.map(num)]));

let r=P(".038612"),rq=P(".007868"),h2=P(".011179"),E8c=0n,C6c=0n;
for(let {a,n}of reps8)if(a.q&&a.thin.some(Boolean)){let row=0n,axis=a.thin.findIndex(Boolean),x=a.thin[axis];for(let b of all[8])if(b.q===a.q&&b.thin[axis]){let y=b.thin[axis],d=(y.lo-x.lo+3)%3,best=cov(a,b);if(d){let z=d===1?mul(x.caps[1],y.caps[0])+mul(rq,mul(x.caps[0],y.caps[1])):mul(x.caps[0],y.caps[1])+mul(rq,mul(x.caps[1],y.caps[0]));z+=mul(r,mul(x.hs,y.hs));best=min(best,sq(z))}row+=best}E8c+=BigInt(n)*row;
let B6=P("3.964"),V6=P("1.225"),rc=0n;for(let p=0;p<3;p++){let group=all[6].filter(b=>b.q===a.q&&xyz(b.path[0])[axis]===p),d=(p-x.lo+3)%3,t=mul(mul(2n*Q,x.hs),mul(r,root(h2)))+(d===2?0n:mul(sq(rq),mul(V6,x.caps[1-d]))),bound=d===2?BigInt(group.length)*sq(mul(mul(rq,V6),x.caps[0]+x.caps[1])+t):sq(mul(B6,x.caps[d])+mul(root(BigInt(group.length)*Q),t));rc+=min(bound,group.reduce((s,b)=>s+cov(a,b),0n))}C6c+=BigInt(n)*rc;console.log("charge orbit",n,num(row),num(rc))}
console.log("charged nonplanar D8 total E",num(mul(pow(P(".2402"),16),E8c)),"one-way C6 all",num(mul(pow(P(".2402"),14),C6c)));

```

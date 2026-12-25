# Actual 3³ remaining neutral D6 cross terms
Author analytic/exact; independent review requested. Conditional prior audited N endpoints, director actual parallel neutral winding-pair frame (108 modes, raw2/variance≤1.24, |μfin|≤.03237), and adjoint winding actual raw2≤1.079493, |μfin|≤.069525. Director covers adjoint×D4/planar6 and pair×D4/planar6, not repeated here.

Adjoint winding A: 27 χ2 lines, weight r2^3 with r2(1)≤.039226. In 2D reference, normalized winding-class transfer eigenvalues r_n³. χ2 multiplication connects n,m of equal parity, |n−m|≤2, n+m≥2. Mean ≤r1^9/(1−r1^9)<.000003. χ2²=χ0+χ2+χ4 gives variance≤1+2 r1^9/(1−r1^9)<1.00001. Different row raw pair corr ≤r2³+r2^6+r1^9/[(1−r1³)(1−r1^6)] <.000064 (sum over n,m≥1 ignoring restrictions). Thus centered reference three-line feature op≤sqrt(1.00001+2*.000064)<1.001. Vacuum feature op≤1.001+sqrt3*(3.000003)δ via projection and perturbation, single centered vacuum norm≤sqrt(1.00001)+3.000003δ<1.061. Vacuum mean ≤.000003+2δ sqrt(1.00001)+3δ²<.042, centered mark norm≤3.042. For each N and winding direction, choose time normal to winding axis (two choices). Each plane contains three winding lines, group endpoint/distant bounds exactly as preceding N/planar spatial analysis. Local private-link cross bound min(VA VN, [3 radj^{kA} sqrt(VN)]², [2 rfund^{kN} sqrt(VA)]²) from conditional integration, actual V_A≤1.13 (loose). Min per whole orientation after group sum; no double counting. Exact C_A,N=.0000012600672828097022.

Neutral winding pair B: two distinct parallel winding-1 rings, 36 pairs per winding direction x (9 choose2). Position coordinates yz. If one of y,z agrees, the other differs; for the unique time perpendicular to x in which both share same plane, each plane contains 3 such pair features. Total 18 spatial pairs per winding direction. Actual finite covariance op≤3*1.24 (trace), so vacuum group feature op≤sqrt((1+h3)*3*1.24) by mixture PSD. Vacuum mark norm≤sqrt((1+h3)*1.24), centered mark sup≤4+.03237+8h3<4.039. Apply same N/spatial group comparison, and local private subset min. Sum C_N,B spatial=.00003197428345914386.

For truly diagonal pairs (remaining 18 per winding direction), both time choices leave W marks in distinct slabs. N thin insertion B'=B_N−μ_v R neutral, norm cap from N proof. For charged single winding sector q, multiplier path V shifts total center parity relative vacuum. Adjacent N path lengths1/3 odd, charge flips to even, op≤2*.117 +.586*.027419 <.251. Diagonal N paths length2 even, flips to odd, op≤2*(3r1³+M sqrt(.000069513))+.222*.027419<.138. Thus charged B' norm caps qnorm. The W winding ground vectors have raw norm ≤sqrt(1.000005324)+2δ<1.05. If W at both endpoints of N bond, trace one B' flanked W with R² blank: vacuum contribution bounded qnorm*(1.05)², all-Q≤4||B'||h2. If one W at N endpoint k and other distant plane, trace B' W R W R (or reflection): two vacuum placements, one has B' acting vacuum and contributes rq *2*1.05*n_k; other acts in charged sector and contributes rq*qnorm*(1.05)². No double vacuum term because W charge conserved nonzero. All-Q≤4||B'||h2. In both cases finite covariance subtract finite E B' times E W W; remainder≤||B'||h2*.03237. Take min of two time choices and local private mask. Exact C_N,B split=.000006601817678550097; combined C_N,B<.000038576102.

Adjoint winding A with pair B: local private subset centered cross min as above (V_A≤1.079493, V_B≤1.24). If A exactly one ring in B, identity χ2 W=χ1+χ3; expectation product with other ring bounded by μpair plus charged separate time transport of χ3 and χ1. Since parallel distinct rings differ some transverse coordinate, take time along that coordinate. χ3²=χ0+χ2+χ4+χ6 gives ref norm≤sqrt(1.00001) (geometric trace bound), vacuum norm≤sqrt(1.00001)+4δ, product with χ1 vacuum norm<1.15. Mixed two-mark transfer ≤(rq+rq²)*1.15+8h3. Finite covariance correction ≤.069525*.03237. Exact C_A,B=.0000005717321796235366.

No neutral D6 contribution outside these three crosses is claimed. All weighting uses kinetic r1^6 or r2^3 and ordered cross terms one-way. Multiply by 2 only in full same-neutral-sector Gram HS. Standalone exact checker below includes irrelevant older diagnostics; use only lines 'adj N refined C', 'N neutral pair spatial/split/full', 'adj neutral pair C'. 

```js
const id=(x,y,z)=>((x+3)%3)+3*((y+3)%3)+9*((z+3)%3),xyz=v=>[v%3,Math.floor(v/3)%3,Math.floor(v/9)],adj=Array.from({length:27},()=>[]),E=[];
for(let v=0;v<27;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i,a,1]);adj[w].push([v,i,a,-1])}
let all={};
for(let L=3;L<=6;L++){let out=[];for(let v=0;v<27;v++){function rec(w,path,es,disp){if(path.length===L){for(let [u,e,a,d]of adj[w])if(u===v&&path[1]<w){let D=disp.slice();D[a]+=d;let q=D.reduce((q,x,i)=>q^((Math.abs(x/3)%2)<<i),0);out.push({path,es:es.concat(e),q})}return}for(let[u,e,a,d]of adj[w])if(u>v&&!path.includes(u)){let D=disp.slice();D[a]+=d;rec(u,path.concat(u),es.concat(e),D)}}rec(v,[v],[],[0,0,0]);}all[L]=out}
const count=(a,f)=>a.reduce((s,x)=>(s[f(x)]=(s[f(x)]||0)+1,s),{});for(let L in all)console.log("degree",L,count(all[L],x=>x.q),all[L].length);
let p=[];for(let i=0;i<all[3].length;i++)for(let j=0;j<i;j++){let a=all[3][i],b=all[3][j];if(a.es.some(e=>b.es.includes(e)))throw Error("3 lines shared edge");p.push({q:a.q^b.q,common:a.path.some(v=>b.path.includes(v))})}
console.log("D6 two line pairs",count(p,x=>x.q+";"+(x.common?"shared":"disjoint")));
const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(24)).slice(0,24))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},num=x=>Number(x)/Number(Q),root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let k=(h+l)/2n;if(k*k>=a*Q)h=k;else l=k}return h},min=(...x)=>x.reduce((a,b)=>a<b?a:b),sq=x=>mul(x,x);
let key=(a,b)=>Math.min(a,b)*27+Math.max(a,b),idx=new Map(E.map(([a,b],i)=>[key(a,b),i])),bm=e=>1n<<BigInt(e),mask=es=>es.reduce((m,e)=>m|bm(e),0n),cf=E.map((_,i)=>bm(i));
for(let v=0;v<27;v++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){let x=xyz(v),y=x.slice(),z=x.slice(),w=x.slice();y[a]++;z[b]++;w[a]++;w[b]++;let u=id(...y),t=id(...z),q=id(...w),es=[[v,u],[u,q],[q,t],[t,v]].map(([r,s])=>idx.get(key(r,s))),m=mask(es);for(let e of es)cf[e]|=m}
let memo=new Map;function mis(m){if(!m)return 0;let z=memo.get(m);if(z!==undefined)return z;let e=m&-m,i=e.toString(2).length-1;z=Math.max(mis(m^e),1+mis(m&~cf[i]));memo.set(m,z);return z}
for(let l of [3,4,5,6])for(let a of all[l]){a.mask=mask(a.es);a.k=mis(a.mask);a.V=Q+3n*pow(P(".341953"),a.k);if(!a.q&&l===4)a.V-=4n*(P(".24019")**2n/Q);}
let att=Array.from({length:13},(_,k)=>pow(P(".658048"),k));
function cov(a,b){if(a.q!==b.q)return 0n;let x=a.mask&~b.mask,y=b.mask&~a.mask,z=x|y;return min(mul(a.V,b.V),sq(4n*att[mis(z)]),4n*mul(sq(att[mis(x)]),b.V),4n*mul(sq(att[mis(y)]),a.V))}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],ts=[];for(let p of perms)for(let g=0;g<8;g++)for(let t=0;t<27;t++){let sh=xyz(t),f=v=>id(...p.map((a,j)=>sh[j]+((g>>j)&1?-1:1)*xyz(v)[a])),z=E.map(([u,v])=>idx.get(key(f(u),f(v))));ts.push(z)}
let seen=new Set,rep=[],lookup=new Map(all[6].map(x=>[x.mask,x]));for(let a of all[6]){if(seen.has(a.mask))continue;let m=new Set(ts.map(z=>mask(a.es.map(e=>z[e]))));for(let k of m){if(!lookup.has(k))throw Error("orbit");seen.add(k)}rep.push({a,n:m.size})}
let self=[0n,0n,0n,0n],cross=[0n,0n,0n,0n];const pop=x=>{let n=0;while(x){x&=x-1;n++}return n}
for(let {a,n}of rep){let c=pop(a.q);self[c]+=BigInt(n)*all[6].reduce((s,b)=>s+cov(a,b),0n);cross[c]+=BigInt(n)*all[4].reduce((s,b)=>s+cov(a,b),0n)}
self=self.map((x,k)=>num(mul(pow(P(".2402"),12),x))/([1,3,3,1][k]));cross=cross.map((x,k)=>num(mul(pow(P(".2402"),10),x))/([1,3,3,1][k]));console.log(JSON.stringify({reps:rep.length,self,cross}));
function thin(a,i){let cs=new Set(a.path.map(v=>xyz(v)[i]));if(cs.size!==2)return null;let lo=[...cs].find(x=>!cs.has((x+2)%3)),hi=(lo+1)%3,te=a.es.filter(e=>E[e][2]===i),x=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===lo),y=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===hi);if(te.length!==2)return null;let uu=te.map(e=>E[e].slice(0,2).find(v=>xyz(v)[i]===lo)),U=xyz(uu[0]),V=xyz(uu[1]),d=U.reduce((s,z,j)=>s+(j===i?0:Number(z!==V[j])),0),base=es=>es.map(e=>{let p=xyz(E[e][0]);p[i]=0;return id(...p)+","+E[e][2]}).sort().join(";"),same=base(x)===base(y);let caps=[0n,0n];
if(d===1){if(x.length===2&&y.length===2&&same)caps=[P(".126"),P(".126")];else if(x.length===1&&y.length===3)caps=[P(".079"),P(".301")];else if(x.length===3&&y.length===1)caps=[P(".301"),P(".079")];else throw Error("adj geometry")}
else{if(x.length!==2||y.length!==2)throw Error("diag geom");caps=[P(same?".097":".138"),P(same?".097":".138")]}
return {lo,caps,hs:P(d===1?".716":".400"),norm:P(d===1?"1.172":".444")}}
let N=all[6].filter(x=>!x.q&&new Set(x.es.map(e=>E[e][2])).size===3);for(let a of N)a.thin=[0,1,2].map(i=>thin(a,i));if(N.some(a=>a.thin.some(x=>!x)))throw Error("nonplanar thin");
function transfer(a,b){let best=100n*Q,r=P(".038612"),h2=P(".011179");for(let i=0;i<3;i++){let x=a.thin[i],y=b.thin[i],d=(y.lo-x.lo+3)%3;if(d===0)continue;
let z=d===1?mul(x.caps[1],y.caps[0])+mul(r,mul(x.caps[0],y.caps[1])):mul(x.caps[0],y.caps[1])+mul(r,mul(x.caps[1],y.caps[0]));z+=mul(r,mul(x.hs,y.hs))+mul(mul(x.norm,y.norm),sq(h2));best=min(z,best)}
return sq(best)}
let EN=0n;for(let {a,n} of rep)if(N.includes(a)){let row=N.reduce((s,b)=>s+min(cov(a,b),transfer(a,b)),0n);EN+=BigInt(n)*row;console.log("N row",a.path,n,num(row))}EN=mul(pow(P(".2402"),12),EN);console.log("EN",num(EN));

let Adj=all[3],Eadj=0n,c4=0n,c6=0n;
const Vadj=P("1.13"),r2=P(".341953"),r1=P(".658048"),wA=pow(P(".039226"),3),max=(a,b)=>a>b?a:b;
for(let a of Adj){for(let b of Adj){let x=a.mask&~b.mask,y=b.mask&~a.mask,z=x|y;
let w=a===b?Vadj:min(Vadj,mul(mul(3n*Q,pow(r2,mis(x))),root(Vadj)),mul(mul(3n*Q,pow(r2,mis(y))),root(Vadj)),9n*pow(r2,mis(z))+9n*pow(r2,6));Eadj+=sq(w)}
for(let l of [4,6])for(let b of all[l])if(!b.q){let x=a.mask&~b.mask,y=b.mask&~a.mask;
let Vb=b.V,w=min(root(mul(Vadj,Vb)),mul(mul(3n*Q,pow(r2,mis(x))),root(Vb)),mul(mul(2n*Q,pow(r1,mis(y))),root(Vadj)));
if(l===4)c4+=sq(w);else c6+=sq(w)}}
console.log("adj wind E / C4 / C6",num(mul(sq(wA),Eadj)),num(mul(mul(wA,pow(P(".2402"),4)),c4)),num(mul(mul(wA,pow(P(".2402"),6)),c6)));

let d=P(".0201"),h3=P(".000726"),h2=P(".011179"),r0=P(".038612"),B4=P("1.118"),V4=P(".995"),F4=P("2.562"),Aop=P("1.001"),Araw=P("1.00001"),VAv=P("1.061"),FA=P("3.042"),AB=Aop+mul(P("3.000003"),mul(root(3n*Q),d));
let za=0n;for(let axis=0;axis<3;axis++)for(let i=0;i<3;i++)if(i!==axis)for(let p=0;p<3;p++){
let AA=Adj.filter(a=>E[a.es[0]][2]===axis&&xyz(a.path[0])[i]===p),FF=all[4].filter(b=>normal4(b)===i&&xyz(b.path[0])[i]===p);
let H=AA.reduce((s,a)=>s+FF.reduce((s,b)=>{let x=a.mask&~b.mask,y=b.mask&~a.mask;return s+sq(min(mul(mul(3n*Q,pow(P(".133746"),mis(x))),root(P(".889"))),mul(mul(2n*Q,pow(P(".433"),mis(y))),root(Araw))))},0n),0n);
let da=mul(P("3.000003"),mul(root(3n*Q),d)),df=mul(P("2.481"),3n*d),bo=root(P(".937"));
let deltaG=mul(Aop,df)+mul(bo,da)+mul(da,df),th=mul(6n*h3,mul(P("3.000003"),mul(P("2.481"),root(27n*Q))));
za+=sq(root(H)+deltaG+th)}
function normal4(a){let S=new Set(a.es.map(e=>E[e][2]));return [0,1,2].find(i=>!S.has(i))}
let parallel=0n,perp=0n;
for(let b of all[4]){let i=normal4(b),p=xyz(b.path[0])[i];for(let a of Adj)if(E[a.es[0]][2]!==i&&xyz(a.path[0])[i]!==p)parallel+=sq(mul(r0+sq(r0),mul(VAv,V4))+mul(mul(FA,F4),h3+sq(h3)));
let axis=i,taxis=[0,1,2].find(j=>j!==i),cs=new Set(b.path.map(v=>xyz(v)[taxis])),lo=[...cs].find(p=>!cs.has((p+2)%3)),t=mul(mul(FA,P("1.172")),mul(h2,Q+h3));for(let q=0;q<3;q++){let a=(q-lo+3)%3;perp+=a===2?3n*sq(mul(mul(r0,VAv),P(".154"))+t):sq(mul(AB,P(".077"))+mul(root(3n*Q),t))}}
console.log("adj D4 refined C",num(mul(mul(wA,pow(P(".2402"),4)),za+parallel+perp)),[za,parallel,perp].map(num));

let AN=0n;for(let a of N)for(let axis=0;axis<3;axis++){
let vals=[];for(let i=0;i<3;i++)if(i!==axis){let x=a.thin[i],g=0n,t=mul(mul(FA,x.norm),mul(h2,Q+h3));for(let p=0;p<3;p++){let arr=Adj.filter(b=>E[b.es[0]][2]===axis&&xyz(b.path[0])[i]===p),z=(p-x.lo+3)%3,cap=z===2?BigInt(arr.length)*sq(mul(mul(r0,VAv),x.caps[0]+x.caps[1])+t):sq(mul(AB,x.caps[z])+mul(root(BigInt(arr.length)*Q),t));let local=arr.reduce((s,b)=>{let xx=b.mask&~a.mask,yy=a.mask&~b.mask,w=min(root(mul(Vadj,a.V)),mul(mul(3n*Q,pow(r2,mis(xx))),root(a.V)),mul(mul(2n*Q,pow(r1,mis(yy))),root(Vadj)));return s+sq(w)},0n);g+=min(cap,local)}vals.push(g)}AN+=min(...vals)}
console.log("adj N refined C",num(mul(mul(wA,pow(P(".2402"),6)),AN)));

let pairN=[];for(let i=0;i<Adj.length;i++)for(let j=i+1;j<Adj.length;j++){let a=Adj[i],b=Adj[j],axis=E[a.es[0]][2];if(axis!==E[b.es[0]][2])continue;pairN.push({a,b,axis,mask:a.mask|b.mask})}
let CN=0n,NpairSpatial=0n,NpairSplit=0n;
const Bpair=root(mul(Q+h3,P("3.72"))),Vpair=root(mul(Q+h3,P("1.24"))),Fpair=P("4.039"),rq=P(".027419"),WP=P("1.05"),muPair=P(".03237");
function localNP(a,b){let x=a.mask&~b.mask,y=b.mask&~a.mask;return sq(min(root(mul(a.V,P("1.24"))),mul(mul(2n*Q,pow(r1,mis(x))),root(P("1.24"))),mul(mul(4n*Q,pow(r1,mis(y))),root(a.V))))}
for(let a of N)for(let axis=0;axis<3;axis++){for(let i=0;i<3;i++)if(i!==axis){let x=a.thin[i],t=mul(mul(Fpair,x.norm),mul(h2,Q+h3));for(let p=0;p<3;p++){let group=pairN.filter(b=>b.axis===axis&&xyz(b.a.path[0])[i]===p&&xyz(b.b.path[0])[i]===p),z=(p-x.lo+3)%3;let bound=z===2?BigInt(group.length)*sq(mul(mul(r0,Vpair),x.caps[0]+x.caps[1])+t):sq(mul(Bpair,x.caps[z])+mul(root(BigInt(group.length)*Q),t));NpairSpatial+=min(bound,group.reduce((s,b)=>s+localNP(a,b),0n))}}
for(let b of pairN.filter(b=>b.axis===axis&&[0,1,2].filter(i=>i!==axis).every(i=>xyz(b.a.path[0])[i]!==xyz(b.b.path[0])[i]))){let vals=[];for(let i=0;i<3;i++)if(i!==axis){let x=a.thin[i],z=(xyz(b.a.path[0])[i]-x.lo+3)%3,w=(xyz(b.b.path[0])[i]-x.lo+3)%3;
let qnorm=x.hs===P(".400")?P(".138"):P(".251"); // B'_q max even or odd, if diagonal .111 leading bound .065 + center correction
let t=mul(x.norm,mul(h2,4n*Q+muPair)),v;if(z!==2&&w!==2){v=mul(qnorm,sq(WP))+t}
else{let k=z===2?w:z;v=mul(rq,mul(2n*WP,x.caps[k])+mul(qnorm,sq(WP)))+t}
vals.push(sq(v))}NpairSplit+=min(localNP(a,b),...vals)}}
console.log("N neutral pair spatial/split/full",num(mul(pow(P(".2402"),12),NpairSpatial)),num(mul(pow(P(".2402"),12),NpairSplit)),num(mul(pow(P(".2402"),12),NpairSpatial+NpairSplit)));

let AP=0n;for(let a of Adj)for(let b of pairN){let x=a.mask&~b.mask,y=b.mask&~a.mask;let t=min(root(mul(P("1.079493"),P("1.24"))),mul(mul(3n*Q,pow(r2,mis(x))),root(P("1.24"))),mul(mul(4n*Q,pow(r1,mis(y))),root(P("1.079493"))));if(a.mask===b.a.mask||a.mask===b.b.mask){let s=muPair+mul(rq+sq(rq),P("1.15"))+8n*h3+mul(P(".069525"),muPair);t=min(s,t)}AP+=sq(t)}
console.log("adj neutral pair C",num(mul(mul(wA,pow(P(".2402"),6)),AP)));

```

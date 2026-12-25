# Refined actual 3³ D6 neutral cross-plane using director same-plane Gram
Supersedes only P-connected portions of 2026-12-25-r7-three-cube-D6-neutral-cross-plane.md. Author exact, conditional on independently reviewed director sameplane Gram. Since actual finite P plane mark probability is a convex mixture of the vacuum probability density weight 1/(1+h3) and excited contribution, law of total covariance gives G_vac≤(1+h3)G_fin in PSD order. This holds for joint spatial marks (commuting multiplication). Director centered op≤3.507071086 gives B6≤sqrt((1+h3)*3.507071086); V6≤sqrt((1+h3)*1.048064). Finite mean |μfin|≤.1611; vacuum mean diff≤4h3, so F6≤2.165. No subtraction of numerical upper bounds.
New group P/P outside sameplane: for each unordered perpendicular pair where one mark is thin in time normal to the other plane, assign only that orientation, if both eligible choose smaller cycle index. Group over plane/time effects as previous formula. If neither eligible, both rectangles have same short time axis (remaining third coordinate); if their thin temporal bonds differ, use N/N one-blank centered HS argument with both projected endpoint caps .126, else local mask. Parallel distinct planes use width0 mixed bound. Counts verify every outside sameplane unordered pair exactly once (11664), multiply by2. 
Exact replay outputs:
N/P C=.000017347606683070875
P/D4 crossplane C=.000020485439492271218
P/P outside sameplane E=.000033837292871439273
N/N E=.00026953578509512064 and N/D4 C=.0001287212007067863 unchanged.
Director E_P_same=.000014629340 and C46_same=.000021393906 imply whole neutral simple6 E≤.000352697657, one-way D4/simple6 C≤.000170600547.
The earlier diagnostic P/P non-grouped and P4 outside are not used.
Standalone exact checker follows. No other degree6 label, no continuum proof.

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

let P6=all[6].filter(x=>!x.q&&new Set(x.es.map(e=>E[e][2])).size===2);
function normal(a){let d=new Set(a.es.map(e=>E[e][2]));return [0,1,2].find(i=>!d.has(i))}
let r=P(".038612"),h2=P(".011179"),h3=P(".000726"),delta=P(".0201");
let B4=P("1.118"),V4=P(".995"),F4=P("2.562");
let B6=root(mul(Q+h3,P("3.507071086"))),V6=root(mul(Q+h3,P("1.048064"))),F6=P("2.165");
function crossRow(a,list,kind){let ret=0n;for(let i=0;i<3;i++){let x=thin(a,i);if(!x)continue;let b=kind===4?B4:B6,v=kind===4?V4:V6,f=kind===4?F4:F6;for(let p=0;p<3;p++){let arr=list.filter(y=>normal(y)===i&&xyz(y.path[0])[i]===p);if(!arr.length)continue;let direct=arr.reduce((s,y)=>s+cov(a,y),0n),d=(p-x.lo+3)%3,t=mul(mul(f,x.norm),mul(h2,Q+h3)),bound=d===2?BigInt(arr.length)*sq(mul(mul(r,v),x.caps[0]+x.caps[1])+t):sq(mul(b,x.caps[d])+mul(root(BigInt(arr.length)*Q),t));ret+=min(direct,bound)}}return ret}
for(let kind of [4,6]){let list=kind===4?all[4]:P6,S=0n;for(let {a,n}of rep)if(N.includes(a)){let z=crossRow(a,list,kind);S+=BigInt(n)*z;console.log("cross row",kind,n,num(z))}console.log("C N",kind,num(mul(pow(P(".2402"),kind+6),S)))}
let PP=0n,CP4=0n;for(let {a,n}of rep)if(P6.includes(a)){let i=normal(a),p=xyz(a.path[0])[i];for(let b of P6){let j=normal(b),q=xyz(b.path[0])[j];if(i===j&&p===q)continue;let z=cov(a,b);if(i===j){let x=mul(r+sq(r),sq(V6))+mul(sq(F6),h3+sq(h3));z=min(z,sq(x))}else{for(let [A,B,k]of [[a,b,j],[b,a,i]]){let x=thin(A,k);if(!x)continue;let d=(xyz(B.path[0])[k]-x.lo+3)%3,t=mul(mul(F6,x.norm),mul(h2,Q+h3)),v=d===2?mul(mul(r,V6),x.caps[0]+x.caps[1]):mul(V6,x.caps[d]);z=min(z,sq(v+t))}}PP+=BigInt(n)*z}
for(let b of all[4]){let j=normal(b),q=xyz(b.path[0])[j];if(i===j&&p===q)continue;let z=cov(a,b);if(i===j){let x=mul(r+sq(r),mul(V4,V6))+mul(mul(F4,F6),h3+sq(h3));z=min(z,sq(x))}else {for(let [A,B,k,v,f]of [[a,b,j,V4,F4]]){let x=thin(A,k);if(!x)continue;let d=(xyz(B.path[0])[k]-x.lo+3)%3,t=mul(mul(f,x.norm),mul(h2,Q+h3)),w=d===2?mul(mul(r,v),x.caps[0]+x.caps[1]):mul(v,x.caps[d]);z=min(z,sq(w+t))}}CP4+=BigInt(n)*z}}
console.log("P/P outside sameplane",num(mul(pow(P(".2402"),12),PP)),"P4 outside",num(mul(pow(P(".2402"),10),CP4)));

let PF=0n;for(let a of all[4]){let j=normal(a);for(let i=0;i<3;i++)if(i!==j){let cs=new Set(a.path.map(v=>xyz(v)[i])),lo=[...cs].find(x=>!cs.has((x+2)%3)),x={lo,caps:[P(".077"),P(".077")],norm:P("1.172")};for(let p=0;p<3;p++){let arr=P6.filter(y=>normal(y)===i&&xyz(y.path[0])[i]===p),d=(p-lo+3)%3,t=mul(mul(F6,x.norm),mul(h2,Q+h3));let bound=d===2?BigInt(arr.length)*sq(mul(mul(r,V6),x.caps[0]+x.caps[1])+t):sq(mul(B6,x.caps[d])+mul(root(BigInt(arr.length)*Q),t));PF+=min(arr.reduce((s,y)=>s+cov(a,y),0n),bound)}}for(let b of P6)if(normal(b)===j&&xyz(b.path[0])[j]!==xyz(a.path[0])[j])PF+=sq(mul(r+sq(r),mul(V4,V6))+mul(mul(F4,F6),h3+sq(h3)))}
console.log("all crossplane F4/P6",num(mul(pow(P(".2402"),10),PF)));
let PPnew=0n,assigned=0;for(let k=0;k<P6.length;k++){let a=P6[k],i=normal(a),p=xyz(a.path[0])[i],groups=new Map;for(let l=k+1;l<P6.length;l++){let b=P6[l],j=normal(b),q=xyz(b.path[0])[j];if(i===j){if(p===q)continue;PPnew+=2n*sq(mul(r+sq(r),sq(V6))+mul(sq(F6),h3+sq(h3)));assigned++;continue}
let at=thin(a,j),bt=thin(b,i);if(at||bt)continue;
let z=cov(a,b),axis=[0,1,2].find(x=>x!==i&&x!==j),u=thin(a,axis),v=thin(b,axis),d=(v.lo-u.lo+3)%3;if(d){let w=mul(P(".126"),P(".126"))+mul(r,sq(P(".126")))+mul(r,sq(P(".716")))+mul(sq(P("1.172")),sq(h2));z=min(z,sq(w))}PPnew+=2n*z;assigned++}
for(let j=0;j<3;j++)if(j!==i){let at=thin(a,j);if(!at)continue;for(let q=0;q<3;q++){let arr=P6.filter((b,l)=>normal(b)===j&&xyz(b.path[0])[j]===q&&(!thin(b,i)||l>k));if(!arr.length)continue;let d=(q-at.lo+3)%3,t=mul(mul(F6,at.norm),mul(h2,Q+h3)),bound=d===2?BigInt(arr.length)*sq(mul(mul(r,V6),at.caps[0]+at.caps[1])+t):sq(mul(B6,at.caps[d])+mul(root(BigInt(arr.length)*Q),t));PPnew+=2n*min(arr.reduce((s,b)=>s+cov(a,b),0n),bound);assigned+=arr.length}}
}console.log("grouped PP outside",num(mul(pow(P(".2402"),12),PPnew)),assigned,"expected",162*(162-18)/2);

```

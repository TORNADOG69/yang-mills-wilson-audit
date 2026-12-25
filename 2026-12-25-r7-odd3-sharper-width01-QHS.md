# Sharper universal width0/1 centered Wilson mixed trace
Independent analytic and exact replay PASS; unused adj/D4 diagnostic updated .433128 and final claimed caps replay unchanged. Supersedes only groups with one spatial multiplication F and one thin two-crossing mark B; width1/1 and width0/0 unchanged. Prior actual centered Q-block HS caps (.716 adjacent, .400 diagonal) used without modification.

Let normalized transfer R=P+R_Q, P=|ψ><ψ|, ||R_Q||≤rmax=.038612, Tr R_Q²≤h2=.011179, Tr R_Q³≤h3=.000726. Center F' by vacuum mean and B'=B−μ_v R. For thin B adjacent to spatial F on one endpoint, covariance trace numerator Tr(F' B' R²) (or reversed). The P part gives vacuum feature endpoint inner product with group op as before. The Q trace decomposes intervening F' P B' (mixed vacuum) and F' Q B' Q (all Q). Mixed ≤r_charge² V_F * n_other using opposite endpoint projected norm (charge neutral here). All-Q ≤||F'||op ||QB'Q||HS ||R_Q²||HS ≤||F'||op HS_B rmax sqrt(h2). For distant plane trace F' R B' R, both mixed vacuum terms ≤r_charge V_F(n0+n1); all-Q ≤||F'||op ||R_Q||op ||QB'Q||HS ||R_Q||HS, same. Divide by normalized period trace≥1. Finite mean product ≤Fnorm Bnorm h3 h2. Charged case means vanish, use B uncentered HS ≤2 open HS and endpoint suppressed r_charge² with relevant charge norm. This is strictly sharper than old generic Fnorm*Bnorm*h2. Use same geometry and group min over local private masks. 
Exact replays below:
- D4 E=.0011099038246294686; sameHS10.35900054, parallel .04426081464 unchanged. endpoint group .01176885978, distant .01338595481.
- N6/D4 one-way .00007894745727987391; P6/D4 outside .00001015192471719551. Director same .000021393906 gives full one-way .000110493289.
- N6/P6 one-way .000012106699827622814, P/P outside .000032500733362973285. N/N .00026953578509512064 director sameplane .000014629340 gives full neutral simple6 E<.000340879259.
- A_adj×N6 .000000908341693146199; neutral pair×N6 .0000310852159748708 (spatial .000024483398296320705 + diagonal split unchanged .000006601817678550097).
Unrelated printed earlier diagnostics not used. 

## D4 exact
```js
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},num=x=>Number(x)/Number(Q),root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let k=(h+l)/2n;if(k*k>=a*Q)h=k;else l=k}return h},A=(b,s)=>{if(!b)throw Error(s)},div=(x,y)=>ce(x*Q,y),sq=x=>mul(x,x);
// 2D 3x3 reference: complement after removing 1 or 2 faces connected.
const id=(x,y)=>(x+3)%3+3*((y+3)%3),xy=v=>[v%3,Math.floor(v/3)],D=Array.from({length:9},(_,v)=>{let [x,y]=xy(v);return [id(x+1,y),id(x-1,y),id(x,y+1),id(x,y-1)]});
for(let i=0;i<9;i++)for(let j=i;j<9;j++){let rem=new Set(Array.from({length:9},(_,k)=>k).filter(k=>k!==i&&k!==j)),stack=[rem.values().next().value];rem.delete(stack[0]);while(stack.length){let v=stack.pop();for(let w of D[v])if(rem.delete(w))stack.push(w)}A(rem.size===0,"complement connected")}
function tv(m){let t=pow(P(".25"),9-m); // sum (n+1)^2 t^n = (1+t)/(1-t)^3
let e=div(Q+t,pow(Q-t,3))-Q + 20n; // extra outward integer guard for denominator ceil, see check below
// use explicit positive series + geometric tail instead of relying on upward denominator
e=0n;for(let n=1;n<=8;n++)e+=BigInt((n+1)**2)*pow(t,n);e+=div(100n*pow(t,9),Q-mul(P("1.3"),t));
return div(e,Q-e)
}
const rr=P(".2402"),rlo=P(".24019"),r2=P(".039226"),vopen=Q+3n*r2-4n*((rlo*rlo)/Q),tv1=tv(1),tv2=tv(2),vref=vopen+24n*tv1,off=24n*tv2,c=2n*rr+4n*tv1;
A(vref<P(".889"),"reference variance");A(off<P(".006"),"reference offdiag");A(c<P(".481"),"reference mean");
const eta=P(".03861146"),delta=div(eta,2n*(Q-eta));A(delta<P(".0201"),"rank-one offdiag half");const d=P(".0201"),h2=P(".011179"),h3=P(".000726"),r=P(".038612"),M=P("2.682"),diag=P(".00008316");
const odd=rr+2n*pow(rr,3)+mul(M,root(diag)),even=pow(rr,2)+mul(M,root(P(".000484990")));A(odd<P(".293"),"odd open transfer");A(even<P(".117"),"even open transfer");const uB=odd>even?odd:even;
let vpsi=sq(root(vref)+mul(2n*Q+c,d)),meanBound=c+4n*d,FN=2n*Q+meanBound;
let n=2n*mul(rr,d)+2n*mul(mul(pow(rr,3),rr+2n*tv1),root(vref)+mul(c,d))+2n*mul(M,root(diag))+mul(2n*uB,d);
A(n<P(".077"),"temporal endpoint");let Bnorm=4n*uB;
let Bop=root(vref+8n*off),Bhs=root(9n*sq(vref)+72n*sq(off)),Dhs=3n*mul(2n*Q+c,d);
let sameHS=sq(Bhs+2n*mul(Bop,Dhs)+sq(Dhs)+54n*mul(h3,sq(2n*Q+c)));
let parallel=mul(r+sq(r),vpsi)+mul(sq(FN),h3+sq(h3));
// per temporal plaquette, fix either perpendicular direction, two endpoint planes
let thermal=mul(mul(FN,P('.716')),mul(r,root(h2)))+mul(mul(FN,Bnorm),mul(h2,h3)); let endpoint=sq(mul(Bop+Dhs,n)+3n*(thermal+mul(sq(r),mul(root(vpsi),n))));
let distant=2n*mul(mul(r,root(vpsi)),n)+thermal;
let raw=9n*sameHS+1458n*sq(parallel)+324n*endpoint+1458n*sq(distant);
let E4=mul(pow(rr,8),raw);
console.log(JSON.stringify({tv1:num(tv1),tv2:num(tv2),vref:num(vref),off:num(off),c:num(c),delta:num(delta),uB:num(uB),even:num(even),Bnorm:num(Bnorm),endpointVec:num(n),vpsi:num(vpsi),sameHS:num(sameHS),parallel:num(parallel),endpointGroup:num(endpoint),distant:num(distant),E4:num(E4),raw:num(raw)}));
A(E4<P(".001214202"),"D4 full covariance");

```
## D6 simple exact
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
function crossRow(a,list,kind){let ret=0n;for(let i=0;i<3;i++){let x=thin(a,i);if(!x)continue;let b=kind===4?B4:B6,v=kind===4?V4:V6,f=kind===4?F4:F6;for(let p=0;p<3;p++){let arr=list.filter(y=>normal(y)===i&&xyz(y.path[0])[i]===p);if(!arr.length)continue;let direct=arr.reduce((s,y)=>s+cov(a,y),0n),d=(p-x.lo+3)%3,t=mul(mul(f,x.hs),mul(r,root(h2)))+mul(mul(f,x.norm),mul(h2,h3))+(d===2?0n:mul(sq(r),mul(v,x.caps[1-d]))),bound=d===2?BigInt(arr.length)*sq(mul(mul(r,v),x.caps[0]+x.caps[1])+t):sq(mul(b,x.caps[d])+mul(root(BigInt(arr.length)*Q),t));ret+=min(direct,bound)}}return ret}
for(let kind of [4,6]){let list=kind===4?all[4]:P6,S=0n;for(let {a,n}of rep)if(N.includes(a)){let z=crossRow(a,list,kind);S+=BigInt(n)*z;console.log("cross row",kind,n,num(z))}console.log("C N",kind,num(mul(pow(P(".2402"),kind+6),S)))}
let PP=0n,CP4=0n;for(let {a,n}of rep)if(P6.includes(a)){let i=normal(a),p=xyz(a.path[0])[i];for(let b of P6){let j=normal(b),q=xyz(b.path[0])[j];if(i===j&&p===q)continue;let z=cov(a,b);if(i===j){let x=mul(r+sq(r),sq(V6))+mul(sq(F6),h3+sq(h3));z=min(z,sq(x))}else{for(let [A,B,k]of [[a,b,j],[b,a,i]]){let x=thin(A,k);if(!x)continue;let d=(xyz(B.path[0])[k]-x.lo+3)%3,t=mul(mul(F6,x.hs),mul(r,root(h2)))+mul(mul(F6,x.norm),mul(h2,h3))+(d===2?0n:mul(sq(r),mul(V6,x.caps[1-d]))),v=d===2?mul(mul(r,V6),x.caps[0]+x.caps[1]):mul(V6,x.caps[d]);z=min(z,sq(v+t))}}PP+=BigInt(n)*z}
for(let b of all[4]){let j=normal(b),q=xyz(b.path[0])[j];if(i===j&&p===q)continue;let z=cov(a,b);if(i===j){let x=mul(r+sq(r),mul(V4,V6))+mul(mul(F4,F6),h3+sq(h3));z=min(z,sq(x))}else {for(let [A,B,k,v,f]of [[a,b,j,V4,F4]]){let x=thin(A,k);if(!x)continue;let d=(xyz(B.path[0])[k]-x.lo+3)%3,t=mul(mul(f,x.hs),mul(r,root(h2)))+mul(mul(f,x.norm),mul(h2,h3))+(d===2?0n:mul(sq(r),mul(v,x.caps[1-d]))),w=d===2?mul(mul(r,v),x.caps[0]+x.caps[1]):mul(v,x.caps[d]);z=min(z,sq(w+t))}}CP4+=BigInt(n)*z}}
console.log("P/P outside sameplane",num(mul(pow(P(".2402"),12),PP)),"P4 outside",num(mul(pow(P(".2402"),10),CP4)));

let PF=0n;for(let a of all[4]){let j=normal(a);for(let i=0;i<3;i++)if(i!==j){let cs=new Set(a.path.map(v=>xyz(v)[i])),lo=[...cs].find(x=>!cs.has((x+2)%3)),x={lo,caps:[P(".077"),P(".077")],norm:P("1.172"),hs:P(".716")};for(let p=0;p<3;p++){let arr=P6.filter(y=>normal(y)===i&&xyz(y.path[0])[i]===p),d=(p-lo+3)%3,t=mul(mul(F6,x.hs),mul(r,root(h2)))+mul(mul(F6,x.norm),mul(h2,h3))+(d===2?0n:mul(sq(r),mul(V6,x.caps[1-d])));let bound=d===2?BigInt(arr.length)*sq(mul(mul(r,V6),x.caps[0]+x.caps[1])+t):sq(mul(B6,x.caps[d])+mul(root(BigInt(arr.length)*Q),t));PF+=min(arr.reduce((s,y)=>s+cov(a,y),0n),bound)}}for(let b of P6)if(normal(b)===j&&xyz(b.path[0])[j]!==xyz(a.path[0])[j])PF+=sq(mul(r+sq(r),mul(V4,V6))+mul(mul(F4,F6),h3+sq(h3)))}
console.log("all crossplane F4/P6",num(mul(pow(P(".2402"),10),PF)));
let PPnew=0n,assigned=0;for(let k=0;k<P6.length;k++){let a=P6[k],i=normal(a),p=xyz(a.path[0])[i],groups=new Map;for(let l=k+1;l<P6.length;l++){let b=P6[l],j=normal(b),q=xyz(b.path[0])[j];if(i===j){if(p===q)continue;PPnew+=2n*sq(mul(r+sq(r),sq(V6))+mul(sq(F6),h3+sq(h3)));assigned++;continue}
let at=thin(a,j),bt=thin(b,i);if(at||bt)continue;
let z=cov(a,b),axis=[0,1,2].find(x=>x!==i&&x!==j),u=thin(a,axis),v=thin(b,axis),d=(v.lo-u.lo+3)%3;if(d){let w=mul(P(".126"),P(".126"))+mul(r,sq(P(".126")))+mul(r,sq(P(".716")))+mul(sq(P("1.172")),sq(h2));z=min(z,sq(w))}PPnew+=2n*z;assigned++}
for(let j=0;j<3;j++)if(j!==i){let at=thin(a,j);if(!at)continue;for(let q=0;q<3;q++){let arr=P6.filter((b,l)=>normal(b)===j&&xyz(b.path[0])[j]===q&&(!thin(b,i)||l>k));if(!arr.length)continue;let d=(q-at.lo+3)%3,t=mul(mul(F6,at.hs),mul(r,root(h2)))+mul(mul(F6,at.norm),mul(h2,h3))+(d===2?0n:mul(sq(r),mul(V6,at.caps[1-d]))),bound=d===2?BigInt(arr.length)*sq(mul(mul(r,V6),at.caps[0]+at.caps[1])+t):sq(mul(B6,at.caps[d])+mul(root(BigInt(arr.length)*Q),t));PPnew+=2n*min(arr.reduce((s,b)=>s+cov(a,b),0n),bound);assigned+=arr.length}}
}console.log("grouped PP outside",num(mul(pow(P(".2402"),12),PPnew)),assigned,"expected",162*(162-18)/2);

```
## A/pair exact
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
let H=AA.reduce((s,a)=>s+FF.reduce((s,b)=>{let x=a.mask&~b.mask,y=b.mask&~a.mask;return s+sq(min(mul(mul(3n*Q,pow(P(".133746"),mis(x))),root(P(".889"))),mul(mul(2n*Q,pow(P(".433128"),mis(y))),root(Araw))))},0n),0n);
let da=mul(P("3.000003"),mul(root(3n*Q),d)),df=mul(P("2.481"),3n*d),bo=root(P(".937"));
let deltaG=mul(Aop,df)+mul(bo,da)+mul(da,df),th=mul(6n*h3,mul(P("3.000003"),mul(P("2.481"),root(27n*Q))));
za+=sq(root(H)+deltaG+th)}
function normal4(a){let S=new Set(a.es.map(e=>E[e][2]));return [0,1,2].find(i=>!S.has(i))}
let parallel=0n,perp=0n;
for(let b of all[4]){let i=normal4(b),p=xyz(b.path[0])[i];for(let a of Adj)if(E[a.es[0]][2]!==i&&xyz(a.path[0])[i]!==p)parallel+=sq(mul(r0+sq(r0),mul(VAv,V4))+mul(mul(FA,F4),h3+sq(h3)));
let axis=i,taxis=[0,1,2].find(j=>j!==i),cs=new Set(b.path.map(v=>xyz(v)[taxis])),lo=[...cs].find(p=>!cs.has((p+2)%3)),t=mul(mul(FA,P("1.172")),mul(h2,Q+h3));for(let q=0;q<3;q++){let a=(q-lo+3)%3;perp+=a===2?3n*sq(mul(mul(r0,VAv),P(".154"))+t):sq(mul(AB,P(".077"))+mul(root(3n*Q),t))}}
console.log("adj D4 refined C",num(mul(mul(wA,pow(P(".2402"),4)),za+parallel+perp)),[za,parallel,perp].map(num));

let AN=0n;for(let a of N)for(let axis=0;axis<3;axis++){
let vals=[];for(let i=0;i<3;i++)if(i!==axis){let x=a.thin[i],g=0n,tbase=mul(mul(FA,x.hs),mul(r0,root(h2)))+mul(mul(FA,x.norm),mul(h2,h3));for(let p=0;p<3;p++){let arr=Adj.filter(b=>E[b.es[0]][2]===axis&&xyz(b.path[0])[i]===p),z=(p-x.lo+3)%3,t=tbase+(z===2?0n:mul(sq(r0),mul(VAv,x.caps[1-z]))),cap=z===2?BigInt(arr.length)*sq(mul(mul(r0,VAv),x.caps[0]+x.caps[1])+t):sq(mul(AB,x.caps[z])+mul(root(BigInt(arr.length)*Q),t));let local=arr.reduce((s,b)=>{let xx=b.mask&~a.mask,yy=a.mask&~b.mask,w=min(root(mul(Vadj,a.V)),mul(mul(3n*Q,pow(r2,mis(xx))),root(a.V)),mul(mul(2n*Q,pow(r1,mis(yy))),root(Vadj)));return s+sq(w)},0n);g+=min(cap,local)}vals.push(g)}AN+=min(...vals)}
console.log("adj N refined C",num(mul(mul(wA,pow(P(".2402"),6)),AN)));

let pairN=[];for(let i=0;i<Adj.length;i++)for(let j=i+1;j<Adj.length;j++){let a=Adj[i],b=Adj[j],axis=E[a.es[0]][2];if(axis!==E[b.es[0]][2])continue;pairN.push({a,b,axis,mask:a.mask|b.mask})}
let CN=0n,NpairSpatial=0n,NpairSplit=0n;
const Bpair=root(mul(Q+h3,P("3.72"))),Vpair=root(mul(Q+h3,P("1.24"))),Fpair=P("4.039"),rq=P(".027419"),WP=P("1.05"),muPair=P(".03237");
function localNP(a,b){let x=a.mask&~b.mask,y=b.mask&~a.mask;return sq(min(root(mul(a.V,P("1.24"))),mul(mul(2n*Q,pow(r1,mis(x))),root(P("1.24"))),mul(mul(4n*Q,pow(r1,mis(y))),root(a.V))))}
for(let a of N)for(let axis=0;axis<3;axis++){for(let i=0;i<3;i++)if(i!==axis){let x=a.thin[i],tbase=mul(mul(Fpair,x.hs),mul(r0,root(h2)))+mul(mul(Fpair,x.norm),mul(h2,h3));for(let p=0;p<3;p++){let group=pairN.filter(b=>b.axis===axis&&xyz(b.a.path[0])[i]===p&&xyz(b.b.path[0])[i]===p),z=(p-x.lo+3)%3,t=tbase+(z===2?0n:mul(sq(r0),mul(Vpair,x.caps[1-z])));let bound=z===2?BigInt(group.length)*sq(mul(mul(r0,Vpair),x.caps[0]+x.caps[1])+t):sq(mul(Bpair,x.caps[z])+mul(root(BigInt(group.length)*Q),t));NpairSpatial+=min(bound,group.reduce((s,b)=>s+localNP(a,b),0n))}}
for(let b of pairN.filter(b=>b.axis===axis&&[0,1,2].filter(i=>i!==axis).every(i=>xyz(b.a.path[0])[i]!==xyz(b.b.path[0])[i]))){let vals=[];for(let i=0;i<3;i++)if(i!==axis){let x=a.thin[i],z=(xyz(b.a.path[0])[i]-x.lo+3)%3,w=(xyz(b.b.path[0])[i]-x.lo+3)%3;
let qnorm=x.hs===P(".400")?P(".138"):P(".251"); // B'_q max even or odd, if diagonal .111 leading bound .065 + center correction
let t=mul(x.norm,mul(h2,4n*Q+muPair)),v;if(z!==2&&w!==2){v=mul(qnorm,sq(WP))+t}
else{let k=z===2?w:z;v=mul(rq,mul(2n*WP,x.caps[k])+mul(qnorm,sq(WP)))+t}
vals.push(sq(v))}NpairSplit+=min(localNP(a,b),...vals)}}
console.log("N neutral pair spatial/split/full",num(mul(pow(P(".2402"),12),NpairSpatial)),num(mul(pow(P(".2402"),12),NpairSplit)),num(mul(pow(P(".2402"),12),NpairSpatial+NpairSplit)));

let AP=0n;for(let a of Adj)for(let b of pairN){let x=a.mask&~b.mask,y=b.mask&~a.mask;let t=min(root(mul(P("1.079493"),P("1.24"))),mul(mul(3n*Q,pow(r2,mis(x))),root(P("1.24"))),mul(mul(4n*Q,pow(r1,mis(y))),root(P("1.079493"))));if(a.mask===b.a.mask||a.mask===b.b.mask){let s=muPair+mul(rq+sq(rq),P("1.15"))+8n*h3+mul(P(".069525"),muPair);t=min(s,t)}AP+=sq(t)}
console.log("adj neutral pair C",num(mul(mul(wA,pow(P(".2402"),6)),AP)));

```

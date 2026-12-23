// Exact purity of opposite all-fundamental cube spoke, inside mixed spoke bound, and combined label gas.
const a=(function(){const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
let cache=new Map(),patcache=new Map();const edge=(n)=>{let E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);return E}
function moment(n,a){let key=n+":"+a.join(",");if(cache.has(key))return cache.get(key);let d=Array(n).fill(0),E=edge(n);E.forEach(([u,v],i)=>{d[u]+=a[i];d[v]+=a[i]});if(d.some(x=>x%2))return F(0);if(n<=1||d.every(x=>x===0))return F(1);let u=d.indexOf(Math.min(...d)),others=Array.from({length:n},(_,i)=>i).filter(i=>i!==u);let nbr=others.map(v=>a[E.findIndex(([x,y])=>Math.min(u,v)===x&&Math.max(u,v)===y)]),B=edge(n-1),base=B.map(([x,y])=>a[E.findIndex(([v,w])=>v===others[x]&&w===others[y])]);let k=nbr.join(",");let pats=patcache.get(k);if(!pats){pats=new Map();let z=Array(B.length).fill(0);const rec=(r,m)=>{let x=r.findIndex(v=>v>0);if(x<0){let key=z.join(",");pats.set(key,(pats.get(key)||0)+m);return}r[x]--;for(let y=x;y<r.length;y++)if(r[y]>0){let count=r[y];r[y]--;let j=x===y?-1:B.findIndex(([a,b])=>a===x&&b===y);if(j>=0)z[j]++;rec(r,m*count);if(j>=0)z[j]--;r[y]++}r[x]++};rec(nbr.slice(),1);patcache.set(k,pats)}
 let out=F(0);for(const [x,m] of pats){let z=x===""?[]:x.split(",").map(Number);out=add(out,mul(F(m),moment(n-1,base.map((y,i)=>y+z[i]))))}let den=1n;for(let j=0;j<d[u]/2;j++)den*=BigInt(4+2*j);out=div(out,F(den));cache.set(key,out);return out}
function classes(d){let E=edge(d.length),Q=[];function rec(k,r,x){if(k===E.length){if(r.every(a=>a%2===0))Q.push(x.slice());return}let [u,v]=E[k];for(let n=0;n<=Math.min(r[u],r[v]);n++){let s=r.slice();s[u]-=n;s[v]-=n;rec(k+1,s,[...x,n])}}rec(0,d,[]);return Q}
function calc(types){let out=[];for(const {d,I} of types){let E=edge(d.length),idx=I.map(([u,v])=>E.findIndex(([x,y])=>x===u&&y===v)),best=F(0),min=F(100),rec=null,C=classes(d);for(const a of C){let old=moment(d.length,a),num=F(0);for(let mask=0;mask<8;mask++){let b=a.slice(),n=0;for(let i=0;i<3;i++)if(mask>>i&1){b[idx[i]]+=2;n++}num=add(num,mul(F((-1)**(3-n)*4**n),moment(d.length,b)))}let r=div(num,old);if(gt(r,best)){best=r;rec=a.slice()}if(gt(min,r))min=r}
let val={d,I,count:C.length,best:best.map(String),min:min.map(String),ratio:Number(best[0])/Number(best[1]),rec};out.push(val)}return out}

const match=a=>a.length===0?[[]]:a.slice(1).flatMap(b=>match(a.filter(x=>x!==a[0]&&x!==b)).map(m=>[[a[0],b],...m]));
function J(n,fund,adj){let E=edge(n),a=Array(E.length).fill(0);for(const [u,v] of fund){let i=E.findIndex(([x,y])=>x===Math.min(u,v)&&y===Math.max(u,v));a[i]++}
 let out=F(0);for(let bits=0;bits<1<<adj.length;bits++){let b=a.slice(),p=0;for(let j=0;j<adj.length;j++)if(bits>>j&1){let [u,v]=adj[j],i=E.findIndex(([x,y])=>x===Math.min(u,v)&&y===Math.max(u,v));b[i]+=2;p++}out=add(out,mul(F((-1)**(adj.length-p)*4**p),moment(n,b)))}return mul(F(2n**BigInt(fund.length)),out)}
const same=([u,v])=>(u>>1)===(v>>1);
const H=edge(8).filter(x=>!same(x)),adj=[[1,2],[1,4],[2,4]],fund=H.filter(([u,v])=>!adj.some(([x,y])=>u===x&&v===y)),total=J(8,fund,adj);
const P=match([2,3,4,5,6,7]),diag=[];
for(const p of P){let f=fund.filter(([u,v])=>u!==0&&v!==0).concat(p).map(([u,v])=>[u-1,v-1]);let a=adj.map(([u,v])=>[u-1,v-1]);diag.push(div(J(7,f,a),F(8)))}
function loops(a,b){let p=Array.from({length:8},(_,i)=>i),f=x=>p[x]===x?x:f(p[x]);for(const [u,v] of a.concat(b))p[f(u)]=f(v);return new Set([2,3,4,5,6,7].map(f)).size}
const G=P.map(a=>P.map(b=>F(4**loops(a,b),64))),R=G.map((r,i)=>r.concat([diag[i]]));
const neg=a=>F(-a[0],a[1]),sub=(a,b)=>add(a,neg(b));let n=15;
for(let j=0;j<n;j++){let i=R.findIndex((r,k)=>k>=j&&r[j][0]!==0n);if(i<0)throw Error('singular');[R[j],R[i]]=[R[i],R[j]];let piv=R[j][j];for(let k=j;k<=n;k++)R[j][k]=div(R[j][k],piv);for(let i=0;i<n;i++)if(i!==j){let q=R[i][j];for(let k=j;k<=n;k++)R[i][k]=sub(R[i][k],mul(q,R[j][k]))}}
let coeff=R.map(r=>r[n]),tr=coeff.reduce(add,F(0)),purity=div(coeff.reduce((a,x,i)=>add(a,mul(x,diag[i])),F(0)),mul(tr,tr));let sumD=diag.reduce(add,F(0));
return {Jtotal:total.map(String),tr:tr.map(String),sumD:sumD.map(String),purity:purity.map(String),P:Number(purity[0])/Number(purity[1]),Pmatch:P,diag:diag.map(x=>x.map(String)),coeff:coeff.map(x=>x.map(String)),cache:cache.size};
})();
if(a.Jtotal.join("/")!=="1411777/2488320"||a.tr.join("/")!==a.Jtotal.join("/")||a.purity.join("/")!=="1202424836791/5979342893187")throw Error('opposite purity');
if(1000n*BigInt(a.purity[0])>=202n*BigInt(a.purity[1]))throw Error('opposite purity bound');
const b=(function(){const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
let cache=new Map(),patcache=new Map();const edge=(n)=>{let E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);return E}
function moment(n,a){let key=n+":"+a.join(",");if(cache.has(key))return cache.get(key);let d=Array(n).fill(0),E=edge(n);E.forEach(([u,v],i)=>{d[u]+=a[i];d[v]+=a[i]});if(d.some(x=>x%2))return F(0);if(n<=1||d.every(x=>x===0))return F(1);let u=d.indexOf(Math.min(...d)),others=Array.from({length:n},(_,i)=>i).filter(i=>i!==u);let nbr=others.map(v=>a[E.findIndex(([x,y])=>Math.min(u,v)===x&&Math.max(u,v)===y)]),B=edge(n-1),base=B.map(([x,y])=>a[E.findIndex(([v,w])=>v===others[x]&&w===others[y])]);let k=nbr.join(",");let pats=patcache.get(k);if(!pats){pats=new Map();let z=Array(B.length).fill(0);const rec=(r,m)=>{let x=r.findIndex(v=>v>0);if(x<0){let key=z.join(",");pats.set(key,(pats.get(key)||0)+m);return}r[x]--;for(let y=x;y<r.length;y++)if(r[y]>0){let count=r[y];r[y]--;let j=x===y?-1:B.findIndex(([a,b])=>a===x&&b===y);if(j>=0)z[j]++;rec(r,m*count);if(j>=0)z[j]--;r[y]++}r[x]++};rec(nbr.slice(),1);patcache.set(k,pats)}
 let out=F(0);for(const [x,m] of pats){let z=x===""?[]:x.split(",").map(Number);out=add(out,mul(F(m),moment(n-1,base.map((y,i)=>y+z[i]))))}let den=1n;for(let j=0;j<d[u]/2;j++)den*=BigInt(4+2*j);out=div(out,F(den));cache.set(key,out);return out}
function classes(d){let E=edge(d.length),Q=[];function rec(k,r,x){if(k===E.length){if(r.every(a=>a%2===0))Q.push(x.slice());return}let [u,v]=E[k];for(let n=0;n<=Math.min(r[u],r[v]);n++){let s=r.slice();s[u]-=n;s[v]-=n;rec(k+1,s,[...x,n])}}rec(0,d,[]);return Q}
function calc(types){let out=[];for(const {d,I} of types){let E=edge(d.length),idx=I.map(([u,v])=>E.findIndex(([x,y])=>x===u&&y===v)),best=F(0),min=F(100),rec=null,C=classes(d);for(const a of C){let old=moment(d.length,a),num=F(0);for(let mask=0;mask<8;mask++){let b=a.slice(),n=0;for(let i=0;i<3;i++)if(mask>>i&1){b[idx[i]]+=2;n++}num=add(num,mul(F((-1)**(3-n)*4**n),moment(d.length,b)))}let r=div(num,old);if(gt(r,best)){best=r;rec=a.slice()}if(gt(min,r))min=r}
let val={d,I,count:C.length,best:best.map(String),min:min.map(String),ratio:Number(best[0])/Number(best[1]),rec};out.push(val)}return out}

const match=a=>a.length===0?[[]]:a.slice(1).flatMap(b=>match(a.filter(x=>x!==a[0]&&x!==b)).map(m=>[[a[0],b],...m]));
function J(n,fund,adj){let E=edge(n),a=Array(E.length).fill(0);for(const [u,v] of fund){let i=E.findIndex(([x,y])=>x===Math.min(u,v)&&y===Math.max(u,v));a[i]++}
 let out=F(0);for(let bits=0;bits<1<<adj.length;bits++){let b=a.slice(),p=0;for(let j=0;j<adj.length;j++)if(bits>>j&1){let [u,v]=adj[j],i=E.findIndex(([x,y])=>x===Math.min(u,v)&&y===Math.max(u,v));b[i]+=2;p++}out=add(out,mul(F((-1)**(adj.length-p)*4**p),moment(n,b)))}return mul(F(2n**BigInt(fund.length)),out)}
const same=([u,v])=>(u>>1)===(v>>1);
const H=edge(8).filter(x=>!same(x)),adj=[[2,4],[2,6],[4,6]],fund=H.filter(([u,v])=>!adj.some(([x,y])=>u===x&&v===y)),total=J(8,fund,adj);

 const mod=fund.filter(([u,v])=>!((u===0&&v===2)||(u===1&&v===2))).concat([[0,1]]);const Jm=J(8,mod,adj);const t=div(Jm,mul(F(2),total));const one=add(F(1),F(-t[0],t[1]));const p=add(mul(t,t),mul(one,one));return {Jm:Jm.map(String),t:t.map(String),p:p.map(String)};
})();
if(b.Jm.join("/")!=="15991/41472"||b.t.join("/")!=="479730/1411777"||b.p.join("/")!=="1098852483109/1993114297729")throw Error('inside trace');
if(1000n*BigInt(b.p[0])>=552n*BigInt(b.p[1]))throw Error('inside purity');
// exact rational arithmetic for Bessel and resulting entropy comparison
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function bessel(n){let t=F(5n**BigInt(n),4n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(25,16*k*(n+k)));S=add(S,t)}t=mul(t,F(25,16*7*(n+7)));return {lo:S,hi:add(S,div(t,sub(F(1),F(25,16*8*(n+8)))))}} 
if(!gt(F(372,1000),div(bessel(3).hi,bessel(2).lo)))throw Error('I3/I2');
const Jratio=div(F(1411777,2488320),F(85784150016n,24n**8n));if(!gt(F(729,1000),Jratio))throw Error('mixed vertex ratio');
const yC=mul(pow(F(558,1000),6),pow(F(729,1000),4)),q24=mul(pow(F(127,500),24),pow(F(33509433600000000n,2562890625n),2));
const P=F(202,1000),pIn=F(552,1000),pGood=F(202,1000),yO=F(3751,100000);
const K=add(pow(add(P,mul(F(24),yO)),2),mul(yC,add(mul(F(12),pow(pIn,2)),mul(F(20),pow(pGood,2)))));
if(!gt(pow(F(999,1000),8),mul(pow(q24,2),K)))throw Error('combined gas bound');
console.log('PASS',a.purity.join('/'),b.t.join('/'),b.p.join('/'),'combined base<.999 per V');

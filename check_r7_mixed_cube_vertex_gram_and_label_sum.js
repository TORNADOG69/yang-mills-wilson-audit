// Exact mixed cube vertex diagonal tomography and fixed-support label-sum bound.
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
const H=edge(8).filter(x=>!same(x)),adj=[[2,4],[2,6],[4,6]],fund=H.filter(([u,v])=>!adj.some(([x,y])=>u===x&&v===y)),total=J(8,fund,adj);
const P=match([2,3,4,5,6,7]),diag=[];
for(const p of P){let f=fund.filter(([u,v])=>u!==0&&v!==0).concat(p).map(([u,v])=>[u-1,v-1]);let a=adj.map(([u,v])=>[u-1,v-1]);diag.push(div(J(7,f,a),F(8)))}
function loops(a,b){let p=Array.from({length:8},(_,i)=>i),f=x=>p[x]===x?x:f(p[x]);for(const [u,v] of a.concat(b))p[f(u)]=f(v);return new Set([2,3,4,5,6,7].map(f)).size}
const G=P.map(a=>P.map(b=>F(4**loops(a,b),64))),R=G.map((r,i)=>r.concat([diag[i]]));
const neg=a=>F(-a[0],a[1]),sub=(a,b)=>add(a,neg(b));let n=15;
for(let j=0;j<n;j++){let i=R.findIndex((r,k)=>k>=j&&r[j][0]!==0n);if(i<0)throw Error('singular');[R[j],R[i]]=[R[i],R[j]];let piv=R[j][j];for(let k=j;k<=n;k++)R[j][k]=div(R[j][k],piv);for(let i=0;i<n;i++)if(i!==j){let q=R[i][j];for(let k=j;k<=n;k++)R[i][k]=sub(R[i][k],mul(q,R[j][k]))}}
let coeff=R.map(r=>r[n]),tr=coeff.reduce(add,F(0)),purity=div(coeff.reduce((a,x,i)=>add(a,mul(x,diag[i])),F(0)),mul(tr,tr));let sumD=diag.reduce(add,F(0));
return {Jtotal:total.map(String),tr:tr.map(String),sumD:sumD.map(String),purity:purity.map(String),P:Number(purity[0])/Number(purity[1]),Pmatch:P,diag:diag.map(x=>x.map(String)),coeff:coeff.map(x=>x.map(String)),cache:cache.size};
})();
if(a.Jtotal.join("/")!=="1411777/2488320"||a.tr.join("/")!==a.Jtotal.join("/")||a.sumD.join("/")!=="1411777/829440"||a.purity.join("/")!=="1203455769607/5979342893187")throw Error(JSON.stringify(a));
if(10000n*BigInt(a.purity[0])>=2013n*BigInt(a.purity[1]))throw Error('purity');
const Jmix=BigInt(a.Jtotal[0]),Jmixden=BigInt(a.Jtotal[1]),Z=573078528n,Hden=6n**3n*24n**5n,rn=Jmix*Hden,rd=Jmixden*Z,N=Z*8n,D=3n**8n;
if(567n**3n*N*N*rn*rn*25n**21n>=448n**3n*D*D*rd*rd*98n**21n)throw Error('adjoint cube factor');
const zn=448n**6n*1000n**2n,zd=996n**6n*202n**2n;
if(996n**48n*202n**2n*(zd+32n*zn)*1000n**8n>=843n**8n*1000n**50n*zd)throw Error('label entropy');
console.log('PASS',a.Jtotal.join('/'),a.purity.join('/'),'cube q<.448','all-placement label sum<.843^V');

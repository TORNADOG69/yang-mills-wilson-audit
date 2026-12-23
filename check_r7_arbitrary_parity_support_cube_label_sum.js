// node check_r7_arbitrary_parity_support_cube_label_sum.js ORBIT.csv
const fs=require('node:fs'),csv=fs.readFileSync(process.argv[2],'utf8');
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};
const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!a)return[0n,1n];let d=gcd(a,b);return[a/d,b/d]};
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,k)=>[a[0]**BigInt(k),a[1]**BigInt(k)];
let cache=new Map(),patcache=new Map();function edge(n){let E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);return E}
function moment(n,a){let key=n+":"+a.join(",");if(cache.has(key))return cache.get(key);let d=Array(n).fill(0),E=edge(n);E.forEach(([u,v],i)=>{d[u]+=a[i];d[v]+=a[i]});if(d.some(x=>x%2))return F(0);if(n<=1||d.every(x=>x===0))return F(1);
 let u=d.indexOf(Math.min(...d)),others=Array.from({length:n},(_,i)=>i).filter(i=>i!==u),nbr=others.map(v=>a[E.findIndex(([x,y])=>Math.min(u,v)===x&&Math.max(u,v)===y)]),B=edge(n-1),base=B.map(([x,y])=>a[E.findIndex(([v,w])=>v===others[x]&&w===others[y])]);
 let k=nbr.join(","),pats=patcache.get(k);if(!pats){pats=new Map();let z=Array(B.length).fill(0);const rec=(r,m)=>{let x=r.findIndex(v=>v>0);if(x<0){let key=z.join(",");pats.set(key,(pats.get(key)||0)+m);return}r[x]--;for(let y=x;y<r.length;y++)if(r[y]>0){let count=r[y];r[y]--;let j=x===y?-1:B.findIndex(([a,b])=>a===x&&b===y);if(j>=0)z[j]++;rec(r,m*count);if(j>=0)z[j]--;r[y]++}r[x]++};rec(nbr.slice(),1);patcache.set(k,pats)}
 let out=F(0);for(const[x,m]of pats){let z=x===""?[]:x.split(",").map(Number);if(!Number.isSafeInteger(m))throw Error("pair multiplicity out of range");out=add(out,mul(F(m),moment(n-1,base.map((y,i)=>y+z[i]))))}let den=1n;for(let j=0;j<d[u]/2;j++)den*=BigInt(4+2*j);out=div(out,F(den));cache.set(key,out);return out}
const all=edge(8),E=all.filter(([u,v])=>(u>>1)!=(v>>1)),idx=new Map(all.map(([u,v],i)=>[u*8+v,i])),ix=new Map(E.map(([u,v],i)=>[u*8+v,i])),tri=[];
for(let u=0;u<8;u++)for(let v=u+1;v<8;v++)for(let w=v+1;w<8;w++){let I=[[u,v],[u,w],[v,w]].map(([a,b])=>ix.get(a*8+b));if(I.every(i=>i!==undefined))tri.push(I)}
let rows=0,cnt=0,max=0,at=null;
for(let row of csv.trim().split("\n").slice(1)){const [mask,c,Z,n4,n6]=row.split(',').map(Number);rows++;if(!Number.isSafeInteger(Z))throw Error("Z out of range");let H=Array(28).fill(0);for(let i=0;i<E.length;i++)if(mask>>i&1)H[idx.get(E[i][0]*8+E[i][1])]=1;
 let J0=F(BigInt(Z)*2n**BigInt(n4),2n**BigInt(c)*3n**BigInt(n4+n6)),S=c===24?F(202n**2n,1000n**2n):F(1);
 for(let I of tri){if(!I.every(i=>mask>>i&1))continue;cnt++;let t=I.map(i=>idx.get(E[i][0]*8+E[i][1])),a=H.slice();for(let j of t)a[j]=0;let J=F(0);
  for(let m=0;m<8;m++){let b=a.slice(),k=0;for(let i=0;i<3;i++)if(m>>i&1){b[t[i]]+=2;k++};J=add(J,mul(F((-1)**(3-k)*4**k),moment(8,b)))}J=mul(J,F(2n**BigInt(c-3)));if(J[0]<0n)throw Error("negative mixed norm");
  S=add(S,mul(pow(F(558,1000),6),pow(div(J,J0),4)))}
 let Q=F(BigInt(Z)*2n**BigInt(n4),3n**BigInt(n4+n6)),B=mul(mul(pow(F(127,500),2*c),pow(Q,4)),S);
 if(B[0]*1000n**BigInt(2*c)>B[1]*972n**BigInt(2*c))throw Error("q fail "+mask);
 if(c){let diagnostic=(Number(B[0])/Number(B[1]))**(1/(2*c));if(diagnostic>max){max=diagnostic;at=mask}}
}
if(rows!==560||cnt!==2336||tri.length!==32)throw Error("coverage failure");
console.log("PASS",rows,cnt,"q=.972",max,at);

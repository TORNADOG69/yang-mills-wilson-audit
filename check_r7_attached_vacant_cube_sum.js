// node check_r7_attached_vacant_cube_sum.js ORBIT.csv [ABSENT_TRIANGLES.csv]
// Exact rational checker for fixed odd O plus attached vacant adjoint cube placement sum.
"use strict";
const fs=require("fs"),assert=require("assert"),csv=fs.readFileSync(process.argv[2],"utf8");
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};
const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!a)return[0n,1n];let d=gcd(a,b);return[a/d,b/d]};
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,k)=>[a[0]**BigInt(k),a[1]**BigInt(k)],sq=a=>pow(a,2),fact=n=>{let x=1n;for(let i=1n;i<=BigInt(n);i++)x*=i;return x},lambda=(a,b)=>F(2n**BigInt(b-a)*fact(a+1),fact(b+1));
const es=Array.from({length:9},(_,n)=>{let E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);return E});
let cache=new Map(),patcache=new Map();
function moment(n,a){
 let key=n+":"+a.join(",");if(cache.has(key))return cache.get(key);
 let d=Array(n).fill(0),E=es[n];E.forEach(([u,v],i)=>{d[u]+=a[i];d[v]+=a[i]});
 if(d.some(x=>x%2))return F(0);if(n<=1||d.every(x=>x===0))return F(1);
 let u=d.indexOf(Math.min(...d)),others=Array.from({length:n},(_,i)=>i).filter(i=>i!==u),nbr=others.map(v=>a[E.findIndex(([x,y])=>Math.min(u,v)===x&&Math.max(u,v)===y)]),B=es[n-1],base=B.map(([x,y])=>a[E.findIndex(([v,w])=>v===others[x]&&w===others[y])]);
 let k=nbr.join(","),pats=patcache.get(k);
 if(!pats){pats=new Map();let z=Array(B.length).fill(0);
  const rec=(r,m)=>{let x=r.findIndex(v=>v>0);if(x<0){let key=z.join(",");pats.set(key,(pats.get(key)||0)+m);return}
   r[x]--;for(let y=x;y<r.length;y++)if(r[y]>0){let count=r[y];r[y]--;let j=x===y?-1:B.findIndex(([a,b])=>a===x&&b===y);if(j>=0)z[j]++;rec(r,m*count);if(j>=0)z[j]--;r[y]++}r[x]++};
  rec(nbr.slice(),1);patcache.set(k,pats)}
 let out=F(0);for(let[x,m]of pats){let z=x===""?[]:x.split(",").map(Number);assert(Number.isSafeInteger(m));out=add(out,mul(F(m),moment(n-1,base.map((y,i)=>y+z[i]))))}
 let den=1n;for(let j=0;j<d[u]/2;j++)den*=BigInt(4+2*j);out=div(out,F(den));cache.set(key,out);return out
}
const all=es[8],E=all.filter(([u,v])=>(u>>1)!=(v>>1)),idx=new Map(all.map(([u,v],i)=>[u*8+v,i])),ix=Array.from({length:8},()=>Array(8).fill(-1)),tri=[];
E.forEach(([u,v],i)=>ix[u][v]=ix[v][u]=i);
for(let u=0;u<8;u++)for(let v=u+1;v<8;v++)for(let w=v+1;w<8;w++){let I=[ix[u][v],ix[u][w],ix[v][w]];if(I.every(i=>i>=0))tri.push({I,nodes:[u,v,w]})}
assert.equal(tri.length,32);
// Exact previous conditional cable pair maxima, oldZ/newZ, for labels4/6.
const pt=[
 [4,4,0,3,3,72,4320],[4,4,0,3,5,576,48384],[4,4,0,5,5,2880,483840],
 [4,4,2,3,3,288,38016],[4,4,2,3,5,1728,338688],[4,4,2,5,5,10368,4008960],
 [4,4,4,3,3,1728,476928],[4,4,4,3,5,10368,4686336],[4,4,4,5,5,58752,49932288],
 [4,6,2,3,5,1728,4838400],[4,6,2,5,5,13824,54190080],
 [4,6,4,3,5,10368,75479040],[4,6,4,5,5,58752,666040320],
 [6,6,0,5,5,2880,96768000],[6,6,2,5,5,10368,1122508800],[6,6,4,5,5,58752,18596044800]];
const pair=new Map();
for(let[n,m,a,b,c,o,z]of pt){let r=F(z,o);r=mul(r,lambda((a+2)/2,(a+n+m-2)/2));r=mul(r,lambda((b+1)/2,(b+n-1)/2));r=mul(r,lambda((c+1)/2,(c+m-1)/2));pair.set([n,m,a,b,c].join(","),r);pair.set([m,n,a,c,b].join(","),r)}
const rho={4:F(109,8000),6:F(777,12800000)},FS=F(21355460733522251567n,20480000000000000000n),b0=mul(pow(F(567,1000),3),F(1,9));
let rows=0,cnt=0,nonempty=0,nonemptyTri=0,max=0,at=null,records=["mask,u,v,w,Jratio_num,Jratio_den"];
for(let line of csv.trim().split(/\r?\n/).slice(1)){
 let [mask,c,Z,n4,n6]=line.split(",").map(Number);rows++;assert(Number.isSafeInteger(Z));
 let H=Array(28).fill(0),d=Array(8).fill(0),present=(i,j)=>ix[i][j]>=0&&Boolean(mask&(1<<ix[i][j]));
 for(let i=0;i<24;i++)if(mask>>i&1){H[idx.get(E[i][0]*8+E[i][1])]=1;d[E[i][0]]++;d[E[i][1]]++}
 let J0=F(BigInt(Z)*2n**BigInt(n4),2n**BigInt(c)*3n**BigInt(n4+n6));
 let Q=F(BigInt(Z)*2n**BigInt(n4),3n**BigInt(n4+n6)),base=mul(pow(F(254,999),c),sq(Q)),S=F(1);
 if(c===24)S=FS;else{
  for(let[u,v]of E)if(present(u,v)){let a=d[u]-1,b=d[v]-1;if([3,5].includes(a)&&[3,5].includes(b))S=add(S,mul(F(218,1000),sq(a===5&&b===5?F(4,5):F(1,2))));if(a===5&&b===5)S=add(S,mul(sq(F(224,45)),rho[6]))}
  for(let u=0;u<8;u++)for(let v=0;v<8;v++)for(let w=v+1;w<8;w++){if(u===v||u===w||!present(u,v)||!present(u,w))continue;for(let n of[4,6])for(let m of[4,6]){let r=pair.get([n,m,d[u]-2,d[v]-1,d[w]-1].join(","));if(r)S=add(S,mul(sq(r),mul(rho[n],rho[m])))}}
 }
 let val=sq(mul(base,S));
 for(let {I,nodes}of tri){if(I.some(i=>mask>>i&1))continue;cnt++;let t=I.map(i=>idx.get(E[i][0]*8+E[i][1])),J=F(0);
  for(let m=0;m<8;m++){let a=H.slice(),k=0;for(let i=0;i<3;i++)if(m>>i&1){a[t[i]]+=2;k++}J=add(J,mul(F((-1)**(3-k)*4**k),moment(8,a)))}
  J=mul(J,F(2n**BigInt(c)));assert(J[0]>=0n);let r=div(J,J0);records.push([mask,...nodes,...r].join(","));
  if(c){nonemptyTri++;let B=mul(mul(base,pow(F(567,1000),3)),sq(r));val=add(val,add(sq(B),mul(F(7),sq(b0))))}
  else assert.equal(r[0]*3n,r[1],"empty triangle");
 }
 if(c){nonempty++;assert(val[0]<=val[1],"site mask "+mask);let q=Number(val[0])/Number(val[1]);if(q>max){max=q;at=mask}}
}
assert.equal(rows,560);assert.equal(cnt,2336);assert.equal(nonempty,559);assert.equal(nonemptyTri,2304);
if(process.argv[3])fs.writeFileSync(process.argv[3],records.join("\n")+"\n");
console.log("PASS attached cube sum",rows,cnt,nonempty,nonemptyTri,"max site",max,at,"moment states",cache.size);

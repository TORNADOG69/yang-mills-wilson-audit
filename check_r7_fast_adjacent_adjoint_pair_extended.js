// Fast exact adjacent-pair leaf-conditioned checker
const cache=new Map();const match=a=>{if(!a.length)return [[]];return a.slice(1).flatMap(b=>match(a.filter(x=>x!==a[0]&&x!==b)).map(m=>[[a[0],b],...m]))};const M=(a)=>{if(!cache.has(a))cache.set(a,match(Array.from({length:a},(_,i)=>i)));return cache.get(a)};
const classes=d=>{let [d0,d1,d2]=d,arr=[];for(let a=0;a<=Math.min(d0,d1);a++)for(let b=0;b<=Math.min(d0-a,d2);b++)for(let c=0;c<=Math.min(d1-a,d2-b);c++)if(!((d0-a-b)%2||(d1-a-c)%2||(d2-b-c)%2))arr.push([a,b,c]);return arr};
function mkR(d,[a,b,c]){let groups=[],t=0;for(let n of d)groups.push(Array.from({length:n},()=>t++));let st=[0,0,0],R=[];const join=(i,j,n)=>{for(let k=0;k<n;k++)R.push([groups[i][st[i]++],groups[j][st[j]++]])};join(0,1,a);join(0,2,b);join(1,2,c);for(let i=0;i<3;i++)join(i,i,(d[i]-st[i])/2);return {groups,t,R}}
function freeTable(d0){let tab=new Map();for(const q of classes([d0,2,2])){let {groups,t,R}=mkR([d0,2,2],q);
 const z=(e,f)=>{let U=groups[0].slice(),close=[];if(e)U.push(...groups[1]);else close.push(groups[1]);if(f)U.push(...groups[2]);else close.push(groups[2]);let Z=0;for(const P of M(U.length)){let p=Array.from({length:t},(_,i)=>i),F=x=>{while(p[x]!==x)x=p[x];return x};let n=t;for(const [u,v] of R.concat(close,P.map(([i,j])=>[U[i],U[j]]))){let a=F(u),b=F(v);if(a!==b){p[a]=b;n--}}Z+=4**n}return Z};
 let z0=z(0,0),z1=z(1,0),z2=z(0,1),z3=z(1,1),num=16*z3-4*(d0+6)*(z1+z2)+(d0+4)*(d0+6)*z0;tab.set(q.join(","),{z0,num})}return tab}
const tab=new Map([2,4,6].map(d=>[d,freeTable(d)]));
for(const [d0,d1,d2,expected,U,V] of [[2,4,4,9,5,4],[2,4,6,10,5,4],[2,6,6,13,7,5],[4,2,2,6,1,1],[4,2,4,9,3,2],[4,2,6,10,3,2],[6,4,4,18,9,4],[6,4,6,24,7,3],[6,6,6,34,45,17],[4,6,8,27,21,10],[6,6,8,40,94,35],[2,2,4,6,1,1],[4,4,8,19,15,8],[6,2,4,10,3,2],[2,6,8,14,7,5],[4,4,4,15,7,4],[4,4,6,18,15,8],[4,6,6,24,31,15]]){let d=[d0,d1,d2],C=classes(d),attain=0;
for(const q of C){let {groups,t,R}=mkR(d,q),A=M(d1).map(m=>m.map(([u,v])=>[groups[1][u],groups[1][v]])),B=M(d2).map(m=>m.map(([u,v])=>[groups[2][u],groups[2][v]])),num=0,den=0;
 for(const P of A)for(const Q of B)for(let a=0;a<P.length;a++)for(let b=0;b<Q.length;b++){
  let p=Int32Array.from({length:t},(_,i)=>i),F=x=>{while(p[x]!==x)x=p[x];return x};let n=t;for(const [u,v] of R.concat(P.filter((_,i)=>i!==a),Q.filter((_,i)=>i!==b))){let u0=F(u),v0=F(v);if(u0!==v0){p[u0]=v0;n--}}
  let free=new Map();for(const [i,g] of [groups[0],P[a],Q[b]].entries())for(let v of g){let r=F(v);if(!free.has(r))free.set(r,[]);free.get(r).push(i)}
  let xyz=[0,0,0];for(const g of free.values()){if(g.length!==2)throw Error('path');let [u,v]=g.sort();if(u===v)continue;xyz[u===0?v-1:2]++}
  let w=4**(n-free.size),entry=tab.get(d0).get(xyz.join(","));if(!entry)throw Error('class');num+=w*entry.num;den+=w*entry.z0;
 }
 if(!Number.isSafeInteger(num)||!Number.isSafeInteger(den))throw Error('unsafe');
 let n=BigInt(d1/2)*BigInt(d2/2)*BigInt(num),m=BigInt((d1/2+2)*(d2/2+2)*(d0+4)*(d0+6))*BigInt(den);
 if(n*BigInt(V)>m*BigInt(U))throw Error('bound');if(n*BigInt(V)===m*BigInt(U))attain++;
}if(C.length!==expected||!attain)throw Error('classes');console.log('PASS',d,C.length,U+'/'+V,attain)}

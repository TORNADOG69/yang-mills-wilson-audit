// Standalone Node.js direct enumeration of all even K_{2,2,2,2} graph orbits
// and optionally first-adjoint same-circuit moments. Run:
// node check_r7_pure_orbits_and_first_pair.js orbit.csv [first_pair.csv]
// The sole full graph Z4 is independently reproduced by check_r7_shared_edge_gram_nonfull.js
// (outside total *192) and the full conditional pairing checker. All other 559 graph
// orbits directly enumerated here. Optional first-pair run is slower.
"use strict";
const fs=require("fs"),assert=require("assert");
const E=[],idx=Array.from({length:8},()=>Array(8).fill(-1)),inc=Array.from({length:8},()=>[]);
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)if((i>>1)!==(j>>1)){idx[i][j]=idx[j][i]=E.length;inc[i].push(E.length);inc[j].push(E.length);E.push([i,j])}
// BFS spanning tree and fundamental cycle basis.
let parent=Array(8).fill(-1),pe=Array(8),seen=new Set([0]),queue=[0];
for(let i of queue)for(let e of inc[i]){let j=E[e][0]^E[e][1]^i;if(!seen.has(j)){seen.add(j);parent[j]=i;pe[j]=e;queue.push(j)}}
let paths=Array(8).fill(0);for(let i of queue.slice(1))paths[i]=paths[parent[i]]^(1<<pe[i]);
const tree=new Set(pe.filter(x=>x!==undefined)),basis=E.map(([i,j],e)=>[i,j,e]).filter(x=>!tree.has(x[2])).map(([i,j,e])=>paths[i]^paths[j]^(1<<e));
assert.equal(basis.length,17);let all=[0];for(let b of basis)all.push(...all.map(x=>x^b));assert.equal(new Set(all).size,131072);
// 384 automorphisms: permute four opposite pairs, swap each pair's members.
let ps=[];function perm(a,b=[]){if(!a.length){ps.push(b);return}for(let i=0;i<a.length;i++)perm(a.filter((_,j)=>i!==j),[...b,a[i]])}perm([0,1,2,3]);
const perms=[];for(let p of ps)for(let f=0;f<16;f++){let q=Array.from({length:8},(_,i)=>2*p[i>>1]+((i&1)^((f>>(i>>1))&1)));perms.push(E.map(([i,j])=>1<<idx[q[i]][q[j]]))}
const done=new Set(),reps=[];
for(let h of all){if(done.has(h))continue;let orbit=new Set();for(let p of perms){let a=h,g=0;while(a){let j=31-Math.clz32(a&-a);a&=a-1;g|=p[j]}orbit.add(g)}for(let g of orbit)done.add(g);let d=inc.map(ee=>ee.filter(e=>h&(1<<e)).length),c=d.reduce((a,b)=>a+b,0)/2;reps.push({h,d,c})}
assert.equal(done.size,131072);assert.equal(reps.length,560);
// All local perfect matchings by even degree.
let match=[];for(let d of [0,2,4,6]){let P=[];function rec(a,p=[]){if(!a.length){P.push(p);return}let[x,...r]=a;for(let k=0;k<r.length;k++)rec(r.filter((_,i)=>i!==k),[...p,[x,r[k]]])}rec(Array.from({length:d},(_,i)=>i));match[d]=P}
const out=["mask,c,Z4,n4,n6"],pairs=["mask,edge,Z4,same_weighted_pair_count"];let firstMode=Boolean(process.argv[3]);
for(let r of reps){let total,moments=[],abs=[];
 if(r.c===24){total=85784150016;}else{
  let ee=inc.map(ls=>ls.filter(e=>r.h&(1<<e)));
  if(firstMode)abs=E.map(([u,v],e)=>({u,v,e})).filter(({u,v,e})=>!(r.h&(1<<e))&&ee[u].length&&ee[v].length);
  let opts=ee.filter(ls=>ls.length).sort((a,b)=>a.length-b.length).map(ls=>match[ls.length].map(P=>P.flatMap(([x,y])=>[ls[x],ls[y]])));
  let par=new Int8Array(24),stack=new Int8Array(24),sp=0,roots=new Int8Array(24);
  for(let i=0;i<24;i++)par[i]=i;let rt=i=>{while(i!==par[i])i=par[i];return i};total=0;moments=Array(abs.length).fill(0);
  function go(k,components){
   if(k===opts.length){let weight=4**components;total+=weight;
    if(abs.length){for(let i=0;i<24;i++)if(r.h&(1<<i))roots[i]=rt(i);for(let l=0;l<abs.length;l++){let{u,v}=abs[l],c=0;for(let a of ee[u])for(let b of ee[v])if(roots[a]===roots[b])c++;moments[l]+=weight*c/4}}return}
   for(let p of opts[k]){let old=sp;for(let i=0;i<p.length;i+=2){let a=rt(p[i]),b=rt(p[i+1]);if(a!==b){par[a]=b;stack[sp++]=a}}go(k+1,components-(sp-old));while(sp>old){let a=stack[--sp];par[a]=a}}
  }
  go(0,r.c);
 }
 const n4=r.d.filter(d=>d===4).length,n6=r.d.filter(d=>d===6).length;
 out.push([r.h,r.c,total,n4,n6].join(","));
 for(let i=0;i<abs.length;i++)pairs.push([r.h,abs[i].e,total,moments[i]].join(","));
 // exact pure all-graph qF=98/25 budget.
 let c=BigInt(r.c),z=BigInt(total)*2n**BigInt(n4)*5n**BigInt(n6),d0=3n**BigInt(n4)*15n**BigInt(n6);
 assert(z*z*25n**c<=d0*d0*98n**c);
}
assert.equal(out.length,561);if(firstMode)assert.equal(pairs.length,5669);
if(process.argv[2])fs.writeFileSync(process.argv[2],out.join("\n")+"\n");else console.log(out.join("\n"));
if(firstMode)fs.writeFileSync(process.argv[3],pairs.join("\n")+"\n");
console.error("PASS: 560 even graph orbits; first-pair mode "+firstMode);

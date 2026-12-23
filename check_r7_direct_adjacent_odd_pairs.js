// Standalone Node.js exact direct J44 and J46 adjacent pair ratios at full local graph.
// run node check_r7_direct_adjacent_odd_pairs.js
"use strict";
const assert=require("assert"),E=[],idx=Array.from({length:8},()=>Array(8).fill(-1)),inc=Array.from({length:8},()=>[]);
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)if((i>>1)!==(j>>1)){idx[i][j]=idx[j][i]=E.length;inc[i].push(E.length);inc[j].push(E.length);E.push([i,j])}
let match={};for(let d of [6,8,10]){let P=[];function gen(a,p=[]){if(!a.length){P.push(p.flat());return}let[x,...r]=a;for(let j=0;j<r.length;j++)gen(r.filter((_,i)=>i!==j),[...p,[x,r[j]]])}gen(Array.from({length:d},(_,i)=>i));match[d]=P}
let expected=[
 {types:18,Z33:378628345036800n,Z35:44356593254400000n,R44:17046031564800n,R46:106685094297600n},
 {types:15,Z33:381782340403200n,Z35:44920386846720000n,R44:20200026931200n,R46:140607465062400n}
],ci=0;
for(let [u,v,w]of [[0,2,3],[0,2,4]]){
 let inside=new Set([u,v,w]),internal=new Set(E.map(([a,b],e)=>inside.has(a)&&inside.has(b)?e:-1).filter(e=>e>=0)),G=[u,v,w].map(i=>inc[i].filter(e=>!internal.has(e))),terminal=G.flat(),a=G[0].length,b=G[1].length,c=G[2].length,T=terminal.length,group=Array.from({length:T},(_,i)=>i<a?0:i<a+b?1:2),opts=inc.map((ls,i)=>({i,ls})).filter(o=>!inside.has(o.i)).map(({ls})=>match[6].map(p=>p.map(j=>ls[j])));
 let par=new Int8Array(24),stack=new Int8Array(24),sp=0;for(let i=0;i<24;i++)par[i]=i;let rt=i=>{while(i!==par[i])i=par[i];return i};let agg=new Map(),first=new Int8Array(24);
 function go(i,components){if(i===opts.length){first.fill(-1);let x=0,y=0,z=0;for(let j=0;j<T;j++){let r=rt(terminal[j]);if(first[r]<0)first[r]=j;else{let g=group[first[r]],h=group[j];if(g>h)[g,h]=[h,g];if(g===0&&h===1)x++;if(g===0&&h===2)y++;if(g===1&&h===2)z++}}let key=[x,y,z].join(",");agg.set(key,(agg.get(key)||0)+4**(components-T/2));return}let old=sp;for(let p of opts[i]){for(let j=0;j<6;j+=2){let a=rt(p[j]),b=rt(p[j+1]);if(a!==b){par[a]=b;stack[sp++]=a}}go(i+1,components-(sp-old));while(sp>old){let a=stack[--sp];par[a]=a}}}
 go(0,24-internal.size);assert.equal(agg.size,expected[ci].types);
 function moment(x,y,z,t,s){let cursor=0,U=Array.from({length:a},()=>cursor++),V=Array.from({length:b},()=>cursor++),W=Array.from({length:c},()=>cursor++),Tt=Array.from({length:t},()=>cursor++),Ss=Array.from({length:s},()=>cursor++),R=idx[v][w]>=0?[cursor++]:[],center=[...U,...Tt,...Ss],L1=[...V,...Tt,...R],L2=[...W,...Ss,...R],out=[],i=0,j=0,k=0;
  for(let h=0;h<x;h++)out.push(U[i++],V[j++]);for(let h=0;h<y;h++)out.push(U[i++],W[k++]);for(let h=0;h<z;h++)out.push(V[j++],W[k++]);while(i<U.length)out.push(U[i++],U[i++]);while(j<V.length)out.push(V[j++],V[j++]);while(k<W.length)out.push(W[k++],W[k++]);
  let p=new Int8Array(cursor),st=new Int8Array(cursor),sp=0;for(let i=0;i<cursor;i++)p[i]=i;let rt=i=>{while(i!==p[i])i=p[i];return i};function push(ls){for(let i=0;i<ls.length;i+=2){let a=rt(ls[i]),b=rt(ls[i+1]);if(a!==b){p[a]=b;st[sp++]=a}}}function pop(k){while(sp>k){let a=st[--sp];p[a]=a}}
  push(out);let base=sp,Z=0;let M=match[L1.length].map(m=>m.map(i=>L1[i])),N=match[L2.length].map(n=>n.map(i=>L2[i]));
  for(let m of M){push(m);let mid=sp;for(let n of N){push(n);Z+=4**(cursor-sp-center.length/2);pop(mid)}pop(base)}
  assert(Number.isSafeInteger(Z));let cm=1n;for(let j=0;j<center.length/2;j++)cm*=BigInt(4+2*j);return BigInt(Z)*cm
 }
 let out={};for(let [t,s]of [[1,1],[3,1],[1,3],[3,3],[1,5],[3,5]]){let z=0n;for(let[key,weight]of agg){let[x,y,w]=key.split(",").map(Number);z+=moment(x,y,w,t,s)*BigInt(weight)}out[[t,s]]=z}
 let S=out["1,1"];assert.equal(S,85784150016n);
 assert.equal(out["3,1"],5157789696000n);assert.equal(out["1,3"],5157789696000n);
 assert.equal(out["1,5"],513058671820800n);assert.equal(out["3,3"],expected[ci].Z33);assert.equal(out["3,5"],expected[ci].Z35);
 let n44=out["3,3"]-60n*out["3,1"]-60n*out["1,3"]+3000n*S,d44=750n*S;
 let n46=out["3,5"]-168n*out["3,3"]+3780n*out["3,1"]-70n*out["1,5"]+10080n*out["1,3"]-189000n*S,d46=31500n*S;
 assert.equal(n44,expected[ci].R44);assert.equal(n46,expected[ci].R46);
 assert(n44*1000n<(ci?314n:265n)*d44);assert(n46*10000n<(ci?521n:395n)*d46);
 console.log("PASS class",ci,"R44",n44.toString(),"/",d44.toString(),"R46",n46.toString(),"/",d46.toString());ci++;
}

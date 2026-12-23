// Standalone Node.js exact mixed nonincident dimension4 Gram purity checker.
// Run node check_r7_single_dirty_n4_gram.js. Outside 15^5 choices each class.
"use strict";
const assert=require("assert"),E=[],idx=Array.from({length:8},()=>Array(8).fill(-1)),inc=Array.from({length:8},()=>[]);
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)if((i>>1)!==(j>>1)){idx[i][j]=idx[j][i]=E.length;inc[i].push(E.length);inc[j].push(E.length);E.push([i,j])}
const match={};for(let d of [6,8]){let P=[];function gen(a,p=[]){if(!a.length){P.push(p.flat());return}let[x,...r]=a;for(let j=0;j<r.length;j++)gen(r.filter((_,i)=>i!==j),[...p,[x,r[j]]])}gen(Array.from({length:d},(_,i)=>i));match[d]=P}
let expected=[{types:266,weight:855846,num:263070246088212480000n},{types:79,weight:935064,num:278917111716249600000n}],ci=0;
for(let [u,v,w]of [[0,1,2],[0,2,4]]){
 let inside=new Set([u,v,w]),internal=new Set(E.map(([a,b],e)=>inside.has(a)&&inside.has(b)?e:-1).filter(e=>e>=0));
 let G=[u,v,w].map(i=>inc[i].filter(e=>!internal.has(e))),terminal=G.flat(),na=G[0].length,nb=G[1].length,nc=G[2].length,T=terminal.length;
 let opts=inc.map((ls,i)=>({i,ls})).filter(o=>!inside.has(o.i)).map(({ls})=>match[6].map(p=>p.map(j=>ls[j])));
 let par=new Int8Array(24),stack=new Int8Array(24),sp=0;for(let i=0;i<24;i++)par[i]=i;let rt=i=>{while(i!==par[i])i=par[i];return i};let agg=new Map(),first=new Int8Array(24),partner=new Int8Array(T);
 function canon(p){let out=new Int8Array(T).fill(-1),b=na,c=na+nb,cross=0;for(let i=0;i<na;i++){if(out[i]>=0)continue;let j=p[i],k;if(j<na)k=j;else if(j<na+nb)k=b++;else k=c++;out[i]=k;out[k]=i}
  for(let i=na;i<na+nb;i++)if(p[i]>=na+nb)cross++;
  for(let k=0;k<cross;k++){out[b]=c;out[c]=b;b++;c++}
  while(b<na+nb){out[b]=b+1;out[b+1]=b;b+=2}while(c<T){out[c]=c+1;out[c+1]=c;c+=2}return String.fromCharCode(...out)}
 function go(i,components){if(i===opts.length){first.fill(-1);for(let j=0;j<T;j++){let r=rt(terminal[j]);if(first[r]<0)first[r]=j;else{partner[j]=first[r];partner[first[r]]=j}}let key=canon(partner);agg.set(key,(agg.get(key)||0)+4**(components-T/2));return}
  let old=sp;for(let p of opts[i]){for(let j=0;j<6;j+=2){let a=rt(p[j]),b=rt(p[j+1]);if(a!==b){par[a]=b;stack[sp++]=a}}go(i+1,components-(sp-old));while(sp>old){let a=stack[--sp];par[a]=a}}}
 go(0,24-internal.size);assert.equal(agg.size,expected[ci].types);assert.equal([...agg.values()].reduce((a,b)=>a+b,0),expected[ci].weight);
 function complete(k){let cursor=T,G0=Array.from({length:na},(_,i)=>i),G1=Array.from({length:nb},(_,i)=>na+i),G2=Array.from({length:nc},(_,i)=>na+nb+i);
  if(idx[u][v]>=0){G0.push(cursor);G1.push(cursor++)}if(idx[u][w]>=0){G0.push(cursor);G2.push(cursor++)}for(let i=0;i<k;i++){G1.push(cursor);G2.push(cursor++)}
  let M=match[G1.length].map(p=>p.map(i=>G1[i])),N=match[G2.length].map(p=>p.map(i=>G2[i])),S=new Map(),par=new Int8Array(cursor),stack=new Int8Array(cursor),sp=0;const rt=i=>{while(i!==par[i])i=par[i];return i};
  function join(i,j){let a=rt(i),b=rt(j);if(a!==b){par[a]=b;stack[sp++]=a}}function push(p){for(let i=0;i<p.length;i+=2)join(p[i],p[i+1])}function pop(k){while(sp>k){let a=stack[--sp];par[a]=a}}
  let fp=new Int8Array(cursor),pt=new Int8Array(6);
  for(let[key,weight]of agg){sp=0;for(let i=0;i<cursor;i++)par[i]=i;for(let i=0;i<T;i++)join(i,key.charCodeAt(i));let b=sp;for(let p of M){push(p);let c=sp;for(let q of N){push(q);let closed=cursor-sp-3;fp.fill(-1);for(let i=0;i<6;i++){let r=rt(G0[i]);if(fp[r]<0)fp[r]=i;else{pt[i]=fp[r];pt[fp[r]]=i}}let s=String.fromCharCode(...pt);S.set(s,(S.get(s)||0)+weight*4**closed);pop(c)}pop(b)}}
  return S
 }
 let S=complete(1),T3=complete(3),sum0=[...S.values()].reduce((a,b)=>a+b,0),sum3=[...T3.values()].reduce((a,b)=>a+b,0);let D=new Map([...S].map(([k,x])=>[k,(T3.get(k)||0)-50*x])),sumD=[...D.values()].reduce((a,b)=>a+b,0),num=0n;
 assert.equal(sum0,446792448);assert.equal(sum3,26863488000);assert.equal(sumD,4523865600);
 for(let[p,a]of D)for(let[q,b]of D){let d=Array.from({length:6},(_,i)=>i),rt=i=>{while(i!==d[i])i=d[i];return i};for(let i=0;i<6;i++){d[rt(i)]=rt(p.charCodeAt(i));d[rt(i)]=rt(q.charCodeAt(i))}let L=d.filter((x,i)=>x===i).length;num+=BigInt(a)*BigInt(b)*4n**BigInt(L)}
 let den=64n*BigInt(sumD)**2n;assert.equal(num,expected[ci].num);assert.equal(den,1309783037879255040000n);assert(num*1000n<213n*den);
 console.log("PASS class",ci,"purity",num.toString(),"/",den.toString());ci++;
}
assert(213n**3n*1000n<314n**4n); // .213^(.75)<.314 

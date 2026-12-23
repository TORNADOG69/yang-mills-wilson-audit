// Standalone Node.js checker. Usage: node check_r7_shared_edge_gram_nonfull.js path/to/even-vertex-graph-orbit-exact-data.csv
// CSV columns mask,c,Z4,n4,n6. Direct outside enumeration 15^6 choices.
// Integer arithmetic exact: circuit weights/aggregates fit <2^53; final rational products BigInt.
"use strict";
const fs=require("fs"), assert=require("assert");
const E=[],inc=Array.from({length:8},()=>[]);
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)if((i>>1)!==(j>>1)){inc[i].push(E.length);inc[j].push(E.length);E.push([i,j])}
const u=0,v=2,uv=E.findIndex(([i,j])=>i===u&&j===v);
const U=inc[u].filter(e=>e!==uv),V=inc[v].filter(e=>e!==uv),terminal=[...U,...V],match=[];
function gen(a,p=[]){if(!a.length){match.push(p.flat());return}let[x,...r]=a;for(let i=0;i<r.length;i++)gen(r.filter((_,j)=>i!==j),[...p,[x,r[i]]]);}
gen([0,1,2,3,4,5]);assert.equal(match.length,15);
const opts=inc.map((ls,i)=>({i,ls})).filter(o=>o.i!==u&&o.i!==v).map(({ls})=>match.map(p=>p.map(j=>ls[j])));
const par=new Int8Array(24),stack=new Int8Array(24);let sp=0;
for(let i=0;i<24;i++)par[i]=i;
const rt=i=>{while(i!==par[i])i=par[i];return i};
const map=new Map(),fst=new Int8Array(24),partner=new Int8Array(10);
function go(i,components){
  if(i===opts.length){fst.fill(-1);for(let j=0;j<10;j++){let r=rt(terminal[j]);if(fst[r]<0)fst[r]=j;else{partner[j]=fst[r];partner[fst[r]]=j}}
    let k=String.fromCharCode(...partner);map.set(k,(map.get(k)||0)+4**(components-5));return}
  let old=sp;for(let p of opts[i]){for(let j=0;j<6;j+=2){let a=rt(p[j]),b=rt(p[j+1]);if(a!==b){par[a]=b;stack[sp++]=a}}
    go(i+1,components-(sp-old));while(sp>old){let a=stack[--sp];par[a]=a}}
}
go(0,23);
assert.equal(map.size,945);assert.equal([...map.values()].reduce((a,b)=>a+b,0),17554752);
const S=new Map(),center=[0,1,2,3,4,10],leaf=[5,6,7,8,9,10];
for(let[s,w]of map)for(let m of match){
  let d=Array.from({length:11},(_,i)=>i),root=i=>{while(i!==d[i])i=d[i];return i};
  for(let i=0;i<10;i++)d[root(i)]=root(s.charCodeAt(i));
  for(let j=0;j<6;j+=2)d[root(leaf[m[j]])]=root(leaf[m[j+1]]);
  let L=d.filter((x,i)=>x===i).length,fp=Array(11).fill(-1),t=Array(6);
  for(let i=0;i<6;i++){let r=root(center[i]);if(fp[r]<0)fp[r]=i;else{t[i]=fp[r];t[fp[r]]=i}}
  let key=String.fromCharCode(...t);S.set(key,(S.get(key)||0)+w*4**(L-3))
}
const total=[...S.values()].reduce((a,b)=>a+b,0);
assert.equal(S.size,15);assert.equal(total,446792448);assert.equal(total*192,85784150016);
assert.deepEqual([...S.values()].sort((a,b)=>a-b),[19814656,...Array(6).fill(27785984),...Array(8).fill(32532736)]);
let num=0n;
for(let[p,a]of S)for(let[q,b]of S){
  let d=Array.from({length:6},(_,i)=>i),root=i=>{while(i!==d[i])i=d[i];return i};
  for(let i=0;i<6;i++){d[root(i)]=root(p.charCodeAt(i));d[root(i)]=root(q.charCodeAt(i))}
  let L=d.filter((x,i)=>x===i).length;num+=BigInt(a)*BigInt(b)*4n**BigInt(L)
}
let den=64n*BigInt(total)**2n;
assert.equal(num,2568376107921309696n);assert.equal(den,12775903461749293056n);assert(num*1000n<den*202n);
const gcd=(a,b)=>{while(b){let t=a%b;a=b;b=t}return a},red=(n,d)=>{let g=gcd(n,d);return[n/g,d/g]},
  add=(a,b)=>red(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>red(a[0]*b[0],a[1]*b[1]),
  fact=n=>{let f=1n;for(let k=1n;k<=BigInt(n);k++)f*=k;return f};
function term(n,k){return[5n**BigInt(n+2*k),4n**BigInt(n+2*k)*fact(k)*fact(n+k)]}
function part(n){let s=[0n,1n];for(let k=0;k<=10;k++)s=add(s,term(n,k));return s}
function upper(n){let d=16n*12n*BigInt(n+12);return add(part(n),mul(term(n,11),[d,d-25n]))}
function ratioUpper(n,m,p,q){let a=upper(n),b=part(m);assert(a[0]*b[1]*q<a[1]*b[0]*p)}
ratioUpper(2,1,508n,1000n);ratioUpper(4,2,109n,1000n);ratioUpper(6,2,518n,100000n);
const rn=347432878080n,rd=857841500160n;
assert(218n*rn*rn<36n*rd*rd);
assert(1554n*14n**2n<151n*45n**2n);
const Z=33509433600000000n,D=2562890625n;
assert(127n**24n*Z**2n*110224n*1250n**24n<500n**24n*D**2n*100000n*1249n**24n);
console.log("PASS: exact full purity and full parity label-sum budget");
if(process.argv[2]){
  let lines=fs.readFileSync(process.argv[2],"utf8").trim().split(/\r?\n/).slice(1),seen=0;
  for(let line of lines){
    let [mask,c,Z4,n4,n6]=line.split(",").map(BigInt),h=Number(mask),ds=new Int8Array(8);
    E.forEach(([i,j],e)=>{if(h&(1<<e)){ds[i]++;ds[j]++}});
    assert.equal(ds.reduce((a,b)=>a+b,0),2*Number(c));
    let S=[1n,1n];if(c===24n)S=[110224n,100000n];else for(let e=0;e<24;e++)if(h&(1<<e)){
      let[u,v]=E[e],a=ds[u]-1,b=ds[v]-1;
      if([3,5].includes(a)&&[3,5].includes(b)){let r=a===3&&b===3?[5n,2n]:a===5&&b===5?[112n,25n]:[14n,5n];S=add(S,mul([r[0]**2n,r[1]**2n],[109n,8000n]))}
      if(a===5&&b===5)S=add(S,mul([224n**2n,45n**2n],[777n,12800000n]));
    }
    let z=Z4*2n**n4*5n**n6,d0=3n**n4*15n**n6;
    assert(127n**c*z**2n*S[0]*1250n**c<=500n**c*d0**2n*S[1]*1249n**c,"nonfull mask "+mask);seen++;
  }
  assert.equal(seen,560);console.log("PASS: 560 full/nonfull local label-sum bounds");
}

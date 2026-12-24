const N=64,xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i]);adj[w].push([v,i])}
const BM=Array.from({length:192},(_,i)=>1n<<BigInt(i)),VM=Array.from({length:64},(_,i)=>1n<<BigInt(i)),mask=ar=>ar.reduce((s,e)=>s|BM[e],0n),pop=m=>{let n=0;while(m){m&=m-1n;n++}return n},bi=b=>b.toString(2).length-1;
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],trans=[],vtrans=[];
for(let p of perms)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let sh=xyz(t),vm=Uint8Array.from({length:64},(_,v)=>{let c=xyz(v);return id(...p.map((a,j)=>sh[j]+(((sg>>j)&1)?-1:1)*c[a]))}),em=Uint8Array.from({length:192},(_,e)=>Eid.get(key(vm[E[e][0]],vm[E[e][1]])));trans.push(em);vtrans.push(vm)}
const rootRot=Array.from({length:64},(_,v)=>Array.from({length:48},(_,r)=>{let w=vtrans[64*r][v],t=id(...xyz(w).map(x=>-x));return trans[64*r+t]}));
const dist=Array.from({length:64},(_,v)=>Uint8Array.from({length:64},(_,u)=>xyz(u).reduce((s,x,a)=>{let d=Math.abs(x-xyz(v)[a]);return s+Math.min(d,4-d)},0)));
const eCharge=E.map(([u,v,a])=>xyz(u)[a]===3?1<<a:0);
function getLoops(L){let out=[];for(let root=0;root<64;root++){let path=[root],es=[];function dfs(v,used,em,q){if(dist[root][v]>L-path.length+1)return;if(path.length===L){for(let[w,e]of adj[v])if(w===root&&path[1]<v)out.push({path:path.slice(),ar:es.concat(e),m:used,em:em|BM[e],q:q^eCharge[e]});return}for(let[w,e]of adj[v])if(w>root&&!(used&VM[w])){path.push(w);es.push(e);dfs(w,used|VM[w],em|BM[e],q^eCharge[e]);es.pop();path.pop()}}dfs(root,VM[root],0n,0)}return out}
const A=getLoops(4),B=getLoops(6);
function tm(ar,t){let m=0n;for(let e of ar)m|=BM[t[e]];return m}
function loopReps(X){let index=new Map(X.map((l,i)=>[l.em,i])),seen=new Set,out=[];for(let i=0;i<X.length;i++)if(!seen.has(i)){let a=X[i],os=new Set,stab=[];for(let t of trans){let j=index.get(tm(a.ar,t));if(j===undefined)throw Error('loop orbit');os.add(j);if(j===i)stab.push(t)}for(let j of os)seen.add(j);out.push({a,n:os.size,stab})}return out}
function canonical(ar,junc){let min=null,stab=0;for(let v of junc)for(let t of rootRot[v]){let m=tm(ar,t);if(min===null||m<min){min=m;stab=1}else if(m===min)stab++}if(!Number.isInteger(3072/stab))throw Error('stabilizer');return {min,n:3072/stab,stab}}
function bitverts(m){let a=[];while(m){let b=m&-m;a.push(bi(b));m^=b}return a}
let supports=new Map,pairTotals={},outer=0,partner=0,generated=0;
for(let spec of[[A,6,46],[A,4,44]])for(let first of loopReps(spec[0])){let {a,n,stab}=first,L=spec[1],typ=spec[2];outer++;let roots=bitverts(a.m);
 for(let root of roots){let forbidden=roots.filter(v=>v<root).reduce((m,v)=>m|VM[v],0n),path=[root],es=[];function dfs(v,used,em,q){if(dist[root][v]>L-path.length+1)return;if(path.length===L){for(let[w,e]of adj[v])if(w===root&&path[1]<v&&!(a.em&BM[e])){let b={path:path.slice(),ar:es.concat(e),m:used,em:em|BM[e],q:q^eCharge[e]};generated++;let os=new Set,lo=b.em;for(let t of stab){let m=tm(b.ar,t);if(m<lo)return;os.add(m)} // unique canonical partner under first-loop stabilizer
 let junc=bitverts(a.m&b.m),vcount=junc.length,ar=a.ar.concat(b.ar),c=canonical(ar,junc),q0=a.q^b.q,pcount=n*os.size,key=c.min.toString(),old=supports.get(key);partner++;let tag=[typ,vcount,pop(BigInt(q0))].join(':');pairTotals[tag]=(pairTotals[tag]||0)+pcount;if(old){if(old.v!==vcount||old.n!==c.n)throw Error('duplicate inconsistent');old.pairs+=pcount;old.types.add(typ)}else supports.set(key,{a,b,ar,n:c.n,pairs:pcount,v:vcount,q:q0,types:new Set([typ])});}return}
 for(let[w,e]of adj[v])if(!(used&VM[w])&&!(forbidden&VM[w])&&!(a.em&BM[e])){path.push(w);es.push(e);dfs(w,used|VM[w],em|BM[e],q^eCharge[e]);es.pop();path.pop()}}
 dfs(root,VM[root],0n,0)}}
let rows=[...supports.values()];

let out=[],tabs={},comps={};for(let l of rows){let typ=l.ar.length===10?46:44;if(l.v>2||typ===44&&l.v!==1)throw Error('unexpected component');let stab=trans.filter(t=>tm(l.ar,t)===mask(l.ar)),compVerts=l.a.m|l.b.m,S=typ===46?A:B,idx=new Map(S.map((p,i)=>[p.em,i])),seen=new Set();if(stab.length*l.n!==3072)throw Error('stabilizer');
let tag=[typ,l.v].join(':');comps[tag]=(comps[tag]||0)+1;for(let i=0;i<S.length;i++){let c=S[i];if(seen.has(i)||c.m&compVerts)continue;let os=new Set;for(let t of stab){let j=idx.get(tm(c.ar,t));if(j===undefined)throw Error('orbit');os.add(j)}for(let j of os)seen.add(j);let n=l.n*os.size,q=l.q^c.q,rec={a:l.a.ar,b:l.b.ar,c:c.ar,v:l.v,typ,n,q};out.push(rec);let k=[typ,l.v,pop(BigInt(q))].join(':');tabs[k]=(tabs[k]||0)+n}}
return {comps,tabs,orbits:out.length,rows:out};
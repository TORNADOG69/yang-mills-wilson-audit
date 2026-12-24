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
const BM2=BM,Cf=E.map((_,e)=>BM[e]);for(let l of A)if(l.q===0)for(let e of l.ar)Cf[e]|=l.em;
const NR=6,NQ=NR*NR*64,ADD=new Uint8Array(4096),DIF=new Uint8Array(4096);for(let a=0;a<64;a++)for(let b=0;b<64;b++){let x=xyz(a),y=xyz(b);ADD[a*64+b]=id(...x.map((v,i)=>v+y[i]));DIF[a*64+b]=id(...x.map((v,i)=>v-y[i]));}

const Q=10n**18n,ce=(a,b)=>(a+b-1n)/b,r=341953n,D=1000000n,pow=n=>ce(Q*r**BigInt(n),D**BigInt(n)),cache=new Map(),tiers=[1020,1040,1080,1120,1180,1240,1350,1500,1650,1850,2200,2600,3200,4000,5400,7000,10000,16000,22000,43000];
function rawVar(cls,c){let key=[cls,...c].join(':');if(cache.has(key))return cache.get(key);let d=c.map(pow),v=0n,cs=d.pop(),mul=Q+3n*cs;
if(cls===1){let a=(Q+3n*d[0])*(3n*Q+d[1]),b=(Q+3n*d[1])*(3n*Q+d[0]);v=ce((a<b?a:b)*mul,3n*Q**2n)}
else{let N=0n;for(let m=0;m<16;m++){let p=0,w=1n;for(let i=0;i<4;i++)if(m>>i&1){p++;w*=d[i]}else w*=Q-d[i];N+=32n*w*[24n,6n,2n,1n,1n][p]*4n**BigInt(p)}v=ce(N*mul,256n*3n*Q**4n)}
cache.set(key,v);return v}
function choose(l){let ar=[...l.a,...l.b,...l.c],L=ar.length,all=(1<<L)-1,adj=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&BM[f])?(1<<j):0),0));if(L!==14||new Set(ar).size!==14)throw Error('row size');let dp=new Int8Array(1<<L).fill(-1),sel=new Uint16Array(1<<L);dp[0]=0;function f(m){if(dp[m]>=0)return dp[m];let t=m&-m,i=31-Math.clz32(t),x=m^t,y=m&~adj[i],a=f(x),b=1+f(y);if(b>a){dp[m]=b;sel[m]=sel[y]|t}else{dp[m]=a;sel[m]=sel[x]}return dp[m]}let k=f(all),m=sel[all],paths=[],la=l.a.length,lb=l.b.length,lc=l.c.length,sp=all^((1<<(la+lb))-1);
if(l.v===1){paths=[(1<<la)-1,((1<<(la+lb))-1)^((1<<la)-1),sp]}
else{let deg=Array.from({length:64},()=>[]);for(let i=0;i<la+lb;i++){let[u,v]=E[ar[i]];deg[u].push([v,i]);deg[v].push([u,i])}let ends=deg.map((a,i)=>a.length===4?i:-1).filter(x=>x>=0);if(ends.length!==2)throw Error('det endpoints');for(let[v,i]of deg[ends[0]]){let p=1<<i,u=ends[0];while(v!==ends[1]){let a=deg[v].find(([w,j])=>w!==u);if(!a)throw Error('path');p|=1<<a[1];u=v;v=a[0]}paths.push(p)}paths.push(sp)}
if(paths.reduce((a,b)=>a+b,0)!==all)throw Error('path partition');let v=rawVar(l.v,paths.map(p=>pop(BigInt(p&m))));
function search(rem,q){if(!rem){let x=rawVar(l.v,paths.map(p=>pop(BigInt(p&q))));if(x<v)v=x;return}let t=rem&-rem,i=31-Math.clz32(t);search(rem^t,q);search(rem&~adj[i],q|t)}search(all,0);
let ks=paths.map(p=>f(p)),seq;if(l.v===1)seq=rawVar(1,ks);else{let d=ks.map(pow),m=Q+3n*d[4];for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(j!==i)for(let o=0;o<4;o++)if(o!==i&&o!==j){let z=ce((Q+3n*d[i])*(2n*Q+2n*d[j])*(3n*Q+d[o])*m,6n*Q**3n);if(seq===undefined||z<seq)seq=z}}if(seq<v)v=seq;
let vt=tiers.findIndex(x=>BigInt(x)*Q/1000n>=v);if(vt<0)throw Error('variance tier '+String(v));return {k,m,vt,ar}}

const U=10n**12n,rr=576000n,dd=1000000n,FF=[0n,ce(64n*U,3n),ce(128n*U,3n)],rp=Array.from({length:29},(_,k)=>ce(U*rr**BigInt(2*k),dd**BigInt(2*k)));
function root(x){let lo=0n,hi=1n<<BigInt(Math.ceil(x.toString(2).length/2)+1);while(hi-lo>1n){let m=(lo+hi)>>1n;if(m*m>=x)hi=m;else lo=m}return x===0n?0n:hi}
let sec={},maxMask=0,checks=0,tot=0;for(let l of out){let s=choose(l),ar=s.ar,ma=ar.filter((e,i)=>s.m>>i&1),all=mask(ar),F=FF[l.v],V=BigInt(tiers[s.vt])*U/1000n,sum=0n;maxMask=Math.max(maxMask,s.k);for(let t=0;t<64;t++){let tr=trans[t],mb=ma.map(e=>tr[e]),other=mask(ar.map(e=>tr[e])),p=0,q=0,c=0;for(let e of ma)if(other&BM[e])p++;for(let e of mb)if(all&BM[e])q++;for(let e of ma)for(let f of mb)if(e!==f&&(Cf[e]&BM[f]))c++;let a=ma.length-p,b=mb.length-q,keep=Math.max(a,b,a+b-c,0),g=[ce(V*V,U),ce(F*V*rp[a],U*U),ce(F*V*rp[b],U*U),ce(F*F*rp[keep],U*U)].reduce((x,y)=>x<y?x:y);sum+=root(g*U);checks++}let cap=ce(BigInt(l.n)*sum*1201n**14n,64n*5000n**14n),tag=[l.v,pop(BigInt(l.q))].join(':');sec[tag]=(sec[tag]||0n)+cap;tot+=l.n}
if(tot!==17681280)throw Error('total');return {sec:Object.fromEntries(Object.entries(sec).map(([k,v])=>[k,String(v)])),maxMask,checks,tot};
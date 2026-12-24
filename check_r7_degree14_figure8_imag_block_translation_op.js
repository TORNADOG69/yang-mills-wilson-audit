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
for(let spec of[[A,10,410],[B,8,68]])for(let first of loopReps(spec[0])){let {a,n,stab}=first,L=spec[1],typ=spec[2];outer++;let roots=bitverts(a.m);
 for(let root of roots){let forbidden=roots.filter(v=>v<root).reduce((m,v)=>m|VM[v],0n),path=[root],es=[];function dfs(v,used,em,q){if(dist[root][v]>L-path.length+1)return;if(path.length===L){for(let[w,e]of adj[v])if(w===root&&path[1]<v&&!(a.em&BM[e])){let b={path:path.slice(),ar:es.concat(e),m:used,em:em|BM[e],q:q^eCharge[e]};generated++;let os=new Set,lo=b.em;for(let t of stab){let m=tm(b.ar,t);if(m<lo)return;os.add(m)} // unique canonical partner under first-loop stabilizer
 let junc=bitverts(a.m&b.m),vcount=junc.length,ar=a.ar.concat(b.ar),c=canonical(ar,junc),q0=a.q^b.q,pcount=n*os.size,key=c.min.toString(),old=supports.get(key);partner++;let tag=[typ,vcount,pop(BigInt(q0))].join(':');pairTotals[tag]=(pairTotals[tag]||0)+pcount;if(old){if(old.v!==vcount||old.n!==c.n)throw Error('duplicate inconsistent');old.pairs+=pcount;old.types.add(typ)}else supports.set(key,{a,b,ar,n:c.n,pairs:pcount,v:vcount,q:q0,types:new Set([typ])});}return}
 for(let[w,e]of adj[v])if(!(used&VM[w])&&!(forbidden&VM[w])&&!(a.em&BM[e])){path.push(w);es.push(e);dfs(w,used|VM[w],em|BM[e],q^eCharge[e]);es.pop();path.pop()}}
 dfs(root,VM[root],0n,0)}}
let rows=[...supports.values()];
const bm=e=>BM[e],Cf=E.map((_,e)=>BM[e]);for(let l of A)if(l.q===0)for(let e of l.ar)Cf[e]|=l.em;
const rows1=rows.filter(l=>l.v===1),Nrows=rows1.reduce((s,l)=>s+l.n,0);if(Nrows!==52865280)throw Error('v1 support count');
const ADD=new Uint8Array(4096),DIF=new Uint8Array(4096);for(let a=0;a<64;a++)for(let b=0;b<64;b++){let x=xyz(a),y=xyz(b);ADD[a*64+b]=id(...x.map((z,i)=>z+y[i]));DIF[a*64+b]=id(...x.map((z,i)=>z-y[i]));}
function translate(e,v){return 3*ADD[v*64+(e/3|0)]+e%3}
const planes=[[0,1],[0,2],[1,2]],T=[],weights=[];for(let a=0;a<3;a++){T.push([a]);weights.push(2)}
let faces=planes.map(([a,b])=>{let x=[0,0,0],y=[0,0,0];x[a]=1;y[b]=1;return [a,b,3*id(...x)+b,3*id(...y)+a]});for(let f of faces){T.push(f);weights.push(8)}for(let f of faces)for(let k=0;k<4;k++){T.push(f.filter((_,i)=>i!==k));weights.push(6)}
const NS=T.length,NR=9,NQ=NR*NR*64;let blockMap=new Map;for(let t=3;t<NS;t++)for(let v=0;v<64;v++){let m=mask(T[t].map(e=>translate(e,v)));if(blockMap.has(m))throw Error('duplicate block shape');blockMap.set(m,[t,v])}
const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,r2=341953n,den=1000000n,pow=n=>ce(Q*r2**BigInt(n),den**BigInt(n)),M=(a,b)=>ce(a*b,Q),F=ce(16n*Q,3n),tiers=[1050n,1100n,1150n,1200n,1250n,1300n,1400n,1500n,1600n,1800n,2000n,2702n];
function choose(l){let ar=l.ar,L=ar.length,all=(1<<L)-1,adj=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&bm(f))?(1<<j):0),0)),dp=Array(1<<L).fill(-1),sel=new Uint16Array(1<<L);dp[0]=0;function f(m){if(dp[m]>=0)return dp[m];let t=m&-m,i=31-Math.clz32(t),x=m^t,y=m&~adj[i],a=f(x),b=1+f(y);if(b>a){dp[m]=b;sel[m]=sel[y]|t}else{dp[m]=a;sel[m]=sel[x]}return dp[m]}
 let aMask=0;for(let i=0;i<L;i++)if(l.a.em&bm(ar[i]))aMask|=1<<i;let ma=f(aMask),mb=f(all&~aMask),da=pow(ma),db=pow(mb),v1=M(F,M(ce(Q+3n*da,4n),ce(3n*Q+db,4n))),v2=M(F,M(ce(Q+3n*db,4n),ce(3n*Q+da,4n))),vv=v1<v2?v1:v2,vt=tiers.findIndex(x=>x*Q/1000n>=vv);if(vt<0)throw Error('variance tier');
 let w=2*f(all),single=sel[all],block=0n,blockW=0,pmax=w;
 if(l.a.ar.length===4&&l.a.q===0){let cand=[l.a.em,...l.a.ar.map(e=>l.a.em&~bm(e))];for(let m of cand){let be=blockMap.get(m);if(!be)throw Error('P block absent');let bw=weights[be[0]],conf=0n,x=m;while(x){let t=x&(-x);conf|=Cf[bi(t)];x^=t}let blocked=0;for(let i=0;i<L;i++)if(conf&bm(ar[i]))blocked|=1<<i;let rem=all&~blocked,n=f(rem),q=bw+2*n,p=bw*pop(m)+2*n;if(q>w||(q===w&&p<pmax)){w=q;single=sel[rem];block=m;blockW=bw;pmax=p}}}
 let items=[];for(let i=0;i<L;i++)if(single>>i&1)items.push(bm(ar[i]));if(block)items.push(block);if(items.reduce((s,m)=>s+(pop(m)===1?2:weights[blockMap.get(m)[0]]),0)!==w)throw Error('weight count');return {items,w,pmax,n:items.length,vt,block:!!block}
}
const root=n=>{if(n<=1n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x*x===n?x:x+1n;x=y}},rt=n=>root(n*Q),rho=576000n,DEN=1000000n,powR=Array.from({length:65},(_,w)=>ce(Q*rho**BigInt(w),DEN**BigInt(w))),lambda=ce(Q*1201n**14n,5000n**14n),tot=[0n,0n,0n,0n];function min(a,b){return a<b?a:b}
for(let l of rows1){let s=choose(l),v=tiers[s.vt]*Q/1000n,em=mask(l.ar),edges=[],cost=[];for(let m of s.items){let size=pop(m),x=m;while(x){let b=x&(-x);edges.push(bi(b));cost.push(size===1?2:3);x^=b}}let row=0n,own=new Set;
for(let t=0;t<64;t++){let em2=mask(l.ar.map(e=>translate(e,t)));own.add(em2);let A=[],B=[],pa=0,pb=0;for(let i=0;i<edges.length;i++){let e=edges[i],f=translate(e,t),c=cost[i];if(em2&bm(e))pa+=c;else A.push([e,c]);if(em&bm(f))pb+=c;else B.push([f,c]);}let C=0;for(let[e,c]of A)for(let[f,d]of B)if(Cf[e]&bm(f))C+=Math.min(c,d);let a=Math.max(0,s.w-pa),b=Math.max(0,s.w-pb),keep=Math.max(a,b,a+b-C),g=[M(v,v),M(M(F,v),powR[a]),M(M(F,v),powR[b]),M(M(F,F),powR[keep])].reduce(min);row+=rt(g)}
if(own.size!==64||l.n%64)throw Error('figure8 translation stabilizer');let z=pop(BigInt(l.q));tot[z]+=BigInt(l.n/64)*M(lambda,row);
}
return {supports:rows1.reduce((s,x)=>s+x.n,0),reps:rows1.length,eta:tot.map(x=>Number(x)/Number(Q))};

const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}

let loops=[];for(let L of[4,6,8])for(let s=0;s<64;s++){function dfs(v,path,es,disp){if(path.length===L){for(let[w,e]of adj[v])if(w===s&&path[1]<v){let ar=es.concat(e),ch=[0,0,0];for(let i of ar){let[u,t,a]=E[i];if(xyz(u)[a]===3&&xyz(t)[a]===0)ch[a]^=1}let n=ch.reduce((a,b)=>a+b,0),a=L===4?(n?"W":"P"):(n?"C":new Set(ar.map(i=>E[i][2])).size===2?"R":"N");if(a==="N"){let cnt=[0,1,2].map(k=>ar.filter(i=>E[i][2]===k).length);let shared=0;for(let k=0;k<3;k++){let cs=[...new Set(path.map(v=>xyz(v)[k]))],lo=cs.find(x=>!cs.includes((x+3)%4)),hi=(lo+1)%4;let top=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===hi),bot=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===lo);if(top.length===2&&bot.length===2){let mt=new Set(top.map(i=>{let[u,t]=E[i],p=xyz(u),q=xyz(t);p[k]=q[k]=lo;return Eid.get(key(id(...p),id(...q)))}));if(bot.every(i=>mt.has(i)))shared++}}a=shared?"H":"S"}let m=path.reduce((s,v)=>s|1n<<BigInt(v),0n);loops.push({L,path,ar,ch,type:a,m,counts:{}})}return}for(let[w,e]of adj[v])if(w>s&&!path.includes(w))dfs(w,path.concat(w),es.concat(e),disp)}dfs(s,[s],[],[])}


const bm=e=>1n<<BigInt(e),mask=ar=>ar.reduce((s,e)=>s|bm(e),0n),pop=m=>{let n=0;while(m){m&=m-1n;n++}return n};for(let l of loops)l.em=mask(l.ar);
let A=loops.filter(l=>l.L===4),B=loops.filter(l=>l.L===6),C8=loops.filter(l=>l.L===8);

const bi=b=>b.toString(2).length-1,Cf=E.map((x,i)=>bm(i));for(let a of A)if(a.type==="P")for(let e of a.ar)Cf[e]|=a.em;
function qualifies(a,b){if(a.em&b.em)return 0;let v=pop(a.m&b.m);return v>0?v:0}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],trans=[];for(let p of perms)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let sh=xyz(t),f=v=>{let c=xyz(v);return id(...p.map((a,j)=>sh[j]+(((sg>>j)&1)?-1:1)*c[a]))},em=new Uint8Array(192);for(let e=0;e<192;e++)em[e]=Eid.get(key(f(E[e][0]),f(E[e][1])));trans.push(em)}

function assert(x,m){if(!x)throw Error(m)}

const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,cp=s=>{let[a,b=""]=String(s).split(".");return BigInt(a||0)*Q+BigInt(b.padEnd(24,"0"))},cm=(a,b)=>ce(a*b,Q),powq=(a,n)=>{let z=Q;for(let i=0;i<n;i++)z=cm(z,a);return z};function sqt(x){if(!x)return 0n;let a=0n,b=Q;while(b*b<x*Q)b*=2n;while(b-a>1n){let z=(a+b)/2n;if(z*z>=x*Q)b=z;else a=z}return b}
const r1b=cp(".2402"),r2b=cp(".039226"),r3b=cp(".004844"),rat=[0n,r1b,r2b,r3b],du=[0n,cp(".576"),cp(".275"),cp(".146")],vr=cp(".275"),vars=Array.from({length:9},(_,k)=>Q+3n*powq(vr,k));
function popi(x){let n=0;while(x){x&=x-1;n++}return n}
function charge(e){let[u,v,a]=E[e];return xyz(u)[a]===3&&xyz(v)[a]===0?1<<a:0}
function masks(ar){let n=ar.length,local=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&bm(f))?1<<j:0),0)),ok=new Uint8Array(1<<n),all=[0];ok[0]=1;for(let m=1;m<ok.length;m++){let t=m&-m,i=31-Math.clz32(t),p=m^t;if(ok[p]&&!(local[i]&p)){ok[m]=1;all.push(m)}}return all.map(m=>({m,k:popi(m)}))}
for(let l of A.concat(B)){l.q=l.ch.reduce((s,x,i)=>s+(x<<i),0);l.k=masks(l.ar).reduce((s,x)=>Math.max(s,x.k),0);l.V=vars[l.k]}for(let l of C8)l.q=l.ch.reduce((s,x,i)=>s+(x<<i),0);
const vr2=cp(".039226"),vr3=cp(".004844"),vr4=ce(vr3,10n),w8=powq(r1b,8),w10=powq(r1b,10),wSpin2=powq(vr2,4),base=cp(".125");
function spinW(L,m,r){let z=BigInt((m+1)**2)*powq(r,L),den=Q-3n*powq(base,2*L);return ce(z*Q,den)}
const ws={};for(let L of[4,6,8])ws[L]={even:spinW(L,L===4?4:2,L===4?vr4:vr2),odd:spinW(L,3,vr3)};
for(let l of C8)l.q=l.ch.reduce((s,x,i)=>s+(x<<i),0);
function lowGroups(L,rep,mp){let M=new Map,hm=rep.mask;for(let l of L){let p=mp.get(l.em&hm);assert(p!==undefined,"pattern");let k=p+4096*l.q;M.set(k,(M.get(k)||0)+1)}return [...M.entries()].map(([k,n])=>({p:k&4095,q:k>>12,n}))}
function padd(M,p,tr,n=1){if(tr===0n)return;let z=M.get(p);if(z){z.tr+=tr;z.n+=n}else M.set(p,{p,tr,n})}
function countTrace(rep){let mp=new Map([[0n,0]]),sub=Array(1<<rep.ar.length).fill(0n);for(let m=1;m<sub.length;m++){let t=m&-m,i=31-Math.clz32(t);sub[m]=sub[m^t]|bm(rep.ar[i]);mp.set(sub[m],m)}
let g4=lowGroups(A,rep,mp),g6=lowGroups(B,rep,mp),g8=lowGroups(C8,rep,mp),R8=new Map,S10=new Map,stats={s10:0,r8pair:0};
for(let a of g4)for(let b of g6)if((a.q^b.q)===rep.q){let n=a.n*b.n;stats.s10+=n;padd(S10,a.p|b.p,BigInt(n)*16n*w10,n)}
for(let i=0;i<g4.length;i++){let a=g4[i];if(rep.q===0){padd(R8,a.p,BigInt(a.n)*9n*wSpin2,a.n);let n=a.n*(a.n-1)/2;if(n){stats.r8pair+=n;padd(R8,a.p,BigInt(n)*16n*w8,n)}}for(let j=i+1;j<g4.length;j++){let b=g4[j];if((a.q^b.q)!==rep.q)continue;let n=a.n*b.n;stats.r8pair+=n;padd(R8,a.p|b.p,BigInt(n)*16n*w8,n)}}
for(let g of g8)if(g.q===rep.q)padd(R8,g.p,BigInt(g.n)*cm(w8,vars[1]),g.n);
for(let [L,gg]of[[4,g4],[6,g6],[8,g8]])for(let g of gg){if(rep.q===0)padd(R8,g.p,BigInt(g.n)*ws[L].even,g.n);if(rep.q===g.q)padd(R8,g.p,BigInt(g.n)*ws[L].odd,g.n)}
return {R8,S10,stats}}

function mapPatterns(rep){let n=1<<rep.ar.length,mp=new Map([[0n,0]]),sub=Array(n).fill(0n);for(let m=1;m<n;m++){let t=m&-m,i=31-Math.clz32(t);sub[m]=sub[m^t]|bm(rep.ar[i]);mp.set(sub[m],m)}return mp}
function lowPat(rep,L){let M=new Map,mp=mapPatterns(rep),weight=powq(r1b,L);for(let a of L===4?A:B)if(a.q===rep.q){let p=mp.get(a.em&rep.mask);assert(p!==undefined,"low mask pattern");padd(M,p,cm(weight,a.V))}return M}

const loopcharge=es=>es.reduce((q,e)=>{let[u,v,a]=E[e];return q^(xyz(u)[a]===3&&xyz(v)[a]===0?1<<a:0)},0);
const rot=Array.from({length:48},(_,i)=>trans[64*i]),shift=Array.from({length:64},(_,i)=>trans[i]);
function compute(L){let root=new Map,Ds=Array.from({length:64},(_,v)=>xyz(v).reduce((s,x)=>s+Math.min(x,4-x),0)),f=id(1,0,0),i=Eid.get(key(0,f));for(let ff of[id(2,0,0),id(1,1,0)]){let ii=Eid.get(key(f,ff));function rec(v,prev,path,es,vs){if(Ds[v]>L-es.length)return;if(es.length===L-1){let e=Eid.get(key(v,0));if(e!==undefined&&prev!==0){let a=es.concat(e);root.set(mask(a).toString(),a)}return}for(let[w,e]of adj[v])if(!(vs&(1n<<BigInt(w))))rec(w,v,path,es.concat(e),vs|1n<<BigInt(w))}
rec(ff,f,[],[i,ii],1n|(1n<<BigInt(f))|(1n<<BigInt(ff)));}
let seen=new Set,rows=[];for(let[k,A]of root){if(seen.has(k))continue;let all=new Set;for(let r of trans)all.add(mask(A.map(e=>r[e])).toString());for(let k of all)if(root.has(k))seen.add(k);
let n=all.size,s=pop(BigInt(loopcharge(A)));rows.push({ar:A,mask:mask(A),n,s,q:loopcharge(A)});}
assert(seen.size===root.size,"complete rooted cover");return rows;
}


let tightP4=[],tightP10=[],vcounts={},capNo=cp("3.34"),capFig=cp("4.93"),capOld=16n*Q;
function pairAdd(a,b,L,out){if(a.q!==b.q)return;let vm=pop(a.m&b.m),e=!!(a.em&b.em),cap=e||vm>=2?capOld:L===8&&vm===1?capFig:capNo,n=L+":"+(e?"edge":vm),tr=cm(L===8?w8:w10,cap);out.push({em:a.em|b.em,tr});vcounts[n]=(vcounts[n]||0)+1;}
for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)pairAdd(A[i],A[j],8,tightP4);
for(let a of A)for(let b of B)pairAdd(a,b,10,tightP10);
function tightCountTrace(rep){let mp=mapPatterns(rep),g4=lowGroups(A,rep,mp),g6=lowGroups(B,rep,mp),g8=lowGroups(C8,rep,mp),R8=new Map,S10=new Map;
assert(rep.q===0,"neutral test");
for(let x of tightP4)padd(R8,mp.get(x.em&rep.mask),x.tr);for(let x of tightP10)padd(S10,mp.get(x.em&rep.mask),x.tr);
for(let g of g4)padd(R8,g.p,BigInt(g.n)*9n*wSpin2,g.n);
for(let g of g8)if(g.q===rep.q)padd(R8,g.p,BigInt(g.n)*cm(w8,vars[1]),g.n);
for(let [L,gg]of[[4,g4],[6,g6],[8,g8]])for(let g of gg){padd(R8,g.p,BigInt(g.n)*ws[L].even,g.n);if(rep.q===g.q)padd(R8,g.p,BigInt(g.n)*ws[L].odd,g.n)}
return {R8,S10};}

const ek=cp(".021270348"),eta=cp(".075012"),delta=cp(".341953"),TQ=Q*Q;
function zetaUnion(pat,N){let z=Array(N).fill(0n);for(let [p,r]of pat)z[p]+=r.tr;let total=z.reduce((a,b)=>a+b,0n);for(let i=1;i<N;i*=2)for(let j=0;j<N;j++)if(j&i)z[j]+=z[j^i];let v=z.map(x=>x*x);for(let i=1;i<N;i*=2)for(let j=0;j<N;j++)if(j&i)v[j]-=v[j^i];assert(v.every(x=>x>=0n)&&v.reduce((a,b)=>a+b,0n)===total*total,"exact OR convolution");return{v,total};}
function run(L){let rows=compute(L),weighted=Array(4).fill(0n),diag=Array(4).fill(0n),num=Array(4).fill(0),stats=Array(4).fill(0),trace0=0n;
for(let r of rows){let actualq=r.q;r.q=0;let M=new Map;for(let f of[lowPat(r,4),lowPat(r,6)])for(let[p,z]of f)padd(M,p,z.tr,z.n);let {R8,S10}=tightCountTrace(r);for(let f of[R8,S10])for(let[p,z]of f)padd(M,p,z.tr,z.n);padd(M,(1<<L)-1,cp(".000000077873"));let {v,total}=zetaUnion(M,1<<L);trace0=total>trace0?total:trace0;
let best=4n*ek,bmask=0;
for(let {m,k}of masks(r.ar)){if(k===0)continue;let z=0n,hit=0n;for(let p=0;p<v.length;p++){let n=k-popi(m&p),d=powq(delta,2*n);z+=ce(v[p]*d,TQ)} // units Q: v units Q², multiply d Q / Q²
let a=ek+3n*sqt(cm(ek,z));if(a<best){best=a;bmask=m;}
for(let[p,x]of M)if(p&m)hit+=x.tr;let eHit=cm(eta,hit);if(eHit<ek){let c=Q+3n*powq(delta,k),bound=mul2(sqt(cm(c,ek))+2n*sqt(eHit));if(bound<best){best=bound;bmask=m;}}
}
if(best<4n*ek)stats[r.s]+=r.n;weighted[r.s]+=BigInt(r.n)*cm(powq(r1b,L),best);diag[r.s]+=BigInt(r.n)*best;num[r.s]+=r.n;}
for(let s of[1,2]){weighted[s]=ce(weighted[s],3n);diag[s]=ce(diag[s],3n);}
console.log(JSON.stringify({L,reps:rows.length,num,stats,trace0:String(trace0),weighted:weighted.map(String),diag:diag.map(String)},(_,x)=>typeof x==="bigint"?String(x):x));}
function mul2(x){return cm(x,x)}
console.log(JSON.stringify(vcounts));run(4);run(6);run(8);run(10);

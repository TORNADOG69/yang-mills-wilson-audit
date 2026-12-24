// Exact mixed-exponent generalized Hölder lookup for actual normalized Wilson masks.
// Only verified actual marginal norms (SO3 neighbor dual §8–11, independent replay)
// and deterministic field4/pair upper norms. Returns numerator, denominator for E product X_i².
const PP=[1,2,3,4,5,6,7,8,9,10,11,12,13,16,24,32,0]; // 0=infinity
const DEN=1000000n, T={
f:[539000,539000,545000,550000,555000,560000,564000,567000,571000,574000,575500,577000,580000,586000,597000,605000,658048],
a:[216000,228000,239000,246000,252000,257000,262000,266000,269000,272000,274000,275000,277000,284000,296000,306000,341953],
p:[482000,483000,484000,485000,486000,487000,488000,488000,489000,490000,490000,520000,520000,520000,520000,520000,520000],
};
const gcd=(a,b)=>b?gcd(b,a%b):a,lc=PP.filter(Boolean).reduce((a,b)=>a/gcd(a,b)*b,1);
function minMixed(counts){let states=new Map([[0,1n]]),n=0;
 for(let [typ,c] of Object.entries(counts)){if(!(typ in T)||!Number.isInteger(c)||c<0)throw Error("invalid count");for(let j=0;j<c;j++){n++;let next=new Map();
 for(let [k,v]of states)for(let i=0;i<PP.length;i++){let cost=k+(PP[i]?lc/PP[i]:0);if(cost>lc)continue;let w=v*BigInt(T[typ][i])**2n,old=next.get(cost);if(old===undefined||w<old)next.set(cost,w)}
 // Among equal factor counts, greater Hölder budget with no smaller numerator is dominated.
 let best=null;states=new Map;for(let [k,v]of [...next].sort((a,b)=>a[0]-b[0]))if(best===null||v<best){best=v;states.set(k,v)}
 }}
 let best=null;for(let v of states.values())if(best===null||v<best)best=v;return{num:best,den:DEN**BigInt(2*n),frontier:states.size}
}
function minMixedVar(counts){ // E product X_i (not squared), use L^{2p}, budget 2
 let states=new Map([[0,1n]]),n=0;
 for(let [typ,c]of Object.entries(counts)){if(!(typ in T)||!Number.isInteger(c)||c<0)throw Error("count");for(let j=0;j<c;j++){n++;let next=new Map;
 for(let[k,v]of states)for(let i=0;i<PP.length;i++){let cost=k+(PP[i]?lc/PP[i]:0);if(cost>2*lc)continue;let w=v*BigInt(T[typ][i]),old=next.get(cost);if(old===undefined||w<old)next.set(cost,w)}
 let best=null;states=new Map;for(let[k,v]of [...next].sort((a,b)=>a[0]-b[0]))if(best===null||v<best){best=v;states.set(k,v)}
 }}let best=null;for(let v of states.values())if(best===null||v<best)best=v;return{num:best,den:DEN**BigInt(n),frontier:states.size}
}
// Example: minMixed({f:6,a:2,p:0}) gives exact rational upper; independent of exterior correlations.


const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}

let loops=[];for(let L of[4,6,8])for(let s=0;s<64;s++){function dfs(v,path,es,disp){if(path.length===L){for(let[w,e]of adj[v])if(w===s&&path[1]<v){let ar=es.concat(e),ch=[0,0,0];for(let i of ar){let[u,t,a]=E[i];if(xyz(u)[a]===3&&xyz(t)[a]===0)ch[a]^=1}let n=ch.reduce((a,b)=>a+b,0),a=L===4?(n?"W":"P"):(n?"C":new Set(ar.map(i=>E[i][2])).size===2?"R":"N");if(a==="N"){let cnt=[0,1,2].map(k=>ar.filter(i=>E[i][2]===k).length);let shared=0;for(let k=0;k<3;k++){let cs=[...new Set(path.map(v=>xyz(v)[k]))],lo=cs.find(x=>!cs.includes((x+3)%4)),hi=(lo+1)%4;let top=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===hi),bot=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===lo);if(top.length===2&&bot.length===2){let mt=new Set(top.map(i=>{let[u,t]=E[i],p=xyz(u),q=xyz(t);p[k]=q[k]=lo;return Eid.get(key(id(...p),id(...q)))}));if(bot.every(i=>mt.has(i)))shared++}}a=shared?"H":"S"}let m=path.reduce((s,v)=>s|1n<<BigInt(v),0n);loops.push({L,path,ar,ch,type:a,m,counts:{}})}return}for(let[w,e]of adj[v])if(w>s&&!path.includes(w))dfs(w,path.concat(w),es.concat(e),disp)}dfs(s,[s],[],[])}


const bm=e=>1n<<BigInt(e),mask=ar=>ar.reduce((s,e)=>s|bm(e),0n),pop=m=>{let n=0;while(m){m&=m-1n;n++}return n};for(let l of loops)l.em=mask(l.ar);
let A=loops.filter(l=>l.L===4),B=loops.filter(l=>l.L===6),C8=loops.filter(l=>l.L===8);

const bi=b=>b.toString(2).length-1,Cf=E.map((x,i)=>bm(i));for(let a of A)if(a.type==="P")for(let e of a.ar)Cf[e]|=a.em;
function qualifies(a,b){if(a.em&b.em)return 0;let v=pop(a.m&b.m);return v>0?v:0}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],trans=[];for(let p of perms)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let sh=xyz(t),f=v=>{let c=xyz(v);return id(...p.map((a,j)=>sh[j]+(((sg>>j)&1)?-1:1)*c[a]))},em=new Uint8Array(192);for(let e=0;e<192;e++)em[e]=Eid.get(key(f(E[e][0]),f(E[e][1])));trans.push(em)}

const ALLREPS=typeof REPS_INPUT!=="undefined"?REPS_INPUT:Array.from({length:11},(_,i)=>JSON.parse(require("fs").readFileSync("r7-d12-row10-extra-translation-reps-"+(i+1)+".json","utf8"))).flat();
function assert(x,m){if(!x)throw Error(m)}
const REPS=ALLREPS.filter(x=>x.cl==="row10-other");assert(REPS.length===900,"row10-other translation reps");
const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,cp=s=>{let[a,b=""]=String(s).split(".");return BigInt(a||0)*Q+BigInt(b.padEnd(24,"0"))},cm=(a,b)=>ce(a*b,Q),powq=(a,n)=>{let z=Q;for(let i=0;i<n;i++)z=cm(z,a);return z};function sqt(x){if(!x)return 0n;let a=0n,b=Q;while(b*b<x*Q)b*=2n;while(b-a>1n){let z=(a+b)/2n;if(z*z>=x*Q)b=z;else a=z}return b}
const r1b=cp(".2402"),r2b=cp(".039226"),r3b=cp(".004844"),rat=[0n,r1b,r2b,r3b],du=[0n,cp(".576"),cp(".275"),cp(".146")],vr=cp(".275"),vars=Array.from({length:9},(_,k)=>Q+3n*powq(vr,k));
function popi(x){let n=0;while(x){x&=x-1;n++}return n}
function charge(e){let[u,v,a]=E[e];return xyz(u)[a]===3&&xyz(v)[a]===0?1<<a:0}
const top=["0:0:1:4|0:1:1:3|0:1:1:3|0:1:2:1","0:0:1:4|0:1:1:1|0:2:1:2|1:2:1:3|1:2:2:1"];
let reps=[],all=[],seen=new Set,topN=Array(2).fill(0),topModes=Array(2).fill(0),chargeN=Array(4).fill(0);
function nib(es){let z=0n;for(let[e,n]of es)z+=BigInt(n)<<BigInt(4*e);return z.toString(16)}
for(let r of REPS){let k=nib(r.es);if(seen.has(k))continue;let tt=top.indexOf(r.t);assert(tt>=0,"topology");let F=cp("64"),frac=ce(BigInt(r.dim)*Q+BigInt(4-r.dim)*cp(".216"),4n),V=cm(F,frac),lam=Q,q=0;for(let[e,n]of r.es){lam=cm(lam,rat[n]);if(n%2)q^=charge(e)}
let orb=new Map;for(let t of trans){let es=r.es.map(([e,n])=>[t[e],n]),key=nib(es);if(orb.has(key))continue;let m=mask(es.map(x=>x[0])),q1=es.reduce((s,[e,n])=>s^(n%2?charge(e):0),0);orb.set(key,{m,q:q1,tr:cm(lam,V)})}
for(let[k,v]of orb){assert(!seen.has(k),"distinct cubic orbits");seen.add(k);all.push(v);chargeN[pop(BigInt(v.q))]++}
let n=orb.size;topN[tt]+=n;topModes[tt]+=n*r.dim;reps.push({es:r.es,ar:r.es.map(x=>x[0]),mask:mask(r.es.map(x=>x[0])),q,dim:r.dim,F,V,frac,lam,n,tt})}
assert(all.length===57600&&topN.join(",")==="11520,46080"&&topModes.reduce((a,b)=>a+b,0)===126720,"all row10-other coverage");
function masks(ar){let n=ar.length,local=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&bm(f))?1<<j:0),0)),ok=new Uint8Array(1<<n),all=[0];ok[0]=1;for(let m=1;m<ok.length;m++){let t=m&-m,i=31-Math.clz32(t),p=m^t;if(ok[p]&&!(local[i]&p)){ok[m]=1;all.push(m)}}return all.map(m=>({m,k:popi(m)}))}
let pairCount=new Map;for(let a of A)if(a.type==="P")for(let i=0;i<a.ar.length;i++)for(let j=i+1;j<a.ar.length;j++){let e=Math.min(a.ar[i],a.ar[j]),f=Math.max(a.ar[i],a.ar[j]),k=e*192+f;pairCount.set(k,(pairCount.get(k)||0)+1)}for(let n of pairCount.values())assert(n===1,"unique common plaquette");
function blockMasks(rep){let ar=rep.ar,n=ar.length,local=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&bm(f))?1<<j:0),0)),out=[];for(let m=0;m<(1<<n);m++){let s=[0,0,0,0],sum=0,ok=true;for(let i=0;i<n;i++)if(m>>i&1){let cmask=local[i]&m,d=popi(cmask)-1;if(d>1){ok=false;break}if(d===1){let j=31-Math.clz32(cmask&~(1<<i));if(rep.es[i][1]!==1||rep.es[j][1]!==1){ok=false;break}sum++}else s[rep.es[i][1]]++}if(!ok)continue;assert(sum%2===0,"pair components");let p=sum/2,nb=s[1]+s[2]+p;assert(nb<=11,"Holder count");let z=minMixed({f:s[1],a:s[2],p});let at=m===0?rep.frac:ce(z.num*Q,z.den);out.push({m,at,k:popi(m)})}return out}
for(let l of A.concat(B)){l.q=l.ch.reduce((s,x,i)=>s+(x<<i),0);l.k=masks(l.ar).reduce((s,x)=>Math.max(s,x.k),0);l.V=vars[l.k]}for(let l of C8)l.q=l.ch.reduce((s,x,i)=>s+(x<<i),0);
function solve(M,ms,eta,rep){let p=[...M.values()];if(!p.length)return {cost:0n,g:0};let mf=Number(eta)/Number(Q),candidates=ms.map(x=>({m:x.m,k:x.k,at:x.at,af:Number(x.at)/Number(Q),eligible:[],count:0,trace:0,base:0}));let rev=p.map(()=>[]);
for(let k=0;k<candidates.length;k++){let x=candidates[k];for(let j=0;j<p.length;j++)if(!(x.m&p[j].p)){x.eligible.push(j);rev[j].push(k)}}
for(let j=0;j<p.length;j++){let z=p[j];z.tf=Number(z.tr)/Number(Q);let am=rev[j].reduce((m,i)=>Math.min(m,candidates[i].af),Infinity);z.base=Math.min(mf,z.tf)*am}
let best=null;
for(let method=0;method<3;method++){let active=Array(p.length).fill(true),left=p.length,total=0n,g=0;
for(let x of candidates){x.count=0;x.trace=0;x.base=0;for(let j of x.eligible){x.count+=p[j].n;x.trace+=p[j].tf;x.base+=p[j].base}}
while(left){let idx=-1,val=-Infinity;for(let i=0;i<candidates.length;i++){let x=candidates[i];if(x.count===0)continue;let cost=Math.min(mf,x.trace)*x.af,score=method===0?x.base-cost:method===1?-cost/x.count:-Math.log(x.af)+x.count/100000;if(score>val){val=score;idx=i}}assert(idx>=0,"cover nonempty");let x=candidates[idx],tr=0n,assigned=0;for(let j of x.eligible)if(active[j]){assert((x.m&p[j].p)===0,"private group");active[j]=false;left--;assigned++;tr+=p[j].tr;for(let i of rev[j]){let y=candidates[i];y.count-=p[j].n;y.trace-=p[j].tf;y.base-=p[j].base}}assert(assigned>0,"group covers");total+=cm(x.at,tr<eta?tr:eta);g++}
if(best===null||total<best.cost)best={cost:total,g}
}
return {cost:cm(rep.F,best.cost),g:best.g};
}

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
function highPat(rep){let mp=mapPatterns(rep),M=new Map;for(let b of all)if(b.q===rep.q){let p=mp.get(b.m&rep.mask);assert(p!==undefined,"high mask pattern");padd(M,p,b.tr)}return M}
function lowPat(rep,L){let M=new Map,mp=mapPatterns(rep),weight=powq(r1b,L);for(let a of L===4?A:B)if(a.q===rep.q){let p=mp.get(a.em&rep.mask);assert(p!==undefined,"low mask pattern");padd(M,p,cm(weight,a.V))}return M}

const capsR=[cp(".029728"),cp(".017348"),cp(".004")],capsS=[cp(".02844"),cp(".008644"),cp(".000995")],targets=[".0005",".001",".002",".004",".008"].map(cp);
let W=Array.from({length:4},()=>targets.map(()=>0n)),direct={},trace=Array(4).fill(0n);
for(let rep of reps){let s=pop(BigInt(rep.q)),ms=blockMasks(rep),hp=highPat(rep);trace[s]+=BigInt(rep.n)*cm(rep.lam,rep.V);
for(let i=0;i<targets.length;i++){let z=solve(hp,ms,targets[i],rep);W[s][i]+=BigInt(rep.n)*cm(rep.lam,z.cost)}
if(s<2)for(let L of[4,6]){let eta=cm(powq(r1b,L),cp(L===4?(s?"4.43":"1.517"):(s?"7.136":"71.12"))),z=solve(lowPat(rep,L),ms,eta,rep),key=L+","+s;direct[key]=(direct[key]||0n)+BigInt(rep.n)*cm(rep.lam,z.cost)}
if(s<3){let {R8,S10}=countTrace(rep);for(let[name,M,eta]of[["R",R8,capsR[s]],["S10",S10,capsS[s]]]){let z=solve(M,ms,eta,rep),key=name+","+s;direct[key]=(direct[key]||0n)+BigInt(rep.n)*cm(rep.lam,z.cost)}}
}
let self=[];for(let s=0;s<4;s++){let res=[];for(let i=0;i<targets.length;i++){let w=W[s][i];if(s===1||s===2)w=ce(w,3n);let x=ce(w*Q,targets[i]),sq=cm(x,x),b=w>sq?w:sq;res.push({t:String(targets[i]),W:String(w),E:String(b)})}self.push(res)}
for(let[k,v]of Object.entries(direct)){let s=Number(k.split(",")[1]);if(s===1||s===2)direct[k]=ce(v,3n)}
console.log(JSON.stringify({reps:reps.length,topN,topModes,chargeN,trace:trace.map(String),self,direct},(_,x)=>typeof x==="bigint"?x.toString():x));


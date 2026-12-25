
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


let tightP4=Array.from({length:8},()=>[]),tightP10=Array.from({length:8},()=>[]),vcounts={},capNo=cp("3.34"),capFig=cp("4.93"),capOld=16n*Q;
function pairAdd(a,b,L,out){let q=a.q^b.q;let vm=pop(a.m&b.m),e=!!(a.em&b.em),cap=e||vm>=2?cp(L===8?"5":"6.592"):(a.ar.some(e=>b.ar.some(f=>!(Cf[e]&bm(f))))?cp(L===8&&vm===1?"4.030976":"2.715904"):L===8&&vm===1?capFig:capNo),n=L+":"+(e?"edge":vm),tr=cm(L===8?w8:w10,cap);out[q].push({em:a.em|b.em,tr});vcounts[n]=(vcounts[n]||0)+1;}
for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)pairAdd(A[i],A[j],8,tightP4);
for(let a of A)for(let b of B)pairAdd(a,b,10,tightP10);
function tightCountTrace(rep){let mp=mapPatterns(rep),g4=lowGroups(A,rep,mp),g6=lowGroups(B,rep,mp),g8=lowGroups(C8,rep,mp),R8=new Map,S10=new Map,T8=new Map;
for(let x of tightP4[rep.q])padd(R8,mp.get(x.em&rep.mask),x.tr);for(let x of tightP10[rep.q])padd(S10,mp.get(x.em&rep.mask),x.tr);
if(rep.q===0)for(let g of g4)padd(R8,g.p,BigInt(g.n)*9n*wSpin2,g.n);
for(let l of C8)if(l.q===rep.q)padd(T8,mp.get(l.em&rep.mask),cm(w8,l.V));
for(let [L,gg]of[[4,g4],[6,g6],[8,g8]])for(let g of gg){if(rep.q===0)padd(R8,g.p,BigInt(g.n)*ws[L].even,g.n);if(rep.q===g.q)padd(R8,g.p,BigInt(g.n)*ws[L].odd,g.n)}
return {R8,S10,T8};}


const FM=[0,539,539,545,550,555,560,564,567,571,574,576].map(x=>BigInt(x)*Q/1000n),AM=[0,216,228,239,246,252,257,262,266,269,272,275].map(x=>BigInt(x)*Q/1000n),PM=[0,482,483,484,485,486,487,488,488,489,490,490].map(x=>BigInt(x)*Q/1000n);
const attTab=Array.from({length:13},(_,s)=>Array.from({length:7},(_,p)=>{if(s+2*p>12)return Q;if(s===0&&p===0)return Q;if(p===0)return s<=11?powq(FM[s],s):powq(cp(".577"),s);if(s===0)return powq(PM[p],p);let best=Q;for(let i=s;i<=11;i++)for(let j=p;j<=11;j++)if(s*j+p*i<=i*j){let z=cm(powq(FM[i],s),powq(PM[j],p));if(z<best)best=z;}return best;}));
function rawV(ar){let k=masks(ar).reduce((m,x)=>Math.max(m,x.k),0);return Q+3n*powq(AM[k],k);}
for(let l of A.concat(B,C8))l.V=rawV(l.ar);for(let l of A){let z=cp(l.q===0?"1.0001":"1.042");if(z<l.V)l.V=z;}
function candidateMasks(ar,V){let n=ar.length,local=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&bm(f))?1<<j:0),0)),out=[],rootV=ce(sqt(V),2n);
for(let m=0;m<(1<<n);m++){let s=0,p=0,ok=true;for(let i=0;i<n;i++)if(m>>i&1){let d=popi(local[i]&m)-1;if(d>1){ok=false;break}if(d===0)s++;else p++;}if(!ok)continue;assert(p%2===0,"pair block count");let a=attTab[s][p/2];if(rootV<a)a=rootV;out.push({m,a,k:popi(m)});}return out;}
const cap4=[cm(powq(r1b,4),cp("1.517")),cm(powq(r1b,4),cp("1.26")),0n,0n],cap6=[cm(powq(r1b,6),cp("71.12")),cm(powq(r1b,6),cp("7.136")),0n,0n],cap8=[".011271084",".005058924",".000686950","0"].map(cp),capR=[".011997",".005122",".004","0"].map(cp),capS=[".027619",".007659",".000795","0"].map(cp),capK=[".043184",".017128",".004","0"].map(cp),etaB={8:cap8,10:[".003634700",".002551226",".001258233","0"].map(cp)},EB={8:[".000155196914",".000051930966",".000001279536","0"].map(cp),10:[".000071056408",".000037110945",".000006585301","0"].map(cp)},EA=[".021270348",".002290731",".0000462","0"].map(cp);
const sum=x=>x.reduce((a,b)=>a+b,0n),min=(a,b)=>a<b?a:b;
function solveVec(maps,ms,caps,global,mode){const ng=maps.length;let pat=new Map;for(let j=0;j<ng;j++)for(let[p,z]of maps[j]){let a=pat.get(p);if(!a){a={p,tr:Array(ng).fill(0n),n:0};pat.set(p,a)}a.tr[j]+=z.tr;a.n+=z.n;}
let nodes=[...pat.values()];if(!nodes.length||global===0n)return 0n;let cf=caps.map(x=>Number(x)/Number(Q)),gf=Number(global)/Number(Q),cap=x=>min(global,sum(x.map((v,i)=>min(v,caps[i])))),capF=x=>Math.min(gf,x.reduce((s,v,i)=>s+Math.min(v,cf[i]),0));
let cand=ms.map(x=>({m:x.m,at:mode===2?cm(x.a,x.a):x.a,eligible:[],base:0,count:0,tr:Array(ng).fill(0)}));for(let x of cand)x.af=Number(x.at)/Number(Q);
let rev=nodes.map(()=>[]);for(let i=0;i<cand.length;i++){let x=cand[i];for(let j=0;j<nodes.length;j++)if(!(x.m&nodes[j].p)){x.eligible.push(j);rev[j].push(i)}}
for(let j=0;j<nodes.length;j++){let x=nodes[j];x.tf=x.tr.map(z=>Number(z)/Number(Q));x.base=capF(x.tf)*rev[j].reduce((a,i)=>Math.min(a,cand[i].af),Infinity);}
let best=sum(nodes.map((x,j)=>cm(cap(x.tr),rev[j].reduce((a,i)=>min(a,cand[i].at),Q))));
for(let method=0;method<3;method++){let active=Array(nodes.length).fill(true),left=nodes.length,total=0n;
for(let x of cand){x.count=0;x.base=0;x.tr.fill(0);for(let j of x.eligible){x.count++;x.base+=nodes[j].base;for(let k=0;k<ng;k++)x.tr[k]+=nodes[j].tf[k];}}
while(left){let idx=-1,val=-Infinity;for(let i=0;i<cand.length;i++){let x=cand[i];if(!x.count)continue;let cost=capF(x.tr)*x.af,score=method===0?x.base-cost:method===1?-cost/x.count:-Math.log(x.af)+x.count/100000;if(score>val){val=score;idx=i}}
assert(idx>=0,"complete mask partition");let x=cand[idx],tv=Array(ng).fill(0n),n=0;for(let j of x.eligible)if(active[j]){active[j]=false;left--;n++;assert(!(x.m&nodes[j].p),"mask disjoint");for(let k=0;k<ng;k++)tv[k]+=nodes[j].tr[k];for(let i of rev[j]){let y=cand[i];y.count--;y.base-=nodes[j].base;for(let k=0;k<ng;k++)y.tr[k]-=nodes[j].tf[k];}}
assert(n>0,"progress");total+=cm(cap(tv),x.at);}
best=min(best,total);}
return best;}

const EF=[[".00236",".000217334","0","0"].map(cp),[".0013138",".000036","0","0"].map(cp),[".000155196914",".000051930966",".000003838606","0"].map(cp),[".000851",".000061322",".000008509","0"].map(cp),[".001864347883",".000276373562",".000015000941","0"].map(cp)];
function opCross(i,j,s,ei,ej){let x=sqt(cm(EF[i][s],EF[j][s]));let key=i+","+j,v=null;if(key==="0,1")v=cp(s===0?".0004942":s===1?".000021667":"0");if(key==="0,2")v=cp(s===0?".000564250182":s===1?".000049705074":"0");if(key==="1,2")v=cp(s===0?".000349752073":s===1?".000052014502":"0");if(v!==null)x=min(x,v);return min(sqt(x),sqt(cm(ei,ej)));}
function weightedIncidence(r,L){if(r.s!==0)return 0n;let vv=new Set(r.ar.flatMap(e=>E[e].slice(0,2))),vm=[...vv].reduce((m,v)=>m|1n<<BigInt(v),0n),short=L===10?A:B,z=0n;for(let a of short){if(a.q!==0||a.em&r.mask)continue;let k=pop(a.m&vm);if(k>2)continue;let m=L===10?cp(".4805"):cp(a.type==="R"?".174":a.type==="H"?".192":".102"),w=k===2?ce(4n*Q,3n):Q;z+=cm(w,cm(m,m));}return cm(powq(r1b,L===10?4:6),z);}

function nib(es){let z=0n;for(let[e,n]of es)z+=BigInt(n)<<BigInt(4*e);return z.toString(16)}
let geom=new Map;
for(let a of A)for(let b of B){if(a.em&b.em)continue;let v=pop(a.m&b.m);if(v!==1&&v!==2)continue;let es=a.ar.concat(b.ar).map(e=>[e,1]),k=nib(es),r={es,arms:[a.ar,b.ar],cl:v===1?"imag":"det"};if(!geom.has(k))geom.set(k,r);else assert(v===2,"unique articulation decomposition");}
for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){let a=A[i],b=A[j];if(a.m&b.m)continue;for(let e=0;e<E.length;e++){let [u,v]=E[e];if(!((a.m&(1n<<BigInt(u)))&&(b.m&(1n<<BigInt(v)))||(a.m&(1n<<BigInt(v)))&&(b.m&(1n<<BigInt(u)))))continue;let es=a.ar.concat(b.ar).map(e=>[e,1]).concat([[e,2]]),k=nib(es);assert(!geom.has(k),"unique connector");geom.set(k,{es,arms:[a.ar,b.ar],cl:"bar"});}}
let seen=new Set,reps=[],allH=Array.from({length:8},()=>[]),counts={},CN=Array(4).fill(0);
function labelQ(es){return es.reduce((q,[e,n])=>q^(n%2?charge(e):0),0)}
function params(r){let F=r.cl==="det"?ce(32n*Q,3n):ce(16n*Q,3n),V=cm(F,cp(".412"));if(r.cl!=="det"&&r.arms[0].some(e=>r.arms[1].some(f=>!(Cf[e]&bm(f)))))V=cp("1.315072");let lam=Q;for(let[e,n]of r.es)lam=cm(lam,rat[n]);return {F,V,lam};}
for(let[k,r]of geom){if(seen.has(k))continue;let orb=new Map;for(let t of trans){let es=r.es.map(([e,n])=>[t[e],n]),key=nib(es);if(orb.has(key))continue;assert(geom.has(key),"cubic cover");let q=labelQ(es);orb.set(key,{m:mask(es.map(x=>x[0])),q});}
let {F,V,lam}=params(r),n=orb.size,q=labelQ(r.es),s=popi(q);for(let[k,x]of orb){assert(!seen.has(k),"orbit partition");seen.add(k);allH[x.q].push({m:x.m,tr:cm(lam,V)});}
let key=r.cl+":"+s;counts[key]=(counts[key]||0)+n;CN[s]+=n;reps.push({...r,F,V,lam,n,q,s,ar:r.es.map(x=>x[0]),mask:mask(r.es.map(x=>x[0]))});}
assert(seen.size===geom.size,"all remainder");console.log(JSON.stringify({counts,CN,reps:reps.length,total:geom.size}));

const EX=Array.from({length:4},()=>Array(5).fill(0n)),EP=Array.from({length:4},()=>Array(5).fill(0n)),Ptot=Array(4).fill(0n),PtotK=Array(4).fill(0n),PtotS=Array(4).fill(0n),XB=Array(4).fill(0n),PB=Array(4).fill(0n),TrH=Array(4).fill(0n),targets=[".0005",".001",".002",".004",".006",".01"].map(cp),W=Array.from({length:4},()=>targets.map(()=>0n));
const ATab=new Map;function mixAtt(s,h,p){let key=s+","+h+","+p;if(ATab.has(key))return ATab.get(key);let best=Q;if(!s&&!h&&!p)return Q;for(let i=s? s:1;i<=(s?11:1);i++)for(let j=h?h:1;j<=(h?11:1);j++)for(let k=p?p:1;k<=(p?11:1);k++)if(s*j*k+h*i*k+p*i*j<=i*j*k){let z=cm(cm(powq(FM[i],s),powq(AM[j],h)),powq(PM[k],p));if(z<best)best=z;}ATab.set(key,best);return best;}
function mixedMasks(r){let ar=r.ar,n=ar.length,local=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&bm(f))?1<<j:0),0)),out=[],rootV=sqt(ce(r.V*Q,r.F));for(let m=0;m<(1<<n);m++){let s=0,h=0,p=0,ok=true;for(let i=0;i<n;i++)if(m>>i&1){let d=popi(local[i]&m)-1,nn=r.es[i][1];if(d>1){ok=false;break}if(d===0){if(nn===1)s++;else h++;}else{let j=31-Math.clz32((local[i]&m)&~(1<<i));if(nn!==1||r.es[j][1]!==1){ok=false;break;}p++;}}if(!ok)continue;assert(!(p%2),"pair blocks");out.push({m,a:min(rootV,mixAtt(s,h,p/2)),k:popi(m)});}return out;}
let B10=Array.from({length:8},()=>[]),bSeen=new Set;
for(let r of compute(10)){let V=rawV(r.ar),tr=cm(powq(r1b,10),V);for(let t of trans){let ar=r.ar.map(e=>t[e]),m=mask(ar),key=m.toString();if(bSeen.has(key))continue;bSeen.add(key);let q=loopcharge(ar);B10[q].push({m,tr});}}
assert(bSeen.size===698112,"simple10 complete");
function ptrace(list,mp,mask0){let M=new Map;for(let r of list)padd(M,mp.get(r.m&mask0),r.tr);return M;}
for(let r of reps){let s=r.s,n=BigInt(r.n),lam=r.lam,F=r.F,ms=mixedMasks(r),mp=mapPatterns(r);TrH[s]+=n*cm(lam,r.V);
let hm=ptrace(allH[r.q],mp,r.mask);for(let j=0;j<targets.length;j++){let w=solveVec([hm],ms,[targets[j]],targets[j],2);W[s][j]+=n*cm(lam,cm(F,w));}
let bm=ptrace(B10[r.q],mp,r.mask),xb=solveVec([bm],ms,[etaB[10][s]],etaB[10][s],2),pb=solveVec([bm],ms,[etaB[10][s]],etaB[10][s],1);XB[s]+=n*cm(lam,cm(F,xb));PB[s]+=n*cm(lam,cm(F,min(cm(pb,pb),cm(etaB[10][s],xb))));
let {R8,S10,T8}=tightCountTrace(r);padd(R8,(1<<r.ar.length)-1,cp(".000000077873"));let maps=[lowPat(r,4),lowPat(r,6),T8,R8,S10],caps=[cap4[s],cap6[s],cap8[s],capR[s],capS[s]],pp=[],xx=[];
for(let i=0;i<5;i++){let p=solveVec([maps[i]],ms,[caps[i]],caps[i],1),x=solveVec([maps[i]],ms,[caps[i]],caps[i],2);p=cm(F,min(cm(p,p),cm(caps[i],x)));x=cm(F,x);pp.push(p);xx.push(x);EP[s][i]+=n*cm(lam,p);EX[s][i]+=n*cm(lam,x);}
let pt=sum(pp),pk=sum(pp.slice(0,4));for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){let o=opCross(i,j,s,caps[i],caps[j]),z=min(sqt(cm(pp[i],pp[j])),cm(o,sqt(cm(xx[i],xx[j]))));pt+=2n*z;if(j<4)pk+=2n*z;}
Ptot[s]+=n*cm(lam,pt);PtotK[s]+=n*cm(lam,pk);PtotS[s]+=n*cm(lam,pp[4]);
}
for(let s of[1,2]){for(let arr of[EX,EP,W])arr[s]=arr[s].map(x=>ce(x,3n));for(let arr of[Ptot,PtotK,PtotS,XB,PB,TrH])arr[s]=ce(arr[s],3n);}
let EH=W.map((a,s)=>a.reduce((b,w,j)=>min(b,w>cm(ce(w*Q,targets[j]),ce(w*Q,targets[j]))?w:cm(ce(w*Q,targets[j]),ce(w*Q,targets[j]))),Q)),OH=EH.map(sqt);
let EC=Array(4).fill(0n),pc=Array(4).fill(0n),qc=Array(4).fill(0n);
for(let s=0;s<4;s++){let caps=[cap4[s],cap6[s],cap8[s],capR[s],capS[s]],p=EP[s].slice(),x=EX[s].slice();for(let i=0;i<5;i++){x[i]=min(x[i],sqt(cm(EF[i][s],EH[s])));p[i]=min(p[i],min(cm(caps[i],x[i]),cm(OH[s],EF[i][s])));}EC[s]=sum(x);let pt=sum(p);for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){let o=opCross(i,j,s,caps[i],caps[j]);pt+=2n*min(sqt(cm(p[i],p[j])),cm(o,sqt(cm(x[i],x[j]))));}pc[s]=min(pt,min(Ptot[s],cm(OH[s],EA[s])));qc[s]=min(cm(OH[s],EC[s]),cm(capK[s]+capS[s],EH[s]));}
console.log(JSON.stringify({reps:reps.length,counts,CN,EH,OH,TrH,W,EX,EP,Ptot,PtotK,PtotS,XB,PB,EC,pc,qc},(_,x)=>typeof x==="bigint"?String(x):x));

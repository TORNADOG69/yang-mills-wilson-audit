
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}

let loops=[];for(let L of[4,6,8])for(let s=0;s<64;s++){function dfs(v,path,es,disp){if(path.length===L){for(let[w,e]of adj[v])if(w===s&&path[1]<v){let ar=es.concat(e),ch=[0,0,0];for(let i of ar){let[u,t,a]=E[i];if(xyz(u)[a]===3&&xyz(t)[a]===0)ch[a]^=1}let n=ch.reduce((a,b)=>a+b,0),a=L===4?(n?"W":"P"):(n?"C":new Set(ar.map(i=>E[i][2])).size===2?"R":"N");if(a==="N"){let cnt=[0,1,2].map(k=>ar.filter(i=>E[i][2]===k).length);let shared=0;for(let k=0;k<3;k++){let cs=[...new Set(path.map(v=>xyz(v)[k]))],lo=cs.find(x=>!cs.includes((x+3)%4)),hi=(lo+1)%4;let top=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===hi),bot=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===lo);if(top.length===2&&bot.length===2){let mt=new Set(top.map(i=>{let[u,t]=E[i],p=xyz(u),q=xyz(t);p[k]=q[k]=lo;return Eid.get(key(id(...p),id(...q)))}));if(bot.every(i=>mt.has(i)))shared++}}a=shared?"H":"S"}let m=path.reduce((s,v)=>s|1n<<BigInt(v),0n);loops.push({L,path,ar,ch,type:a,m,counts:{}})}return}for(let[w,e]of adj[v])if(w>s&&!path.includes(w))dfs(w,path.concat(w),es.concat(e),disp)}dfs(s,[s],[],[])}


const bm=e=>1n<<BigInt(e),mask=ar=>ar.reduce((s,e)=>s|bm(e),0n),pop=m=>{let n=0;while(m){m&=m-1n;n++}return n};for(let l of loops)l.em=mask(l.ar);
let A=loops.filter(l=>l.L===4),B=loops.filter(l=>l.L===6),C8=loops.filter(l=>l.L===8);

const bi=b=>b.toString(2).length-1,Cf=E.map((x,i)=>bm(i));for(let a of A)if(a.type==="P")for(let e of a.ar)Cf[e]|=a.em;
function qualifies(a,b){if(a.em&b.em)return 0;let v=pop(a.m&b.m);return v>0?v:0}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],trans=[];for(let p of perms)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let sh=xyz(t),f=v=>{let c=xyz(v);return id(...p.map((a,j)=>sh[j]+(((sg>>j)&1)?-1:1)*c[a]))},em=new Uint8Array(192);for(let e=0;e<192;e++)em[e]=Eid.get(key(f(E[e][0]),f(E[e][1])));trans.push(em)}
function tm(l,t){return mask(l.ar.map(e=>t[e]))}
function orbits(X,Y,typ){let mx=new Map(X.map((x,i)=>[x.em,i])),my=new Map(Y.map((y,i)=>[y.em,i])),seen=new Set,reps=[];for(let i=0;i<X.length;i++)if(!seen.has(i)){let a=X[i],os=new Set,stab=[];for(let t of trans){let m=tm(a,t),j=mx.get(m);if(j===undefined)throw Error("A orb");os.add(j);if(j===i)stab.push(t)}for(let j of os)seen.add(j);let by=new Set;for(let j=0;j<Y.length;j++){if(by.has(j)||!qualifies(a,Y[j]))continue;let b=Y[j],s=new Set;for(let t of stab){let l=my.get(tm(b,t));if(l===undefined||!qualifies(a,Y[l]))throw Error("B orb");s.add(l)}for(let l of s)by.add(l);let n=os.size*s.size/(typ===66?2:1);if(!Number.isInteger(n))throw Error("half");let v=qualifies(a,b);if(v>2)throw Error('unknown v');reps.push({a,b,n,v,typ,q:a.ch.reduce((s,u,i)=>s+((u^b.ch[i])<<i),0)})}}return reps}
let pairReps=orbits(A,C8,48).concat(orbits(B,B,66)),pairs={},rows=[],rowmap=new Map,tab={};for(let rep of pairReps){let key=rep.typ+':'+rep.v;pairs[key]=(pairs[key]||0)+rep.n;let ar=[...new Set(rep.a.ar.concat(rep.b.ar))],orb=new Set,canon=null;for(let t of trans){let m=mask(ar.map(e=>t[e]));orb.add(m);if(canon===null||m<canon)canon=m}if(rowmap.has(canon))continue;rowmap.set(canon,rows.length);let deg=new Uint8Array(64);for(let e of ar){let [u,v]=E[e];deg[u]++;deg[v]++}if([...deg].filter(x=>x===4).length!==rep.v||[...deg].some(x=>x&&x!==2&&x!==4))throw Error('topology');rows.push({a:rep.a,b:rep.b,ar,n:orb.size,v:rep.v,q:rep.q});let tag=rep.v+':'+pop(BigInt(rep.q));tab[tag]=(tab[tag]||0)+orb.size;}

function assert(x,m){if(!x)throw Error(m)}
assert(rows.length===835&&rows.reduce((s,l)=>s+l.n,0)===2184000,"union orbit count");
const Q=10n**18n,ce=(a,b)=>(a+b-1n)/b,cp=s=>{let[a,b=""]=String(s).split(".");return BigInt(a||0)*Q+BigInt(b.padEnd(18,"0"))},cm=(a,b)=>ce(a*b,Q),powq=(a,n)=>{let z=Q;for(let k=0;k<n;k++)z=cm(z,a);return z};
function sqrtq(a){if(!a)return 0n;let l=0n,u=Q;while(u*u<a*Q)u*=2n;while(u-l>1n){let m=(l+u)/2n;if(m*m>=a*Q)u=m;else l=m}return u}
const r=cp(".576"),r2=cp(".275"),r1=cp(".2402"),rr=cp(".0145"),hh=[0n,0n,cp(".000824"),cp(".00001195"),cp(".000000174")],att=Array.from({length:13},(_,k)=>k===0?cp(".45625"):cm(powq(r,2*Math.min(k,11)),powq(cp(".659"),2*Math.max(k-11,0)))),vars=Array.from({length:9},(_,k)=>Q+3n*powq(r2,k)),attF=att.map(x=>Number(x)/Number(Q));
function popi(x){let n=0;while(x){x&=x-1;n++}return n}
function masks(ar){let n=ar.length,local=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&bm(f))?1<<j:0),0)),ok=new Uint8Array(1<<n),all=[0];ok[0]=1;for(let m=1;m<ok.length;m++){let t=m&-m,i=31-Math.clz32(t),p=m^t;if(ok[p]&&!(local[i]&p)){ok[m]=1;all.push(m)}}return all.map(m=>({m,k:popi(m)}))}
function slices(vertices){let s=[0,0,0];for(let v of vertices){let p=xyz(v);for(let i=0;i<3;i++)s[i]|=1<<p[i]}return s}
for(let l of A.concat(B)){l.q=l.ch.reduce((s,x,i)=>s+(x<<i),0);l.sm=slices(l.path);l.k=masks(l.ar).reduce((s,x)=>Math.max(s,x.k),0);l.V=vars[l.k]}
let pat=Array.from({length:16},()=>Array.from({length:16},()=>[]));function arc(s,l){let m=0;for(let j=0;j<=l;j++)m|=1<<((s+j)%4);return m}
for(let x=1;x<16;x++)for(let y=1;y<16;y++)if(!(x&y)){let p=new Set;for(let sf=0;sf<4;sf++)for(let lf=0;lf<=2;lf++)if((arc(sf,lf)&x)===x)for(let sc=0;sc<4;sc++)for(let lc=0;lc<=2;lc++)if((arc(sc,lc)&y)===y){let g1=((sc-sf+4)%4)-lf,g2=4-lf-lc-g1;if(g1>=1&&g2>=1){let st=[lf,lc,g1,g2].join(",");if(!p.has(st)){p.add(st);pat[x][y].push([lf,lc,g1,g2])}}}}
const fsum={1:ce(16n*Q,3n),2:ce(128n*Q,3n)},cache=new Map;
function tcap(rep,a,score,p,scalar=false){let [lH,lA,d1,d2]=p,key=[scalar?0:rep.v,scalar?rep.scalarV.toString():'',rep.q?1:0,a.L,a.k,score?1:0,...p].join(',');if(cache.has(key))return cache.get(key);
let FF=scalar?16n*Q:fsum[rep.v],M=sqrtq(FF),raw=scalar?rep.scalarV:cm(cp(".45625"),FF),th=hh[4-lH]+hh[4],vh=raw+cm(FF,th),nh=M+(rep.q?0n:sqrtq(raw)+cm(M,th));
let ta=hh[4-lA]+hh[4],av=score?cp(".109636"):sqrtq(a.V+4n*ta),an=score?cp("2.505"):2n*Q+(rep.q?0n:cp(a.L===4?".485208":".192")+2n*ta);
let z=cm(powq(rr,d1)+powq(rr,d2),cm(sqrtq(vh),av))+cm(cm(nh,an),cm(hh[2],powq(rr,d1+d2-2))+(rep.q?0n:cm(hh[4-lH],hh[4-lA])));let w=cm(z,z);cache.set(key,w);return w}
function transfer(rep,a,scalar=false){let u=null;for(let axis=0;axis<3;axis++){let x=rep.sm[axis],y=a.sm[axis];for(let p of pat[x][y]){let score=a.L===4&&a.q===0&&(y&(y-1))!==0&&p[1]===1,z=tcap(rep,a,score,p,scalar);if(u===null||z<u)u=z}}return u}
function patadd(M,p,a){let s=M.get(p);if(s){s.n++;s.tr+=a.V}else M.set(p,{p,n:1,tr:a.V})}

let pairCount=new Map;for(let a of A)if(a.type==="P")for(let i=0;i<a.ar.length;i++)for(let j=i+1;j<a.ar.length;j++){let e=Math.min(a.ar[i],a.ar[j]),f=Math.max(a.ar[i],a.ar[j]),k=e*192+f;pairCount.set(k,(pairCount.get(k)||0)+1)}for(let n of pairCount.values())assert(n===1,"unique common plaquette");
function blockMasks(ar){let n=ar.length,local=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&bm(f))?1<<j:0),0)),out=[];for(let m=0;m<(1<<n);m++){let sum=0,k=popi(m),ok=true;for(let i=0;i<n;i++)if(m>>i&1){let d=popi(local[i]&m)-1;if(d>1){ok=false;break}sum+=d}if(!ok)continue;assert(sum%2===0,"pair components");let p=sum/2,s=k-2*p,nb=s+p;let at=nb===0?cp(".45625"):nb<=11?cm(powq(cp(".576"),2*s),powq(cp(".499"),2*p)):cm(powq(cp(".576"),22),powq(cp(".659"),2*(nb-11)));out.push({m,k,s,p,nb,at})}return out}

function solve(M,ms,eta,rep){let p=[...M.values()];if(!p.length)return {cost:0n,g:0};let mf=Number(eta)/Number(Q),candidates=ms.map(x=>({m:x.m,k:x.k,at:x.at,af:Number(x.at)/Number(Q),eligible:[],count:0,trace:0,base:0}));let rev=p.map(()=>[]);
for(let k=0;k<candidates.length;k++){let x=candidates[k];for(let j=0;j<p.length;j++)if(!(x.m&p[j].p)){x.eligible.push(j);rev[j].push(k)}}
for(let j=0;j<p.length;j++){let z=p[j];z.tf=Number(z.tr)/Number(Q);let am=rev[j].reduce((m,i)=>Math.min(m,candidates[i].af),Infinity);z.base=Math.min(mf,z.tf)*am}
let best=null;
for(let method=0;method<3;method++){let active=Array(p.length).fill(true),left=p.length,total=0n,g=0;
for(let x of candidates){x.count=0;x.trace=0;x.base=0;for(let j of x.eligible){x.count+=p[j].n;x.trace+=p[j].tf;x.base+=p[j].base}}
while(left){let idx=-1,val=-Infinity;for(let i=0;i<candidates.length;i++){let x=candidates[i];if(x.count===0)continue;let cost=Math.min(mf,x.trace)*x.af,score=method===0?x.base-cost:method===1?-cost/x.count:-Math.log(x.af)+x.count/100000;if(score>val){val=score;idx=i}}assert(idx>=0,"cover nonempty");let x=candidates[idx],tr=0n,assigned=0;for(let j of x.eligible)if(active[j]){assert((x.m&p[j].p)===0,"private group");active[j]=false;left--;assigned++;tr+=p[j].tr;for(let i of rev[j]){let y=candidates[i];y.count-=p[j].n;y.trace-=p[j].tf;y.base-=p[j].base}}assert(assigned>0,"group covers");total+=cm(x.at,tr<eta?tr:eta);g++}
if(best===null||total<best.cost)best={cost:total,g}
}
return {cost:cm(fsum[rep.v],best.cost),g:best.g};
}
let out={},scalarOut={},diagn={rows:rows.length};
for(let rep of rows){rep.sm=slices([...new Set(rep.ar.flatMap(e=>E[e].slice(0,2)))]);let im=masks(rep.ar),ms=blockMasks(rep.ar);if(rep.v===1){rep.scalarV=100n*Q;for(let m of im){let p=0;for(let i=0;i<rep.ar.length;i++)if(m.m>>i&1&&rep.a.em&bm(rep.ar[i]))p++;let q=m.k-p,va=vars[p],vb=vars[q],v=cm(va,vb);if(v<rep.scalarV)rep.scalarV=v}}for(let L of[4,6]){let sector=pop(BigInt(rep.q));if(sector>1)continue;let eta=cp(L===4?(sector?"4.43":"1.517"):(sector?"7.136":"71.12")),all=new Map,comp=new Map,tc=0n,scal=0n,nn=0,nsep=0;
for(let a of L===4?A:B){if(a.q!==rep.q)continue;let p=rep.ar.reduce((s,e,i)=>s|((a.em&bm(e))?1<<i:0),0);patadd(all,p,a);nn++;let z=transfer(rep,a);if(z===null)patadd(comp,p,a);else{tc+=z;nsep++;if(rep.v===1){let z=tcap;let s=transfer(rep,a,true);assert(s!==null,'scalar separation');scal+=s}}}
let u=solve(all,ms,eta,rep),v=solve(comp,ms,eta,rep),use=tc+v.cost<u.cost,best=use?tc+v.cost:u.cost,k=[rep.v,L,sector].join(',');
let z=out[k]||(out[k]={count:0,pairs:0,sep:0,sepUsed:0,groups:0,unweighted:0n,allOnly:0n,combined:0n});z.count+=rep.n;z.pairs+=rep.n*nn;z.sep+=rep.n*nsep;if(use)z.sepUsed+=rep.n;z.groups+=rep.n*(use?v.g:u.g);z.unweighted+=BigInt(rep.n)*best;z.allOnly+=BigInt(rep.n)*u.cost;z.combined+=BigInt(rep.n)*(tc+v.cost);if(rep.v===1){let sk=[rep.a.L===4?48:66,L,sector].join(',');let g=scalarOut[sk]||(scalarOut[sk]={pairs:0,weighted:0n});g.pairs+=rep.n*nsep;g.weighted+=BigInt(rep.n)*scal;}
}}
for(let[k,z]of Object.entries(out)){let [v,L,s]=k.split(",").map(Number);let w=powq(r1,12+L);z.weighted=cm(z.unweighted,w);z.allWeighted=cm(z.allOnly,w);z.combinedWeighted=cm(z.combined,w);if(s){z.weighted=ce(z.weighted,3n);z.allWeighted=ce(z.allWeighted,3n);z.combinedWeighted=ce(z.combinedWeighted,3n)}}
for(let[k,z]of Object.entries(scalarOut)){let [v,L,s]=k.split(',').map(Number);z.weighted=cm(z.weighted,powq(r1,12+L));if(s)z.weighted=ce(z.weighted,3n)}
console.log(JSON.stringify({out,scalarOut},(_,x)=>typeof x==='bigint'?x.toString():x));

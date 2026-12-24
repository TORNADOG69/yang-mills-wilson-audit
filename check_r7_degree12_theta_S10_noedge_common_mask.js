
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}

let loops=[];for(let L of[4,6,8])for(let s=0;s<64;s++){function dfs(v,path,es,disp){if(path.length===L){for(let[w,e]of adj[v])if(w===s&&path[1]<v){let ar=es.concat(e),ch=[0,0,0];for(let i of ar){let[u,t,a]=E[i];if(xyz(u)[a]===3&&xyz(t)[a]===0)ch[a]^=1}let n=ch.reduce((a,b)=>a+b,0),a=L===4?(n?"W":"P"):(n?"C":new Set(ar.map(i=>E[i][2])).size===2?"R":"N");if(a==="N"){let cnt=[0,1,2].map(k=>ar.filter(i=>E[i][2]===k).length);let shared=0;for(let k=0;k<3;k++){let cs=[...new Set(path.map(v=>xyz(v)[k]))],lo=cs.find(x=>!cs.includes((x+3)%4)),hi=(lo+1)%4;let top=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===hi),bot=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===lo);if(top.length===2&&bot.length===2){let mt=new Set(top.map(i=>{let[u,t]=E[i],p=xyz(u),q=xyz(t);p[k]=q[k]=lo;return Eid.get(key(id(...p),id(...q)))}));if(bot.every(i=>mt.has(i)))shared++}}a=shared?"H":"S"}let m=path.reduce((s,v)=>s|1n<<BigInt(v),0n);loops.push({L,path,ar,ch,type:a,m,counts:{}})}return}for(let[w,e]of adj[v])if(w>s&&!path.includes(w))dfs(w,path.concat(w),es.concat(e),disp)}dfs(s,[s],[],[])}


const bm=e=>1n<<BigInt(e),mask=ar=>ar.reduce((s,e)=>s|bm(e),0n),pop=m=>{let n=0;while(m){m&=m-1n;n++}return n};for(let l of loops)l.em=mask(l.ar);
let A=loops.filter(l=>l.L===4),B=loops.filter(l=>l.L===6),C8=loops.filter(l=>l.L===8);

const bi=b=>b.toString(2).length-1,Cf=E.map((x,i)=>bm(i));for(let a of A)if(a.type==="P")for(let e of a.ar)Cf[e]|=a.em;
const N=1601280;
function ch(a,b){return a.ch.reduce((s,x,k)=>s+((x^b.ch[k])<<k),0)}
function qualifies(a,b){let h=a.em&b.em;if(!h)return 0;let k=pop(h);return pop(a.m&b.m)===k+1?k:0}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],trans=[];for(let p of perms)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let sh=xyz(t),f=v=>{let c=xyz(v);return id(...p.map((a,j)=>sh[j]+(((sg>>j)&1)?-1:1)*c[a]))},em=new Uint8Array(192);for(let e=0;e<192;e++)em[e]=Eid.get(key(f(E[e][0]),f(E[e][1])));trans.push(em)}
function tm(l,t){return mask(l.ar.map(e=>t[e]))}
function orbits(X,Y,typ){let mx=new Map(X.map((x,i)=>[x.em,i])),my=new Map(Y.map((y,i)=>[y.em,i])),seen=new Set,reps=[];for(let i=0;i<X.length;i++)if(!seen.has(i)){let a=X[i],os=new Set,stab=[];for(let t of trans){let m=tm(a,t),j=mx.get(m);if(j===undefined)throw Error("A orb");os.add(j);if(j===i)stab.push(t)}for(let j of os)seen.add(j);let by=new Set;for(let j=0;j<Y.length;j++){if(by.has(j)||!qualifies(a,Y[j]))continue;let b=Y[j],s=new Set;for(let t of stab){let l=my.get(tm(b,t));if(l===undefined||!qualifies(a,Y[l]))throw Error("B orb");s.add(l)}for(let l of s)by.add(l);let n=os.size*s.size/(typ?2:1);if(!Number.isInteger(n))throw Error("half");reps.push({a,b,n,k:qualifies(a,b),ch:ch(a,b)})}}return reps}
let reps=orbits(A,C8,0).concat(orbits(B,B,1)),nrep=reps.reduce((s,x)=>s+x.n,0);if(nrep!==N)throw Error("orbit total "+nrep);

const Q=10n**18n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(18)).slice(0,18))},mp=(a,b)=>ce(a*b,Q),sq=a=>mp(a,a),pw=(a,n)=>{let p=Q;while(n--)p=mp(p,a);return p},min=(a,b)=>a<b?a:b,num=x=>Number(x)/Number(Q),r=P(".658048"),V=P("4.8");

let lam1=P('.2402'),lam2=P('.039227'),lam=[0n,...[1,2,3,4].map(k=>mp(pw(lam2,k),pw(lam1,12-2*k)))],M=Array.from({length:61},(_,w)=>min(V,12n*pw(r,w)));let lA=A,lB=B;for(let l of lA.concat(lB)){l.chv=l.ch.reduce((s,x,i)=>s+(x<<i),0);l.wX=l.L===4?(l.type==="P"?P("2.486"):P("1.458")):(l.type==="C"?P("1.458"):P("1.817"));l.wR=l.L===4?(l.type==="P"?P("2.311"):P("1.458")):(l.type==="C"?P("1.458"):P("1.752"));}
let etaZ=[P(".020254"),P(".005851"),P(".000709"),0n],etaQ=[P(".008200"),P(".003412"),P(".000709"),0n],lamAB=pw(lam1,10),totZ=[0n,0n,0n,0n],totQ=[0n,0n,0n,0n];
const col=E.map(([v,t,a])=>{const c=xyz(v),al=[0,2,3],be=[[0,1,2],[1,0,3],[2,3,0]];let q=al[a];for(let j=0;j<3;j++)if(j!==a&&(c[j]&1))q^=be[a][j];return q});
let masks=[0,1,2,3].map(c=>E.reduce((m,_,e)=>m|(col[e]===c?bm(e):0n),0n)),rho=P('.811203'),totZ2=[0n,0n,0n,0n],totQ2=[0n,0n,0n,0n];for(let a of A)if(a.type==='P'){if(new Set(a.ar.map(e=>col[e])).size!==4)throw Error('color')}
for(let rep of reps){let ar=[...new Set(rep.a.ar.concat(rep.b.ar))],h=rep.a.em&rep.b.em,L=ar.length,all=(1<<L)-1,adj=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&bm(f))?(1<<j):0),0)),w=ar.map(e=>(h&bm(e))?5:2),dp=Array(1<<L).fill(-1),sel=new Uint32Array(1<<L);dp[0]=0;function f(m){if(dp[m]>=0)return dp[m];let t=m&-m,i=31-Math.clz32(t),x=m^t,y=m&~adj[i],a=f(x),b=w[i]+f(y);if(b>a){dp[m]=b;sel[m]=sel[y]|t}else{dp[m]=a;sel[m]=sel[x]}return dp[m]}
 let W=f(all),best=sel[all],idx=new Int32Array(192),conf=rep.a.em|rep.b.em;for(let i=0;i<L;i++)if(best>>i&1){idx[ar[i]]=1<<i;conf|=Cf[ar[i]]}
 let z=pop(BigInt(rep.ch)),bestQ=null,bestZ=null;
 for(let color of masks){let low=color&~conf;
 function group(arr){let m=new Map;for(let l of arr){let j=0;for(let e of l.ar)j|=idx[e];let key=j*8+l.chv,old=m.get(key)||[0n,0n,0n,0n,0n],k=pop(l.em&low),mu=l.chv?0n:l.L===4?P('.49'):P('.2'),sR=4n*pw(r,k),sX=sq(2n*pw(rho,k)+mu);old[0]+=min(l.wX,sX);old[1]+=min(l.wR,sR);old[2]++;old[3]+=sX;old[4]+=sR;m.set(key,old)}return [...m.entries()].map(([k,v])=>[k>>3,k&7,...v])}
 let gA=group(lA),gB=group(lB),traceX=new Map,traceR=new Map,opX=new Map,opR=new Map;for(let [a,ca,xa,ra,na,sxa,sra]of gA)for(let[b,cb,xb,rb,nb,sxb,srb]of gB)if((ca^cb)===rep.ch){let j=a|b;traceX.set(j,(traceX.get(j)||0n)+mp(xa,xb));traceR.set(j,(traceR.get(j)||0n)+mp(ra,rb));let etaA=min(P(ca?'4.43':'1.517'),min(mp(na*Q,P(ca?'1.042':'1')),sxa)),etaB=min(P(cb?'7.136':'71.12'),min(mp(nb*Q,P(cb?'1.042':'1.351')),sxb)),AX=min(mp(xa,xb),min(mp(etaA,sxb),mp(etaB,sxa))),AR=min(mp(ra,rb),min(mp(min(etaA+na*P(ca?'0':'.2401'),sra),srb),mp(min(etaB+nb*P(cb?'0':'.04'),srb),sra)));opX.set(j,(opX.get(j)||0n)+AX);opR.set(j,(opR.get(j)||0n)+AR)}
 let sumQ=0n,sumZ=0n;for(let[J,tr]of traceX){let mask=best&~J,ww=0;while(mask){let t=mask&-mask,i=31-Math.clz32(t);ww+=w[i];mask^=t}sumQ+=mp(min(etaQ[z],mp(lamAB,min(tr,opX.get(J)))),M[ww]);sumZ+=mp(min(etaZ[z],mp(lamAB,min(traceR.get(J),opR.get(J)))),M[ww]);}
 if(bestQ===null||sumQ<bestQ)bestQ=sumQ;if(bestZ===null||sumZ<bestZ)bestZ=sumZ;
 }
 totQ2[z]+=BigInt(rep.n)*mp(lam[rep.k],bestQ);totZ2[z]+=BigInt(rep.n)*mp(lam[rep.k],bestZ);
}
if(!(totQ2[0]<P('.000100109')&&totQ2[1]<P('.000070780')&&totQ2[2]<P('.000003161')&&totZ2[0]<P('.000269709')&&totZ2[1]<P('.000149055')&&totZ2[2]<P('.000003161')))throw Error('common mask noedge cross');return {orbits:reps.length,Q:totQ2.map(num),Z:totZ2.map(num)};

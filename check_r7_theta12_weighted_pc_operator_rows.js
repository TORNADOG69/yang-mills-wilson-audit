
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}

let loops=[];for(let L of[4,6,8])for(let s=0;s<64;s++){function dfs(v,path,es,disp){if(path.length===L){for(let[w,e]of adj[v])if(w===s&&path[1]<v){let ar=es.concat(e),ch=[0,0,0];for(let i of ar){let[u,t,a]=E[i];if(xyz(u)[a]===3&&xyz(t)[a]===0)ch[a]^=1}let n=ch.reduce((a,b)=>a+b,0),a=L===4?(n?"W":"P"):(n?"C":new Set(ar.map(i=>E[i][2])).size===2?"R":"N");if(a==="N"){let cnt=[0,1,2].map(k=>ar.filter(i=>E[i][2]===k).length);let shared=0;for(let k=0;k<3;k++){let cs=[...new Set(path.map(v=>xyz(v)[k]))],lo=cs.find(x=>!cs.includes((x+3)%4)),hi=(lo+1)%4;let top=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===hi),bot=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===lo);if(top.length===2&&bot.length===2){let mt=new Set(top.map(i=>{let[u,t]=E[i],p=xyz(u),q=xyz(t);p[k]=q[k]=lo;return Eid.get(key(id(...p),id(...q)))}));if(bot.every(i=>mt.has(i)))shared++}}a=shared?"H":"S"}let m=path.reduce((s,v)=>s|1n<<BigInt(v),0n);loops.push({L,path,ar,ch,type:a,m,counts:{}})}return}for(let[w,e]of adj[v])if(w>s&&!path.includes(w))dfs(w,path.concat(w),es.concat(e),disp)}dfs(s,[s],[],[])}


const bm=e=>1n<<BigInt(e),mask=ar=>ar.reduce((s,e)=>s|bm(e),0n),pop=m=>{let n=0;while(m){m&=m-1n;n++}return n};for(let l of loops)l.em=mask(l.ar);
let A=loops.filter(l=>l.L===4),B=loops.filter(l=>l.L===6),C8=loops.filter(l=>l.L===8);

const bi=b=>b.toString(2).length-1,Cf=E.map((x,i)=>bm(i));for(let a of A)if(a.type==="P")for(let e of a.ar)Cf[e]|=a.em;
const N=1601280,aid=new Uint16Array(N),bid=new Uint16Array(N),gcode=new Uint8Array(N),type=new Uint8Array(N),ec=new Uint32Array(192),gc=new Uint32Array(5*8);let cnt=0;
function ch(a,b){return a.ch.reduce((s,x,k)=>s+((x^b.ch[k])<<k),0)}
function qualifies(a,b){let h=a.em&b.em;if(!h)return 0;let k=pop(h);return pop(a.m&b.m)===k+1?k:0}
for(let typ=0;typ<2;typ++){let X=typ?B:A,Y=typ?B:C8;for(let i=0;i<X.length;i++){let a=X[i];for(let j=typ?i+1:0;j<Y.length;j++){let b=Y[j],k=qualifies(a,b);if(!k)continue;let g=k*8+ch(a,b);if(cnt>=N)throw Error("overflow");aid[cnt]=i;bid[cnt]=j;gcode[cnt]=g;type[cnt]=typ;cnt++;gc[g]++;for(let e of a.ar)ec[e]++;for(let e of b.ar)if(!(a.em&bm(e)))ec[e]++}}}
if(cnt!==N)throw Error("count "+cnt);
let off=new Uint32Array(193);for(let i=0;i<192;i++)off[i+1]=off[i]+ec[i];let cur=off.slice(),inv=new Uint32Array(off[192]);for(let i=0;i<N;i++){let a=type[i]?B[aid[i]]:A[aid[i]],b=type[i]?B[bid[i]]:C8[bid[i]];for(let e of a.ar)inv[cur[e]++]=i;for(let e of b.ar)if(!(a.em&bm(e)))inv[cur[e]++]=i}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],trans=[];for(let p of perms)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let sh=xyz(t),f=v=>{let c=xyz(v);return id(...p.map((a,j)=>sh[j]+(((sg>>j)&1)?-1:1)*c[a]))},em=new Uint8Array(192);for(let e=0;e<192;e++)em[e]=Eid.get(key(f(E[e][0]),f(E[e][1])));trans.push(em)}
function tm(l,t){return mask(l.ar.map(e=>t[e]))}
function orbits(X,Y,typ){let mx=new Map(X.map((x,i)=>[x.em,i])),my=new Map(Y.map((y,i)=>[y.em,i])),seen=new Set,reps=[];for(let i=0;i<X.length;i++)if(!seen.has(i)){let a=X[i],os=new Set,stab=[];for(let t of trans){let m=tm(a,t),j=mx.get(m);if(j===undefined)throw Error("A orb");os.add(j);if(j===i)stab.push(t)}for(let j of os)seen.add(j);let by=new Set;for(let j=0;j<Y.length;j++){if(by.has(j)||!qualifies(a,Y[j]))continue;let b=Y[j],s=new Set;for(let t of stab){let l=my.get(tm(b,t));if(l===undefined||!qualifies(a,Y[l]))throw Error("B orb");s.add(l)}for(let l of s)by.add(l);let n=os.size*s.size/(typ?2:1);if(!Number.isInteger(n))throw Error("half");reps.push({a,b,n,k:qualifies(a,b),ch:ch(a,b)})}}return reps}
let reps=orbits(A,C8,0).concat(orbits(B,B,1)),nrep=reps.reduce((s,x)=>s+x.n,0);if(nrep!==N)throw Error("orbit total "+nrep);
function best(a,b){let ar=[...new Set(a.ar.concat(b.ar))],h=a.em&b.em,L=ar.length,adj=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&bm(f))?(1<<j):0),0)),w=ar.map(e=>(h&bm(e))?5:2),dp=Array(1<<L).fill(-1),sel=Array(1<<L).fill(0);dp[0]=0;function f(m){if(dp[m]>=0)return dp[m];let t=m&-m,i=31-Math.clz32(t),x=m^t,y=m&~adj[i],a=f(x),b=w[i]+f(y);if(b>a){dp[m]=b;sel[m]=sel[y]|t}else{dp[m]=a;sel[m]=sel[x]}return dp[m]}let wmax=f((1<<L)-1),m=sel[(1<<L)-1];return {w:wmax,edges:ar.map((e,i)=>({e,w:w[i]})).filter((_,i)=>m>>i&1)}}

const groups=new Map(),NR=9,NQ=NR*NR*64,ADD=new Uint8Array(4096),DIF=new Uint8Array(4096);
for(let a=0;a<64;a++)for(let b=0;b<64;b++){let x=xyz(a),y=xyz(b);ADD[a*64+b]=id(...x.map((z,i)=>z+y[i]));DIF[a*64+b]=id(...x.map((z,i)=>z-y[i]));}
const edgeCharge=e=>{let [u,v,a]=E[e];return xyz(u)[a]===3&&xyz(v)[a]===0?1<<a:0};
for(let rep of reps){let edges=[...new Set(rep.a.ar.concat(rep.b.ar))],s=best(rep.a,rep.b),w=s.w,shared=rep.a.em&rep.b.em;for(let tid=0;tid<trans.length;tid+=64){let tr=trans[tid],q=0;for(let e of edges)if(!(shared&bm(e)))q^=edgeCharge(tr[e]);let key=[q,rep.k,w].join(':'),g=groups.get(key);if(!g){g={N:0,first:new Float64Array(NR),second:new Float64Array(NQ)};groups.set(key,g)}g.N+=rep.n;
let atoms=edges.map(e=>{let f=tr[e];return [6+f%3,f/3|0]});for(let {e,w} of s.edges){let f=tr[e];atoms.push([f%3+(w===5?3:0),f/3|0]);}
for(let [t,v] of atoms){g.first[t]+=rep.n;for(let [u,y] of atoms)g.second[(t*NR+u)*64+DIF[y*64+v]]+=rep.n;}
}}
const P=Array.from({length:NR},()=>[]),C=Array.from({length:NR},()=>[]);
for(let a=0;a<3;a++)for(let i=0;i<2;i++){let t=3*i+a,w=i?5:2;P[t].push([6+a,0,w]);P[6+a].push([t,0,w]);for(let f=0;f<192;f++)if(f!==a&&(Cf[a]&bm(f)))for(let j=0;j<2;j++){let v=3*j+f%3,z=f/3|0;C[t].push([v,z,Math.min(w,j?5:2)])}}
function mult(g,C){let d=new Float64Array(NQ);for(let t=0;t<NR;t++)for(let u=0;u<NR;u++)for(let z=0;z<64;z++){let x=g.second[(t*NR+u)*64+z];if(!x)continue;for(let [v,delta,w] of C[u]){let k=(t*NR+v)*64+ADD[z*64+delta];d[k]+=w*x;if(!Number.isSafeInteger(d[k]))throw Error('unsafe incidence')}}return d}
const DP={},DC={},out={};for(let [key,g] of groups){DP[key]=mult(g,P);DC[key]=mult(g,C)}
function first(a,b,C){let m=0n;for(let t=0;t<NR;t++)for(let [u,d,w] of C[t])m+=BigInt(a.first[t])*BigInt(b.first[u])*BigInt(w);return 64n*m}
function second(A,B){let m=0n;for(let t=0;t<NR;t++)for(let u=0;u<NR;u++)for(let d=0;d<64;d++)m+=BigInt(A[(t*NR+u)*64+d])*BigInt(B[(u*NR+t)*64+DIF[d]]);return 64n*m}
const den=3072n**2n;let check=0;
for(let [ka,a] of groups){let na=a.N/48; if(!Number.isInteger(na))throw Error('N');check+=na;for(let [kb,b] of groups){if(ka.split(':')[0]!==kb.split(':')[0])continue;let nb=b.N/48; if(!Number.isInteger(nb))throw Error('N');let M=[BigInt(na)*BigInt(nb)*den,first(a,b,P),first(a,b,C),second(DP[ka],DP[kb]),second(DP[ka],DC[kb]),second(DC[ka],DC[kb])];out[ka+'|'+kb]={M:M.map(String),den:String(den)}}}
if(check!==N)throw Error('θ normalization');
function left(C,g){let d=new Float64Array(NQ);for(let t=0;t<NR;t++)for(let [u,z,m] of C[t])for(let v=0;v<NR;v++)for(let w=0;w<64;w++){let x=g[(u*NR+v)*64+w];if(x){let k=(t*NR+v)*64+ADD[z*64+w];d[k]+=m*x;if(!Number.isSafeInteger(d[k]))throw Error('unsafe left')}}return d}
const BB={};for(let [key,g] of groups){let [,k]=key.split(':').map(Number),D=1000000n**4n*5000n**10n,d=1000000n**BigInt(k)*5000n**BigInt(12-2*k),num=39227n**BigInt(k)*1201n**BigInt(12-2*k)*(D/d);if(D%d)throw Error('kinetic denom');let lp=P.map(ls=>ls.reduce((s,[u,d,m])=>s+m*g.first[u],0)),lc=C.map(ls=>ls.reduce((s,[u,d,m])=>s+m*g.first[u],0));BB[key]={N:g.N,num,lp,lc,KPP:left(P,DP[key]),KPC:left(P,DC[key]),KCC:left(C,DC[key])}}
let kernels={},D=1000000n**4n*5000n**10n*3072n,up=x=>{x*=1000000n;return x<0n?x/D:(x+D-1n)/D};
for(let [ka,ag] of groups){let [q,k,w]=ka.split(':').map(Number),q0=[0,1,3,7][q.toString(2).replace(/0/g,'').length],c0=0n,lin=Array(NR).fill(0n),quad=Array(NQ).fill(0n);
for(let [kb,b] of Object.entries(BB)){let [r,l,v]=kb.split(':').map(Number);if(r!==q)continue;let key=q0+':'+k+':'+w+'|'+q0+':'+l+':'+v,c=cert[key].map(BigInt);c0+=c[0]*BigInt(b.N)*64n*b.num;for(let t=0;t<NR;t++)lin[t]+=(c[1]*BigInt(b.lp[t])+c[2]*BigInt(b.lc[t]))*b.num;for(let i=0;i<NQ;i++)quad[i]+=(c[3]*BigInt(b.KPP[i])+c[4]*BigInt(b.KPC[i])+c[5]*BigInt(b.KCC[i]))*b.num;}
kernels[ka]={cc:up(c0),ll:lin.map(up),qq:quad.map(up)};}
let max=[0n,0n,0n,0n];for(let rep of reps){let edges=[...new Set(rep.a.ar.concat(rep.b.ar))],s=best(rep.a,rep.b),K=kernels[rep.ch+':'+rep.k+':'+s.w],atoms=edges.map(e=>[6+e%3,e/3|0]);for(let {e,w} of s.edges)atoms.push([e%3+(w===5?3:0),e/3|0]);let v=K.cc;for(let [t,x] of atoms){v+=K.ll[t];for(let [u,y] of atoms)v+=K.qq[(t*NR+u)*64+DIF[y*64+x]];}if(v<0n)throw Error('negative row');let z=rep.ch.toString(2).replace(/0/g,'').length;if(v>max[z])max[z]=v;}
return {N,rows:reps.length,groups:groups.size,eta:max.map(String)};
